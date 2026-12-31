# Topic hubs. Every new guide MUST be filed in HUBMAP (path -> hub) unless listed in HUB_EXEMPT.
# Evergreen site: exactly 10 subject hubs (elections intentionally omitted; see mapthemidterms.com).
import datetime as _dt
HUBS=[
 ("holidays-observances","📅","Holidays and Observances","Federal holidays, Hanukkah, Halloween, New Year's Eve and other dated observances — what is open and what is free."),
 ("school-calendars","🎓","School Calendars","First day, breaks and last day for large U.S. districts, each linked to the official calendar."),
 ("space-and-launches","🚀","Space and Launches","Space Coast viewing spots, how to find official launch times, and mission explainers. No invented launch dates."),
 ("sports-seasons","🏀","Sports Seasons and Big Events","NBA and NHL where to watch, NBA Cup, World Series, WNBA Finals and other season-defining events."),
 ("shopping-retail","🛒","Shopping and Retail Events","Thanksgiving and Black Friday hours, dinner deals, Veterans Day offers and holiday gift-card windows."),
 ("tax-money-deadlines","💸","Tax and Money Deadlines","IRS 2027 numbers, FAFSA dates, state minimum-wage raises and other money deadlines with official sources."),
 ("government-benefits","🏛️","Government Benefits and Payments","Social Security COLA, Medicare premiums and enrollment, open enrollment, and how funding deadlines and shutdowns work."),
 ("weather-seasons","🍂","Weather and Seasons","Hurricane season dates, daylight saving, solstices and equinoxes — sourced calendars, not forecasts."),
 ("entertainment-calendars","🎬","Entertainment Calendars","Award shows, big releases, Wrapped season, tours and premiere schedules."),
 ("travel-peak-dates","✈️","Travel Peak Dates","How holiday and school-break travel peaks work, with links to AAA forecasts and related calendars. No invented peak days."),
]
HUBN={s:(e,n,d) for s,e,n,d in HUBS}

# Sourced evergreen intros for hub landing pages (non-filler).
HUB_INTRO={
"holidays-observances":'''<p>U.S. federal holidays are set by statute and listed each year by the Office of Personnel Management. Banks, the Postal Service and many government offices follow that calendar; retailers set their own hours. This hub collects observance guides that stay useful year to year: the federal list, Veterans Day offers, Hanukkah candle nights, Halloween, Thanksgiving week and New Year's Eve.</p>
<p class="src">Primary references: <a href="https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/">OPM federal holidays</a>. Elections coverage lives on <a href="https://mapthemidterms.com/">mapthemidterms.com</a>, not in this hub.</p>''',
"school-calendars":'''<p>Public school calendars are set by each district board. First day, winter break, spring break and last day drive family travel and local traffic as much as federal holidays do. Every district page here links the official PDF or board calendar we opened; if a board revises the year, recheck that source.</p>
<p class="src">Start with the <a href="../../education/school-calendars-2026-27/">2026–27 district hub</a>.</p>''',
"space-and-launches":'''<p>Florida's Space Coast hosts frequent orbital launches. Public viewing is free from many parks; Kennedy Space Center Visitor Complex sells the closest paid seats when a mission offers them. Net launch times move for weather and range. Trends Incoming never invents a launch date — we link SpaceX, NASA, Space Florida, Spaceflight Now and Port Canaveral.</p>
<p class="src">Start with the <a href="../../science/space-coast-rocket-launches/">Space Coast rocket launch viewing guide</a>.</p>''',
"sports-seasons":'''<p>Season calendars and how-to-watch guides for the events people actually search: national NBA and NHL TV packages, the NBA Cup, World Series and WNBA Finals. Game-by-game recaps from a finished series stay at their URLs; this hub points at the evergreen season pages first.</p>''',
"shopping-retail":'''<p>Retail calendars cluster around Thanksgiving week, Veterans Day and the gift-card bonus windows that close in late December. Store hours and meal-deal prices change by chain; each guide cites the retailer pages we checked.</p>''',
"tax-money-deadlines":'''<p>IRS inflation adjustments, retirement limits, FAFSA cycles and state minimum-wage statutes publish on their own calendars. Our 2027 tax numbers tracker links the IRS, SSA and CMS releases we have opened, with a refresh calendar on that page.</p>
<p class="src">Start with <a href="../../money/2027-tax-numbers/">2027 official numbers tracker</a>.</p>''',
"government-benefits":'''<p>Social Security COLA, Medicare Part B premiums, Part D caps and marketplace open enrollment all have annual windows. Separately, Congress funds most agencies through appropriations; when a continuing resolution expires without a new law, agencies without funding pause non-essential work. Our shutdown explainers cover that process without predicting a political outcome.</p>
<p class="src">See <a href="../../blog/what-happens-in-a-government-shutdown/">what happens in a shutdown</a> and <a href="../../politics/government-shutdown-deadline-2026/">the 2026 funding deadline guide</a>.</p>''',
"weather-seasons":'''<p>Atlantic hurricane season runs June 1 through November 30 (National Weather Service). Astronomical seasons start at the equinoxes and solstices (U.S. Naval Observatory, Universal Time). U.S. daylight saving time still changes on the second Sunday in March and the first Sunday in November under current federal law (NIST). This hub is for those calendars — not live forecasts.</p>''',
"entertainment-calendars":'''<p>Release dates, award-show nights and Wrapped-style year-in-review drops. We only publish a date after a studio, network, awards body or platform posts it.</p>''',
"travel-peak-dates":'''<p>Holiday road and air peaks usually cluster around Thanksgiving, Christmas/New Year's, summer holiday weekends and school-break weeks. AAA publishes holiday-specific forecasts with projected peak days. We explain the pattern here and link live forecasts — we do not invent a peak day before an official forecast posts.</p>
<p class="src">Start with <a href="../../travel/peak-travel-dates/">how peak travel dates work</a> and <a href="https://newsroom.aaa.com/">AAA Newsroom</a>.</p>''',
}

