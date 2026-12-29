"""Measure the processed impulses at both endpoints and across the fade."""
import os
import subprocess
from math import cos, sin, pi
import numpy as np

def render(mix):
    subprocess.run(['./harness','1200','60','120','31'],check=True,
                   env=dict(os.environ,MIX=str(mix),BASE='1'),
                   stdout=subprocess.DEVNULL,stderr=subprocess.STDOUT)
    x=np.fromfile('out.raw','<i4').reshape(-1,8,16,2).transpose(1,3,0,2).reshape(8,2,-1)
    return x[:,:,4096:]

dry,wet=render(0),render(127)
assert np.max(abs(dry[:7,:,16:]))<2
assert np.max(abs(wet[:7,:,:9000]))<2
assert abs(int(dry[0,0,0])-2**29)<=1
for value in (0,32,64,96,127):
    y=render(value)
    angle=pi/4*(value/64 if value<=64 else 1+(value-64)/63)
    assert np.array_equal(y[7],dry[7])
    assert np.array_equal(y[:7,0],np.broadcast_to(y[0,0],y[:7,0].shape))
    direct=y[0,0,0]/dry[0,0,0]
    echo=y[0,0,11025]/wet[0,0,11025]
    print(value,round(direct,5),round(echo,5))
    assert abs(direct-cos(angle))<0.00001
    assert abs(echo-sin(angle))<0.00001
