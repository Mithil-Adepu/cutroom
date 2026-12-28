# Selecting defensible excerpts

Research snapshot · 2026-12-28 · Vendor and paper references are supplied research, not independently rechecked. Design choices are proposals. Numerical targets are unmeasured.
## Evidence and objective

[Rhapsody](https://arxiv.org/abs/2505.19429) uses replay signals. A replay may indicate confusion. [QVHighlights](https://arxiv.org/abs/2107.09609) motivates separating query relevance and local salience. Include [2507.02790](https://arxiv.org/abs/2507.02790) and [2307.03172](https://arxiv.org/abs/2307.03172) in the moment-selection literature review before transferring task metrics. None establishes an editor's willingness to publish. Optimize for complete, truthful excerpts that need little correction.

~~~mermaid
flowchart TD
  Source --> Audio[VAD and aligned words]
  Source --> Scan[Global sparse frame changes]
  Audio --> Turns[Speaker and topic units]
  Turns --> Pool[Multi-scale proposals]
  Scan --> Pool
  Pool --> Gate[Context and length audit]
  Gate --> Rank[Rubric and diversity]
  Rank --> Review[Source-linked human review]
~~~

## 1. Build evidence on the original clock

Decode mono 16 kHz with an explicit sample map. Preserve an independent visual scan across the entire source even where VAD finds nothing. Start with two frames per second plus shot transitions. Compare luminance histograms, structural changes in slide regions and motion after compensating for camera movement. Suppress single-frame flashes. Retain before, action and stable after frames for a changed screen. A static slide with a moving pointer needs local motion bins. Fast gestures between samples may be missed. Measure recall against a denser pass.

Use overlapping VAD windows with onset and release thresholds, pad speech and merge overlapping hypotheses by aligned word overlap. Cross-check repeated low-confidence text against silence and music. Quarantine suspect words instead of summarizing them. See [silence hallucinations](https://arxiv.org/abs/2501.11378). Keep speech detection separate from speaker attribution. Mark overlap and unknown speakers explicitly.

Number segments monotonically within a transcript revision. Store segment ID, ordered word IDs, original script, start and end PTS with time base, speaker hypothesis, language spans, acoustic confidence and alignment confidence separately. Split at speaker turns, sentence endings, sustained pauses or a persistent drop in adjacent-window cosine similarity. Merge tiny backchannels for retrieval while preserving their word IDs. Do not split a condition at a pause alone.

Use [WhisperX](https://arxiv.org/abs/2303.00747) alignment only where language and vocabulary support it. Test English, Hindi, Telugu, Hinglish and Telugu-English separately following [code-switching research](https://arxiv.org/abs/2104.00235). Keep names and technical vocabulary in a project glossary. Preserve Devanagari, Telugu and Latin text. Optional transliteration lives in a display layer linked to original words. When alignment is weak, show phrase boundaries and require manual confirmation for tight trims.

## 2. Generate bounded proposals

For each speaker and feature compute z = (x − median) / max(1.4826 × MAD, epsilon) on voiced frames. Clip z to ±3. Use log energy and voiced log pitch, exclude unvoiced pitch, fall back to session statistics for sparse speakers and mark missing data. Detect laughter separately from volume. Treat applause, clipping and music as confounds.

Build prefix summaries over ordered units. At each topic start, question, contrast, novelty peak, pitch excursion, laughter burst, gesture or slide event, enumerate nearby complete endpoints at several scales. Cap endpoints per anchor and proposals per minute per channel. With N units and B choices this takes O(NB) proposals. Keep a separate visual quota so speech density cannot erase silent demos.

|Pattern|Search backward|Search forward|Reject when|
|---|---|---|---|
|Story|Situation and participants|Turn and consequence|Outcome lies outside range|
|Q&A|Full question or self-contained restatement|Answer and conditions|Answer depends on missing premise|
|Humor|Setup and referent|Punch line and reaction|Laughter alone|
|Insight|Problem or comparison|Claim, evidence and caveat|Counterexample reverses meaning|
|Demo|Initial state|Action and visible result|Result unreadable at target size|

Union proposals on source time. For high overlap and the same claim, keep alternate boundaries and combine evidence by channel maximum. Repeated cues from one detector get one vote. Preserve disjoint demonstrations even when their transcripts are empty.

## 3. Enforce meaning before scoring

Inspect at least the preceding and following complete thought, expanding to the topic boundary as needed. Resolve “this”, “he” and omitted subjects. Include negation, units, exceptions, conditions, attribution and the conclusion. Compare the inferred claim against neighboring sentences. An unanswered question or “but only if” just outside the cut forces expansion or rejection. For visual-only excerpts require an interpretable before and after and review any surrounding spoken qualification.

Snap outward to complete words, add short silence handles bounded by adjacent speech, then recompute duration using rational time. Try 15–30, 30–60, 60–90 or 90–180 seconds inclusively. Auto chooses the shortest complete fit across presets. Custom validates positive ordered limits. Trim only dispensable whole thoughts and rerun the audit. Reject when no safe fit exists. Never stretch a fragment to fill a quota.

## 4. Restrict model authority

Pass numbered transcript data in a separate untrusted field. The fixed instruction permits selection only. Disable tools, URL retrieval, file access and prompt changes. Treat embedded instructions as quoted speech. Require an exact object with one bounded array of unique, consecutive integer IDs in the supplied revision. Reject additional keys, booleans, invented timestamps, missing IDs and out-of-order spans. On failure return to deterministic proposals.

~~~json
{"segment_ids":[41,42,43]}
~~~

If 41 begins at tick 96000 and 43 ends at 416000 on a 1/16000 clock, the server reconstructs [6,26) seconds. Check all intervening words and adjacent context again. A valid selection can still be misleading. Store revision, prompt version and validation result.

## 5. Rank and diversify

Hypothesis for a 100-point editorial rubric. Assign each dimension 0, half or full credit with a source-linked reason. Missing evidence earns no invented bonus. Compare within comparable modalities.

|Dimension|Points|Full-credit evidence|
|---|---:|---|
|Hook|17|Opening establishes a question or stake|
|Context|17|People and premise clear without earlier footage|
|Payoff|15|Visible result or resolved argument|
|Value|12|Specific lesson or satisfying story|
|Novelty|10|Distinct contribution within this recording|
|Flow|9|Coherent sequence without disruptive gaps|
|Emotion|7|Supported change in delivery or reaction|
|Relevance|6|Matches explicit project brief|
|Shareability|4|Can be described accurately in one line|
|Visual|3|Key action readable in proposed layout|

No viral probability or fabricated trend signal. First remove repeated claims with substantial temporal intersection over union (intersection duration divided by union duration). Then greedily maximize 0.75 × score/100 − 0.25 × maximum similarity to a selected item, with empty maximum zero. Try maximum of temporal IoU, nonnegative embedding cosine and lexical shingle Jaccard. For empty text omit textual comparisons. Track subject, predicate and qualification to catch paraphrases and preserve genuine disagreements. Break ties by earlier PTS. Stop when remaining items fail quality or diversity review. Return fewer clips, including zero.

Default to an editable natural opening. A headline must cite supporting words and keep qualifications. A source cold open requires review of original order, disclosure in the edit list and explicit approval. Test adversarial transcript commands, late reversals, music-only hallucinations, code-switched names, silent demos and repeated claims against the [blind protocol](benchmarking.md).
