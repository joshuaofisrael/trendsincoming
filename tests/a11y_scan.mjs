import { chromium } from 'playwright';
import { createServer } from 'http';
import { readFileSync, existsSync, statSync, writeFileSync } from 'fs';
import { extname, join, normalize } from 'path';
import { fileURLToPath } from 'url';
import { createRequire } from 'module';

const require = createRequire(import.meta.url);
const axeSource = readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const ROOT = fileURLToPath(new URL('..', import.meta.url));
const PAGES = ['/', '/money/medicare-part-b-premium-2027/', '/money/open-enrollment-2027/'];

function startServer(port = 8766) {
  const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'application/javascript', '.json': 'application/json', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.xml': 'application/xml', '.txt': 'text/plain', '.svg': 'image/svg+xml' };
  const server = createServer((req, res) => {
    let path = decodeURIComponent((req.url || '/').split('?')[0]);
    if (path.endsWith('/')) path += 'index.html';
    const file = normalize(join(ROOT, path.replace(/^\//, '')));
    if (!file.startsWith(ROOT) || !existsSync(file) || !statSync(file).isFile()) {
      res.writeHead(404); res.end('not found'); return;
    }
    res.writeHead(200, { 'content-type': types[extname(file)] || 'application/octet-stream' });
    res.end(readFileSync(file));
  });
  return new Promise((resolve) => server.listen(port, '127.0.0.1', () => resolve(server)));
}

const server = await startServer();
const browser = await chromium.launch({ headless: true });
const context = await browser.newContext({ locale: 'en-US' });
const lines = ['# axe-core scan (WCAG 2.2 AA tags where available)', 'Automated only; no conformance claim.', ''];
try {
  for (const path of PAGES) {
    const page = await context.newPage();
    await page.goto('http://127.0.0.1:8766' + path, { waitUntil: 'domcontentloaded' });
    await page.addScriptTag({ content: axeSource });
    const results = await page.evaluate(async () => await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] } }));
    const bad = results.violations.filter((v) => ['critical', 'serious'].includes(v.impact));
    lines.push(`## ${path}`);
    lines.push(`violations=${results.violations.length} serious_or_critical=${bad.length}`);
    for (const v of results.violations.slice(0, 25)) {
      lines.push(`- [${v.impact}] ${v.id}: ${v.help} (nodes=${v.nodes.length})`);
    }
    lines.push('');
    await page.close();
  }
} finally {
  await context.close();
  await browser.close();
  server.close();
}
writeFileSync(join(ROOT, 'tests/a11y_scan_results.txt'), lines.join('\n'));
console.log(lines.join('\n'));
