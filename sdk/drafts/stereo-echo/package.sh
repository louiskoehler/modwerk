#!/bin/bash
set -eu
cd "$(dirname "$0")"
work="$HOME/.modwerk/tape-spread"
mkdir -p "$work/private/sdk/octabam/modules/stereo-echo" out
cp src/* "$work/private/sdk/octabam/modules/stereo-echo/"
python3 -B curve.py "$work/private/sdk/octabam/modules/stereo-echo/spread.s"
docker run --rm --network none -w /app -v "$work/private:/app:ro" -v "$PWD/build.py:/build.py:ro" \
 -v "$work/stock-emu/stock.raw:/stock.raw:ro" -v "$HOME/.modwerk/stock/OCTATRACK_OS1.40C.bin:/stock.bin:ro" \
 -v "$PWD/out:/out" -e ELEKLOADER_DSP_ASM=/opt/toolchain/vendor/dsp56300/build/source/dsp_host/dsp_asm \
 modwerk-source-tools python3 -B /build.py
