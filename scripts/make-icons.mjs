// Generates PWA icons from an SVG. Run: node scripts/make-icons.mjs
import sharp from 'sharp'
import { writeFileSync } from 'node:fs'

const art = (pad) => `
<g transform="translate(${pad} ${pad}) scale(${(512 - pad * 2) / 512})">
  <circle cx="256" cy="256" r="196" fill="none" stroke="url(#rg)" stroke-width="10" opacity=".9"/>
  <circle cx="256" cy="256" r="224" fill="none" stroke="#5ee7ff" stroke-opacity=".25" stroke-width="3" stroke-dasharray="4 14"/>
  <g filter="url(#gl)">
    <line x1="256" y1="118" x2="256" y2="158" stroke="#5ee7ff" stroke-width="10" stroke-linecap="round"/>
    <circle cx="256" cy="108" r="12" fill="#ff5fa8"/>
    <rect x="148" y="158" width="216" height="180" rx="52" fill="#0b1030" stroke="url(#rg)" stroke-width="12"/>
    <rect x="178" y="206" width="156" height="72" rx="30" fill="#04061a" stroke="#5ee7ff" stroke-opacity=".5" stroke-width="3"/>
    <circle cx="222" cy="242" r="17" fill="#5ee7ff"/>
    <circle cx="290" cy="242" r="17" fill="#5ee7ff"/>
    <path d="M214 306 H298" stroke="#a66bff" stroke-width="9" stroke-linecap="round"/>
    <path d="M148 224 H122 M364 224 H390" stroke="#a66bff" stroke-width="12" stroke-linecap="round"/>
  </g>
</g>`

const svg = (pad, rounded) => `<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
<defs>
  <radialGradient id="bg" cx="50%" cy="38%" r="75%"><stop offset="0" stop-color="#26194f"/><stop offset=".55" stop-color="#0a0c24"/><stop offset="1" stop-color="#04050c"/></radialGradient>
  <linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5ee7ff"/><stop offset=".5" stop-color="#a66bff"/><stop offset="1" stop-color="#ff5fa8"/></linearGradient>
  <filter id="gl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect width="512" height="512" ${rounded ? 'rx="112"' : ''} fill="url(#bg)"/>
${art(pad)}
</svg>`

const out = async (name, size, pad, rounded) => {
  await sharp(Buffer.from(svg(pad, rounded))).resize(size, size).png().toFile(`public/${name}`)
}
writeFileSync('public/favicon.svg', svg(0, true))
await out('icons/icon-192.png', 192, 0, true)
await out('icons/icon-512.png', 512, 0, true)
await out('icons/icon-maskable-512.png', 512, 64, false)
await out('apple-touch-icon.png', 180, 0, false) // iOS rounds the corners itself
console.log('icons ok')
