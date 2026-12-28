# From authorized source to final frame

Research snapshot · 2026-12-28 · Vendor and paper references are supplied research, not independently rechecked. Design choices are proposals. Numerical targets are unmeasured.
## Ingestion boundary

Accept operator-authorized local files. A YouTube URL is reference metadata unless acquisition is explicitly permitted. Follow the [terms](https://www.youtube.com/static?template=terms) and [owner download guidance](https://support.google.com/youtube/answer/56100). Never bypass DRM, authentication or access restrictions. Probe actual streams, reject external references and unsupported clocks, record rotation, pixel aspect, color range and audio offsets. Keep originals immutable.

## Directing the crop

[AutoFlip](https://research.google/blog/autoflip-an-open-source-framework-for-intelligent-video-reframing/) motivates shot-level reframing. In each shot detect faces and landmarks with MediaPipe. Predict track boxes, associate confident detections by gated overlap and center distance, then recover unmatched tracks with weaker detections following [ByteTrack](https://arxiv.org/abs/2110.06864). Expire occlusions and reset on cuts. Track IDs are temporary and never identify people across projects.

Estimate audiovisual lag by correlating speech onset with normalized mouth opening velocity over short windows. Reject flat or ambiguous peaks. Combine synchronization, track continuity, diarization turn consistency and face visibility. Smiling listeners and dubbed audio can fool motion rules. Compare [Light-ASD](https://github.com/Junhua-Liao/Light-ASD) against [TalkNet](https://arxiv.org/abs/2107.06592) on difficult selected spans, measuring attribution gain per second of inference. Check weights separately.

Try 300–500 ms of sustained advantage and a 1.2 s minimum hold before switching. Reset immediately at shot cuts. Smooth offline by minimizing weighted subject offset plus velocity and acceleration penalties, constrained to image bounds and face margins. Interpolate short gaps only. For overlap use stacked split, for offscreen narration retain the presentation or fit full frame, for confident solo use fill. Manual keyframes override automation. Show crop loss before export. From 1920×1080 a vertical center crop retains about 608×1080 versus 1215×2160 from UHD before even-pixel rounding. Upscaling cannot restore detail.

## Caption and export contract

Group words at phrase boundaries, measure shaped widths and wrap on grapheme boundaries. Use ASS through libass with licensed fallback fonts and complex-script shaping. Escape control sequences, quantize cumulative cue boundaries to centiseconds and check monotonicity. Karaoke follows reliable words only. Limit keyword emphasis to reviewed terms and disable animation for reduced motion. Keep text clear of eyes, slides and configurable platform safe zones.

|Original preset|Typography and motion|Default composition|
|---|---|---|
|Minimal|Small white text, static|Fit|
|Podcast|Speaker accent, phrase fade|Stacked pair|
|Bold|Heavy outline, keyword color|Solo fill|
|Educational|Two lines on opaque band|Slide over presenter|
|Cinematic|Restrained serif, slow fade|Fit with matte|
|High-energy|Short groups, subtle word scale|Tracked fill|
|Professional|Neutral sans, no bounce|Stable presentation|

Compile ordered trims, timestamp resets, crop and scale, overlays, captions and audio into one final encode using [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html). Allow authorized assets only. Silence cuts are opt-in with handles and listening review. Optional two-pass EBU loudnorm measures first, then applies during render. Default 1080×1920 H.264/AAC, also 1:1, 4:5 and 16:9 with even dimensions. Probe and decode output. Inspect first and last words, drift, clipping, missing glyphs, color shifts, shot switches and slide legibility. Block delivery on invalid duration or missing streams.
