"""One synthesized chord at 120 BPM. Render the inserts in the paired emulator."""
from pathlib import Path
import numpy as np
import os
import subprocess
import wave

d=Path('demo')
d.mkdir(exist_ok=True)
for f in ('stock.raw','stubs.bin','spread.bin','40003506.bin','40003230.bin','4000361a.bin'):
    if not (d/f).exists(): (d/f).symlink_to('../'+f)
subprocess.run(['../harness','7000','60','120','47'],cwd=d,env=dict(os.environ,BASE='1',DEMO='1',MIX='52'),
               check=True,stdout=subprocess.DEVNULL,stderr=subprocess.STDOUT)
audio=np.fromfile(d/'out.raw','<i4').reshape(-1,8,16,2).transpose(1,0,2,3).reshape(8,-1,2).astype(float)
assert np.max(abs(audio[:4]))<2**31-1
assert np.array_equal(audio[0,:,0],audio[0,:,1])
for k in (1,3):
    assert np.array_equal(audio[0,:,0],audio[k,:,0])
    assert not np.array_equal(audio[0,:,1],audio[k,:,1])
demo=np.vstack([audio[k] for k in (0,1,3)])
print('peak / FS',abs(demo).max()/2**31)
with wave.open('Stereo-Echo.wav','wb') as wav:
    wav.setparams((2,2,44100,0,'NONE','NONE'))
    wav.writeframes(np.rint(demo*(27500/np.max(abs(demo)))).astype('<i2').tobytes())
