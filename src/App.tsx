import { useCallback, useEffect, useMemo, useState } from 'react'
import data from './data/robots.json'
import type { Robot } from './types'
import { CATEGORY_ICONS, CATEGORY_LABELS, HIGH_ROLLER_USD, TIER_ORDER } from './types'
import { RobotCard } from './components/Card'
import { Detail } from './components/Detail'

const robots = data as unknown as Robot[]
const decadeOf = (y: number) => `${Math.floor(y / 10) * 10}s`
const SEEN_KEY = 'robocodex.seen.v1'

type Sort = 'rarity' | 'oldest' | 'newest' | 'az' | 'priciest'
const isRich = (r: Robot) => (r.costUsd ?? 0) >= HIGH_ROLLER_USD

function loadSeen(): Set<string> {
  try {
    return new Set(JSON.parse(localStorage.getItem(SEEN_KEY) ?? '[]'))
  } catch {
    return new Set()
  }
}

export default function App() {
  const [q, setQ] = useState('')
  const [cat, setCat] = useState('all')
  const [era, setEra] = useState('all')
  const [country, setCountry] = useState('all')
  const [maker, setMaker] = useState('all')
  const [tier, setTier] = useState('all')
  const [sort, setSort] = useState<Sort>('rarity')
  const [openId, setOpenId] = useState<string | null>(() => location.hash.slice(1) || null)
  const [seen, setSeen] = useState<Set<string>>(loadSeen)
  const [showFilters, setShowFilters] = useState(false)

  useEffect(() => {
    const onHash = () => setOpenId(location.hash.slice(1) || null)
    window.addEventListener('hashchange', onHash)
    return () => window.removeEventListener('hashchange', onHash)
  }, [])

  const open = useCallback((id: string) => {
    location.hash = id
  }, [])
  const close = useCallback(() => {
    if (location.hash) history.pushState('', document.title, location.pathname + location.search)
    setOpenId(null)
  }, [])

  useEffect(() => {
    if (!openId) return
    setSeen((s) => {
      if (s.has(openId) || !robots.some((r) => r.id === openId)) return s
      const n = new Set(s).add(openId)
      try {
        localStorage.setItem(SEEN_KEY, JSON.stringify([...n]))
      } catch {
        /* storage unavailable */
      }
      return n
    })
  }, [openId])

  const categories = useMemo(() => {
    const m = new Map<string, number>()
    robots.forEach((r) => r.categories.forEach((c) => m.set(c, (m.get(c) ?? 0) + 1)))
    return [...m.entries()].sort((a, b) => b[1] - a[1])
  }, [])
  const richCount = useMemo(() => robots.filter(isRich).length, [])
  const eras = useMemo(() => [...new Set(robots.map((r) => decadeOf(r.year)))].sort(), [])
  const countries = useMemo(
    () => [...new Set(robots.filter((r) => !r.special).flatMap((r) => (r.region ? [r.country, r.region] : [r.country])))].sort(),
    [],
  )
  const makers = useMemo(() => [...new Set(robots.filter((r) => !r.special).map((r) => r.maker))].sort((a, b) => a.localeCompare(b)), [])

  const filtered = useMemo(() => {
    const needle = q.trim().toLowerCase()
    const list = robots
      .map((r, i) => ({ r, i }))
      .filter(({ r }) => {
        if (cat === 'highroller') {
          if (!isRich(r)) return false
        } else if (cat !== 'all' && !r.categories.includes(cat)) return false
        if (era !== 'all' && decadeOf(r.year) !== era) return false
        if (country !== 'all' && r.country !== country && r.region !== country) return false
        if (maker !== 'all' && r.maker !== maker) return false
        if (tier !== 'all' && r.tier !== tier) return false
        if (!needle) return true
        const hay = [r.name, r.maker, r.country, r.region ?? '', r.tagline, r.description, String(r.year), ...r.categories.map((c) => CATEGORY_LABELS[c]), ...r.facts]
          .join(' ')
          .toLowerCase()
        return needle.split(/\s+/).every((t) => hay.includes(t))
      })
    list.sort((a, b) => {
      if (sort === 'oldest') return a.r.year - b.r.year
      if (sort === 'newest') return b.r.year - a.r.year
      if (sort === 'az') return a.r.name.localeCompare(b.r.name)
      if (sort === 'priciest') return (b.r.costUsd ?? -1) - (a.r.costUsd ?? -1) || a.r.name.localeCompare(b.r.name)
      return TIER_ORDER.indexOf(b.r.tier) - TIER_ORDER.indexOf(a.r.tier) || a.r.year - b.r.year
    })
    return list
  }, [q, cat, era, country, maker, tier, sort])

  const activeFilters = [era, country, maker, tier].filter((v) => v !== 'all').length + (cat !== 'all' ? 1 : 0) + (q ? 1 : 0)
  const reset = () => {
    setQ('')
    setCat('all')
    setEra('all')
    setCountry('all')
    setMaker('all')
    setTier('all')
  }

  const openIndex = openId ? robots.findIndex((r) => r.id === openId) : -1
  const step = useCallback(
    (d: number) => {
      const ids = filtered.map((f) => f.r.id)
      if (!openId) return
      const at = ids.indexOf(openId)
      const base = at === -1 ? robots.findIndex((r) => r.id === openId) : at
      const list = at === -1 ? robots.map((r) => r.id) : ids
      const next = list[(base + d + list.length) % list.length]
      history.replaceState('', document.title, `#${next}`)
      setOpenId(next)
    },
    [filtered, openId],
  )
  const onPrev = useCallback(() => step(-1), [step])
  const onNext = useCallback(() => step(1), [step])

  return (
    <>
      <div className="cosmos" aria-hidden />
      <div className="app">
        <header className="hero-head">
          <div className="brand">
            <span className="logo-mark" aria-hidden>◈</span>
            <div>
              <h1>ROBOCODEX</h1>
              <p>The encyclopedia of robots, forged as collector cards</p>
            </div>
          </div>
          <div className="progress" aria-label={`${seen.size} of ${robots.length} cards inspected`}>
            <div className="bar">
              <i style={{ width: `${(seen.size / robots.length) * 100}%` }} />
            </div>
            <span>
              {seen.size}/{robots.length} inspected
            </span>
          </div>
        </header>

        <div className="toolbar">
          <div className="search">
            <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden>
              <circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" strokeWidth="2" />
              <path d="M20 20l-4-4" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
            </svg>
            <input
              type="search"
              inputMode="search"
              enterKeyHint="search"
              placeholder="Search robots, makers, countries…"
              value={q}
              onChange={(e) => setQ(e.target.value)}
              aria-label="Search robots"
            />
            {q && (
              <button className="clear" onClick={() => setQ('')} aria-label="Clear search">
                ✕
              </button>
            )}
          </div>
          <button className={`filter-toggle${showFilters ? ' on' : ''}`} onClick={() => setShowFilters((v) => !v)} aria-expanded={showFilters}>
            Filters{activeFilters ? <b>{activeFilters}</b> : null}
          </button>
        </div>

        <nav className="chips scroll" aria-label="Categories">
          <button className={`chip${cat === 'all' ? ' on' : ''}`} onClick={() => setCat('all')}>
            All <small>{robots.length}</small>
          </button>
          <button className={`chip rich${cat === 'highroller' ? ' on' : ''}`} onClick={() => setCat(cat === 'highroller' ? 'all' : 'highroller')}>
            💰 High roller <small>{richCount}</small>
          </button>
          {categories.map(([c, n]) => (
            <button key={c} className={`chip${cat === c ? ' on' : ''}`} onClick={() => setCat(cat === c ? 'all' : c)}>
              {CATEGORY_ICONS[c]} {CATEGORY_LABELS[c]} <small>{n}</small>
            </button>
          ))}
        </nav>

        <div className={`filters${showFilters ? ' open' : ''}`}>
          <label>
            <span>Era</span>
            <select value={era} onChange={(e) => setEra(e.target.value)}>
              <option value="all">All eras</option>
              {eras.map((e) => (
                <option key={e}>{e}</option>
              ))}
            </select>
          </label>
          <label>
            <span>Country</span>
            <select value={country} onChange={(e) => setCountry(e.target.value)}>
              <option value="all">All countries</option>
              {countries.map((e) => (
                <option key={e}>{e}</option>
              ))}
            </select>
          </label>
          <label>
            <span>Maker</span>
            <select value={maker} onChange={(e) => setMaker(e.target.value)}>
              <option value="all">All makers</option>
              {makers.map((e) => (
                <option key={e}>{e}</option>
              ))}
            </select>
          </label>
          <label>
            <span>Rarity</span>
            <select value={tier} onChange={(e) => setTier(e.target.value)}>
              <option value="all">All tiers</option>
              {[...TIER_ORDER].reverse().map((t) => (
                <option key={t}>{t}</option>
              ))}
            </select>
          </label>
          <label>
            <span>Sort</span>
            <select value={sort} onChange={(e) => setSort(e.target.value as Sort)}>
              <option value="rarity">Rarity</option>
              <option value="oldest">Oldest first</option>
              <option value="newest">Newest first</option>
              <option value="az">A → Z</option>
              <option value="priciest">Priciest first</option>
            </select>
          </label>
        </div>

        <p className="count" role="status">
          {filtered.length} {filtered.length === 1 ? 'card' : 'cards'}
          {activeFilters > 0 && (
            <button className="link" onClick={reset}>
              Reset filters
            </button>
          )}
        </p>

        {filtered.length ? (
          <main className="grid">
            {filtered.map(({ r, i }) => (
              <RobotCard key={r.id} robot={r} index={i} seen={seen.has(r.id)} onOpen={open} />
            ))}
          </main>
        ) : (
          <main className="empty">
            <div className="empty-card">◈</div>
            <p>No robots match those filters.</p>
            <button className="chip on" onClick={reset}>
              Reset filters
            </button>
          </main>
        )}

        <footer className="site-foot">
          <p>
            {robots.filter((r) => !r.fictional).length} real robots, bots and machines, plus {robots.filter((r) => r.fictional).length} clearly labeled fictional legends. Facts are sourced from manufacturer pages, NASA and Wikipedia; fields are left blank rather than guessed. Photos are from
            Wikimedia Commons and NASA with attribution on each card.
          </p>
        </footer>
      </div>

      {openIndex >= 0 && <Detail robot={robots[openIndex]} index={openIndex} onClose={close} onPrev={onPrev} onNext={onNext} />}
    </>
  )
}
