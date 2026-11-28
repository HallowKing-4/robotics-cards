// Writes bundled binary assets (card photos, PWA icons, UI screenshots)
// out of scripts/bundled-binaries*.json. Runs automatically before dev/build.
import { readFileSync, readdirSync, mkdirSync, writeFileSync, existsSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = join(dirname(fileURLToPath(import.meta.url)), '..')
// Bundles are split into several JSON files (scripts/bundled-binaries*.json) to stay under upload size limits.
const bundle = {}
for (const f of readdirSync(join(root, 'scripts')).filter((n) => /^bundled-binaries.*\.json$/.test(n)).sort()) {
  Object.assign(bundle, JSON.parse(readFileSync(join(root, 'scripts', f), 'utf8')))
}

let written = 0
let skipped = 0
for (const [rel, b64] of Object.entries(bundle)) {
  const dest = join(root, rel)
  const buf = Buffer.from(b64, 'base64')
  if (existsSync(dest)) {
    const current = readFileSync(dest)
    if (current.equals(buf)) {
      skipped++
      continue
    }
  }
  mkdirSync(dirname(dest), { recursive: true })
  writeFileSync(dest, buf)
  written++
}
if (written) console.log(`restore-art: wrote ${written} file(s), ${skipped} already up to date`)
