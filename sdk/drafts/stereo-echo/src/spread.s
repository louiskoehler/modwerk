.text
.global select_echo,offset_echo
.equ SE_ID,30

| Also admit our private handle to the stock time calculation. Never change
| the snapshot ID: all other tracks and the original DELAY retain their path.
select_echo:
 mvz.b (%a2),%d0
 moveq #8,%d1
 cmpi.l #SE_ID,%d0
 bne.s stock
 tst.b -4(%a2)
 beq.s selected
 mvz.b (%fp),%d0
 cmpi.l #7,%d0
 beq.s selected
| Rejoin the donor before its TIME latch. Only the synced TIME operand
| changes, leaving the shared control snapshot and the free mode intact.
 move.b -4(%a2),(%a3)
 move.l %d7,%d1
 movea.l %d3,%a0
 mvz.b (%a0),%d0
 andi.l #127,%d0
 lea sync_ticks(%pc),%a0
 adda.l %d0,%a0
 mvz.b (%a0),%d0
 lsl.l #8,%d0
 jmp 0x40003288
stock:
 cmp.l %d0,%d1
selected:
 jmp 0x40003236

| The gain/filter path tests the ID independently of the time calculation.
.global select_mix
select_mix:
 mvz.b 7(%a0),%d0
 moveq #8,%d1
 cmpi.l #SE_ID,%d0
 beq.s insert
 cmp.l %d0,%d1
 jmp 0x4000350e

| Stock ramps the gains over the block. The input stays open at stock
| SEND 127 even with MIX down, so raising MIX reveals the existing tail.
insert:
 movea.l 72(%sp),%a1
 mvz.b 10(%a1),%d1
 andi.l #127,%d1
 lea mix_curve(%pc),%a1
 lsl.l #3,%d1
 adda.l %d1,%a1
 move.l (%a1),%d7
 movea.l 4(%a1),%fp
 move.l #0x7e020000,%d6
 jmp 0x40003510

offset_echo:
 movea.l 92(%sp),%a5
 move.l 0x800000e8,%d0
 movea.l 76(%sp),%a1
 mvz.b 7(%a1),%d1
 cmpi.l #SE_ID,%d1
 bne.w done
| Stock tests (a5) for cross-feedback before discarding a5. Point only
| our track at a constant zero. Never edit the shared setup snapshot.
 lea straight(%pc),%a5
 movea.l 72(%sp),%a1
 mvz.b 4(%a1),%d2
 andi.l #127,%d2
 sub.l #64,%d2
 beq.w done
 movea.l 108(%sp),%a1
 mvz.b (%a1),%d1
 cmpi.l #7,%d1
 beq.w done
 movea.l 80(%sp),%a1
 movea.l 88(%sp),%a2
 adda.l #0x4f502c10,%a2
 move.l 0x40003626,%d1
 eor.l %d0,%d1
 movea.l %d1,%a0
 movea.l %a2,%a3
 adda.l #1411200,%a3
.macro fill off
 move.l 48(%sp),%d1
 sub.l \off(%a1),%d1
 bgt.s 1f
 add.l #1411200,%d1
| Recompute each of the two transition taps in whole stereo frames.
| The factor is positive. 176400 * 1063 + 500 fits a signed long.
1: lsr.l #3,%d1
 muls.l %d2,%d1
 add.l #500,%d1
 move.l #1000,%d0
 divs.l %d0,%d1
 lsl.l #3,%d1
 cmpi.l #128,%d1
 bge.s 2f
 move.l #128,%d1
2: cmpi.l #1411200,%d1
 ble.s 7f
 move.l #1411200,%d1
7: neg.l %d1
 add.l 48(%sp),%d1
 cmp.l %a2,%d1
 bhs.s 8f
 add.l #1411200,%d1
8: movea.l %d1,%a4
 add.l #128,%d1
 cmp.l %a3,%d1
 bhi.s 3f
 .irp k,4,12,20,28,36,44,52,60,68,76,84,92,100,108,116,124
 move.l \k(%a4),\k(%a0)
 .endr
 bra.s 6f
3: moveq #15,%d1
4: move.l 4(%a4),4(%a0)
 addq.l #8,%a4
 addq.l #8,%a0
 cmpa.l %a3,%a4
 bne.s 5f
 movea.l %a2,%a4
5: subq.l #1,%d1
 bpl.s 4b
 lea -128(%a0),%a0
6:
.endm
 add.l #1000,%d2
 fill 48
 lea 160(%a0),%a0
 fill 52
 move.l 0x800000e8,%d0
done:
 jmp 0x40003624
straight:
 .word 0
