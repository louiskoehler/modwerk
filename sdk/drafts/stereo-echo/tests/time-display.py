"""Check the real formatter text and the delay latch, independently of the builder."""
import os
import subprocess

notes = {1: '1/256', 2: '1/128', 3: '1/128.', 4: '1/64', 6: '1/64.',
         8: '1/32', 12: '1/32.', 16: '1/16', 24: '1/16.', 32: '1/8',
         48: '1/8.', 64: '1/4', 96: '1/4.', 128: '1/2'}
rows = subprocess.check_output(['./harness'], env=dict(os.environ, TEST_TIME='1'), text=True)
tested = set()
for row in rows.splitlines():
    track, sync, raw, latch, label = row.split()
    tick = int(raw) + 1
    expected = str(tick)
    if int(sync):
        tick = min(notes, key=lambda n: (abs(tick - n), -n))
        expected = notes[tick]
    assert label == expected and int(latch) == (tick - 1) * 256, (row, expected)
    tested.add((track, sync, raw))
assert len(tested) == 3 * 2 * 128
print('TIME display and delay latch verified for', len(tested), 'cases')