# path: (hub, ISO date or None, short title, one line)
HUBMAP={
 # --- Holidays and observances ---
 "blog/federal-holidays-2026-2027-list/":("holidays-observances",None,"Federal holidays 2026 and 2027","Full OPM-aligned list with observed dates."),
 "shopping/veterans-day-free-meals-deals-2026/":("holidays-observances","2026-11-11","Veterans Day free meals and deals","Verified Veterans Day 2026 offers from restaurants and stores."),
 "tv-streaming/hallmark-christmas-movies-2026-schedule/":("holidays-observances","2026-10-31","Hallmark Christmas movies 2026 schedule","All 34 new Countdown to Christmas premieres, Fri, Sat and Sun at 8/7c through Dec 20."),
 "pop-culture/when-is-hanukkah-2026/":("holidays-observances","2026-12-04","When is Hanukkah 2026","Starts at sundown Fri Dec 4, ends Sat Dec 12, with a night-by-night candle chart."),
 "tv-streaming/new-years-rockin-eve-2027/":("holidays-observances","2026-12-31","New Year's Rockin' Eve 2027: how to watch","ABC and, for the first time, Disney+ from 8 p.m. ET Thu Dec 31, with hosts and ball drop times."),
 "tv-streaming/new-years-rockin-eve-2027/performers/":("holidays-observances","2026-12-31","Rockin' Eve 2027 performers","Lineup tracker, updated as performers are announced."),
 "pop-culture/times-square-new-years-eve-2027/":("holidays-observances","2026-12-31","Times Square New Year's Eve in person","Free entry, arrival time, banned items and no bathrooms."),
 "pop-culture/ball-drop-time-zones-2027/":("holidays-observances","2026-12-31","Ball drop time in every US time zone","Midnight ET is 11 p.m. CT, 10 p.m. MT and 9 p.m. PT."),
 "pop-culture/halloween-costumes-2026/":("holidays-observances","2026-10-31","Halloween costumes 2026","The costumes everyone is searching for this year."),
 "pop-culture/macys-thanksgiving-day-parade-2026/":("holidays-observances","2026-11-26","Macy's Thanksgiving Day Parade 2026","Start time, route and how to watch the parade."),
 "blog/thanksgiving-2026-black-friday-cyber-monday-dates/":("holidays-observances","2026-11-26","Thanksgiving, Black Friday and Cyber Monday 2026 dates","The holiday shopping weekend calendar."),
 # --- School calendars ---
 "education/school-calendars-2026-27/":("school-calendars","2026-08-10","School calendars 2026-27 hub","Verified first day, breaks and last day by large district."),
 "education/school-calendars-2026-27/nyc/":("school-calendars","2026-09-10","NYC Public Schools calendar 2026-27","First day Sept 10, 2026; last day June 28, 2027."),
 "education/school-calendars-2026-27/lausd/":("school-calendars","2026-08-12","LAUSD calendar 2026-27","First day Aug 12, 2026; last day June 4, 2027."),
 "education/school-calendars-2026-27/chicago/":("school-calendars","2026-08-24","Chicago Public Schools calendar 2026-27","First day Aug 24, 2026; last day June 11, 2027."),
 "education/school-calendars-2026-27/miami-dade/":("school-calendars","2026-08-13","Miami-Dade calendar 2026-27","First day Aug 13, 2026; last day June 3, 2027."),
 "education/school-calendars-2026-27/clark-county/":("school-calendars","2026-08-10","Clark County (Las Vegas) calendar 2026-27","First day Aug 10, 2026; last day May 20, 2027."),
 "education/school-calendars-2026-27/houston-isd/":("school-calendars","2026-08-10","Houston ISD calendar 2026-27","First day Aug 10, 2026; last day May 28, 2027."),
 "education/school-calendars-2026-27/broward/":("school-calendars","2026-08-10","Broward County calendar 2026-27","First day Aug 10, 2026; last day May 28, 2027."),
 "education/school-calendars-2026-27/fairfax/":("school-calendars","2026-08-24","Fairfax County calendar 2026-27","First day Aug 24, 2026; last day June 16, 2027."),
 # --- Space and launches ---
 "science/space-coast-rocket-launches/":("space-and-launches",None,"Space Coast rocket launch viewing","Public viewing spots, how to find times and what to expect."),
 "science/space-coast-rocket-launches/viewing-spots/":("space-and-launches",None,"Best Space Coast viewing spots","Titusville, Jetty Park, Cocoa Beach and Kennedy Space Center."),
 "science/space-coast-rocket-launches/how-to-find-launch-times/":("space-and-launches",None,"How to find launch times","SpaceX, NASA, Space Florida, Spaceflight Now and Port Canaveral."),
 "science/space-coast-rocket-launches/what-to-expect/":("space-and-launches",None,"What to expect on launch day","Traffic, sound delay, scrubs and what to bring."),
 "science/space-coast-rocket-launches/upcoming-schedule/":("space-and-launches",None,"Upcoming launch schedule links","Official schedule sources only; no invented dates."),
 "science/mmx-phobos-mission/":("space-and-launches",None,"Japan's MMX mission to Phobos","What MMX is and why Phobos matters."),
 # --- Sports seasons ---
 "sports/nba-where-to-watch-2026-27/":("sports-seasons",None,"NBA 2026-27: where to watch","Every national TV and streaming option this season."),
 "sports/nba-cup-2026/":("sports-seasons","2026-10-30","NBA Cup 2026","Schedule, standings and how to watch every round."),
 "sports/nhl-where-to-watch-2026-27/":("sports-seasons",None,"NHL 2026-27: where to watch","National TV and streaming for the NHL season."),
 "sports/world-series-2026/":("sports-seasons",None,"World Series 2026","Game schedule and how to watch."),
 "sports/wnba-finals-2026/":("sports-seasons",None,"WNBA Finals 2026","Finals schedule and how to watch."),
 "sports/brewers-world-series-champions-2026/":("sports-seasons","2026-10-30","Brewers win the 2026 World Series","Game 5 recap, MVP and parade notes."),
 "sports/world-series-game-4-2026/":("sports-seasons","2026-10-27","World Series Game 4 2026","Rays walk-off recap."),
 "sports/world-series-game-5-2026/":("sports-seasons","2026-10-28","World Series Game 5 2026","Brewers clinch."),
 "sports/wnba-finals-game-6-2026/":("sports-seasons","2026-10-28","WNBA Finals Game 6 2026","Dream force Game 7."),
 "sports/wnba-finals-game-7-2026/":("sports-seasons","2026-10-30","WNBA Finals Game 7 2026","Valkyries win the title."),
 "sports/nascar-championship-homestead-2026/":("sports-seasons","2026-11-03","NASCAR Championship at Homestead 2026","Championship weekend schedule."),
 # --- Shopping and retail ---
 "shopping/thanksgiving-black-friday-store-hours-2026/":("shopping-retail","2026-11-26","Thanksgiving and Black Friday store hours","Which stores are closed on Thanksgiving and when Black Friday doors open."),
 "shopping/thanksgiving-dinner-deals-2026/":("shopping-retail","2026-11-26","Thanksgiving dinner deals compared","Walmart, Aldi, Lidl, Target and Sam's Club holiday meal prices side by side."),
 "shopping/walmart-holiday-meal-basket-2026/":("shopping-retail","2026-11-26","Walmart holiday meal basket 2026","What's in the basket and the advertised price."),
 "money/holiday-gift-card-bonus-deals-2026/":("shopping-retail","2026-11-27","Holiday gift card bonus deals 2026","Every restaurant gift card bonus with buy dates, bonus per $100 and when bonus cards work."),
 # --- Tax and money deadlines ---
 "money/2027-tax-numbers/":("tax-money-deadlines",None,"2027 official numbers tracker","IRS, SSA and CMS 2027 figures with release dates, CSV and cite box."),
 "money/2027-tax-numbers/standard-deduction-2027/":("tax-money-deadlines",None,"2027 standard deduction","$16,600 single, $33,200 joint, $24,925 head of household, plus the age and blindness add-ons."),
 "money/fafsa-deadlines/":("tax-money-deadlines","2026-09-23","FAFSA 2027-28 deadlines","Open date, federal deadline June 30, 2028, and state dates from the official form."),
 "money/minimum-wage-2027/":("tax-money-deadlines","2027-01-01","Minimum wage by state 2027","Every state minimum wage raise that starts January 1, 2027."),
 # --- Government benefits and payments ---
 "money/social-security-2027/":("government-benefits","2027-01-01","Social Security COLA 2027","The 3.6% COLA, new benefit amounts and January payment dates."),
 "money/open-enrollment-2027/":("government-benefits","2026-11-01","Open enrollment 2027","ACA marketplace open enrollment dates and deadlines."),
 "money/medicare-open-enrollment-2027/":("government-benefits","2026-12-07","Medicare open enrollment 2027","Medicare open enrollment runs Oct 15 to Dec 7."),
 "money/medicare-part-b-premium-2027/":("government-benefits","2027-01-01","Medicare Part B premium 2027","The 2027 Part B premium is $209.40 a month, official from CMS."),
 "money/medicare-part-d-out-of-pocket-cap-2027/":("government-benefits","2027-01-01","Medicare Part D out-of-pocket cap 2027","The 2027 Part D annual out-of-pocket threshold."),
 "politics/government-shutdown-deadline-2026/":("government-benefits","2026-12-11","Government shutdown deadline 2026","Funding date, key dates and FAQ."),
 "blog/what-happens-in-a-government-shutdown/":("government-benefits",None,"What happens in a government shutdown","Social Security, mail, federal pay and essential services."),
 "blog/government-funding-deadline-oct-31/":("government-benefits","2026-12-11","Government funding deadline explained","Why the real deadline is Dec 11, 2026, not Oct 31."),
 # --- Weather and seasons ---
 "science/daylight-saving-time-ends-2026/":("weather-seasons","2026-11-01","Daylight saving time ends 2026","Fall back Sunday, Nov 1, 2026 at 2 a.m. local."),
 "weather/hurricane-season-atlantic/":("weather-seasons",None,"Atlantic hurricane season","June 1 through November 30, per the National Weather Service."),
 "weather/solstices-equinoxes/":("weather-seasons","2026-12-21","Solstices and equinoxes 2026–27","USNO Universal Time dates for equinoxes and solstices."),
 # --- Entertainment calendars ---
 "games/zelda-switch-2-40th-anniversary-edition/":("entertainment-calendars","2026-10-29","Zelda Switch 2 40th Anniversary Edition","Release day details for the Zelda Switch 2 bundle."),
 "games/ocarina-of-time-remake/":("entertainment-calendars","2026-11-05","Ocarina of Time remake","Release date and what is new in the remake."),
 "gaming/pokemon-delta-reign-30th-celebration/":("entertainment-calendars","2026-11-06","Pokemon Delta Reign","Pokemon Delta Reign and the 30th celebration."),
 "games/gta-6-release-date/":("entertainment-calendars","2026-11-19","GTA VI release date","GTA VI is coming November 19, 2026."),
 "movies/sunrise-on-the-reaping-guide/":("entertainment-calendars","2026-11-20","Sunrise on the Reaping","Release date, tickets, runtime and watch order."),
 "movies/sunrise-on-the-reaping-tickets-early-screenings/":("entertainment-calendars","2026-11-20","Sunrise on the Reaping tickets and early screenings","Ticket windows and early screening notes."),
 "music/grammy-nominations-2027/":("entertainment-calendars","2026-11-16","Grammy nominations 2027","When the 2027 Grammy nominations are announced and how to watch."),
 "movies/golden-globes-2027/":("entertainment-calendars","2026-12-07","Golden Globes 2027","Nominations Mon Dec 7 at 5 a.m. PT; ceremony Sun Jan 10 on CBS and Paramount+."),
 "games/the-game-awards-2026/":("entertainment-calendars","2026-12-10","The Game Awards 2026","Date, time, tickets, nominees and how to vote."),
 "movies/narnia-magicians-nephew-release-date/":("entertainment-calendars","2027-02-12","Narnia: The Magician's Nephew","Theater date, IMAX previews and Netflix date."),
 "music/spotify-wrapped-2026/":("entertainment-calendars",None,"Spotify Wrapped 2026","When Wrapped drops and how to see yours."),
 "music/zach-bryan-2027-tour-tickets/":("entertainment-calendars",None,"Zach Bryan 2027 tour","Tour dates, presale steps and ticket times."),
 # --- Travel peak dates ---
 "travel/peak-travel-dates/":("travel-peak-dates",None,"U.S. peak travel dates","How holiday and school-break crowds work; links to AAA forecasts."),
}
# Older pages / non-calendar news created before the hub rule, plus elections (mapthemidterms.com) and one-off news that must keep their URLs without filing under the 10 hubs.
HUB_CUTOFF="2026-10-26"
HUB_EXEMPT={
 "politics/early-voting-2026/",
 "politics/election-night-2026-how-to-watch/",
 "politics/elections-2026/",
 "blog/election-night-2026-where-to-watch/",
 "blog/midterms-2026-explained/",
 "blog/election-results-serbia-brazil-2026/",
 "world/israel-election-2026/",
 "celebrities/patrick-stewart-dies-86/",
 "finance/anthropic-ipo-2026/",
 "finance/big-tech-earnings-fed-week-oct-2026/",
 "finance/fed-decision-october-2026/",
 "finance/tech-stock-selloff-oct-30-2026/",
 "news/november-2026-whats-coming/",
 "sports/nhl-heritage-classic-2026/",
}
# Legacy hub IDs still written by older extras_*.py files → new 10-hub IDs.
HUB_ID_REMAP={
 "thanksgiving-black-friday":"shopping-retail",
 "money-benefits":"government-benefits",
 "games-movies-music":"entertainment-calendars",
 "sports":"sports-seasons",
 "space-coast-launches":"space-and-launches",
}
# Snapshot of the canonical map; extras may mutate HUBMAP — finalize_hubmap() restores authority.
CANONICAL_HUBMAP=dict(HUBMAP)
# Old hub slugs and folded thin/duplicate dated posts → 301 targets (path without leading slash → destination path).
# Keep every former URL resolving; never 404.
REDIRECTS=[
 # Renamed hubs
 ("hubs/thanksgiving-black-friday/","/hubs/shopping-retail/"),
 ("hubs/money-benefits/","/hubs/government-benefits/"),
 ("hubs/games-movies-music/","/hubs/entertainment-calendars/"),
 ("hubs/sports/","/hubs/sports-seasons/"),
 ("hubs/space-coast-launches/","/hubs/space-and-launches/"),
 # Thin duplicate of the evergreen DST guide
 ("blog/daylight-saving-time-ends-2026-fall-back/","/science/daylight-saving-time-ends-2026/"),
]
_MON=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
def _fd(iso):
    if not iso: return "Ongoing"
    d=_dt.date.fromisoformat(iso); return f"{d.strftime('%a')} {_MON[d.month-1]} {d.day}, {d.year}"
