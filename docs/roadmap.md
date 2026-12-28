# Release gates

Research snapshot · 2026-12-28 · Vendor and paper references are supplied research, not independently rechecked. Design choices are proposals. Numerical targets are unmeasured.
Advance only after recording fixtures, commands, failures and remaining limitations in [project status](../PROJECT_STATUS.md). Use the [benchmark protocol](benchmarking.md) for quality decisions.

|Phase|Deliverable|Exit evidence|
|---|---|---|
|0 Research|Workflow, architecture, alternatives, cost and decisions|Local links resolve, assumptions labeled, reviewable documentation commit|
|1 Core|Authorized ingest, durable jobs, exact clocks, transcription and word timestamps|Synthetic offset, VFR, recovery and cancellation pass. Human-check aligned multilingual sample|
|2 Intelligence|Candidate and context pipeline|Review silent and spoken fixtures, reject misleading cuts and injected IDs|
|3 Vision|Tracking, active speaker and fallback layouts|Measure jitter and attribution, demonstrate manual rescue on overlap|
|4 Editing and render|Revisioned timeline, captions, audio and exports|Undo round trips and decoded aspect, glyph and sync checks pass|
|5 UI|Two-editor loopback workflow|Complete keyboard workflow, stale save and origin denial tests|
|6 Optimization|Bounded caches, backend selection and thermal runs|Record sustained M5 measurements and matched quality comparisons|
|7 Refinement|Frozen blind evaluation|Report 30 then 100 inputs, quality gates and unresolved strata|

If a gate fails, retain the previous working path and log the failing fixture. No deployment or external upload follows automatically.
