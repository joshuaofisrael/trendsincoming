#!/usr/bin/env python3
"""Build frozen scorecard rows from archive cards and Wikimedia pageviews. No invented metrics."""
import csv, datetime, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FREEZE = "2026-10-31"
WINDOW_START = "2026-10-01"
WINDOW_END = "2026-12-22"
CHECKED = "2026-12-23"

ORG_ARTICLES = {
    "Walmart", "OpenAI", "Nintendo Switch 2", "Taco Bell", "Wingstop", "Dunkin' Donuts", "Popeyes",
    "Home Depot", "Ford Motor Company", "Jeep", "Tesla, Inc.", "Netflix", "Spotify", "Pinterest",
    "ChatGPT", "Gemini (language model)", "Moderna", "Dell Technologies", "FMC Corporation", "Bumble",
    "Revolut", "Chicago Bears", "NASCAR Cup Series", "Pokémon Trading Card Game", "Boeing 737 MAX",
    "Anthropic", "Kylie Jenner", "Tate McRae", "Zach Bryan", "Olivia Rodrigo", "Harry Styles",
    "Miley Cyrus", "Taylor Swift", "Drake (musician)", "Girl in Red", "Blueface", "Pauly D",
    "Tobey Maguire", "Tinder (app)", "HealthCare.gov", "Medicare (United States)",
    "Social Security (United States)", "Influenza vaccine", "COVID-19 vaccine", "FAFSA",
    "National Hockey League", "Grammy Awards", "60 Minutes", "Halloween", "Halloween costume",
    "Daylight saving time", "Black Friday (shopping)", "Macy's Thanksgiving Day Parade",
    "Victoria's Secret Fashion Show", "Academy Museum of Motion Pictures", "Strait of Hormuz",
    "Houthis", "Bundibugyo ebolavirus", "Martian Moons eXploration", "Artemis III",
    "Eurofighter Typhoon", "Japan Meteorological Agency", "Santa Ana winds", "Autumn leaf color",
    "Lame duck", "The Magician's Nephew", "The Legend of Zelda: Ocarina of Time",
    "Girls (TV series)", "Helluva Boss", "Clayface (film)", "NBA Cup", "AEW WrestleDream",
    "Deadlock (video game)", "Call of Duty: Modern Warfare 4", "Grand Theft Auto VI",
    "The Hunger Games: Sunrise on the Reaping", "Star Wars: Galactic Racer", "IPhone Duo",
    "You Can See Everything", "Other Mommy", "Street Fighter (2026 film)", "Crystal Lake (TV series)",
    "VisionQuest", "2026 World Series", "2026 WNBA Finals", "2026 Brazilian general election",
    "2026 Serbian parliamentary election", "2026 Tibet earthquake", "2026 United States elections",
    "2026 United States federal government shutdowns", "SpaceX CRS-35", "Patrick Stewart",
    "Katie Zacharia", "Russo-Ukrainian war (2022–present)",
}

# Articles that are the named work, person, or dated event.
SPECIFIC = {
    "Patrick Stewart", "The Hunger Games: Sunrise on the Reaping", "2026 Brazilian general election",
    "2026 Serbian parliamentary election", "2026 Tibet earthquake", "Zach Bryan", "OpenAI",
    "Grand Theft Auto VI", "Deadlock (video game)", "Call of Duty: Modern Warfare 4",
    "Crystal Lake (TV series)", "You Can See Everything", "Clayface (film)", "Tate McRae",
    "2026 World Series", "2026 WNBA Finals", "IPhone Duo", "Kylie Jenner",
    "2026 United States elections", "Martian Moons eXploration", "Revolut", "Bumble",
    "The Legend of Zelda: Ocarina of Time", "Star Wars: Galactic Racer", "Girls (TV series)",
    "Helluva Boss", "Street Fighter (2026 film)", "The Magician's Nephew", "Other Mommy",
    "Olivia Rodrigo", "Harry Styles", "Miley Cyrus", "Taylor Swift", "Drake (musician)",
    "Girl in Red", "AEW WrestleDream", "Katie Zacharia", "FMC Corporation", "Dell Technologies",
    "SpaceX CRS-35", "Artemis III", "VisionQuest", "Anthropic", "Nintendo Switch 2",
}

def parse_cards():
    raw = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    dates = json.load(open(os.path.join(ROOT, "dates.json")))
    parts = re.findall(r'<div class="card" data-id="([^"]+)"[^>]*>(.*?)</div></div>', raw)
    rows, seen = [], set()
    for cid, body in parts:
        m = re.search(r"<h3>(.*?)</h3>", body)
        if not m:
            continue
        title = html.unescape(re.sub("<[^>]+>", "", m.group(1))).replace("NEW since your last visit", "").strip()
        if title in seen:
            continue
        seen.add(title)
        cat = re.search(r'class="cat" href="([^"]+)"', body)
        guide = re.search(r'class="in" href="([^"]+)">Our guide', body)
        expl = re.search(r'class="in" href="([^"]+)">Read the explainer', body)
        when = re.search(r'class="pill">([^<]+)', body)
        take = re.search(r"<p>(.*?)</p>", body)
        def pub(path):
            if not path:
                return None
            p = path.lstrip("./")
            if not p.endswith("/"):
                p += "/"
            d = dates.get(p) or {}
            return d.get("pub")
        g = guide.group(1) if guide else ""
        e = expl.group(1) if expl else ""
        pubs = [x for x in (pub(g), pub(e)) if x]
        published = min(pubs) if pubs else FREEZE
        # Later evergreen rewrites are not the card's first publish. Cap at the 3 Nov desk update.
        if published > "2026-11-03":
            published = FREEZE
        if published < "2026-10-14":
            published = "2026-10-14"
        rows.append({
            "id": cid,
            "title": title,
            "category": (cat.group(1).strip("/") if cat else ""),
            "when_label": html.unescape(when.group(1)) if when else "",
            "take": html.unescape(re.sub("<[^>]+>", "", take.group(1))) if take else "",
            "guide": g,
            "explainer": e,
            "published": published,
        })
    return rows

