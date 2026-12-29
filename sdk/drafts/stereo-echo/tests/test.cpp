// SPDX-License-Identifier: GPL-3.0-or-later
// Adapted from Modwerk's delay-harness. Compare each unmodified lane and
// render the processed stereo pairs for time and gain assertions.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <fstream>
#include <iterator>
#include <vector>
#include "machine.h"
#include "periph.h"
#include "mc68k/Musashi/m68k.h"
#include "mc68k/cpuState.h"
static std::vector<uint8_t> rd(const char* p){ std::ifstream f(p,std::ios::binary); return {std::istreambuf_iterator<char>(f),std::istreambuf_iterator<char>()}; }
static constexpr uint32_t stack=0x47100000,endpc=0x47200000,LOAD=0x40000400,SITE=0x4000362a,STUB=0x400c45b0,RING=0x4f502c10,STRIDE=1411328,RINGB=1411200;
static uint64_t rs=88172645463325252ull; static uint32_t rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return uint32_t(rs>>16); }
static unsigned run(ot::Machine& m,uint32_t pc,uint32_t until,unsigned max){
    m68k_set_reg(m.getCpuState(),M68K_REG_PC,pc); unsigned n=0;
    while(m.pc()!=until && n++<max) if(!m.step()) break;
    if(m.pc()!=until){ std::fprintf(stderr,"stopped at %08x after %u\n",m.pc(),n); std::exit(1);} return n; }
static uint64_t g_xfer[2]; static ot::Machine* g_first;
static uint32_t g_clock;   // DTCN3: 47,890 counts a frame
static void dma_model(ot::Machine& m,ot::Edma& dma){
    m.setPeripheralHandlers([&](uint32_t a,uint8_t n,uint32_t& v){ if(a==0xfc07c00c){ v=g_clock; return true; } if(a<ot::Edma::g_base||a>=ot::Edma::g_tcd+512) return false; v=dma.read(a,n); return true; },
        [&](uint32_t a,uint8_t n,uint32_t v){ if(a>=ot::Edma::g_base&&a<ot::Edma::g_tcd+512) dma.write(a,n,v,false); });
    dma.setDataHooks({},[&](uint32_t ch){ ++g_xfer[&m==g_first?0:1]; auto src=dma.tcdField(ch,0,4),dst=dma.tcdField(ch,16,4); auto size=dma.tcdField(ch,8,4)*dma.minorLoops(ch);
        if(size>144){ std::fprintf(stderr,"bad DMA size %u\n",size); std::exit(1);} std::vector<uint8_t> b(size);
        for(unsigned i=0;i<size;++i) b[i]=m.read8(src+i); for(unsigned i=0;i<size;++i) m.write8(dst+i,b[i]); }); }
