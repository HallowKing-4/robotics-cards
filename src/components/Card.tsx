import type { Robot } from '../types'
import { CATEGORY_ICONS, CATEGORY_LABELS } from '../types'
import { useTilt } from '../hooks'
import { RobotArt } from './RobotArt'

const base = import.meta.env.BASE_URL

// Shorten a stat value for the compact card face (drops parentheticals).
const compact = (v: string) => v.replace(/\s*\([^)]*\)/g, '').trim() || v

export function CardArt({ robot }: { robot: Robot }) {
  const img = robot.image
  if (img.type === 'art') return <RobotArt art={img} id={robot.id} />
  return (
    <img
      className={`art-img${img.studio ? ' studio' : ''}${img.transparent ? ' transparent' : ''}`}
      src={`${base}${img.src}`}
      alt={`${robot.name}${img.note ? ` (${img.note})` : ''}`}
      loading="lazy"
      decoding="async"
      draggable={false}
      style={{ objectPosition: img.position ?? 'center' }}
    />
  )
}

function Shine() {
  return (
    <>
      <span className="foil" aria-hidden />
      <span className="glare" aria-hidden />
    </>
  )
}

export function CardFront({ robot, index, large = false }: { robot: Robot; index: number; large?: boolean }) {
  const cat = robot.categories[0]
  const topStats = robot.stats.slice(0, large ? 3 : 2)
  return (
    <div className="face front">
      <div className="frame">
        <header className="card-head">
          <span className="no">No.{String(index + 1).padStart(3, '0')}</span>
          <span className="tier-badge">
            <i className="gem" />
            {robot.tier}
          </span>
        </header>
        <h3 className="card-name">{large ? robot.name : (robot.shortName ?? robot.name)}</h3>
        <div className={`art${robot.image.type === 'photo' && robot.image.studio ? ' art-studio' : ''}`}>
          <CardArt robot={robot} />
          <span className="art-fade" />
          <span className="year-chip">{robot.year}</span>
          <span className="cat-chip">
            {CATEGORY_ICONS[cat]} {CATEGORY_LABELS[cat]}
          </span>
        </div>
        <p className="card-tag">{robot.tagline}</p>
        <div className="mini-stats">
          {topStats.map((s) => (
            <div key={s.label} className="mini">
              <b>{large ? s.value : compact(s.value)}</b>
              <small>{large ? s.label : s.label.replace('Degrees of freedom', 'DOF')}</small>
            </div>
          ))}
        </div>
        <footer className="card-foot">
          <span>
            {robot.flag} {robot.maker}
          </span>
        </footer>
      </div>
      <Shine />
    </div>
  )
}

export function RobotCard({
  robot,
  index,
  seen,
  onOpen,
}: {
  robot: Robot
  index: number
  seen: boolean
  onOpen: (id: string) => void
}) {
  const { ref, handlers, style } = useTilt<HTMLButtonElement>(14)
  return (
    <button
      ref={ref}
      type="button"
      className={`card tier-${robot.tier.toLowerCase()}${seen ? ' seen' : ''}`}
      style={style}
      onClick={() => onOpen(robot.id)}
      aria-label={`${robot.name}, ${robot.tier} ${CATEGORY_LABELS[robot.categories[0]]}, ${robot.year}`}
      {...handlers}
    >
      <div className="card-inner">
        <CardFront robot={robot} index={index} />
      </div>
      {seen && <span className="seen-mark" aria-hidden>✓</span>}
    </button>
  )
}
