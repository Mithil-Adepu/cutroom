from fractions import Fraction
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
import wave

import cutroom as app


class Core(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.db = self.root / "db"
        self.con = app.connect(self.db)
        self.addCleanup(self.con.close)
        self.file = self.root / "sample.mp4"

    def test_clock(self):
        clock = app.Clock(90090, Fraction(1, 90000))
        self.assertEqual(clock.origin, Fraction(1001, 1000))
        self.assertEqual(clock.sample_time(16000), Fraction(2001, 1000))
        negative = app.Clock(-1, Fraction(1, 3))
        self.assertLessEqual(abs(negative.sample_time(0) - negative.origin), Fraction(1, 32000))
        with self.assertRaises(ValueError):
            clock.sample_time(-1)

    def test_local_only(self):
        self.file.write_bytes(b"#EXTM3U\nhttp://example.invalid/")
        with self.assertRaises(PermissionError):
            app.source(self.root, self.file.name, False)
        for name in ("../sample.mp4", str(self.file), "https://x/a.mp4", "a.m3u8", "sample.mp4"):
            with self.assertRaises(ValueError):
                app.source(self.root, name, True)
        self.file.write_bytes(b"\0\0\0\x18ftypisom")
        (self.root / "alias.mov").symlink_to(self.file)
        with self.assertRaises(ValueError):
            app.source(self.root, "alias.mov", True)

    def test_migrations(self):
        self.assertEqual(self.con.execute("PRAGMA user_version").fetchone(), (1,))
        self.con.execute("PRAGMA user_version=2")
        with self.assertRaises(ValueError):
            app.connect(self.db)

    def test_recovery_and_cancel(self):
        one = app.enqueue(self.con, self.file)
        two = app.enqueue(self.con, self.file)
        old, _ = app.claim(self.con, one)
        other = app.connect(self.db)
        self.addCleanup(other.close)
        with self.assertRaises(ValueError):
            app.claim(other, two)
        with self.con:
            self.con.execute("UPDATE jobs SET expires=0 WHERE id=?", (one,))
        new, _ = app.claim(other, one)
        self.assertNotEqual(old, new)
        self.assertTrue(app.cancel(self.con, one))
        self.assertTrue(app.cancel(other, two))
        self.assertFalse(app.cancel(other, two))
        with self.assertRaises(ValueError):
            app.claim(other, one)

    def test_failed_job(self):
        job = app.enqueue(self.con, self.file)
        with self.assertRaises(ValueError):
            app.work(self.con, self.root, job)
        self.assertEqual(self.con.execute("SELECT state FROM jobs").fetchone(), ("failed",))
        self.assertFalse(list(self.root.glob("*.wav")))

    def test_subprocess_limits(self):
        cmd = [sys.executable, "-c"]
        sleep = cmd + ["import time; time.sleep(5)"]
        with self.assertRaises(TimeoutError):
            app.run(sleep, 0.02, lambda: None)
        with self.assertRaises(ValueError):
            app.run(cmd + ["print('a'*1200000)"], 10, lambda: None)

        def stop():
            raise app.Cancelled()

        with self.assertRaises(app.Cancelled):
            app.run(sleep, 10, stop)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
    def test_cli_offset(self):
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i",
                        "color=size=64x64:rate=25:duration=1", "-f", "lavfi", "-i",
                        "sine=frequency=440:sample_rate=48000:duration=1",
                        "-c:v", "mpeg4", "-c:a", "aac", "-output_ts_offset", "3",
                        str(self.file)], timeout=30, check=True)

        def cli(*args):
            return subprocess.check_output([sys.executable, app.__file__, "--state",
                                            str(self.root), *args], timeout=40, text=True).strip()

        job = cli("add", str(self.root), self.file.name, "--authorized")
        cli("run", job)
        saved = json.loads(cli("show", job))
        self.assertEqual(saved["state"], "complete")
        result = saved["result"]
        origin = result["audio_pts"] * Fraction(result["audio_base"])
        self.assertGreater(origin, 2)
        self.assertLessEqual(abs(Fraction(result["sample_zero"]) - origin), Fraction(1, 32000))
        self.assertEqual(result["video_pts"] * Fraction(result["video_base"]), 3)
        with wave.open(str(self.root / result["file"]), "rb") as audio:
            self.assertEqual(audio.getparams()[:3], (1, 2, 16000))
            self.assertTrue(15000 <= audio.getnframes() <= 17500, audio.getnframes())
            self.assertTrue(any(audio.readframes(16000)))


if __name__ == "__main__":
    unittest.main()