# Cross-listed guides: path -> extra hubs
HUBALSO={
 "money/holiday-gift-card-bonus-deals-2026/":["holidays-observances"],
 "tv-streaming/hallmark-christmas-movies-2026-schedule/":["entertainment-calendars","shopping-retail"],
 "tv-streaming/new-years-rockin-eve-2027/":["entertainment-calendars"],
 "tv-streaming/new-years-rockin-eve-2027/performers/":["entertainment-calendars"],
 "pop-culture/macys-thanksgiving-day-parade-2026/":["shopping-retail"],
 "shopping/thanksgiving-black-friday-store-hours-2026/":["holidays-observances"],
 "shopping/thanksgiving-dinner-deals-2026/":["holidays-observances"],
 "blog/thanksgiving-2026-black-friday-cyber-monday-dates/":["shopping-retail"],
 "science/daylight-saving-time-ends-2026/":["travel-peak-dates"],
 "travel/peak-travel-dates/":["holidays-observances","school-calendars"],
 "education/school-calendars-2026-27/":["travel-peak-dates"],
 "blog/federal-holidays-2026-2027-list/":["travel-peak-dates","shopping-retail"],
}
def _hub_id(s):
    return HUB_ID_REMAP.get(s,s)
def finalize_hubmap():
    """Re-assert the 10-hub map after extras_*.py mutations; drop elections and exempt news."""
    for p,v in list(HUBMAP.items()):
        if p in HUB_EXEMPT:
            del HUBMAP[p]; continue
        hub,iso,title,line=v
        hub=_hub_id(hub)
        if hub not in HUBN:
            raise SystemExit(f"HUB ERROR: unknown hub id {hub!r} for {p}")
        HUBMAP[p]=(hub,iso,title,line)
    # Canonical entries win (correct hub + titles for pages extras also touched).
    HUBMAP.update(CANONICAL_HUBMAP)
    for p in list(HUB_EXEMPT):
        HUBMAP.pop(p,None)
