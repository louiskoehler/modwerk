#!/bin/bash
set -eu
cd "$(dirname "$0")"
export N="$HOME/.cache/modwerk-upstream/octabam"
private="$HOME/.modwerk/tape-spread/stock-emu"
test -f out/stock.raw || ln -s "$private/stock.raw" out/stock.raw
cp "$private/stubs.bin" out/
python3 tests/extract.py
python3 tests/page.py
cd out
B=$N/out/emu V=$N/vendor U=$N
c++ -O2 -std=gnu++17 -fwrapv -DASMJIT_STATIC -DDSP56300_DEBUGGER=0 -I$V -I$U/tools/emu/ot_emu -I$V/dsp56300/source \
  -I$V/dsp56300/source/asmjit/src ../tests/test.cpp -o harness $B/libot_machine.a $B/mc68k/lib68kEmu.a \
  $B/dsp56300/dsp56kEmu/libdsp56kEmu.a $B/dsp56300/dsp56kBase/libdsp56kBase.a $B/dsp56300/asmjit/libasmjit.a -lpthread
python3 ../tests/time-display.py
python3 ../tests/check.py
python3 ../tests/mix.py
