import { chromium } from 'playwright';
import { createServer } from 'http';
import { readFileSync, existsSync, statSync } from 'fs';
import { extname, join, normalize } from 'path';
import { fileURLToPath } from 'url';

const ROOT = fileURLToPath(new URL('..', import.meta.url));
const TRACK = /(googletagmanager|google-analytics|pagead2|adsbygoogle|doubleclick|fundingchoices|googleadservices|static\.cloudflareinsights\.com\/beacon)/i;

function startServer(port = 8765) {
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

async function snapshot(page, label) {
  await page.waitForTimeout(1200);
  const reqs = await page.evaluate(() => (window.__tiReqs || []).slice());
  const cookies = await page.context().cookies();
  const ls = await page.evaluate(() => {
    const o = {};
    try { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); o[k] = localStorage.getItem(k); } } catch (e) {}
    return o;
  });
  const tracked = reqs.filter((u) => TRACK.test(u));
  return { label, tracked, cookies: cookies.map((c) => c.name), ls, reqCount: reqs.length };
}

async function runTarget(base, locale, timezoneId, extraHeaders = {}, opts = {}) {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    locale,
    timezoneId,
    extraHTTPHeaders: extraHeaders,
  });
  const page = await context.newPage();
  if (opts.emulateGpc) {
    await page.addInitScript(() => {
      try { Object.defineProperty(navigator, 'globalPrivacyControl', { get: () => true, configurable: true }); } catch (e) {}
    });
  }
  await page.addInitScript(() => {
    window.__tiReqs = [];
    const push = (u) => { try { window.__tiReqs.push(String(u)); } catch (e) {} };
    const origFetch = window.fetch.bind(window);
    window.fetch = (...args) => { push(args[0] && args[0].url ? args[0].url : args[0]); return origFetch(...args); };
    const open = XMLHttpRequest.prototype.open;
    XMLHttpRequest.prototype.open = function (m, u, ...rest) { push(u); return open.call(this, m, u, ...rest); };
    const append = Element.prototype.appendChild;
    Element.prototype.appendChild = function (n) {
      if (n && n.tagName === 'SCRIPT' && n.src) push(n.src);
      return append.call(this, n);
    };
  });

  const out = { base, locale, timezoneId, headers: extraHeaders, steps: [] };
  await page.goto(base + '/', { waitUntil: 'domcontentloaded' });
  out.steps.push(await snapshot(page, 'first_load_before_interaction'));

  const reject = page.locator('#mtm-consent button.rej');
  if (await reject.count()) {
    await reject.click();
    out.steps.push(await snapshot(page, 'after_reject'));
  } else {
    out.steps.push({ label: 'after_reject', note: 'banner absent (prior choice or GPC)', tracked: (await snapshot(page, 'after_reject')).tracked, cookies: [], ls: {} });
  }

  // withdraw via cookie settings then reject again if needed
  await page.locator('[data-consent-open]').first().click();
  await page.waitForSelector('#mtm-consent');
  out.steps.push(await snapshot(page, 'after_withdraw_open_settings'));
  if (await page.locator('#mtm-consent button.rej').count()) {
    await page.locator('#mtm-consent button.rej').click();
    out.steps.push(await snapshot(page, 'after_withdraw_reject'));
  }

  await page.locator('[data-consent-open]').first().click();
  await page.waitForSelector('#mtm-consent');
  const acc = page.locator('#mtm-consent button.acc');
  const rej = page.locator('#mtm-consent button.rej');
  out.acceptRejectEqual = (await acc.count()) === 1 && (await rej.count()) === 1;
  await acc.click();
  out.steps.push(await snapshot(page, 'after_accept'));

  await browser.close();
  return out;
}

function summarize(results) {
  const lines = [];
  for (const r of results) {
    lines.push(`## ${r.base} | ${r.locale} | ${r.timezoneId} | headers=${JSON.stringify(r.headers)}`);
    lines.push(`acceptRejectEqual=${r.acceptRejectEqual}`);
    for (const s of r.steps) {
      lines.push(`- ${s.label}: tracked=${(s.tracked || []).length} ${(s.tracked || []).slice(0, 8).join(' | ')}`);
      lines.push(`  cookies=${(s.cookies || []).join(',') || '(none)'} ls.consent=${(s.ls || {})['mtm-analytics-consent'] || '(none)'}`);
    }
  }
  return lines.join('\n');
}

const server = await startServer(8765);
const local = 'http://127.0.0.1:8765';
const live = 'https://trendsincoming.com';
const results = [];
try {
  results.push(await runTarget(local, 'en-US', 'America/New_York'));
  results.push(await runTarget(local, 'de-DE', 'Europe/Berlin'));
  results.push(await runTarget(local, 'en-US', 'America/New_York', { 'Sec-GPC': '1' }, { emulateGpc: true }));
  // Live: observe current production behavior (may still load ads before consent).
  results.push(await runTarget(live, 'en-US', 'America/New_York'));
  results.push(await runTarget(live, 'de-DE', 'Europe/Berlin'));
} finally {
  server.close();
}

const report = summarize(results) + '\n\nNOTE: Real geo-IP cannot be simulated; EEA-like context uses de-DE + Europe/Berlin only.\n';
import { writeFileSync } from 'fs';
writeFileSync(join(ROOT, 'tests/consent_gate_results.txt'), report);
console.log(report);

// Fail if local branch loads nonessential trackers before accept / after reject (non-GPC runs)
let failed = false;
for (const r of results.filter((x) => x.base.startsWith('http://127.0.0.1') && !x.headers['Sec-GPC'])) {
  for (const s of r.steps) {
    if (['first_load_before_interaction', 'after_reject', 'after_withdraw_reject'].includes(s.label)) {
      if ((s.tracked || []).length) {
        console.error('FAIL', r.locale, s.label, s.tracked);
        failed = true;
      }
    }
  }
  if (!r.acceptRejectEqual) { console.error('FAIL unequal accept/reject', r.locale); failed = true; }
}
process.exit(failed ? 1 : 0);