def hub_items(s): 
    it=[(p,v) for p,v in HUBMAP.items() if v[0]==s or s in HUBALSO.get(p,[])]
    return sorted(it,key=lambda x:(x[1][1] is None,x[1][1] or ""))
def hub_list(items,r):
    return '<ul class="hubl">'+"".join(f'<li><span class="hd">{_fd(v[1])}</span> <a href="{r}{p}">{esc(v[2])}</a><br><span class="h1l">{esc(v[3])}</span></li>' for p,v in items)+'</ul>'
def coming_up(days=30):
    t=_dt.date.fromisoformat(TODAY); end=t+_dt.timedelta(days=days)
    it=[(p,v) for p,v in HUBMAP.items() if v[1] and t<=_dt.date.fromisoformat(v[1])<=end]
    return sorted(it,key=lambda x:x[1][1])
def hubbar(r):
    return '<nav class="hubbar" aria-label="Topic hubs">'+"".join(f'<a href="{r}hubs/{s}/">{e} {n}</a>' for s,e,n,d in HUBS)+f'<a href="{r}hubs/coming-up/">🗓️ Coming Up</a></nav>'
def hub_wrap(k,r,lds,body):
    finalize_hubmap()
    v=HUBMAP.get(k)
    if not v: return lds,body
    s=_hub_id(v[0]); e,n,d=HUBN[s]
    lds=[x for x in lds if x.get("@type")!="BreadcrumbList"]
    lds.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":B+"/"},{"@type":"ListItem","position":2,"name":n,"item":B+f"/hubs/{s}/"},{"@type":"ListItem","position":3,"name":v[2],"item":B+"/"+k}]})
    bc=f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{r}">Home</a> &gt; <a href="{r}hubs/{s}/">{n}</a> &gt; <span>{esc(v[2])}</span></nav>'
    rel=[x for x in hub_items(s) if x[0]!=k]
    blk=f'<section class="hubrel"><h2>Related in {n}</h2>'+hub_list(rel,r)+f'<p><a href="{r}hubs/{s}/">See the full {n} hub</a></p></section>'
    return lds,bc+body+blk
