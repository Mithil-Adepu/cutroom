# Planning costs and external processing

Research snapshot · 2026-12-28 · Vendor and paper references are supplied research, not independently rechecked. Design choices are proposals. Numerical targets are unmeasured.
For M source minutes assume 1 + 0.15M to 1 + 0.60M elapsed minutes, 6–10 GB target peak and one potential proposal per five minutes. A 1 Mbps proxy plus 16000 mono signed 16-bit samples per second costs 125000 + 32000 = 157000 bytes/s. Decimal MB exclude source, exports, model storage and temporary files. Assume 3000 input and 600 output tokens per ten minutes.

|M|Elapsed min|MB|Input / output tokens|Proposals|Local API USD|
|---:|---:|---:|---:|---:|---:|
|10|2.5–7|94.2|3000 / 600|2|0|
|30|5.5–19|282.6|9000 / 1800|6|0|
|60|10–37|565.2|18000 / 3600|12|0|
|120|19–73|1130.4|36000 / 7200|24|0|
|180|28–109|1695.6|54000 / 10800|36|0|

Hardware, electricity and editing labor are excluded. Candidate counts are capacity assumptions, never a promised yield.

## Optional text review

[Pricing](https://ai.google.dev/gemini-api/docs/pricing), [model selection](https://aistudio.google.com/docs/choosing-a-model) and [structured output](https://ai.google.dev/gemini-api/docs/structured-output) snapshot. Reported family capabilities include 1M context and structured multimodal input. Confirm exact model availability and schema support before any integration.

|Gemini model|USD per million input / output|Access listed|Hypothetical 60 min USD|
|---|---|---|---:|
|3.5 Flash-Lite|0.30 / 2.50|Free listed|0.0144|
|Helium|1.50 / 7.50|Free listed|0.054|
|Neon|3 / 15|Paid only|0.108|
|Carbon|4 / 20|Paid only|0.144|

Illustrations multiply each token column by its rate and divide by one million. No paid fallback. [Rate limits](https://ai.google.dev/gemini-api/docs/rate-limits) for account RPM, TPM and RPD are unverified. [countTokens](https://ai.google.dev/gemini-api/docs/tokens) and actual usage remain pending. Review [terms](https://ai.google.dev/gemini-api/terms) for unpaid data use, geography and professional or business eligibility. Keep external processing off. Never transmit raw media. Require explicit permission and policy clearance for minimized redacted text.

If enabled later, reserve quota transactionally by provider, model and window. Cache validated IDs by transcript digest, prompt and schema version. Reconcile returned usage, checkpoint batches, back off with jitter on 429 and stop on unknown quota or exhausted allowance. Reject invalid schema and resume offline or manually. [Groq GPT-OSS](https://console.groq.com/docs/models) requires a separate terms and quota review. Local rules avoid disclosure and local Qwen trades memory for optional semantic judgment.
