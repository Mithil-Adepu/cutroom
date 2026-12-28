"""Local, single-worker media ingest. Python 3.11+, no Python dependencies."""
from __future__ import annotations

import argparse
from contextlib import closing
from dataclasses import dataclass
from fractions import Fraction
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import threading
import time
from typing import Callable
from uuid import uuid4
import wave

RATE = 16000
MAX_SECONDS = 36000
MAX_BYTES = 10_000_000_000
LEASE = 30
FORMATS = {".mp4": "mov", ".mov": "mov", ".webm": "matroska"}


class Cancelled(Exception):
    pass


@dataclass(frozen=True)
class Clock:
    start: int
    base: Fraction

    @property
    def origin(self) -> Fraction:
        return self.start * self.base

    def sample_time(self, index: int) -> Fraction:
        if index < 0:
            raise ValueError("negative sample")
        return Fraction(round(self.origin * RATE) + index, RATE)


def source(root: Path, name: str, authorized: bool) -> Path:
    if not authorized:
        raise PermissionError("confirm rights with --authorized")
    if not name or Path(name).name != name or any(c in name for c in ":\\\r\n\0"):
        raise ValueError("expected one local filename")
    root = root.resolve(strict=True)
    path = root / name
    if path.suffix.lower() not in FORMATS or path.is_symlink() or not path.is_file():
        raise ValueError("expected a regular MP4, MOV or WebM")
    if not 0 < path.stat().st_size <= MAX_BYTES:
        raise ValueError("empty or oversized input")
    with path.open("rb") as stream:
        header = stream.read(12)
    if FORMATS[path.suffix.lower()] == "mov":
        valid = header[4:8] == b"ftyp"
    else:
        valid = header.startswith(b"\x1aE\xdf\xa3")
    if not valid:
        raise ValueError("unsupported container signature")
    return path


def run(args: list[str], seconds: float, pulse: Callable[[], None]) -> bytes:
    """Bound combined diagnostic output and kill on timeout or lost lease."""
    deadline = time.monotonic() + seconds
    overflow = threading.Event()
    data = bytearray()
    with subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, shell=False) as child:
        pipe = child.stdout
        assert pipe is not None

        def drain() -> None:
            while chunk := pipe.read(65536):
                if len(data) + len(chunk) > 1_048_576:
                    overflow.set()
                    return
                data.extend(chunk)

        reader = threading.Thread(target=drain, daemon=True)
        reader.start()
        try:
            while child.poll() is None:
                pulse()
                if overflow.is_set():
                    raise ValueError("process output limit")
                if time.monotonic() >= deadline:
                    raise TimeoutError("media process timed out")
                try:
                    child.wait(timeout=0.2)
                except subprocess.TimeoutExpired:
                    continue
        finally:
            if child.poll() is None:
                child.kill()
            child.wait()
            reader.join()
        if overflow.is_set():
            raise ValueError("process output limit")
        if child.returncode:
            raise ValueError(f"{args[0]} failed with code {child.returncode}")
    return bytes(data)


def inputs(path: Path) -> list[str]:
    return ["-protocol_whitelist", "file", "-f", FORMATS[path.suffix.lower()],
            "-i", str(path)]


def probe(path: Path, pulse: Callable[[], None]) -> tuple[Clock, Clock]:
    raw = run(["ffprobe", "-v", "error", "-show_entries",
               "format=duration:stream=codec_type,time_base,start_pts,index",
               "-of", "json", *inputs(path)], 30, pulse)
    info = json.loads(raw)
    if not 0 < Fraction(info["format"]["duration"]) <= MAX_SECONDS:
        raise ValueError("invalid duration")

    def clock(kind: str) -> Clock:
        for stream in info["streams"]:
            if stream["codec_type"] == kind:
                base = Fraction(stream["time_base"])
                if base <= 0:
                    raise ValueError("invalid time base")
                return Clock(int(stream["start_pts"]), base)
        raise ValueError(f"missing {kind} stream")

    return clock("audio"), clock("video")


def connect(db: Path) -> sqlite3.Connection:
    con = sqlite3.connect(db, timeout=5)
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            version = con.execute("PRAGMA user_version").fetchone()[0]
            if version == 0:
                con.execute("""CREATE TABLE jobs(
                    id TEXT PRIMARY KEY, source TEXT NOT NULL,
                    state TEXT NOT NULL CHECK(state IN
                    ('queued','running','complete','failed','cancelled')),
                    token TEXT, expires REAL, result TEXT, error TEXT)""")
                con.execute("PRAGMA user_version=1")
            elif version != 1:
                raise ValueError("unknown database version")
    except Exception:
        con.close()
        raise
    return con


def enqueue(con: sqlite3.Connection, path: Path) -> str:
    job = uuid4().hex
    with con:
        con.execute("INSERT INTO jobs(id,source,state) VALUES(?,?,'queued')",
                    (job, str(path)))
    return job


