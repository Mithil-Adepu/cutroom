# Local architecture and editor contract

Research snapshot · 2026-12-28 · Vendor and paper references are supplied research, not independently rechecked. Design choices are proposals. Numerical targets are unmeasured.
Two trusted editors share a machine with one active writer per revision. Start with a loopback service and static assets. No mandatory containers, Redis or Celery.

~~~mermaid
flowchart LR
  UI[React TypeScript Vite Tailwind] --> API[FastAPI and Pydantic]
  API --> DB[(SQLite)]
  DB --> W[One leased heavy worker]
  W --> A[Private artifact store]
  W --> DB
  API --> A
~~~

## Interaction contract

Dashboard rows show owner alias, duration, last saved revision, disk use and resumable job state. Project setup requests rights confirmation, language hints, vocabulary, desired length, layout, exclusions and a preview of local storage. Progress shows decoded source time against probed duration or an indeterminate stage, heartbeat age, warnings, cancel and retry. Never animate simulated progress.

Results pair a playable excerpt with source handles, score breakdown, uncertainty, duplication reason and keep/reject controls. The timeline and searchable transcript share a playhead. Selecting words previews the corresponding range. Drag handles snap to safe boundaries with a frame override. Provide keyboard transport, accessible labels, crop keyframes, caption safe guides, audio meters, source comparison, undo/redo and export validation. Settings expose storage cleanup, fonts, device limits and outbound processing disabled by default. On stale save show changed spans and offer a fork.

## Time and revisions

Preserve packet presentation timestamps as integers with rational stream time bases. For PTS 90090 at 1/90000 the source time is 1001/1000 seconds. Keep negative offsets and nonzero starts. For variable frame rate seek to a preceding keyframe then decode to actual timestamps. Never reconstruct time from nominal FPS. Keep half-open intervals. Convert between clocks exactly until final sampling, floor starts and ceil ends. Map discontinuities as separate runs or refuse the edit.

An immutable edit decision list stores schema, revision, parent, source digest, stream IDs, ordered source spans with time bases, anchored word IDs, normalized crop paths keyed by source PTS, layout per span, overlay text and style, gain and fades. Output time is cumulative prior span duration plus time within this span at unit speed. Reordering creates a revision. Undo moves the cursor to its parent, redo chooses a child. Export pins a revision and renderer version.

## Persistence and trust

Target SQLAlchemy repositories with reviewed Alembic migrations. Back up before upgrades and test a populated previous schema. A small initial CLI can use numbered SQLite migrations. Claim in a short immediate transaction, fence writes by lease token, renew during work and recover expired leases. Poll cancellation between batches and terminate children. Write private temporary files, validate, flush, rename on the same volume then commit references. Sweep orphan files after a grace interval. Retry transient failures with a cap and preserve input errors for repair.

~~~mermaid
stateDiagram-v2
  queued --> running
  running --> complete
  running --> failed
  running --> queued: expired lease
  running --> cancelled
  queued --> cancelled
  failed --> queued: explicit retry
~~~

Bind loopback only, allow exact Host and Origin, require session and CSRF protection, reject traversal, symlinks, playlists and arbitrary protocol URLs. Serve artifacts by opaque project-scoped IDs. Keep logs free of media and transcript text. Future hosting requires identity, tenant-scoped repositories, object storage, isolated workers and quotas before network exposure. Test cross-project denial, duplicate claims, crash between rename and commit, and VFR seek round trips. See [SQLite transactions](https://sqlite.org/lang_transaction.html) and [FFmpeg time bases](https://ffmpeg.org/ffmpeg.html).
