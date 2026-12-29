"""Check the packed page against the verified donor, including hidden settings."""
from pathlib import Path
import struct
import hashlib

package=Path('out/stereo-echo.mwrm').read_bytes()
recipe=package[72:]
assert recipe[:4]==b'MWPG'
start=int.from_bytes(recipe[4:8],'big')-0x40000400
desc=bytearray(Path('out/stock.raw').read_bytes()[start:start+402])
assert hashlib.sha256(desc).digest()==recipe[8:40]
p=52
for _ in range(recipe[42]):
    off,size,_,value=struct.unpack_from('>HBBI',recipe,p)
    desc[off:off+size]=value.to_bytes(size,'big')
    p+=8
for _ in range(recipe[43]):
    off,size,n=struct.unpack_from('>HBB',recipe,p)
    desc[off:off+size]=recipe[p+4:p+4+n].ljust(size,b'\0')
    p+=(n+7)&~3
assert desc[3]==30 and desc[9:22].rstrip(b'\0')==b'STEREO ECHO'
enabled=int.from_bytes(desc[-8:],'big')
names=[desc[22+6*i:28+6*i].rstrip(b'\0').decode() for i in range(12) if (enabled>>(4*i))&1]
assert names==['TIME','FB','SPRD','BASE','WDTH','MIX','TAPE','SYNC']
assert enabled == 0x1010111111
assert struct.unpack_from('>I', desc, 0x9a + 9*4)[0] == 2
assert list(desc[94:106])==[47,0,64,0,127,32,0,1,127,1,0,0]
assert recipe[44] == 2
for expected in (0, 2):
    index, fixups, clear, maximum, addr = struct.unpack_from('>BBBBI', recipe, p)
    assert (index, fixups, clear, maximum) == (expected, 0, 0, 127)
    if index == 0:
        Path('out/time-address.txt').write_text(str(addr))
    p += 12
print('Verified page',names)