def cancel(con: sqlite3.Connection, job: str) -> bool:
    with con:
        return bool(con.execute("""UPDATE jobs SET state='cancelled',token=NULL,
            expires=NULL WHERE id=? AND state IN ('queued','running')""", (job,)).rowcount)


def claim(con: sqlite3.Connection, job: str) -> tuple[str, Path]:
    token = uuid4().hex
    with con:
        con.execute("BEGIN IMMEDIATE")
        now = time.time()
        con.execute("""UPDATE jobs SET state='queued',token=NULL,expires=NULL
                       WHERE state='running' AND expires<=?""", (now,))
        changed = con.execute("""UPDATE jobs SET state='running',token=?,expires=?
            WHERE id=? AND state='queued' AND NOT EXISTS
            (SELECT 1 FROM jobs WHERE state='running')""", (token, now + LEASE, job))
        if not changed.rowcount:
            raise ValueError("job unavailable or worker busy")
        path = con.execute("SELECT source FROM jobs WHERE id=?", (job,)).fetchone()[0]
    return token, Path(path)


def work(con: sqlite3.Connection, folder: Path, job: str) -> None:
    token, path = claim(con, job)
    target = folder / f"{token}.wav"
    published = False
    renewal = 0.0

    def pulse() -> None:
        nonlocal renewal
        now = time.time()
        if now >= renewal:
            with con:
                changed = con.execute("""UPDATE jobs SET expires=? WHERE id=?
                    AND token=? AND state='running' AND expires>?""",
                                      (now + LEASE, job, token, now))
                if not changed.rowcount:
                    raise Cancelled("job cancelled or lease lost")
            renewal = now + 1

    try:
        source(path.parent, path.name, True)
        before = path.stat()
        audio, video = probe(path, pulse)
        with tempfile.TemporaryDirectory(dir=folder) as tmp:
            wav = Path(tmp) / "audio.wav"
            run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-threads", "1",
                 "-copyts", *inputs(path), "-map", "0:a:0", "-vn", "-ac", "1",
                 "-af", f"aresample={RATE}:async=1:first_pts={round(audio.origin * RATE)}",
                 "-ar", str(RATE), "-c:a", "pcm_s16le", "-fs",
                 str(MAX_SECONDS * RATE * 2 + 65536), str(wav)], 3600, pulse)
            with wave.open(str(wav), "rb") as pcm:
                count = pcm.getnframes()
                if (pcm.getnchannels(), pcm.getsampwidth(), pcm.getframerate()) != (1, 2, RATE):
                    raise ValueError("unexpected PCM format")
                if not 0 < count <= MAX_SECONDS * RATE:
                    raise ValueError("invalid sample count")
                pcm.setpos(count - 1)
                if len(pcm.readframes(1)) != 2:
                    raise ValueError("incomplete audio")
            after = path.stat()
            if (before.st_ino, before.st_size, before.st_mtime_ns) != (
                    after.st_ino, after.st_size, after.st_mtime_ns):
                raise ValueError("source changed")
            result = json.dumps({"schema": 1, "file": target.name, "samples": count,
                                 "rate": RATE, "audio_pts": audio.start,
                                 "audio_base": str(audio.base), "video_pts": video.start,
                                 "video_base": str(video.base),
                                 "sample_zero": str(audio.sample_time(0))})
            os.replace(wav, target)
            with con:
                updated = con.execute("""UPDATE jobs SET state='complete',result=?,
                    token=NULL,expires=NULL WHERE id=? AND token=? AND expires>?""",
                                      (result, job, token, time.time()))
                if not updated.rowcount:
                    raise Cancelled("lost lease")
            published = True
    except Exception as exc:
        with con:
            con.execute("""UPDATE jobs SET state='failed',error=?,token=NULL,
                expires=NULL WHERE id=? AND token=?""", (type(exc).__name__, job, token))
        raise
    finally:
        if not published:
            target.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state", type=Path, default=Path(os.getenv("CUTROOM_STATE", ".cutroom")))
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add")
    add.add_argument("root", type=Path)
    add.add_argument("name")
    add.add_argument("--authorized", action="store_true")
    for action in ("run", "cancel", "show"):
        commands.add_parser(action).add_argument("id")
    args = parser.parse_args()
    folder = args.state.resolve()
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    with closing(connect(folder / "jobs.sqlite")) as con:
        if args.command == "add":
            print(enqueue(con, source(args.root, args.name, args.authorized)))
        elif args.command == "run":
            work(con, folder, args.id)
        elif args.command == "cancel":
            print(cancel(con, args.id))
        else:
            row = con.execute("SELECT state,result,error FROM jobs WHERE id=?", (args.id,)).fetchone()
            if not row:
                raise ValueError("unknown job")
            print(json.dumps({"state": row[0], "result": json.loads(row[1] or "null"),
                              "error": row[2]}))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, sqlite3.Error, Cancelled, KeyError, wave.Error,
            ZeroDivisionError, EOFError) as error:
        raise SystemExit(str(error)) from None
