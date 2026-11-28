import type { ArtImage } from '../types'

// Stylized vector art used when no properly licensed photo is bundled.
export function RobotArt({ art, id }: { art: ArtImage; id: string }) {
  const h = art.hue
  const c1 = `hsl(${h} 95% 62%)`
  const c2 = `hsl(${(h + 40) % 360} 95% 70%)`
  const g = `g-${id}`
  const glow = `glow-${id}`
  return (
    <svg viewBox="0 0 300 300" className="art-svg" role="img" aria-label={`${art.kind} illustration`} preserveAspectRatio="xMidYMid slice">
      <defs>
        <radialGradient id={g} cx="50%" cy="42%" r="70%">
          <stop offset="0" stopColor={`hsl(${h} 70% 22%)`} />
          <stop offset="0.6" stopColor={`hsl(${h} 60% 9%)`} />
          <stop offset="1" stopColor="#03040a" />
        </radialGradient>
        <filter id={glow} x="-30%" y="-30%" width="160%" height="160%">
          <feGaussianBlur stdDeviation="4" result="b" />
          <feMerge>
            <feMergeNode in="b" />
            <feMergeNode in="SourceGraphic" />
          </feMerge>
        </filter>
        <linearGradient id={`${g}-l`} x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor={c2} />
          <stop offset="1" stopColor={c1} />
        </linearGradient>
        <pattern id={`${g}-grid`} width="20" height="20" patternUnits="userSpaceOnUse">
          <path d="M20 0H0V20" fill="none" stroke={c1} strokeOpacity="0.12" strokeWidth="0.6" />
        </pattern>
      </defs>
      <rect width="300" height="300" fill={`url(#${g})`} />
      <rect width="300" height="300" fill={`url(#${g}-grid)`} />
      <g fill="none" stroke={c1} strokeOpacity="0.35">
        <circle cx="150" cy="140" r="104" strokeWidth="1" strokeDasharray="2 6" />
        <circle cx="150" cy="140" r="128" strokeWidth="0.8" />
        <path d="M150 6V30M150 250V274M22 140H46M254 140H278" strokeWidth="1.5" />
      </g>
      <g filter={`url(#${glow})`} stroke={`url(#${g}-l)`} strokeWidth="9" strokeLinecap="round" strokeLinejoin="round" fill="none">
        {art.kind === 'humanoid' ? <Humanoid c={c1} /> : <Arm c={c1} />}
      </g>
      <ellipse cx="150" cy="262" rx="86" ry="9" fill={c1} opacity="0.22" />
    </svg>
  )
}

function Humanoid({ c }: { c: string }) {
  return (
    <>
      <rect x="132" y="38" width="36" height="34" rx="12" fill={`${c}33`} />
      <circle cx="141" cy="55" r="3" fill="#fff" stroke="none" />
      <circle cx="159" cy="55" r="3" fill="#fff" stroke="none" />
      <path d="M150 72V82" />
      <path d="M118 90 Q150 80 182 90 L176 150 Q150 160 124 150 Z" fill={`${c}22`} />
      <path d="M118 92 L92 138 L96 184" />
      <path d="M182 92 L208 138 L204 184" />
      <path d="M134 156 L128 206 L132 252" />
      <path d="M166 156 L172 206 L168 252" />
      <path d="M126 252 H142 M158 252 H174" />
      <circle cx="150" cy="118" r="8" strokeWidth="3" />
    </>
  )
}

function Arm({ c }: { c: string }) {
  return (
    <>
      <path d="M96 252 H204" />
      <path d="M112 252 L120 226 H180 L188 252" fill={`${c}22`} />
      <path d="M150 226 V200" />
      <circle cx="150" cy="190" r="12" fill={`${c}33`} />
      <path d="M150 190 L112 128" />
      <circle cx="112" cy="124" r="11" fill={`${c}33`} />
      <path d="M112 124 L178 76" />
      <circle cx="182" cy="74" r="9" fill={`${c}33`} />
      <path d="M186 72 L214 62 M214 62 L226 46 M214 62 L230 72" strokeWidth="6" />
    </>
  )
}
