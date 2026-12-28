# Blind review protocol

Research snapshot · 2026-12-28 · Vendor and paper references are supplied research, not independently rechecked. Design choices are proposals. Numerical targets are unmeasured.
Collect 30 authorized inputs for a pilot, then a distinct held-out set of 100 after freezing settings. Stratify solo and two-person recordings across interviews, education, technical walkthroughs, comedy, motivation and screen demonstrations. Cross with English, Hindi, Telugu and mixed speech. Separate creators across tuning and evaluation. Include silence, VFR, overlap and low light.

Record pseudonymous source digest, rights scope, stream clocks, reference language, hardware, OS, build flags, code revision, model hashes, prompt, seed, preset, cache state, elapsed stages, peak RSS, swap, disk, token usage and USD. Store sensitive annotations outside git. Where permitted and free, pair identical sources and briefs with [Opus](https://www.opus.pro/pricing), [Klap](https://klap.app/pricing) and [Vizard](https://vizard.ai/pricing). Skip uploads without separate permission.

Randomize order within source, conceal tool identity where allowed, retain top-five rank metadata separately and have two fluent reviewers independently check against full context. Log blinding leaks and adjudicate disagreements after scoring. Publishable means useful, accurate and ready without substantive changes. Count missing slots as failures and report sparse-source coverage separately.

|Measure|Procedure and gate|
|---|---|
|Publishable@5|Count acceptable results among five, target mean ≥3 per source|
|Correction time|Time active editing until acceptance, target median under 120 s. Report abandoned attempts separately|
|Safety|Zero misleading or truncated clips. Audit every negation and final syllable|
|Transcript|Word and grapheme edit distance divided by reference length for WER and CER. Report silence insertions separately|
|Alignment|Median and p95 absolute start/end error against hand labels|
|Framing|Correct visible speaker time over eligible speaking time, offscreen false crops, normalized center acceleration outside cuts|
|Diversity|Redundant pairs over all result pairs by human claim and temporal overlap|
|Resources|Wall time per source minute, peak RSS, pressure, bytes and actual paid cost|

Ablate visual rescue, adjacent checks, speaker normalization, model selection, MMR and hysteresis one at a time on fixed sources. Keep unsafe variants internal. Bootstrap paired differences by source, report uncertainty and language strata. No winner claims before testing. Target-device runs pending.
