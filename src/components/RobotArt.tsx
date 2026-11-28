import type { ArtImage } from '../types'
import { TesseractStatic } from '../tesseract/TesseractStatic'

// Stylized vector art used when no properly licensed photo is bundled.
export function RobotArt({ art, id }: { art: ArtImage; id: string }) {
  if (art.kind === 'tesseract') return <TesseractStatic id={id} />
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
        {art.kind === 'humanoid' ? (
          <Humanoid c={c1} />
        ) : art.kind === 'implement' ? (
          <Implement c={c1} />
        ) : art.kind === 'pod' ? (
          <Pod c={c1} />
        ) : art.kind === 'rover' ? (
          <Rover c={c1} />
        ) : art.kind === 'sub' ? (
          <Sub c={c1} />
        ) : art.kind === 'hand' ? (
          <Hand c={c1} />
        ) : (
          <Arm c={c1} />
        )}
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

function Implement({ c }: { c: string }) {
  return (
    <>
      <path d="M40 200 H250" />
      <rect x="58" y="150" width="184" height="50" rx="8" fill={`${c}22`} />
      <path d="M58 200 V230 M242 200 V230" />
      <circle cx="58" cy="236" r="10" fill={`${c}33`} />
      <circle cx="242" cy="236" r="10" fill={`${c}33`} />
      <path d="M40 175 H20 M20 175 V155" />
      <path d="M88 200 V248 M126 200 V248 M174 200 V248 M212 200 V248" strokeWidth="4" />
      <path d="M80 248 L96 248 M118 248 L134 248 M166 248 L182 248 M204 248 L220 248" strokeWidth="3" />
    </>
  )
}

function Pod({ c }: { c: string }) {
  return (
    <>
      <path d="M70 200 Q70 128 150 118 Q230 128 230 200 Z" fill={`${c}22`} />
      <path d="M88 168 Q150 148 212 168 Q212 188 150 192 Q88 188 88 168 Z" />
      <path d="M70 200 H230" />
      <circle cx="96" cy="228" r="16" fill={`${c}33`} />
      <circle cx="204" cy="228" r="16" fill={`${c}33`} />
      <path d="M150 118 V96" />
      <circle cx="150" cy="88" r="7" fill={`${c}33`} />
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

function Rover({ c }: { c: string }) {
  return (
    <>
      <path d="M62 196 H238 L226 150 H74 Z" fill={`${c}22`} />
      <path d="M96 150 L108 118 H192 L204 150" />
      <path d="M150 118 V92" />
      <circle cx="150" cy="84" r="8" fill={`${c}33`} />
      <path d="M118 134 H182" strokeWidth="5" />
      <circle cx="90" cy="226" r="20" fill={`${c}33`} />
      <circle cx="150" cy="230" r="16" fill={`${c}33`} />
      <circle cx="210" cy="226" r="20" fill={`${c}33`} />
      <path d="M90 196 V206 M150 196 V214 M210 196 V206" strokeWidth="5" />
    </>
  )
}

function Sub({ c }: { c: string }) {
  return (
    <>
      <path d="M44 150 Q44 116 100 112 H206 Q256 116 256 150 Q256 184 206 188 H100 Q44 184 44 150 Z" fill={`${c}22`} />
      <path d="M256 150 H276 M276 134 V166" strokeWidth="6" />
      <path d="M44 150 H28" />
      <circle cx="96" cy="150" r="9" fill={`${c}33`} strokeWidth="4" />
      <path d="M130 150 H214" strokeWidth="4" strokeDasharray="4 8" />
      <path d="M150 112 V92 H178 V112" strokeWidth="6" />
      <path d="M96 230 Q120 218 144 230 T192 230 T240 230" strokeWidth="4" strokeOpacity="0.6" />
    </>
  )
}

function Hand({ c }: { c: string }) {
  return (
    <>
      <path d="M112 252 V196 Q112 170 130 168 H176 Q198 170 198 196 V252" fill={`${c}22`} />
      <path d="M126 168 V104 M146 164 V80 M168 164 V92 M188 172 V120" strokeWidth="11" />
      <path d="M118 188 L78 150 L68 128" strokeWidth="11" />
      <circle cx="154" cy="214" r="8" strokeWidth="3" />
    </>
  )
}
