# Legal gate report — trendsincoming.com (2027-01-01)

Branch: `legal-gate-2027-01` (draft PR only; do not merge/deploy).  
Operator: Joshua Israel Ventures LLC.  
Scope: Trends Incoming accuracy + consent/privacy gate for this domain.  
This report does **not** claim zero risk or legal compliance.

## Overlapping open PRs (listed; not merged)

| PR | Title | Head | Overlap note |
|---|---|---|---|
| #21 (pending) | 10 evergreen hubs + Space Coast launch guide + school calendars 2026–27 | `cursor/rocket-school-calendars-c4d2` | Content/hubs; low direct conflict with IRMAA/OE |
| #20 | Refresh stale October hubs, homepage dates, and finished-event explainers | `cursor/weekly-stale-info-8ced` | Dates/freshness; may touch shared cards |
| #19 | Label archived trend cards and add a frozen /trend-scorecard/ hub | `cursor/freshness-trend-scorecard-671c` | Freshness labeling |
| #18 | Fix GA4 undercounting with Consent Mode v2 | `cursor/ga4-consent-mode-v2-e13a` | **Consent/analytics overlap** with this PR’s gating changes |
| #17 | Stop serving expired today and tonight cards as live trends | `cursor/freshness-dated-archive-05e2` | Card lifecycle |
| #16 | Raise content quality for a future AdSense review | `cursor/adsense-content-quality-41ea` | AdSense/content quality overlap |
| #14 | Add the 2027 Part D page to the sitemap and llms.txt | `cursor/partd-sitemap-llms-1cd9` | Part D discovery links |

## Live vs repo

- Live `https://trendsincoming.com/money/open-enrollment-2027/` was **ahead of main** (Dec 29, 2026 update: Jan 31 end date after CMS extension). Repo still said Jan 15. **Ported** the accuracy fix into this branch and retained timestamped official links. Further live-only chrome may still differ.
- Live Part B IRMAA table matched repo’s overlapping wording; both needed the CMS boundary fix.

## Issue table

