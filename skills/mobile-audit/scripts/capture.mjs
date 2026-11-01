// Usage: node capture.mjs <url> <out-dir> [widths]
// Resolves playwright (or playwright-core) from the current directory, so run it where playwright is installed.
import { createRequire } from 'node:module'
import { mkdirSync } from 'node:fs'
import { join } from 'node:path'

const [url, outDir, widthArg = '320,390,640,768,1024,1280,1440'] = process.argv.slice(2)
if (!url || !outDir) {
  console.error('Usage: node capture.mjs <url> <out-dir> [widths]')
  process.exit(1)
}

const requireHere = createRequire(join(process.cwd(), 'noop.js'))
const load = (name) => { try { return requireHere(name) } catch { return null } }
const { chromium } = load('playwright') ?? load('playwright-core') ?? {}
if (!chromium) {
  console.error('playwright not found from this directory; run where it is installed or `npx playwright install chromium`')
  process.exit(1)
}
const slug = new URL(url).pathname.replace(/\W+/g, '-').replace(/^-|-$/g, '') || 'home'
mkdirSync(outDir, { recursive: true })

const browser = await chromium.launch().catch(() => chromium.launch({ channel: 'chrome' }))
try {
  for (const width of widthArg.split(',').map(Number)) {
    const page = await browser.newPage({ viewport: { width, height: width < 768 ? 844 : 900 } })
    await page.goto(url, { waitUntil: 'networkidle' }).catch(() => {})
    await page.waitForTimeout(500)
    const scrollWidth = await page.evaluate(() => document.documentElement.scrollWidth)
    const path = join(outDir, `${slug}-${width}.png`)
    await page.screenshot({ path, fullPage: true })
    console.log(`${width}px ${scrollWidth > width ? `OVERFLOW scrollWidth=${scrollWidth}` : 'ok'} ${path}`)
    await page.close()
  }
} finally {
  await browser.close()
}
