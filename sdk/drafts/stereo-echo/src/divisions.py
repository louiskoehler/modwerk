"""One whole note is 256 stock delay ticks. Halfway points round up."""
NOTES = {1: '1/256', 2: '1/128', 3: '1/128.', 4: '1/64', 6: '1/64.',
         8: '1/32', 12: '1/32.', 16: '1/16', 24: '1/16.', 32: '1/8',
         48: '1/8.', 64: '1/4', 96: '1/4.', 128: '1/2'}
TICKS = tuple(min(NOTES, key=lambda n: (abs(t - n), -n)) for t in range(1, 129))
LABELS = tuple(NOTES[t] for t in TICKS)
