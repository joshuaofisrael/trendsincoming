# Freshness pass. Executed from build.py after every extras file and before pages render.
# Cards with an editorial end time (CD) or a date in the pill leave the live modules once that
# time has passed. Nothing here invents a new trend, score, price or schedule.
import datetime, json, os, re
MON=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
MONTH_INDEX={m.lower():i+1 for i,m in enumerate(MON)}
ET=datetime.timezone(datetime.timedelta(hours=-5))
POST_KIND={}
LIVE_RX=re.compile(r"\b(tonight|today|right now|this morning|this afternoon|this evening|this week|this weekend)\b", re.I)
DAY_RX=re.compile(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+(\d{1,2})(?:,?\s*(20\d{2}))?\b", re.I)
ISO_RX=re.compile(r"\b(20\d{2})-(\d{2})-(\d{2})\b")

def pretty(d):
    return f"{d.day} {MON[d.month-1]} {d.year}"

def live_intent(s):
    return bool(LIVE_RX.search(s or ""))

def _year_for(month, day, today):
    d=datetime.date(today.year, month, day)
    # Jan through Mar mentioned on a late year page are the coming year (enrollment close, wage date).
    if d<today and month<=3 and today.month>=10:
        return today.year+1
    return today.year

def explicit_dates(text, today):
    out=[]
    for m in DAY_RX.finditer(text or ""):
        month=MONTH_INDEX[m.group(1)[:3].lower()]
        day=int(m.group(2))
        year=int(m.group(3)) if m.group(3) else _year_for(month, day, today)
        try: out.append(datetime.date(year, month, day))
        except ValueError: pass
    for m in ISO_RX.finditer(text or ""):
        try: out.append(datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3))))
        except ValueError: pass
    return out

def parse_cd(value):
    return datetime.datetime.fromisoformat(value.replace("Z","+00:00"))

def card_end(title, pill, text, cd, today):
    """Editorial countdown wins. Otherwise the latest date written on the pill or title."""
    if title in cd:
        return parse_cd(cd[title])
    found=explicit_dates(f"{pill} {title}", today)
    if not found: return None
    last=max(found)
    return datetime.datetime(last.year, last.month, last.day, 23, 59, tzinfo=ET)

def classify_card(title, pill, text, cd, now):
    end=card_end(title, pill, text, cd, now.date())
    blob=f"{title} {pill} {text}"
    if end is None:
        return ("archive" if live_intent(blob) else "background"), None
    if end<=now:
        return "archive", end
    if live_intent(blob) and end.date()!=now.date():
        # "today" or "tonight" written for a different day is not still live.
        return "archive", end
    return "open", end

def neutralize_text(s):
    if not s: return s
    s=re.sub(r"\bis tonight\b","was that night",s,flags=re.I)
    s=re.sub(r"\bis today\b","was that day",s,flags=re.I)
    s=re.sub(r"\bare tonight\b","were that night",s,flags=re.I)
    s=re.sub(r"\bare today\b","were that day",s,flags=re.I)
    s=re.sub(r"\btonight\b","that night",s,flags=re.I)
    s=re.sub(r"\btoday\b","that day",s,flags=re.I)
    s=re.sub(r"\bright now\b","at the time",s,flags=re.I)
    s=re.sub(r"\bthis morning\b","that morning",s,flags=re.I)
    s=re.sub(r"\bthis afternoon\b","that afternoon",s,flags=re.I)
    s=re.sub(r"\bthis evening\b","that evening",s,flags=re.I)
    s=re.sub(r"\bthis weekend\b","that weekend",s,flags=re.I)
    s=re.sub(r"\bthis week\b","that week",s,flags=re.I)
    return s

def neutralize_html(s):
    parts=re.split(r"(<[^>]+>)", s or "")
    return "".join(p if p.startswith("<") else neutralize_text(p) for p in parts)

def strip_live(s):
    n=LIVE_RX.sub("", s or "")
    n=re.sub(r"\s+"," ",n)
    n=re.sub(r"\s+([:;,.])", r"\1", n)
    return n.strip(" ,:;") or s

def recap_title(s):
    n=strip_live(s)
    if n and n.lower()!= (s or "").lower() and not n.lower().endswith("recap"):
        n=n+" recap"
    return n or s

def recap_banner(date_label, assembled):
    when=f" The date filed for this guide is {date_label}." if date_label else ""
    return f'<p class="warn" data-recap="1"><b>Dated recap.</b>{when} That event time has passed. Read this page as a record of what was published then, not as a live update. Label applied {assembled}.</p>'

def _rewrite_known(title, text):
    if title=="NBA Cup is underway":
        text="The final date written on this card is Dec 11 at Hinkle Fieldhouse, per NBA.com. Group play is described here as November, which is a dated note."
        title="NBA Cup final date on file"
    if title=="November 2026: what's coming":
        title="November 2026 calendar recap"
    return title, text

