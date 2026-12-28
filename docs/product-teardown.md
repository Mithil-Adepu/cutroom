# From recording to reviewed excerpt

Research snapshot · 2026-12-28 · Vendor and paper references are supplied research, not independently rechecked. Design choices are proposals. Numerical targets are unmeasured.
## Observable workflow

The [introduction](https://help.opus.pro/docs/article/introduction-to-opusclip), [uploads](https://help.opus.pro/docs/article/local-file-uploads), [ClipAnything](https://help.opus.pro/docs/article/9947095-clip-anything) and [editor overview](https://www.opus.pro/tools/auto-video-editor) describe turning long recordings into shareable edits. The [score guide](https://help.opus.pro/docs/article/virality-score) describes a 0–99 display and Hook, Flow, Value and Trend. These labels reveal neither training data nor implementation. We infer a need to help editors allocate review time. All implementation columns below describe Cutroom alone.

Let F be frames, P pixels per frame, W words, S sampled frames, C candidates and K retained results. Costs assume fixed model dimensions and bounded windows. Memory excludes model weights.

|Public capability and purpose|Proposed method and necessity|Work / live space|Benefit, failure and alternative|
|---|---|---|---|
|Upload to start a project|Required local probe and streamed fingerprint|Linear bytes / fixed buffer|Avoid reprocessing, reject disguised inputs, offer manual authorized remux|
|Find moments by speech or visuals|Required VAD, ASR and OpenCV novelty|O(FP + W) / O(P + W)|Recover quiet demonstrations, cap slide-change floods, allow manual marks|
|Score to prioritize viewing|Optional rubric and greedy diversity|O(CK) / O(C)|Expose reasons, avoid rewarding empty excitement, offer chronological order|
|Review clip boundaries for meaning|Required adjacent transcript audit|O(W + C) / O(W)|Keep conditions and answers, flag unresolved references for expansion|
|Reframe for mobile|Required safe layout, optional face tracking|O(FP) / O(P + F)|Larger faces can hide slides, revert to fit|
|Caption for silent viewing|Required editable word cues and libass|O(W + FP) / O(W + P)|Improve access, flag drifting names, allow sidecar only|
|Add opening text for orientation|Optional extractive heading|O(W) / O(W)|Clarify premise, drop unsupported promises, retain natural start|
|Style consistently with templates|Optional versioned style tokens|O(W) / O(W)|Repeatable typography, preview collisions, revert to plain|
|Edit and correct before sharing|Required revisioned edit list|O(W) rebuild / O(W) per snapshot|Undo mistakes, detect stale revisions, fork instead of overwriting|
|Export a deliverable|Required FFmpeg streaming encode|O(FP) / bounded frame ring|Stable output, catch sync error by decoding, offer original aspect|

## Failure probes

An editor may get an answer without its question or watch the camera follow a listener. These are anecdotal scenarios consistent with Vizard guidance on [extending selections](https://help.vizard.ai/en/articles/8984381-how-to-extend-and-add-more-content-to-ai-generated-clips) and [incorrect framing](https://help.vizard.ai/en/articles/14671161-why-does-the-ai-frame-the-wrong-person-in-multi-person-videos). They establish no frequency or attribution to Opus. Test a delayed “unless” and a laughing listener. Compare the final render with source context and require a visible repair path for each.
