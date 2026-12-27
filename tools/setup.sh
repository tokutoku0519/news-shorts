#!/bin/bash
# 新しい環境で最初に1回だけ実行する
set -e
cd "$(dirname "$0")/.."; mkdir -p .models; cd .models
pip install -q --break-system-packages kokoro-onnx "misaki[ja]" soundfile cairosvg opencv-python-headless sherpa-onnx scipy pillow
K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s voices-v1.0.bin ] || { curl -sfLO $K/kokoro-v1.0.onnx; curl -sfLO $K/voices-v1.0.bin; }
A=https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models
for m in sherpa-onnx-zipformer-ja-reazonspeech-2024-08-01 sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17; do
  [ -d $m ] || { curl -sfL $A/$m.tar.bz2 -o m.tbz; tar xjf m.tbz; rm m.tbz; }
done
fc-list | grep -q "Noto Sans CJK JP" || { echo "Noto Sans CJK JP がありません"; exit 1; }
command -v ffmpeg >/dev/null
echo SETUP_OK
