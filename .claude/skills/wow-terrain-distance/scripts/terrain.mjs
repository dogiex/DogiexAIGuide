// Vertaa siirtymiä (legs.py) linnuntienä ja maastossa Twinmapin reitinhaulla (GPL-3.0, ladataan erikseen, ei kopioida).
// node --no-warnings --experimental-strip-types terrain.mjs TWINMAP_KANSIO LEGS.json TULOS.json [prosesseja=4]
import { readFileSync, writeFileSync, existsSync } from 'node:fs'
import { registerHooks } from 'node:module'
import { fork } from 'node:child_process'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { resolve } from 'node:path'
const [dir, inp, outp, procs = '4'] = process.argv.slice(2), app = resolve(dir, 'app')
const d = JSON.parse(readFileSync(inp, 'utf8')), key = (l) => l.slice(0, 5).map(Math.round).join()
const unique = [...new Map(d.legs.map((l) => [key(l), l])).values()]

if (process.env.SHARD) { // lapsiprosessi: joka n:s eri siirtymä
  registerHooks({ resolve(s, c, next) {
    if (s.startsWith('.') && !/\.\w+$/.test(s)) { const u = new URL(s + '.ts', c.parentURL); if (existsSync(fileURLToPath(u))) return next(u.href, c) }
    return next(s, c) } })
  const { walker } = await import(pathToFileURL(app + '/src/main/walk.ts').href)
  const { navFrom } = await import(pathToFileURL(app + '/src/shared/nav-data.ts').href)
  const find = {}, res = {}
  unique.forEach((l, i) => {
    if (i % procs != process.env.SHARD) return
    const [m, ax, ay, bx, by] = l
    if (!(m in find)) {
      const f = `${app}/resources/nav/nav${m}.json`, nav = existsSync(f) ? navFrom(readFileSync(f, 'utf8')) : null
      if (existsSync(f) && !nav) throw new Error('Tuntematon verkon muoto: ' + f)
      find[m] = nav && walker(nav)
    }
    res[key(l)] = find[m] ? (find[m]([ax, ay], [bx, by], undefined, undefined, undefined, d.side)?.yards ?? null) : 'ei verkkoa'
  })
  process.send(res, () => process.exit(0))
} else {
  const t0 = Date.now(), yards = {}
  await Promise.all(Array.from({ length: +procs }, (_, i) => new Promise((done, fail) => {
    const p = fork(fileURLToPath(import.meta.url), process.argv.slice(2), { env: { ...process.env, SHARD: String(i) } })
    p.on('message', (r) => Object.assign(yards, r)); p.on('exit', (c) => c ? fail(new Error('laskenta kaatui, osa ' + i)) : done()) })))
  const rows = d.legs.map((l) => ({ m: l[0], from: [l[1], l[2]], to: [l[3], l[4]], lv: l[5], crow: Math.hypot(l[1] - l[3], l[2] - l[4]), walk: yards[key(l)] }))
  const ok = rows.filter((r) => typeof r.walk === 'number'), sum = (k, a = ok) => a.reduce((x, r) => x + r[k], 0)
  const q = ok.map((r) => r.walk / r.crow).sort((a, b) => a - b), at = (p) => q[Math.floor((q.length - 1) * p)]?.toFixed(2)
  console.log(`${inp.split('/').pop()}: laskettu ${ok.length}/${rows.length}, ei reittiä ${rows.filter((r) => r.walk === null).length}, ei verkkoa ${rows.filter((r) => r.walk === 'ei verkkoa').length} (${((Date.now() - t0) / 1000).toFixed(0)} s)`)
  console.log(`  suhde linnuntiehen ${(sum('walk') / sum('crow')).toFixed(3)} (malli 1.2), mediaani ${at(.5)}, p90 ${at(.9)}; juoksu ${(sum('crow') * 1.2 / 420).toFixed(0)} -> ${(sum('walk') / 420).toFixed(0)} min`)
  const by = {} // sama siirtymä yhteen riviin: ylitys malliin nähden x kerrat
  for (const r of ok) { const k = [r.m, ...r.from, ...r.to].map(Math.round).join(); (by[k] ??= { ...r, n: 0 }).n++ }
  const extra = (r) => (r.walk - 1.2 * r.crow) * r.n, top = Object.values(by).sort((a, b) => extra(b) - extra(a))
  console.log(`  20 pahinta siirtymää selittää ${(top.slice(0, 20).reduce((x, r) => x + extra(r), 0) / 420).toFixed(0)} min`)
  for (const r of top.slice(0, 12)) console.log(`  t${r.lv} kartta ${r.m} [${r.from.map(Math.round)}] -> [${r.to.map(Math.round)}] x${r.n}: ${r.crow | 0} -> ${r.walk | 0} yd`)
  writeFileSync(outp, JSON.stringify(rows))
}
