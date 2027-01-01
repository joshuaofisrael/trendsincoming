#!/usr/bin/env python3
"""Inventory legal pages/contacts and check key money/benefits claim links."""
from __future__ import annotations
import re, json, urllib.request, ssl
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "tests/legal_pages_check_results.txt"
UA = "TrendsIncomingLegalGate/1.0 (+https://trendsincoming.com; legal-risk review)"
CTX = ssl.create_default_context()

LEGAL = [
    "about/", "contact/", "terms/", "privacy/", "disclaimer/", "copyright/",
    "corrections/", "advertising-disclosure/", "image-policy/",
]
KEY_PAGES = [
    "money/medicare-part-b-premium-2027/",
    "money/open-enrollment-2027/",
    "money/medicare-open-enrollment-2027/",
    "money/social-security-2027/",
    "money/2027-tax-numbers/",
]
MUST_LINKS = {
    "money/medicare-part-b-premium-2027/": [
        "https://www.cms.gov/newsroom/fact-sheets/2027-medicare-parts-b-premiums-deductibles",
    ],
    "money/open-enrollment-2027/": [
        "https://www.healthcare.gov/quick-guide/dates-and-deadlines/",
        "https://content.govdelivery.com/accounts/USCMSHIM/bulletins/4367295",
    ],
}

def fetch(url: str, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, context=CTX, timeout=timeout) as r:
            return r.status, r.geturl(), len(r.read(200000))
    except Exception as e:
        return None, None, str(e)

lines = [f"# legal pages check {datetime.now(timezone.utc).isoformat()}", ""]
lines.append("## Legal page inventory (repo)")
for p in LEGAL:
    f = ROOT / p / "index.html"
    ok = f.exists()
    text = f.read_text(encoding="utf-8", errors="ignore") if ok else ""
    has_llc = "Joshua Israel Ventures LLC" in text
    has_contact = ("joshuaofisrael@gmail.com" in text) or ("/contact/" in text)
    lines.append(f"- {p}: exists={ok} names_LLC={has_llc} contact_path_or_email={has_contact}")

lines.append("")
lines.append("## Changed/key page official link checks")
for page, urls in MUST_LINKS.items():
    html = (ROOT / page / "index.html").read_text(encoding="utf-8", errors="ignore")
    for u in urls:
        present = u in html
        status, final, info = fetch(u)
        lines.append(f"- {page} -> {u}: in_html={present} http={status} final={final} info={info}")

# IRMAA / OE content assertions
pb = (ROOT / "money/medicare-part-b-premium-2027/index.html").read_text(encoding="utf-8", errors="ignore")
oe = (ROOT / "money/open-enrollment-2027/index.html").read_text(encoding="utf-8", errors="ignore")
lines.append("")
lines.append("## Accuracy assertions")
lines.append(f"- IRMAA uses CMS non-overlapping wording: {'Greater than $112,000 and less than or equal to $141,000' in pb}")
lines.append(f"- IRMAA correction note present: {'Correction, 1 Jan 2027' in pb}")
lines.append(f"- OE ends Jan 31 after CMS extension: {'January 31, 2027' in oe and '4367295' in oe}")
lines.append(f"- OE correction history note present: {'Correction, 1 Jan 2027' in oe}")
lines.append(f"- Corrections page history section: {'id=\"history\"' in (ROOT/'corrections/index.html').read_text(encoding='utf-8', errors='ignore')}")

# Consent static-load absence on branch pages
bad_static = 0
for page in KEY_PAGES + ["index.html"]:
    path = ROOT / page
    html = path.read_text(encoding="utf-8", errors="ignore") if path.is_file() else (path/"index.html").read_text(encoding="utf-8", errors="ignore")
    # static ads tag should not appear as a top-level script before consent loader defines loadAds
    if re.search(r'<script async src="https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js', html):
        bad_static += 1
        lines.append(f"- STATIC_ADS_SCRIPT still present on {page}")
    if "loadAds()" not in html and page != "index.html":
        # index uses same head
        pass
lines.append(f"- pages_with_static_adsbygoogle_script_tag={bad_static}")
lines.append("")
lines.append("NOTE: live Cloudflare Pages can be ahead of repo; OE was live-ahead and was ported.")
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
