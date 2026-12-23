#!/bin/sh
# One-time setup in a fresh workspace (about 2 minutes). Everything comes from PyPI and npm. Work folder: $WORK (default /tmp/photo-kit)
set -e
W=${WORK:-/tmp/photo-kit}; mkdir -p "$W" && cd "$W"
[ -d v ]   || { python3 -m venv --system-site-packages v; ./v/bin/pip install -q openvino opencv-python-headless pillow numpy; }
[ -d v12 ] || { python3.12 -m venv v12 || uv venv --python 3.12 v12; { ./v12/bin/pip install -q "mediapipe==0.10.21" pillow || uv pip install -q --python v12/bin/python "mediapipe==0.10.21" pillow; }; }
[ -d models ] || { ./v/bin/pip download --no-deps -q --python-version 3.12 --only-binary=:all: --platform manylinux1_x86_64 -d dl realesrgan-ncnn-py==2.0.0; mkdir -p x && (cd x && unzip -qo ../dl/realesrgan_ncnn_py-*.whl) && mv x/realesrgan_ncnn_py/models models && rm -rf x dl; }
[ -f isnet.onnx ] || { npm pack --silent @imgly/background-removal-node@1.4.5 >/dev/null; tar xzf imgly-background-removal-node-1.4.5.tgz; python3 -c "
import json; d='package/dist/'; e=json.load(open(d+'resources.json'))['/models/medium']; open('isnet.onnx','wb').write(b''.join(open(d+c['hash'],'rb').read() for c in e['chunks']))"; rm -rf package *.tgz; }
echo "ready: $W"
