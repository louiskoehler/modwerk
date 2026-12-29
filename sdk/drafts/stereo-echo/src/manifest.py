"""Private 1.40C FX2. The stock page and engine stay on the owner's machine."""
from remix.schema import (BusRole, Category, Detour, DspSection, Harness, Kind, Linked,
                          MenuEntry, Module, Param, Proof, YBase)
from remix.stock_guard import LocalStockSpan

FX_ID = 30
SPREAD = 2
PARAMS = [Param(active=i < 6 or i in (7, 9)) for i in range(12)]
PARAMS[5] = Param(b"MIX", 32, 128, True, doc="Equal-power dry/wet blend")
PARAMS[SPREAD] = Param(b"SPRD", 64, 128, True, doc="Right delay offset in percent")
MODULE = Module(
    name="stereo-echo", key="STEREOECHO", kind=Kind.DSP_EFFECT, category=Category.TRACK,
    doc="Stereo Echo with proportional right-channel timing",
    author="louiskoehler", author_url="https://github.com/louiskoehler",
    proof=Proof.UNTESTED, proof_note="Private development build",
    menu=MenuEntry(fx2_id=FX_ID, donor_desc=0x400d4a96, abbr=b"SECH", fullname=b"STEREO ECHO"),
    params=tuple(PARAMS),
    dsp=DspSection(asm="modules/stereo-echo/pass.asm", priority=18, bus_role=BusRole.NONE,
                   ybase=YBase.NEVER, r7_latch_slot=None, gate_label=None),
    harness=Harness(layout_char=None, is_server=False),
    linked=(Linked("stereo", "modules/stereo-echo/spread.s", dram=True),),
    detours=(
        Detour(0x40003230, LocalStockSpan(0x40003230, 6,
               "a304cf37ae43972334add907e128e23af531313a1d4ee62dcff720268ae9bb1b"),
               "stereo", "select_echo"),
        Detour(0x40003506, LocalStockSpan(0x40003506, 8,
               "313e571addf310c602f9ef9ab2717331620b041f7d9b9245a328f3a9082f83ac"),
               "stereo", "select_mix", pad_to=8),
        Detour(0x4000361a, LocalStockSpan(0x4000361a, 10,
               "44c264b0c51850739e6cc12dc26e78557067c3998a3fae1ba32b6bc0f337e49e"),
               "stereo", "offset_echo", pad_to=10),
    ),
)
