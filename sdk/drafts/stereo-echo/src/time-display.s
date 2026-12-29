.text
| OS 1.40C, selected audio track, 72 bytes per track. SETUP D is byte 59.
 mvz.b 0x80000000,%d0
 cmpi.l #8,%d0
 bhs.s numeric
 moveq #72,%d1
 muls.l %d1,%d0
 movea.l #0x8000084b,%a0
 adda.l %d0,%a0
 tst.b (%a0)
 bne.s labels
numeric:
 jmp 0x4003c718
labels:
 | The package builder appends the position-independent label formatter.
