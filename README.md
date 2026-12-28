# Cutroom

A self-hosted workspace for two editors to turn authorized recordings into short, source-linked edits. Review meaning, framing and captions before rendering. The local path requires no hosted inference.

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
