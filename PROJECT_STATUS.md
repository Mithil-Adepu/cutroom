# Project status

## Phase 1 · core started

The CLI implements local validation, stream probing, rational clock metadata, mono PCM extraction, SQLite schema v1, leased execution and cancellation. Seven tests include a temporary FFmpeg offset fixture. [First run](https://github.com/Mithil-Adepu/cutroom/actions/runs/52326465254) failed the offset sample-count check. Commit fb60ec0 rebased audio before resampling while retaining original stream clocks. The [Ubuntu 24.04 rerun](https://github.com/Mithil-Adepu/cutroom/actions/runs/52326864250) passed all seven tests in 1.338 seconds with no skips. This is test-suite time only. Cloud Linux provisioning failed with HTTP 429.

## Phase 0 · documentation complete

The [index](README.md) links ten design studies and twelve decisions based on supplied research dated 2026-12-28. Local-first processing, rational timestamps, revisioned edits and a single durable worker guide implementation.

## Open issues and debt

Confirm vendor limits, model terms, release compatibility and target hardware behavior before adoption. No protected media or model artifacts belong in git. External processing remains disabled.

## Benchmarks

No quality, memory or speed measurements yet. [Evaluation gates](docs/benchmarking.md) include zero misleading or truncated outputs.

## Next

Continue Phase 1 with discontinuity and VFR fixtures, source fingerprinting, orphan cleanup, retry policy, transcription and word alignment. The current CLI has no model, editor, web service or automated queue loop.