def peak_of(series):
    if not series:
        return None
    return max(series, key=lambda x: (x["views"], x["date"]))

def scope_for(article):
    if not article:
        return "unmatched"
    if article in SPECIFIC:
        return "specific"
    return "topic-or-organization"

def main():
    cards = parse_cards()
    pv = json.load(open(os.path.join(ROOT, "trend-scorecard/pageviews.json")))
    wiki = json.load(open(os.path.join(ROOT, "trend-scorecard/wiki-map.json")))
    out_rows = []
    for c in cards:
        rec = pv["results"].get(c["title"]) or {}
        article = rec.get("article")
        series = rec.get("series") or []
        status = rec.get("status") or "unmatched"
        peak = peak_of(series) if status == "matched" else None
        row = dict(c)
        row["wiki_candidates"] = wiki.get(c["title"], [])
        row["wikipedia_article"] = article
        row["match_status"] = status if status == "matched" else "unmatched"
        row["match_scope"] = scope_for(article) if status == "matched" else "unmatched"
        row["window_start"] = WINDOW_START
        row["window_end"] = WINDOW_END
        if peak:
            pub = datetime.date.fromisoformat(c["published"])
            pk = datetime.date.fromisoformat(peak["date"])
            lead = (pk - pub).days
            row["peak_date"] = peak["date"]
            row["peak_views"] = peak["views"]
            row["window_views"] = sum(x["views"] for x in series)
            row["lead_days"] = lead
            row["result"] = "hit" if c["published"] <= peak["date"] else "miss"
            row["wikipedia_url"] = "https://en.wikipedia.org/wiki/" + urllib_title(article)
            row["pageviews_url"] = (
                "https://pageviews.wmcloud.org/?project=en.wikipedia.org&platform=all-access"
                "&agent=user&redirects=0&start=" + WINDOW_START + "&end=" + WINDOW_END +
                "&pages=" + urllib_title(article)
            )
        else:
            row["peak_date"] = None
            row["peak_views"] = None
            row["window_views"] = None
            row["lead_days"] = None
            row["result"] = "unmatched"
            row["wikipedia_url"] = None
            row["pageviews_url"] = None
            if not wiki.get(c["title"]):
                row["unmatched_reason"] = "No English Wikipedia article was a close match for this card."
            elif status == "no-pageviews":
                row["unmatched_reason"] = "A candidate article was found, but Wikimedia returned no user pageview series for the window."
            else:
                row["unmatched_reason"] = "Candidate Wikipedia titles did not resolve to an article."
        out_rows.append(row)

    hits = [r for r in out_rows if r["result"] == "hit"]
    misses = [r for r in out_rows if r["result"] == "miss"]
    unmatched = [r for r in out_rows if r["result"] == "unmatched"]
    scored = hits + misses
    summary = {
        "checked": CHECKED,
        "archive_freeze": FREEZE,
        "archive_freeze_label": "31 Oct 2026, 09:00 GMT",
        "window_start": WINDOW_START,
        "window_end": WINDOW_END,
        "source": "Wikimedia Analytics pageviews API, English Wikipedia, all-access, user agents",
        "source_url": "https://wikimedia.org/api/rest_v1/metrics/pageviews/",
        "not_search_volume": True,
        "cards": len(out_rows),
        "matched": len(scored),
        "hits": len(hits),
        "misses": len(misses),
        "unmatched": len(unmatched),
        "hit_rate_among_matched": (round(len(hits) / len(scored), 4) if scored else None),
        "median_lead_days_among_matched": median([r["lead_days"] for r in scored]),
    }
    payload = {"summary": summary, "rows": out_rows}
    os.makedirs(os.path.join(ROOT, "trend-scorecard"), exist_ok=True)
    json.dump(payload, open(os.path.join(ROOT, "trend-scorecard/scorecard.json"), "w"), indent=2)
    fields = [
        "id", "title", "category", "published", "when_label", "wikipedia_article", "match_scope",
        "result", "peak_date", "peak_views", "window_views", "lead_days", "window_start", "window_end",
        "wikipedia_url", "pageviews_url", "unmatched_reason",
    ]
    with open(os.path.join(ROOT, "trend-scorecard/trend-scorecard.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in out_rows:
            w.writerow(r)
    print(json.dumps(summary, indent=2))
    print("misses:")
    for r in misses:
        print(" ", r["published"], r["title"], "peak", r["peak_date"], r["wikipedia_article"])

def urllib_title(article):
    return article.replace(" ", "_")

def median(vals):
    if not vals:
        return None
    s = sorted(vals)
    n = len(s)
    mid = n // 2
    if n % 2:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2

if __name__ == "__main__":
    main()
