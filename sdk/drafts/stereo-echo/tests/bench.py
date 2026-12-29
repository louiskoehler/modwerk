from pathlib import Path
w=Path.home()/'.modwerk/tape-spread/control/scripts'
s=(w/'device.mjs').read_text()
s=s.replace("const bench = new Bench(values.socket)", """if (!values.emulator || !values.socket.startsWith('/tmp/secho.')) throw Error('Virtual test only')
const bench = new Bench(values.socket)""")
i=s.index("  const missed = values.pick")
j=s.index("  if (missed)",i)
s=s[:i]+"""  process.chdir(process.env.SE_OUT)
  const missed = await (async () => {
    await wait(2300)
    const t=await effectTables()
    console.log("FX2 ID 30", t.count, t.ids[1][30]?.toString(16), t.rows[1][30])
    await run('T1 w1200 FX2 w1600 png:before.png')
    try { await run("pickid:T1:FX2:30") }
    catch (error) {
      console.log('Pick diagnostics',error.message)
      await run("NO w1800 T1 w1500 FX2 w1800 FUNC+FX2 w1800 png:retry.png encLEVEL+30 w1800 png:last.png YES w2200")
    }
    await run("w1800 FX2 w1750 png:main.png encA-16 w400 png:eighth.png encA+16 w400 png:dotted.png encC+20 w850 png:spread.png FX2 w100 FX2 w1500 png:setup.png")
    for (const [turn, expected] of [['-100', 0], ['+100', 1]]) {
      await run('encD' + turn + ' w1500 png:sync-' + expected + '.png')
      const sync = (await mem(0x8000084b,1))[0]
      console.log('SYNC',sync)
      if(sync !== expected) throw Error('SETUP D failed to toggle SYNC')
    }
    const live=(await mem(0x80000ecc,1))[0]
    console.log("Live id",live)
    if(live!==30) throw Error("T1 not on ID 30")
    console.log("FX2 state",Buffer.from(await mem(0x80000810+24,6)).toString('hex'),Buffer.from(await mem(0x80000810+56,6)).toString('hex'))
  })().then(() => '', async error => {await screen('failure.png');return error.message})
"""+s[j:]
s=s.replace('process.env.SE_OUT',repr(str(Path.cwd()/'out')))
s=s.replace("await panelKeys(devIn, codes)","await panelKeys(devIn, codes, {wait:ms=>wait(ms*5)})")
s=s.replace('FUNC+FX${slot} w150','FUNC+FX${slot} w1800 png:chooser.png').replace('Math.abs(move)} w100','Math.abs(move)} w1400 png:target.png')
(w/'echo-check.mjs').write_text(s)
