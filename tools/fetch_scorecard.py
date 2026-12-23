#!/usr/bin/env python3
"""Fetch Wikimedia pageviews for frozen Trends Incoming calls. Does not invent figures."""
import json, os, time, urllib.parse, urllib.request, ssl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = json.load(open(os.path.join(ROOT, "trend-scorecard/wiki-map.json")))
OUT = os.path.join(ROOT, "trend-scorecard/pageviews.json")
UA = "TrendsIncomingScorecard/1.0 (https://trendsincoming.com/; educational archive check)"
START, END = "20261001", "20261222"
CTX = ssl.create_default_context()

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, context=CTX, timeout=30) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode() if e.fp else ""
        try:
            data = json.loads(body) if body else {}
        except Exception:
            data = {"raw": body[:300]}
        return e.code, data
    except Exception as e:
        return 0, {"error": str(e)}

def wiki_exists(title):
    q = urllib.parse.urlencode({"action": "query", "titles": title, "format": "json", "redirects": 1})
    code, data = get("https://en.wikipedia.org/w/api.php?" + q)
    if code != 200:
        return None
    pages = (data.get("query") or {}).get("pages") or {}
    for p in pages.values():
        if int(p.get("pageid") or 0) > 0 and "missing" not in p:
            return p.get("title") or title
    return None

def pageviews(title):
    art = urllib.parse.quote(title.replace(" ", "_"), safe="")
    url = (
        "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/"
        f"en.wikipedia/all-access/user/{art}/daily/{START}/{END}"
    )
    code, data = get(url)
    if code != 200:
        return None
    items = data.get("items") or []
    series = []
    for it in items:
        ts = str(it.get("timestamp") or "")
        day = f"{ts[0:4]}-{ts[4:6]}-{ts[6:8]}" if len(ts) >= 8 else None
        if day:
            series.append({"date": day, "views": int(it.get("views") or 0)})
    return series

def main():
    results = {}
    titles_needed = []
    for call, cands in MAP.items():
        titles_needed.append((call, cands or []))
    resolved = {}
    for call, cands in titles_needed:
        chosen = None
        tried = []
        for cand in cands:
            tried.append(cand)
            exists = wiki_exists(cand)
            time.sleep(0.05)
            if exists:
                chosen = exists
                break
        rec = {"candidates": cands, "tried": tried, "article": chosen, "series": None, "status": "unmatched"}
        if chosen:
            series = pageviews(chosen)
            time.sleep(0.08)
            if series:
                rec["series"] = series
                rec["status"] = "matched"
            else:
                rec["status"] = "no-pageviews"
        results[call] = rec
        print(f"{rec['status']:12} {call} -> {chosen}")
    json.dump({"start": START, "end": END, "project": "en.wikipedia", "access": "all-access", "agent": "user", "results": results}, open(OUT, "w"), indent=2)
    print("wrote", OUT, "matched", sum(1 for r in results.values() if r["status"]=="matched"), "of", len(results))

if __name__ == "__main__":
    main()
