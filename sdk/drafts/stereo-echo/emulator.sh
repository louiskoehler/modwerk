#!/bin/bash
set -eu
cd "$(dirname "$0")"
pkg="$PWD/out/stereo-echo.mwrm"
bench="$(mktemp -d /tmp/secho.XXXXXX)"
fixture="$HOME/.modwerk/beat-scope/evidence-57e41e9a8"
cp -c "$fixture/stock.img" "$bench/card.img"
cd ../beat-scope
NSUnbufferedIO=YES "$fixture/adapt/ot_emu" --image "$HOME/.modwerk/duck/key-test/twin/MAIN.raw" --max 400000000000 --mkii \
 --card "$bench/card.img" --set LAB --project BEAT --mount --load-ms 20000 --frame --dsp \
 --usb-host "$bench/ot.sock" --usb-hold-ms 600000 >"$bench/boot.log" 2>&1 &
pid=$!
echo "$bench"
trap 'kill "$pid" 2>/dev/null || true' EXIT
until grep -q "holding for a bench client" "$bench/boot.log"; do kill -0 "$pid"; sleep 0.3; done
node "$HOME/.modwerk/tape-spread/control/scripts/echo-check.mjs" --emulator --socket "$bench/ot.sock" test "$pkg" --seconds 6 --pick 'T1:FX2:STEREO ECHO'
