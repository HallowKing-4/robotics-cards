import type { ReactNode } from 'react'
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
        ) : art.kind === 'aircraft' ? (
          <Fit s={0.8}><Aircraft c={c1} /></Fit>
        ) : art.kind === 'quad' ? (
          <Fit s={0.8}><Quad c={c1} /></Fit>
        ) : art.kind === 'tank' ? (
          <Fit s={0.8}><Tank c={c1} /></Fit>
        ) : art.kind === 'vessel' ? (
          <Fit s={0.8}><Vessel c={c1} /></Fit>
        ) : art.kind === 'bot' ? (
          <Bot c={c1} />
        ) : art.kind === 'nano' ? (
          <Nano c={c1} />
        ) : art.kind === 'dog' ? (
          <Fit s={0.8} dx={-14}><Dog c={c1} /></Fit>
        ) : art.kind === 'mech' ? (
          <Fit s={art.variant === 'jet' ? 0.82 : 1}>
            <Mech variant={art.variant ?? 'prime'} />
          </Fit>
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

function Aircraft({ c }: { c: string }) {
  return (
    <>
      <path d="M150 50 Q167 100 160 198 L150 232 L140 198 Q133 100 150 50 Z" fill={`${c}2a`} />
      <path d="M145 126 L30 142 L30 156 L145 150 M155 126 L270 142 L270 156 L155 150" fill={`${c}1a`} strokeWidth="6" />
      <path d="M141 214 L108 238 M159 214 L192 238" strokeWidth="6" />
      <circle cx="150" cy="78" r="6" fill="#fff" stroke="none" />
      <path d="M150 52 V34" strokeWidth="4" />
    </>
  )
}

function Quad({ c }: { c: string }) {
  const rotors: [number, number][] = [[80, 80], [220, 80], [80, 220], [220, 220]]
  return (
    <>
      <path d="M138 138 L98 98 M162 138 L202 98 M138 162 L98 202 M162 162 L202 202" strokeWidth="7" />
      {rotors.map(([x, y]) => (
        <g key={`${x}${y}`}>
          <circle cx={x} cy={y} r="34" strokeWidth="3.5" strokeDasharray="5 6" fill={`${c}12`} />
          <circle cx={x} cy={y} r="6" fill={`${c}55`} strokeWidth="3" />
        </g>
      ))}
      <rect x="122" y="122" width="56" height="56" rx="16" fill={`${c}2a`} />
      <circle cx="150" cy="150" r="10" fill="#fff" stroke="none" />
      <circle cx="150" cy="150" r="14" strokeWidth="3" />
    </>
  )
}

function Tank({ c }: { c: string }) {
  return (
    <>
      <path d="M62 222 H238 Q264 222 264 198 Q264 174 238 174 H62 Q36 174 36 198 Q36 222 62 222 Z" fill={`${c}22`} />
      {[70, 110, 150, 190, 230].map((x) => (
        <circle key={x} cx={x} cy="198" r="11" strokeWidth="4" fill={`${c}33`} />
      ))}
      <path d="M78 174 L96 138 H200 L218 174" fill={`${c}2a`} />
      <path d="M170 138 V102 L212 82" strokeWidth="7" />
      <path d="M212 82 L232 76 M212 82 L230 98" strokeWidth="5" />
      <circle cx="116" cy="124" r="9" fill="#fff" stroke="none" />
      <path d="M116 138 V132" strokeWidth="4" />
    </>
  )
}

function Vessel({ c }: { c: string }) {
  return (
    <>
      <path d="M26 184 H274 L248 212 H58 Z" fill={`${c}2a`} />
      <path d="M84 212 L74 232 H226 L216 212" strokeWidth="5" />
      <path d="M108 184 V148 H196 V184" fill={`${c}22`} />
      <path d="M150 148 V92 M126 108 H174" strokeWidth="6" />
      <circle cx="150" cy="86" r="6" fill="#fff" stroke="none" />
      <path d="M26 252 Q56 240 86 252 T146 252 T206 252 T266 252" strokeWidth="4" strokeOpacity="0.55" />
    </>
  )
}

function Bot({ c }: { c: string }) {
  return (
    <>
      <rect x="50" y="78" width="200" height="130" rx="16" fill={`${c}1a`} />
      <path d="M50 108 H250" strokeWidth="5" />
      <circle cx="72" cy="93" r="4" fill="#fff" stroke="none" />
      <circle cx="90" cy="93" r="4" fill="#fff" stroke="none" />
      <circle cx="108" cy="93" r="4" fill="#fff" stroke="none" />
      <path d="M72 136 H140 M72 158 H196 M72 180 H122" strokeWidth="7" />
      <path d="M196 136 H212" strokeWidth="7" strokeOpacity="0.5" />
      <path d="M150 78 V52" strokeWidth="5" />
      <circle cx="150" cy="44" r="8" fill={`${c}55`} />
      <path d="M62 208 L44 236 M110 208 L100 244 M190 208 L200 244 M238 208 L256 236" strokeWidth="6" />
    </>
  )
}

function Nano({ c }: { c: string }) {
  const pts1: string[] = []
  const pts2: string[] = []
  const rungs: string[] = []
  for (let y = 36; y <= 252; y += 6) {
    const a = (y - 36) / 21
    const x1 = 150 + 46 * Math.sin(a)
    const x2 = 150 - 46 * Math.sin(a)
    pts1.push(`${pts1.length ? 'L' : 'M'}${x1.toFixed(1)} ${y}`)
    pts2.push(`${pts2.length ? 'L' : 'M'}${x2.toFixed(1)} ${y}`)
    if ((y - 36) % 18 === 0 && Math.abs(Math.sin(a)) > 0.25) rungs.push(`M${x1.toFixed(1)} ${y}H${x2.toFixed(1)}`)
  }
  return (
    <>
      <path d={rungs.join('')} strokeWidth="3.5" strokeOpacity="0.7" />
      <path d={pts1.join('')} strokeWidth="7" />
      <path d={pts2.join('')} strokeWidth="7" strokeOpacity="0.75" />
      {[[62, 70, 12], [238, 110, 9], [70, 200, 8], [236, 226, 13]].map(([x, y, r]) => (
        <circle key={`${x}${y}`} cx={x} cy={y} r={r} strokeWidth="3.5" fill={`${c}33`} />
      ))}
    </>
  )
}

function Dog({ c }: { c: string }) {
  return (
    <>
      <rect x="82" y="128" width="136" height="54" rx="24" fill={`${c}26`} />
      <path d="M212 140 L232 110" strokeWidth="9" />
      <path d="M222 96 H262 L270 116 H228 Z" fill={`${c}2a`} />
      <path d="M232 96 L236 78 M250 96 L256 80" strokeWidth="5" />
      <circle cx="248" cy="106" r="3.5" fill="#fff" stroke="none" />
      <path d="M102 182 L96 236 M134 182 L138 236 M172 182 L168 236 M202 182 L208 236" />
      <path d="M86 138 Q58 126 62 98" strokeWidth="6" />
      <path d="M150 148 C140 138 128 148 150 164 C172 148 160 138 150 148 Z" strokeWidth="3" fill={`${c}55`} />
      <path d="M86 252 H214" strokeWidth="4" strokeOpacity="0.4" />
    </>
  )
}

// Original stylized robot silhouettes for the fictional Fiction / Legends cards (not official artwork).
const MECH: Record<string, { body: string; accent: string; trim: string }> = {
  prime: { body: '#d63a2f', accent: '#2f6bff', trim: '#d8e4ff' },
  bee: { body: '#ffc61a', accent: '#1b1b22', trim: '#fff4b0' },
  jet: { body: '#8d93a8', accent: '#d12f5e', trim: '#e8ebf5' },
  tape: { body: '#4b3fb5', accent: '#27d2e8', trim: '#c9c2ff' },
  mega: { body: '#6b6f80', accent: '#a13bff', trim: '#d9c2ff' },
  medic: { body: '#e8eef2', accent: '#26c481', trim: '#ffffff' },
}
function Mech({ variant }: { variant: string }) {
  const m = MECH[variant] ?? MECH.prime
  const sw = 4
  const bee = variant === 'bee'
  const mega = variant === 'mega'
  const top = bee ? 78 : 70
  return (
    <g strokeWidth={sw} stroke={m.trim} strokeOpacity="0.85">
      {/* variant extras behind the body */}
      {variant === 'jet' && (
        <>
          <path d="M120 100 L34 138 L40 166 L124 138 Z" fill={m.accent} />
          <path d="M180 100 L266 138 L260 166 L176 138 Z" fill={m.accent} />
          <path d="M138 200 L112 246 L132 246 M162 200 L188 246 L168 246" fill={m.accent} />
        </>
      )}
      {variant === 'prime' && (
        <>
          <path d="M92 108 V38 M208 108 V38" stroke={m.trim} strokeWidth="7" />
        </>
      )}
      {bee && (
        <>
          <path d="M116 96 L74 62 L82 108 Z M184 96 L226 62 L218 108 Z" fill={m.accent} />
        </>
      )}
      {/* legs */}
      <rect x={bee ? 124 : 118} y="176" width={bee ? 20 : 24} height={bee ? 56 : 66} rx="6" fill={m.body} />
      <rect x={bee ? 156 : 158} y="176" width={bee ? 20 : 24} height={bee ? 56 : 66} rx="6" fill={m.body} />
      <rect x={bee ? 118 : 112} y={bee ? 226 : 236} width="32" height="14" rx="5" fill={m.accent} />
      <rect x={bee ? 150 : 156} y={bee ? 226 : 236} width="32" height="14" rx="5" fill={m.accent} />
      {/* arms */}
      <rect x={mega ? 66 : 76} y="96" width={mega ? 34 : 28} height="80" rx="8" fill={m.body} />
      <rect x={mega ? 200 : 196} y="96" width={mega ? 34 : 28} height="80" rx="8" fill={m.body} />
      {mega && <path d="M66 166 H44 L40 128 H72" fill={m.accent} />}
      {variant === 'medic' && <path d="M80 180 L66 206 M220 180 L234 206" strokeWidth="6" stroke={m.accent} />}
      {/* torso */}
      <path d={bee ? 'M112 96 H188 L180 176 H120 Z' : 'M104 92 H196 L186 180 H114 Z'} fill={m.body} />
      <path d={bee ? 'M122 112 H178 M126 128 H174 M130 144 H170' : 'M118 108 H182 V138 H118 Z'} fill={m.accent} strokeWidth={bee ? 7 : sw} stroke={bee ? m.accent : m.trim} />
      {variant === 'tape' && (
        <>
          <rect x="112" y="104" width="76" height="46" rx="6" fill="#0d1022" stroke={m.trim} />
          <circle cx="132" cy="127" r="10" fill={m.accent} />
          <circle cx="168" cy="127" r="10" fill={m.accent} />
          <path d="M144 127 H156" />
        </>
      )}
      {variant === 'prime' && <path d="M128 154 H172 M128 164 H172" stroke={m.trim} />}
      {variant === 'medic' && <circle cx="150" cy="123" r="10" fill={m.accent} />}
      {/* shoulders */}
      <rect x="90" y="84" width="34" height="26" rx="8" fill={m.accent} />
      <rect x="176" y="84" width="34" height="26" rx="8" fill={m.accent} />
      {/* head */}
      {variant === 'jet' ? (
        <path d="M150 28 L172 60 V80 H128 V60 Z" fill={m.body} />
      ) : mega ? (
        <path d="M122 82 V58 L134 38 L150 52 L166 38 L178 58 V82 Z" fill={m.body} />
      ) : variant === 'medic' ? (
        <>
          <rect x="130" y={top - 12} width="40" height="34" rx="10" fill={m.body} />
          <rect x="136" y={top - 24} width="28" height="10" rx="4" fill={m.accent} />
        </>
      ) : (
        <rect x={bee ? 134 : 130} y={top - 14} width={bee ? 32 : 40} height={bee ? 30 : 34} rx={bee ? 14 : 8} fill={m.body} />
      )}
      {variant === 'tape' && <rect x="130" y="62" width="40" height="12" rx="3" fill={m.accent} />}
      {variant !== 'tape' && (
        <>
          <rect x="136" y={bee ? 64 : top - 4} width="9" height="5" rx="2" fill={m.accent === '#1b1b22' ? '#7fe3ff' : '#9ff1ff'} stroke="none" />
          <rect x="155" y={bee ? 64 : top - 4} width="9" height="5" rx="2" fill={m.accent === '#1b1b22' ? '#7fe3ff' : '#9ff1ff'} stroke="none" />
        </>
      )}
    </g>
  )
}

/** Scales wide silhouettes toward the centre so the portrait frame (preserveAspectRatio=slice) doesn't crop them. */
function Fit({ s, dx = 0, children }: { s: number; dx?: number; children: ReactNode }) {
  return <g transform={`translate(${150 + dx} 150) scale(${s}) translate(-150 -150)`}>{children}</g>
}