def apply_freshness():
    global T, HASH, PRETTY, OPEN_TITLES, ARCH_TITLES, OPEN_END
    now=datetime.datetime.now(ET)
    today=now.date()
    PRETTY=pretty(today)
    OPEN_TITLES=set(); ARCH_TITLES=set(); OPEN_END={}
    REN={}
    used=set()
    original=list(T)
    fresh=[]
    for t in T:
        c,ti,take,pill,srcs,tag,inn,home=t
        ti,take=_rewrite_known(ti, take)
        old=t[1]
        status,end=classify_card(old if old in CD else ti, pill, take, CD, now)
        if status!="open":
            if live_intent(f"{ti} {pill} {take}"):
                ti=recap_title(ti)
                take=neutralize_text(take)
            if end is not None:
                pill="Recap, "+pretty(end.astimezone(ET).date() if end.tzinfo else end.date())
            elif status=="archive":
                pill="Recap"
            home=0
            CD.pop(old, None)
            CD.pop(ti, None)
        if ti in used:
            ti=ti+" ("+pretty(end.date())+")" if end else ti+" note"
        used.add(ti)
        if status=="archive":
            ARCH_TITLES.add(ti)
        elif status=="open":
            OPEN_TITLES.add(ti)
            if end is not None:
                OPEN_END[ti]=pretty(end.astimezone(ET).date() if end.tzinfo else end.date())
        if ti!=old:
            REN[old]=ti
            if old in CD and ti not in CD and status=="open":
                CD[ti]=CD.pop(old)
        fresh.append((c,ti,take,pill,srcs,tag,inn,home))
    T[:]=fresh
    for i,p in enumerate(POSTS):
        slug,ti,desc,hub,sub,tt,tag,src,body=p[:9]
        rest=p[9:]
        linked=REN.get(tt, tt)
        if linked in OPEN_TITLES or tt in OPEN_TITLES:
            if live_intent(ti): ti=strip_live(ti)
            if live_intent(desc): desc=neutralize_text(desc)
            POST_KIND[slug]="lead"
            POSTS[i]=(slug,ti,desc,hub,sub,linked,tag,src,body)+rest
            continue
        recap=live_intent(ti) or live_intent(desc) or linked in ARCH_TITLES or tt in ARCH_TITLES
        if recap:
            ti=recap_title(ti)
            desc=neutralize_text(desc)
            if 'data-recap="1"' not in body:
                body=recap_banner("", PRETTY)+neutralize_html(body)
            POST_KIND[slug]="recap"
        else:
            POST_KIND[slug]="lead"
        POSTS[i]=(slug,ti,desc,hub,sub,linked,tag,src,body)+rest
    for i,(h,w,s) in enumerate(list(HASH)):
        if live_intent(w):
            HASH[i]=(h, neutralize_text(w), s)
    _stamp_subdeep(today)
    _write_retired(original, PRETTY)
    print(f"freshness: {len(OPEN_TITLES)} cards still inside a recorded window, {len(ARCH_TITLES)} recap or archive cards, assembled {PRETTY}")

def _stamp_subdeep(today):
    past=set()
    for path,v in HUBMAP.items():
        if not (path.startswith("sports/") or path.startswith("news/")): continue
        if not v[1]: continue
        if datetime.date.fromisoformat(v[1])<today:
            past.add(path.strip("/").split("/")[-1])
    for slug in list(SUBDEEP):
        block=SUBDEEP[slug]
        blob=" ".join([block.get("intro",""), block.get("body",""), STITLE.get(slug,""), SDESC.get(slug,"")])
        dated_out=slug in past
        if not dated_out and not live_intent(blob):
            continue
        if slug in ("nba-cup-2026",) and not dated_out:
            continue
        label=""
        for path,v in HUBMAP.items():
            if path.strip("/").split("/")[-1]==slug and v[1]:
                label=pretty(datetime.date.fromisoformat(v[1]))
                break
        if dated_out or live_intent(blob):
            # Lead paragraph only. Day-of words become past tense. The rest of the article stays as filed.
            if 'data-recap="1"' not in block.get("intro",""):
                block["intro"]=recap_banner(label if dated_out else "", PRETTY)+neutralize_html(block.get("intro",""))
            SUBDEEP[slug]=block
        if slug in STITLE and (dated_out or live_intent(STITLE[slug])):
            STITLE[slug]=recap_title(STITLE[slug]) if live_intent(STITLE[slug]) else STITLE[slug]
        if slug in SDESC and live_intent(SDESC[slug]):
            SDESC[slug]=neutralize_text(SDESC[slug])
    if "november-2026-whats-coming" in STITLE:
        STITLE["november-2026-whats-coming"]="November 2026 calendar recap"
    if "november-2026-whats-coming" in SDESC:
        SDESC["november-2026-whats-coming"]="A dated record of the November 2026 calendar, from the first of the month through Black Friday. The month has ended."
    for i,sb in enumerate(SUBS):
        h,slug,ti,ex,kw,src=sb[:6]
        if slug=="november-2026-whats-coming":
            ti="November 2026 calendar recap"
        if slug in past or live_intent(ti) or live_intent(ex) or slug=="november-2026-whats-coming":
            ti2=recap_title(ti) if live_intent(ti) else ti
            ex2=neutralize_text(ex)
            SUBS[i]=(h,slug,ti2,ex2,kw,src)+sb[6:]

