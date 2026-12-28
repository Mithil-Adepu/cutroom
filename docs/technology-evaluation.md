# Dependency decision record

Research snapshot · 2026-12-28 · Vendor and paper references are supplied research, not independently rechecked. Design choices are proposals. Numerical targets are unmeasured.
Observed versions below are research leads. Verify each release, wheel, license file and transitive dependency before pinning. Skip unavailable releases. Record artifact checksums and a removal path. Keep ingestion independent of ML packages.

|Package|Reported version and code license|Fit and release risk|
|---|---|---|
[mlx-whisper](https://pypi.org/project/mlx-whisper/)|0.4.3 MIT|Apple silicon ASR candidate. Verify Metal memory release
[faster-whisper](https://pypi.org/project/faster-whisper/)|1.2.1 MIT|CPU baseline via CTranslate2. Check wheel architecture
[whisperx](https://pypi.org/project/whisperx/)|3.8.6 BSD-2, Python >=3.10 and <3.14|Forced alignment. Isolate Torch and language packs
[pyannote.audio](https://pypi.org/project/pyannote.audio/)|4.2.0 MIT|Diarization. Community-1 requires gated access
[silero-vad](https://pypi.org/project/silero-vad/)|6.3 MIT|Speech gate. Measure quiet syllable recall
[opencv-python-headless](https://pypi.org/project/opencv-python-headless/)|5.1.0.95 Apache-2.0|Frame statistics. Avoid competing cv2 wheels
[mediapipe](https://pypi.org/project/mediapipe/)|1.5.0 Apache-2.0|Landmarks. Check arm64 and protobuf compatibility
[scenedetect](https://pypi.org/project/scenedetect/)|0.7.4 BSD-3|Shot cuts. Calibrate fades
[librosa](https://pypi.org/project/librosa/)|1.1.0 ISC, Python >=3.13|Optional pitch features. Avoid imposing its interpreter floor
|[FFmpeg](https://ffmpeg.org/download.html)|9.1 LGPL or GPL by build|Inspect build flags, demuxers, encoders and redistribution terms|
|[libass](https://github.com/libass/libass/releases)|0.17.5 ISC|Check shaping libraries, fallback fonts and glyph coverage|

Start CPU comparisons with a common PCM fixture. Compare [whisper.cpp](https://github.com/ggml-org/whisper.cpp/releases) Metal and Core ML against MLX for cold load, timestamps and sustained speed. Conversion adds maintenance. Evaluate [IndicConformer](https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual) for Hindi and Telugu where multilingual decoding struggles. Test mixed turns before routing by language. [Community-1](https://huggingface.co/pyannote/speaker-diarization-community-1) weights carry CC-BY-4.0 and access conditions independent of MIT code.

[MLX-LM](https://github.com/ml-explore/mlx-lm/releases) with [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) could select IDs after unloading ASR. Compare with lexical rules and [multilingual-e5-small](https://huggingface.co/intfloat/multilingual-e5-small) normalized 384-dimensional vectors. Reserve [Qwen3-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct) for ambiguous visual events if memory permits. Audit each weight revision, conversion, attribution and intended use separately. No automatic downloads.

## Build versus integrate

Study [ClipsAI](https://github.com/ClipsAI/clipsai) for transcript segmentation, [autoclip](https://github.com/zhouxiaoka/autoclip) for workflow decomposition, [OpenCut](https://github.com/OpenCut-app/OpenCut) for editing interactions and [Auto-Editor](https://github.com/WyattBlue/auto-editor) for silence rules. Reuse requires checking current licenses, activity, export determinism and whether source clocks survive edits. Prefer a narrow FFmpeg compiler over coupling the timeline to another editor. Review [Remotion licensing](https://www.remotion.dev/license) for team and automation terms. Avoid [Ultralytics](https://www.ultralytics.com/license) until AGPL obligations or other applicable rights are resolved. Maintain independent environment locks per tested backend and rerun multilingual and thermal fixtures on upgrades.
