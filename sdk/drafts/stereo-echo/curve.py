"""Append the fixed-point equal-power table to the build copy of the source."""
from math import cos, sin, pi
from pathlib import Path
import sys
from src.divisions import TICKS
with Path(sys.argv[1]).open('a') as f:
    f.write('\nmix_curve:\n')
    for i in range(128):
        phase = pi/4 * (i/64 if i<=64 else 1+(i-64)/63)
        f.write(f' .long {round(2147483647*cos(phase))},{round(2147483647*sin(phase))}\n')

    f.write('sync_ticks:\n .byte ' + ','.join(str(t - 1) for t in TICKS) + '\n')