def _write_retired(original, assembled):
    """Keep the pre-pass card wording on disk. The live modules no longer present it as current."""
    os.makedirs("archive/retired-live-cards", exist_ok=True)
    payload={"assembled":assembled,"note":"Card wording before the freshness pass. Not a live feed.","cards":[
        {"category":t[0],"title":t[1],"text":t[2],"pill":t[3],"sources":[{"label":l,"url":u} for l,u in t[4]],"path":t[6]} for t in original]}
    json.dump(payload, open("archive/retired-live-cards/cards.json","w"), indent=1)
    page_html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Retired live card wording | Trends Incoming</title>
<meta name="robots" content="noindex,follow"><meta name="description" content="Archive backup of trend card wording that is no longer presented as current.">
</head><body>{BEACON}<main><h1>Retired live card wording</h1><p>Backup of trend card wording before the {assembled} freshness pass. The full wording is in the cards.json file beside this page. These notes are not a live feed.</p></main></body></html>'''
    open("archive/retired-live-cards/index.html","w").write(page_html)

def stamp_guides():
    """Banner sports and news guides that were written before this pass and not rebuilt from SUBDEEP."""
    if not PRETTY: return
    today=datetime.date.today()
    for root,dirs,files in os.walk("."):
        if root.startswith("./.git") or "/.legal-gate" in root or root.startswith("./archive"): continue
        rel=root[2:] if root.startswith("./") else root
        if rel in ("",".") or not (rel=="sports" or rel=="news" or rel.startswith("sports/") or rel.startswith("news/")): continue
        if "index.html" not in files: continue
        if rel in ("sports","news"): continue
        path=os.path.join(root,"index.html")
        key=rel.strip("/")+"/"
        raw=open(path,encoding="utf-8").read()
        if 'data-recap="1"' in raw: continue
        filed=None
        v=HUBMAP.get(key)
        if v and v[1]:
            filed=datetime.date.fromisoformat(v[1])
        title_m=re.search(r"<title>(.*?)</title>", raw)
        h1_m=re.search(r"<h1>(.*?)</h1>", raw, re.S)
        title=title_m.group(1) if title_m else ""
        h1=h1_m.group(1) if h1_m else ""
        past=filed is not None and filed<today
        if not past and not live_intent(title) and not live_intent(re.sub("<[^>]+>"," ",h1)):
            continue
        label=pretty(filed) if filed else ""
        banner=recap_banner(label, PRETTY)
        raw2=re.sub(r"(<p class=\"stamp\">.*?</p>)", r"\1"+banner, raw, count=1, flags=re.S)
        if raw2==raw:
            raw2=raw.replace("<main>", "<main>"+banner, 1)
        def fix_title(m):
            inner=re.sub(r"\s*\|\s*Trends Incoming\s*$","", m.group(1))
            suffix=" | Trends Incoming" if "Trends Incoming" in m.group(1) else ""
            return "<title>"+recap_title(neutralize_text(inner))+suffix+"</title>"
        if live_intent(title):
            raw2=re.sub(r"<title>(.*?)</title>", fix_title, raw2, count=1)
        if h1 and live_intent(re.sub("<[^>]+>"," ",h1)):
            raw2=re.sub(r"<h1>(.*?)</h1>", lambda m:"<h1>"+neutralize_html(recap_title(re.sub("<[^>]+>","",m.group(1))))+"</h1>", raw2, count=1, flags=re.S)
        if raw2!=raw:
            open(path,"w",encoding="utf-8").write(raw2)

def refresh_tickers():
    rx=re.compile(r'<div class="ticker" aria-label="[^"]*"><div class="tk">.*?</div></div>', re.S)
    for root,dirs,files in os.walk("."):
        if ".git" in root.split(os.sep) or ".legal-gate" in root.split(os.sep): continue
        for fn in files:
            if not fn.endswith(".html"): continue
            path=os.path.join(root,fn)
            rel=os.path.relpath(path,".").replace("\\","/")
            raw=open(path,encoding="utf-8").read()
            if '<div class="ticker"' not in raw: continue
            depth=rel.count("/")
            if fn!="index.html": depth=0
            r="../"*depth
            raw2=rx.sub(ticker_html(r), raw, count=1)
            if raw2!=raw: open(path,"w",encoding="utf-8").write(raw2)

def ticker_html(r):
    items=[t for t in T if t[1] in OPEN_TITLES]
    if not items:
        return f'<div class="ticker" aria-label="Dated archive"><div class="tk"><span style="color:#ffd60a;font-weight:800;margin:0 18px;font-size:.85rem">Dated archive. Assembled {PRETTY}.</span></div></div>'
    return '<div class="ticker" aria-label="Recorded dates still ahead"><div class="tk">'+"".join(f'<a href="{r}{t[0]}/">🔥 {esc(t[1])}</a>' for t in items)+"</div></div>"
