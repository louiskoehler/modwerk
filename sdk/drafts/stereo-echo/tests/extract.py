"""Load the private ABI 7 image at the emulator's test address and check both detours."""
import hashlib
import struct
from pathlib import Path
p=Path('out/stereo-echo.mwrm').read_bytes()
assert p[:8]==b'MWRM\0\7\0\3' and p[38:40]==bytes([30,2])
n,bss,relocs,hooks,sites=struct.unpack_from('>5I',p,8)
assert (bss,relocs,hooks,sites)==(0,2,0,3)
raw=Path('out/stock.raw').read_bytes()
image=bytearray(p[72:72+n])
assert image[:4]==b'MWPG'
base=0x47300000
def relocate(data,at):
    addr=struct.unpack_from('>I',data,at)[0]
    assert addr<n
    struct.pack_into('>I',data,at,base+addr)
at=72+n
for _ in range(relocs):
    relocate(image,struct.unpack_from('>I',p,at)[0])
    at+=4
Path('out/spread.bin').write_bytes(image)
for site in (0x40003230,0x40003506,0x4000361a):
    addr,size,keep,checked,count=struct.unpack_from('>IBBBB',p,at)
    assert (addr,keep,checked,count)==(site,0,size,1)
    target=addr-0x40000400
    assert hashlib.sha256(raw[target:target+size]).digest()==p[at+8:at+40]
    at+=40
    code=bytearray(p[at:at+size])
    at+=size
    relocate(code,struct.unpack_from('>H',p,at)[0])
    at+=2
    Path(f'out/{site:x}.bin').write_bytes(code)
assert p[at:]==bytes.fromhex('0000000c0000000c')
