#!/bin/bash
# baja los "oídos" (modelos AudioSet de sherpa-onnx, ~212 MB) desde GitHub
D=${OIDO_MODELOS:-/home/claude/modelos/oido}; mkdir -p $D; pip install -q --break-system-packages sherpa-onnx soundfile scipy
B=https://github.com/k2-fsa/sherpa-onnx/releases/download/audio-tagging-models
for p in "ced sherpa-onnx-ced-small-audio-tagging-2024-04-19" "zip sherpa-onnx-zipformer-small-audio-tagging-2024-04-15"; do set -- $p; [ -f $D/$1/model.int8.onnx ] && continue; T=$(mktemp -d); curl -sL $B/$2.tar.bz2 | tar xj -C $T && mkdir -p $D/$1 && cp $T/$2/model.int8.onnx $T/$2/class_labels_indices.csv $D/$1/; rm -rf $T; done
ls $D/*/model.int8.onnx && echo "Oídos listos"