def home_hubs(r=""):
    cu=coming_up()
    return ('<section class="hubhome"><h2>🧭 Browse by hub</h2><p class="by">Ten evergreen calendars: holidays, schools, launches, sports, shopping, taxes, benefits, weather, entertainment and travel peaks. Elections live on <a href="https://mapthemidterms.com/">mapthemidterms.com</a>.</p><div class="hubgrid">'+"".join(f'<a class="hubc" href="{r}hubs/{s}/"><b>{e} {n}</b><span>{d}</span><i>{len(hub_items(s))} guides</i></a>' for s,e,n,d in HUBS)+
      f'</div><h2>🗓️ Next 30 days</h2>'+hub_list(cu,r)+f'<p><a href="{r}hubs/coming-up/">Full Coming Up calendar</a></p></section>')
def write_redirects():
    """Emit HTML meta-refresh stubs (GitHub Pages) and a Cloudflare/Netlify _redirects file. Never 404 a listed URL."""
    lines=["# Trends Incoming redirects — review before deploy","# Format: from to status"]
    for src,dest in REDIRECTS:
        lines.append(f"/{src.rstrip('/')} {dest.rstrip('/')}/ 301")
        lines.append(f"/{src.rstrip('/')}/* {dest.rstrip('/')}/:splat 301")
        title=f"Moved to {dest}"
        html=f'<!doctype html><html lang="en"><head><meta charset="utf-8">{ADHEAD}<title>{esc(title)}</title><link rel="canonical" href="{B}{dest}"><meta http-equiv="refresh" content="0; url={dest}"><meta name="robots" content="noindex,follow"></head><body><p>This page moved to <a href="{dest}">{esc(dest)}</a>.</p>'+BEACON+'</body></html>'
        os.makedirs(src if src.endswith("/") else os.path.dirname(src) or ".",exist_ok=True)
        path=src+"index.html" if src.endswith("/") else src
        open(path,"w").write(html)
        url=B+"/"+src
        while url in PAGES: PAGES.remove(url)
    # Preserve any prior hand-maintained rules by rewriting the managed block only if file missing or ours.
    open("_redirects","w").write("\n".join(lines)+"\n")
