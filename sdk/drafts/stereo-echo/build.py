"""Private FX2 page recipe, packed by the checkout's development tools."""
import hashlib
import json
import runpy
import subprocess
import sys
from pathlib import Path

dev = runpy.run_path('scripts/module-dev-package.py')
load = dev['load']
builder = load('modwerk_build', dev['BUILD'])
dsp = load('dsp_packages', dev['DSP_PACKAGES'])
sdk = dev['SDK']
ob = dsp.Octabam(str(sdk))
name = 'stereo-echo'
m = ob.modules[name]
# The assembler receives only our generated coefficients in the private build folder.
pkg = dsp.package(ob, name, '0.1.0-private', '/tmp')
Path('/tmp/dsp.json').write_text(json.dumps(pkg))
sys.path.insert(0, str(sdk / 'tools/build'))
import label_fmt

donor = m.menu.donor_desc + 0x38
raw = Path('/stock.raw').read_bytes()
pos = donor - 0x40000400
desc = raw[pos:pos + 402]
digest = hashlib.sha256(desc).hexdigest()
if digest != 'c5139c3fa849bbadcdbd35ef9bdca5cf8e10f535492aab9ffa43ffbeb7d3e512':
    raise ValueError('Expected the verified OS 1.40C delay descriptor')
def time_formatter():
    source = sdk / 'modules/stereo-echo/time-display.s'
    subprocess.run(['m68k-elf-as', '-mcpu=5407', '-o', '/tmp/time.o', source], check=True)
    subprocess.run(['m68k-elf-objcopy', '-O', 'binary', '-j', '.text', '/tmp/time.o', '/tmp/time.bin'], check=True)
    return Path('/tmp/time.bin').read_bytes() + label_fmt.emit(runpy.run_path(str(source.with_name('divisions.py')))['LABELS'])

slot = 2
labels = tuple(f'{i/10:.1f}' for i in range(-64,64))
def field(offset,width,value):
    return dict(offset=offset,width=width,value=value)

page = dict(donor=donor,donorSha256=digest,inheritedEnable=[],integers=[
    field(3,1,m.menu.fx2_id),field(0x63,1,32),
    field(0x18e,4,0x10111111),field(0x18a,4,0x10),
    *[field(0x64+i,1,v) for i,v in enumerate((0,1,127,1,0,0))],field(0x5e+slot,1,64),field(0x6a+4*slot,4,0),
    field(0x9a+4*slot,4,128),field(0xca+4*slot,4,0),field(0xfa+4*slot,4,0),
    field(0x12a+4*slot,4,dev['BIPOLAR_12A'])],
    strings=[field(4,5,m.menu.abbr.decode()),field(9,13,m.menu.fullname.decode()),
             field(0x16+6*slot,6,'SPRD'),field(0x16+5*6,6,'MIX')],
    formatters=[dict(slot=index, code=code.hex(), relocations=[], fixups=[],
                     clearWidget=False, wideMaximum=127)
                for index, code in ((0, time_formatter()), (slot, label_fmt.emit(labels)))])
builder.page_section = lambda key: dev['pack_page'](builder,page)
sys.argv = ['build','--octabam',name,'--upstream','/app','--stock','/stock.bin',
            '--name','Stereo Echo','--pinned','--slots','fx2','--dsp','/tmp/dsp.json',
            '--state','1','--cycles','4','--cycles-kind','modeled','--buffer','0',
            '-o','/out/stereo-echo.mwrm']
builder.main()
