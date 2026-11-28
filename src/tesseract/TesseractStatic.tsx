import { apply, identity4, project, rotate, type Projected, type Vec4 } from './math4d'
import { getPolytope } from './polytopes'

const hue = (w: number) => 288 - 266 * Math.min(1, Math.max(0, (w / 1.8 + 1) / 2))

/** The same 4D → 3D → 2D math, frozen at one orientation: used for the grid thumbnail and as a no-WebGL fallback. */
export function TesseractStatic({ id = 'tesseract' }: { id?: string }) {
  const poly = getPolytope('tesseract')
  const R = identity4()
  rotate(R, 'XW', 0.62)
  rotate(R, 'ZW', 0.5)
  rotate(R, 'XY', 0.35)
  rotate(R, 'YZ', 0.38)
  rotate(R, 'XZ', -0.45)
  const out: Projected = { x: 0, y: 0, z3: 0, w: 0 }
  const pts = poly.vertices.map((v) => {
    const r = apply(R, v, [0, 0, 0, 0] as Vec4)
    project(r, out)
    return { x: 150 + out.x * 36, y: 150 - out.y * 36, w: r[3], z: out.z3 }
  })
  const gl = `tess-glow-${id}`
  return (
    <svg viewBox="0 0 300 300" className="art-svg" role="img" aria-label="Tesseract illustration" preserveAspectRatio="xMidYMid slice">
      <defs>
        <radialGradient id={`${gl}-bg`} cx="50%" cy="46%" r="70%">
          <stop offset="0" stopColor="#1b1245" />
          <stop offset="0.6" stopColor="#090a22" />
          <stop offset="1" stopColor="#03040a" />
        </radialGradient>
        <filter id={gl} x="-30%" y="-30%" width="160%" height="160%">
          <feGaussianBlur stdDeviation="3.2" result="b" />
          <feMerge>
            <feMergeNode in="b" />
            <feMergeNode in="SourceGraphic" />
          </feMerge>
        </filter>
      </defs>
      <rect width="300" height="300" fill={`url(#${gl}-bg)`} />
      {[...Array(26)].map((_, i) => (
        <circle key={i} cx={(i * 97) % 300} cy={(i * 61 + 17) % 300} r={0.6 + (i % 3) * 0.5} fill="#cfe4ff" opacity={0.25 + (i % 4) * 0.15} />
      ))}
      <g filter={`url(#${gl})`} strokeLinecap="round">
        {poly.edges.map(([a, b], i) => {
          const A = pts[a]
          const B = pts[b]
          const h = hue((A.w + B.w) / 2)
          return <line key={i} x1={A.x} y1={A.y} x2={B.x} y2={B.y} stroke={`hsl(${h} 95% 66%)`} strokeWidth={2.4} />
        })}
        {pts.map((p, i) => (
          <circle key={i} cx={p.x} cy={p.y} r={3.6} fill="#fff" stroke={`hsl(${hue(p.w)} 100% 70%)`} strokeWidth={2} />
        ))}
      </g>
    </svg>
  )
}