static void init(ot::Machine& m){ m68k_set_reg(m.getCpuState(),M68K_REG_SR,0x2700); m68k_set_reg(m.getCpuState(),M68K_REG_SP,stack); m.write32(stack,endpc); run(m,0x40002f44,endpc,50000000); }
#include "time-display.h"
int main(int argc,char** argv){
 auto image=rd("stock.raw"), code=rd("spread.bin");
 ot::Machine a(image),b(image); g_first=&a; ot::Edma da,db;
 dma_model(a,da); dma_model(b,db); init(a); init(b);
 a.endPeripheralWriteLog(); b.endPeripheralWriteLog();
 if(getenv("BASE")){
  auto st=rd("stubs.bin");
  for(auto m:{&a,&b}){
   for(unsigned i=0;i<st.size();i++)m->write8(0x47308000+i,st[i]);
   m->write16(0x4000332a,0x4ef9); m->write32(0x4000332a+2,1194361010);
   m->write16(0x400035ba,0x4ef9); m->write32(0x400035ba+2,1194361040);
   m->write16(0x4000362a,0x4ef9); m->write32(0x4000362a+2,1194361070);
  }
 }
 for(auto addr:{0x40003230u,0x40003506u,0x4000361au}){
  char file[16]; snprintf(file,sizeof(file),"%x.bin",addr); auto patch=rd(file);
  for(unsigned i=0;i<patch.size();i++) b.write8(addr+i,patch[i]);
 }
 for(unsigned i=0;i<code.size();i++) b.write8(0x47300000+i,code[i]);
 if (getenv("TEST_TIME")) { test_time_display(b); return 0; }
 int spread[]={0,20,-20,63,-64,1,-1,0};
 unsigned frames=atoi(argv[1]), vol=atoi(argv[2]), bpm=atoi(argv[3]),time=atoi(argv[4]);
 if(getenv("ZERO")) for(auto &k:spread) k=0;
 if(getenv("ONE")) for(int i=2;i<8;i++) spread[i]=0;
 FILE *out=fopen("out.raw","wb");
 unsigned long long ins[2]={}; unsigned err=0;
 for(unsigned f=0;f<frames;f++){
  unsigned slot=f%4,ping=f%2,base=0x80003190+1024*ping;
  for(auto* mp:{&a,&b}){
   auto& m=*mp;
   m.write32(0x800000e0,ping); m.write32(0x80004804,slot); m.write32(0x8000181c,bpm*24);
   m.write32(0x80001820,-2147483648LL/(bpm*24));
   for(unsigned t=0;t<8;t++){

    unsigned setup[]={0,0,127,getenv("UNSYNC") ? 0u : 1u,0,0,0,8}, knobs[]={time,getenv("DEMO")?88u:127u,vol,0,127,127};
    if(mp==&b && t!=7 && (!getenv("ONE")||t==1)){
     knobs[2]=64+spread[t];
     setup[7]=30;
    }
    if(mp==&b && setup[7]==30) knobs[5]=getenv("MIX")?atoi(getenv("MIX")):64;
    if(getenv("QUIET")&&f<17000)setup[7]=8;
    if(setup[7]!=30 || (getenv("SWEEP")&&t==3)){knobs[2]=vol;knobs[5]=127;}
    if(getenv("QUIET")&&f<17000)knobs[5]=0;
    if(getenv("SWEEP")){knobs[0]=(f/150)%120+5;setup[1]=1; if(t==3)setup[7]=9;}
    for(int i=0;i<8;i++)m.write8(0x80001b80+slot*64+t*8+i,setup[i]);
    for(int i=0;i<6;i++)m.write16(0x80001a00+slot*96+t*12+2*i,knobs[i]<<8);
    m.write8(0x80000eb4+ping*8+t,1);
    for(int i=0;i<32;i++){
     int sample=int(16*f+i/2)-(getenv("QUIET")?17300:256)*16;
     int value=(sample==0&&!(i%2))||(sample==3&&(i%2))?0x20000000:0;
     if(getenv("DEMO")){
      double sec=sample/44100.,wave=0;
      if(sec>=0 && sec<0.24){
       for(double hz:{196.,233.08,293.66,349.23,440.})
        wave+=sin(6.283185307*hz*sec)+0.3*sin(12.566370614*hz*sec);
       wave*=exp(-27*sec)*(1-exp(-1800*sec));
      }
      value=int(wave*145000000);
     }
     m.write32(base+t*128+4*i,value);
    }
   }
   m68k_set_reg(m.getCpuState(),M68K_REG_SP,stack); m.write32(stack,endpc);
   ins[mp==&b]+=run(m,0x400031a0,endpc,250000);
  }
  for(unsigned t=0;t<8;t++)for(int i=0;i<32;i++){
   auto ad=base+t*128+4*i,x=a.read32(ad),y=b.read32(ad);
   if((t==7||(getenv("ONE")&&t!=1)||(getenv("SWEEP")&&t==3))&&x!=y)err++;
   fwrite(&y,4,1,out);
  }
  if(f==255)printf("time %u %u\n",(a.read32(0x80005f9c)+RINGB-128-(a.read32(0x80005f90)-RING))%RINGB/8,(a.read32(0x80005f9c)+RINGB-128-(a.read32(0x80005f94)-RING))%RINGB/8);
 }
 fclose(out);printf("errors %u stock %.1f extra %.1f\n",err,ins[0]/double(frames),(ins[1]-ins[0])/double(frames));
}
