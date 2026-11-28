// Writes bundled binary assets (card photos, PWA icons, UI screenshots)
// out of scripts/bundled-binaries.json. Runs automatically before dev/build.
import { readFileSync, mkdirSync, writeFileSync, existsSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = join(dirname(fileURLToPath(import.meta.url)), '..')
const bundlePath = join(root, 'scripts/bundled-binaries.json')
const bundle = JSON.parse(readFileSync(bundlePath, 'utf8'))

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
