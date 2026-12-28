# Cutroom

A self-hosted workspace for two editors to turn authorized recordings into short, source-linked edits. Review meaning, framing and captions before rendering. The local path requires no hosted inference.

## Phase 1 CLI

[Seven core tests passed on Ubuntu](https://github.com/Mithil-Adepu/cutroom/actions/runs/52326864250) at fb60ec0, including synthetic FFmpeg extraction. Transcription and word alignment remain pending.

Use Python 3.11+ and trusted FFmpeg and FFprobe binaries on PATH. On Ubuntu install python3 and ffmpeg from the distribution. There are no Python dependencies. Run from the checkout. CUTROOM_STATE defaults to .cutroom and can be exported in the shell. The example environment file is documentation only.

~~~sh
python3 -m unittest -v
job=$(python3 cutroom.py add /absolute/media recording.mp4 --authorized)
python3 cutroom.py run "$job"
python3 cutroom.py show "$job"
~~~

Use only your own authorized, stable local recording in a trusted directory. Supply a single filename relative to that directory. MP4 and MOV require an initial ftyp box. WebM uses the Matroska demuxer. Audio and video clocks must be present. The CLI selects the first stream of each type. No URL ingestion. Use a private local state directory. The CLI validates input but provides no hostile decoder sandbox.

Run `python3 cutroom.py cancel JOB_ID` from another terminal to cancel. After a hard interruption wait 30 seconds then run the same ID to reclaim the lease. Add a new job after a terminal failure. The show command returns the WAV filename relative to the state directory and original stream clocks. Sample i maps to sample_zero + i/16000 seconds. The origin is rounded once to the nearest sample. Use continuous clocks only. Discontinuities and arbitrary edit lists need additional validation.

## Project

Read [current status](PROJECT_STATUS.md) and [engineering instructions](AGENTS.md) before contributing. Phase 0 records the supplied 2026-12-28 research snapshot. Pricing and dependency observations need fresh verification before adoption.

## Research and design

- [From recording to reviewed excerpt](docs/product-teardown.md)
- [Comparing editor workflows and limits](docs/competitor-comparison.md)
- [Local architecture and editor contract](docs/architecture.md)
- [Dependency decision record](docs/technology-evaluation.md)
- [Selecting defensible excerpts](docs/ai-pipeline.md)
- [From authorized source to final frame](docs/video-processing.md)
- [Resource plan for a fanless 16 GB M5 Air](docs/optimization-strategy.md)
- [Planning costs and external processing](docs/cost-analysis.md)
- [Blind review protocol](docs/benchmarking.md)
- [Release gates](docs/roadmap.md)

## Architecture decisions

- [001 · Modular monolith](docs/adr/001.md)
- [002 · Durable queue](docs/adr/002.md)
- [003 · Source time](docs/adr/003.md)
- [004 · Revisioned edits](docs/adr/004.md)
- [005 · Hybrid discovery](docs/adr/005.md)
- [006 · Editorial scoring](docs/adr/006.md)
- [007 · Optional external AI](docs/adr/007.md)
- [008 · Sequential inference](docs/adr/008.md)
- [009 · Confidence-based framing](docs/adr/009.md)
- [010 · FFmpeg rendering](docs/adr/010.md)
- [011 · Authorized ingestion](docs/adr/011.md)
- [012 · Measured hardware selection](docs/adr/012.md)