| domain | exact URL | observed issue | priority | current evidence | fix made | test results | unresolved / owner |
|---|---|---|---|---|---|---|---|
| trendsincoming.com | https://trendsincoming.com/money/medicare-part-b-premium-2027/ | IRMAA brackets used overlapping income wording (`$112,000 or less` next to `$112,000 to $141,000`) | P0 | Repo + live table; CMS 2027 fact sheet uses non-overlapping “less than or equal to” / “greater than … and less than or equal to” (checked 2027-01-01) | Rewrote table to CMS wording in HTML + `extras_medicare_partb_1118.py`; correction note on page; corrections history entry | Legal-pages check asserts non-overlap; CMS link HTTP 200 | Counsel not required for paraphrase; Joshua should re-check if CMS revises mid-year |
| trendsincoming.com | https://trendsincoming.com/money/open-enrollment-2027/ | ACA open enrollment text inconsistent Jan 15 vs Jan 31 | P0 | Repo: Jan 15 end. HealthCare.gov banner: “ends January 31”; older HCG bullets still list Jan 15. CMS GovDelivery bulletin 4367295 (2026-12-15): enroll by Jan 31, 2027 (5:00 a.m. ET Feb 1) for Feb 1 coverage | Updated page/meta/sources to Jan 31 CMS-extended HealthCare.gov deadline; noted state exchanges may differ; correction note + corrections history; updated build.py / extras / cards / search-index | Legal-pages check: HCG + CMS bulletin links present; bulletin HTTP 200 | State-by-state exchange deadlines not exhaustively inventoried — Joshua / counsel if productizing state calendars |
| trendsincoming.com | sitewide head tags | AdSense `adsbygoogle.js` and Cloudflare beacon loaded before consent; privacy said GA waits for Accept but ads loaded anyway | P0 | Every HTML head included unconditional AdSense script; privacy advertising section did not match | Gate GA4, AdSense, and Cloudflare beacon behind Accept; equal Accept/Reject; Cookie settings withdraw; GPC → deny; `page_location` without query string; privacy text updated | Local Playwright consent test: no tracked requests before consent / after reject (US + EEA-like locale). Live still loads ads before consent (live-only until deploy) | Google-certified CMP for EEA/UK/CH personalized ads: **unresolved — Joshua**. Real geo-IP not simulated |
| trendsincoming.com | /privacy/ /corrections/ | Policy/behavior mismatch; missing dated correction history for these fixes | P1 | Privacy claimed cookieless CF analytics always-on and ads without pre-consent gating | Privacy updated 2027-01-01; corrections history entries for IRMAA + OE | Legal-pages inventory: LLC named; contact path present | Ongoing counsel review of privacy/terms — Joshua/counsel |
| trendsincoming.com | money/social-security-2027/, money/2027-tax-numbers/, medicare Part D cap | Other date-sensitive money/benefits claims | monitor | Spot-check: COLA 3.6%, standard deduction $16,600, Part D $2,400 / $700 still present with agency links | No change where figures matched linked official releases | Spot-check only | Full figure re-audit vs every IRS/SSA/CMS PDF — Joshua/qualified reviewer |
| trendsincoming.com | assets under `assets/img/*` marked undocumented in `.legal-gate/image-provenance.json` | Image provenance incomplete for some AI/“hyper-realistic” assets | P1 | `image-provenance.json` status undocumented / licence null | Catalogued in `license-manifest.csv` with `proof_found=none found` where applicable; did not delete assets | Manifest generated | Rights proof or hold unused images — Joshua |
| trendsincoming.com | Data/IP scrapers (RCDB etc.) | Brief’s portfolio IP hold list | monitor / n/a for this domain | No CoasterMap/RCDB/CruiseMapper/F1 import scripts found in this repo | no finding for those named third-party datasets on this domain | Repo search | Other portfolio sites — separate repos |
| trendsincoming.com | COPPA / child-directed | Animal-site tracking rules in brief | n/a | This domain is Trends Incoming news/trends, not the animal sites | no finding for child-directed classroom games on this domain | Content survey | Animal sites — other repos |
| trendsincoming.com | TaxDeedPack / paid personalized reports | Brief P0 paid-report hold | n/a | No `/order` paid personalized report flow found | no finding | Path survey | TaxDeedPack — other repo |
| trendsincoming.com | WCAG 2.2 AA | Accessibility target | P1 | axe-core on `/`, Part B, OE pages | Ran axe-core on `/`, Part B, OE: serious color-contrast on each (31/8/10 nodes). See `tests/a11y_scan_results.txt` | Automated only | Contrast remediation + manual AT/screen reader — Joshua/engineer; automation ≠ conformance |
| trendsincoming.com | Legal pages present | Portfolio control | monitor | about/contact/terms/privacy/disclaimer/copyright/corrections/ads disclosure/image-policy | Left intact; LLC named | `tests/legal_pages_check_results.txt` | no finding that pages are missing; counsel still owns substance |

## Tests actually run

| Test | Command / method | Result |
|---|---|---|
| Consent gate (local US + EEA-like + Sec-GPC; live observe) | `node tests/consent_gate.spec.mjs` | Local: zero nonessential tracker fetches before Accept / after Reject. Accept≈Reject prominence. Live: still fetches AdSense/beacon before consent (expected until deploy). Geo-IP not simulated. |
| Accessibility | `node tests/a11y_scan.mjs` (axe-core) | See `tests/a11y_scan_results.txt`. Automated findings only. |
| Legal pages + official links | `python3 tests/legal_pages_check.py` | Legal pages present; CMS/HCG/bulletin links resolve; about/contact/image-policy now name Joshua Israel Ventures LLC. |
| License manifest | `license-manifest.csv` | 84 rows from provenance + key government fact tables. |
| Build syntax | `python3 -c 'import ast; ast.parse(open("build.py").read())'` | Passes parse. Full `build.py` site regenerate not run (would rewrite unrelated live-ahead pages). |

## Unresolved items (owners)

1. **Google-certified CMP** for EEA/UK/CH personalized AdSense — Joshua.  
2. **Deploy approval** after review — Joshua (this PR must stay draft; no merge/deploy by agent).  
3. **Image assets with `proof_found=none found`** — Joshua (document generator/terms or keep unused).  
4. **PR #18 consent overlap** — reconcile before merge order — Joshua.  
5. **State marketplace deadline matrix** beyond HealthCare.gov — optional product work; not claimed complete here.

## Files of record

- `LEGAL_GATE_REPORT.md` (this file)
- `license-manifest.csv`
- `tests/consent_gate.spec.mjs`, `tests/consent_gate_results.txt`
- `tests/a11y_scan.mjs`, `tests/a11y_scan_results.txt`
- `tests/legal_pages_check.py`, `tests/legal_pages_check_results.txt`