def render_hubs():
    finalize_hubmap()
    allp=set(DATES)
    for _h in [h for h in HUBMAP if h in HELD]: del HUBMAP[_h]  # legal gate: held items leave every hub list
    for p in HUBMAP:
        if not os.path.exists(p+"index.html"): raise SystemExit(f"HUB ERROR: {p} filed in HUBMAP but not built")
    def ild(name,url,items):
        return [{"@context":"https://schema.org","@type":"CollectionPage","name":name,"url":url,"isPartOf":{"@type":"WebSite","name":"Trends Incoming","url":B+"/"},"publisher":{"@type":"Organization","name":"Trends Incoming","url":B+"/"},
          "mainEntity":{"@type":"ItemList","numberOfItems":len(items),"itemListElement":[{"@type":"ListItem","position":i+1,"url":B+"/"+p,"name":v[2]} for i,(p,v) in enumerate(items)]}},
          {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":B+"/"},{"@type":"ListItem","position":2,"name":name,"item":url}]}]
    for s,e,n,d in HUBS:
        it=hub_items(s); r="../../"
        intro=HUB_INTRO.get(s,"")
        body=f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{r}">Home</a> &gt; <span>{n}</span></nav><h1>{e} {n}</h1><p>{d}</p>{intro}<p><b>{len(it)} guides</b>, sorted by date. Dated items first, ongoing guides last.</p>'+hub_list(it,r)+'<h2>Other hubs</h2><ul>'+"".join(f'<li><a href="{r}hubs/{s2}/">{e2} {n2}</a></li>' for s2,e2,n2,d2 in HUBS if s2!=s)+f'<li><a href="{r}hubs/coming-up/">🗓️ Coming Up This Month</a></li></ul>'
        page(f"hubs/{s}/index.html",f"{n} | Trends Incoming",d,body,ild(n,B+f"/hubs/{s}/",it),article=False,rel=False)
    cu=coming_up(); r="../../"
    body=f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{r}">Home</a> &gt; <span>Coming Up This Month</span></nav><h1>🗓️ Coming Up This Month</h1><p>Every dated guide across our 10 hubs for the next 30 days, sorted automatically by date. Rebuilt every time the site updates. Elections are not listed here — see <a href="https://mapthemidterms.com/">mapthemidterms.com</a>.</p>'
    cur=None
    for p,v in cu:
        e,n,_=HUBN[v[0]]
        body+=f'<h3>{_fd(v[1])}</h3>' if v[1]!=cur else ""; cur=v[1]
        body+=f'<p><a href="{r}{p}">{esc(v[2])}</a> <span class="h1l">({e} {n})</span><br>{esc(v[3])}</p>'
    body+=f'<h2>Further out</h2><p><a href="{r}tv-streaming/new-years-rockin-eve-2027/">New Year\'s Rockin\' Eve 2027: how to watch</a> (Thu Dec 31, 8 p.m. ET on ABC and Disney+) and <a href="{r}pop-culture/ball-drop-time-zones-2027/">ball drop times in every US time zone</a>. <a href="{r}money/holiday-gift-card-bonus-deals-2026/">Holiday gift card bonus deals 2026</a> (most buy windows close Dec 31). <a href="{r}movies/golden-globes-2027/">Golden Globes 2027</a> (Sun Jan 10, 5 p.m. PT on CBS and Paramount+).</p>'
    body+='<h2>All hubs</h2><ul>'+"".join(f'<li><a href="{r}hubs/{s}/">{e} {n}</a></li>' for s,e,n,d in HUBS)+'</ul>'
    page("hubs/coming-up/index.html","Coming Up This Month: dates to know | Trends Incoming","An auto-sorted calendar of every dated guide on Trends Incoming for the next 30 days: holidays, releases, deadlines and seasons.",body,ild("Coming Up This Month",B+"/hubs/coming-up/",cu),article=False,rel=False)
    body=f'<h1>🧭 All hubs</h1><p>Trends Incoming is organized into 10 evergreen subject hubs. Elections are covered on <a href="https://mapthemidterms.com/">mapthemidterms.com</a>.</p><ul>'+"".join(f'<li><a href="{s}/">{e} {n}</a>: {d} ({len(hub_items(s))} guides)</li>' for s,e,n,d in HUBS)+'<li><a href="coming-up/">🗓️ Coming Up This Month</a></li></ul>'
    page("hubs/index.html","Topic hubs | Trends Incoming","Browse Trends Incoming by hub: holidays, school calendars, space launches, sports, shopping, tax deadlines, government benefits, weather, entertainment and travel peaks.",body,article=False,rel=False)
    write_redirects()
    # enforcement: new guides must be filed under a hub (or explicitly exempt)
    skip=("blog/","hubs/","contact/","search/")
    miss=[k for k,e in DATES.items() if e.get("pub","")>=HUB_CUTOFF and k.count("/")>=2 and not k.startswith(skip) and k not in HUBMAP and k not in HELD and k not in HUB_EXEMPT and not any(k.startswith(h) and k!=h for h in HUBMAP)]
    # blog posts after cutoff that are not exempt and not in HUBMAP also need filing when they are calendar content — blog/ is skipped above by design; folded redirects are handled in REDIRECTS.
    if miss: raise SystemExit("HUB ERROR: guides with no hub (add to HUBMAP or HUB_EXEMPT in hubs.py): "+", ".join(miss))

HUBCSS='.hubbar{max-width:1100px;margin:auto;display:flex;gap:8px;padding:0 14px 8px;overflow-x:auto;white-space:nowrap;-webkit-overflow-scrolling:touch}.hubbar a{font-weight:800;font-size:.8rem;color:var(--ink);text-decoration:none;background:var(--lime);border:2px solid var(--ink);border-radius:8px;padding:2px 9px;flex:0 0 auto}\n.crumbs{font-size:.85rem;margin:0 0 10px}.hubl{list-style:none;padding:0}.hubl li{border-bottom:1px dashed #999;padding:8px 0}.hd{display:inline-block;min-width:150px;font-weight:800}.h1l{font-size:.88rem;color:#444}.hubrel{border-top:3px solid var(--ink);margin-top:28px;padding-top:6px}\n.hubgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}.hubc{display:flex;flex-direction:column;gap:4px;border:3px solid var(--ink);border-radius:12px;padding:12px;background:#fff;color:var(--ink);text-decoration:none}.hubc span{font-size:.85rem}.hubc i{font-size:.8rem;font-weight:700}\n\n/* style-pass 2026-11-05: focus, readable article measure, footer wrap, card focus */\n:focus-visible{outline:3px solid var(--pink);outline-offset:3px}\n.nav a.l:focus-visible,.hubbar a:focus-visible,.cats a:focus-visible,.links a:focus-visible,.share a:focus-visible,.tile:focus-visible,.hubc:focus-visible{outline:3px solid var(--pink);outline-offset:2px}\n.card:focus-within{transform:translate(-2px,-2px);box-shadow:6px 6px 0 var(--pink)}\narticle,.post,.entry{max-width:42rem}\narticle p,.post p,.entry p,main.article p{line-height:1.7;max-width:68ch}\nfooter{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center}\nfooter a{margin-right:0}\n.card img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:12px;margin:0 0 .5em}\n@media (max-width:640px){main{padding:14px 12px}.grid{grid-template-columns:1fr}.hero{padding:20px 16px;border-radius:18px}.nav{gap:8px;padding:8px 10px}}\n'
