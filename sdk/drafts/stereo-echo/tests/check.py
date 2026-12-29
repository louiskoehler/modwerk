import os,subprocess,re,numpy as np
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def check(arg):
 name,bpm,t,n=arg
 p=Path(name);p.mkdir(exist_ok=True)
 for f in ('stock.raw','stubs.bin','spread.bin','40003506.bin','40003230.bin','4000361a.bin'):
  if not (p/f).exists(): (p/f).symlink_to('../'+f)
 env=dict(os.environ,BASE='1')
 if name=='stock': del env['BASE']
 env[name]='1'
 if name.startswith('free'):
  env['UNSYNC']='1'
 log=subprocess.check_output(['../harness',str(n),'60',str(bpm),str(t)],cwd=p,env=env,stderr=subprocess.STDOUT).decode()
 summary=log[log.rfind('time '):].strip().replace('\n',' ')
 x=np.memmap(p/'out.raw','<i4','r').reshape(-1,8,16,2)
 delay=int(summary.split()[1])
 start=(17300 if name=='QUIET' else 256)*16
 misses=[]
 if name!='SWEEP':
  for tr,offset in enumerate([0,20,-20,63,-64,1,-1,0]):
   if name=='ZERO' or (name=='ONE' and tr>1):offset=0
   for ch in [0,1]:
    y=x[:,tr,:,ch].flatten()[start+3*ch:]
    d=min(176400,max(16,(delay*(1000+ch*offset)+500)//1000))
    first=np.flatnonzero(abs(y[10:])>50000)
    if not len(first) or first[0]+10!=d:misses.append((tr,ch,d,int(first[0]+10) if len(first) else None))
 print(name,summary,misses[:5],flush=True)
 assert not misses and 'errors 0 ' in summary
 return delay
with ThreadPoolExecutor(4) as pool:
 slow,fast,free_slow,free_fast=pool.map(check,[
  ('sync90',90,47,3000),('sync120',120,47,3000),
  ('free90',90,47,12000),('free120',120,47,12000)])
 assert abs(slow-22050)<=1 and abs(fast-16537.5)<=1
 assert free_slow==free_fast
 list(pool.map(check,[('QUIET',120,31,19500),('SWEEP',126,31,12100),('max',30,127,11600),('min',300,0,1800),('ONE',120,63,3000),('ZERO',120,63,3000),('stock',127,47,12000),('normal',120,63,12000)]))
