# --- Evergreen pages for weather/seasons + travel peak dates hubs (2026-12-31).
# exec'd from build.py after extras_rocket_school_1231.py (uses srcl, crumbs, faqld, fhtml).
PUBH="2026-12-31"; FCH="Dec 31, 2026"; CHKH=f"checked {FCH}"
PHOTO["no-ai-caption"]="unused placeholder so photo_for can fail closed without a caption"

# Official sources (verified; no invented forecast dates)
S_NWS_HURR=("NWS: Hurricane awareness — Atlantic season dates","https://www.weather.gov/safety/hurricane-ww")
S_NHC=("National Hurricane Center","https://www.nhc.noaa.gov/")
S_USNO_2026=("US Naval Observatory: Earth's seasons 2026 (UT)","https://aa.usno.navy.mil/calculated/seasons?dst=false&tz=0&tz_label=true&tz_sign=1&year=2026")
S_USNO_2027=("US Naval Observatory: Earth's seasons 2027 (UT)","https://aa.usno.navy.mil/calculated/seasons?dst=false&tz=0&tz_label=true&tz_sign=1&year=2027")
S_NIST_DST=("NIST: Daylight saving time","https://www.nist.gov/pml/time-and-frequency-division/popular-links/daylight-saving-time-dst")
S_AAA_NR=("AAA Newsroom (holiday travel forecasts)","https://newsroom.aaa.com/")
S_OPM_HOL=("OPM: Federal holidays","https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/")
S_BTS=("Bureau of Transportation Statistics","https://www.bts.gov/")

def _hc_art(title,desc,path,cites,about):
    return {"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"datePublished":PUBH,"dateModified":PUBH,"mainEntityOfPage":B+"/"+path,"author":{"@type":"Organization","name":"The Trends Incoming team","url":B+"/about/"},"publisher":pub,"citation":[u for _,u in cites],"about":{"@type":"Thing","name":about}}

# ===================== Atlantic hurricane season =====================
WH="weather/hurricane-season-atlantic/"
KEYPH[WH]="no-ai-caption"
WHQ=[("When is Atlantic hurricane season?","The National Weather Service states that the Atlantic hurricane season runs from June 1 through November 30."),
("When is Eastern Pacific hurricane season?","The National Weather Service states that the Eastern Pacific hurricane season runs from May 15 through November 30."),
("Does a storm outside those dates count?","Yes. Tropical cyclones can form outside the marked season. The season dates are when activity is most common, not a hard ban on storms."),
("Where should I check live alerts?","Start with the National Hurricane Center (nhc.noaa.gov) and your local National Weather Service office.")]
whbody=f'''<article><p class="by"><a href="../">🍂 Weather</a> › Atlantic hurricane season</p><span class="pill">Evergreen · {CHKH}</span>
<h1>Atlantic Hurricane Season: When It Runs and Where to Check</h1><p class="by">{BY} · Published {PUBH} · Last updated {PUBH}</p>
<p><b>Short answer:</b> The Atlantic hurricane season runs <b>June 1 through November 30</b>, according to the National Weather Service. Peak activity is usually mid-August through mid-October. This page explains the calendar, related Pacific dates, and which official sites to use for watches and warnings. We do not invent storm forecasts or landfall dates here.</p>
<div class="warn"><b>Live weather only:</b> For current storms, watches and warnings, use the <a href="https://www.nhc.noaa.gov/">National Hurricane Center</a> and your local NWS office. Trends Incoming is not a forecast service.</div>
<h2>Season dates (official)</h2>
<table><tr><th>Basin</th><th>Season (NWS)</th></tr>
<tr><td>Atlantic</td><td>June 1 through November 30</td></tr>
<tr><td>Eastern Pacific</td><td>May 15 through November 30</td></tr>
<tr><td>Central Pacific</td><td>June 1 through November 30</td></tr></table>
<p class="src">Source: National Weather Service hurricane safety page (weather.gov/safety/hurricane-ww), checked {FCH}.</p>
<h2>How to use the calendar</h2>
<ul><li><b>Before June 1:</b> Review your family plan, insurance and go-bag even if the season is quiet.</li>
<li><b>June through November:</b> Recheck NHC outlooks when a tropical wave or named storm appears in the Atlantic or Gulf.</li>
<li><b>After November 30:</b> The marked season ends, but rare late storms still get NHC products when needed.</li></ul>
<h2>Related on Trends Incoming</h2>
<ul><li><a href="../../hubs/weather-seasons/">Weather and seasons hub</a></li>
<li><a href="../../science/daylight-saving-time-ends-2026/">Daylight saving time ends 2026</a></li>
<li><a href="../../weather/solstices-equinoxes/">Solstices and equinoxes</a></li>
<li><a href="../../travel/peak-travel-dates/">Travel peak dates</a></li></ul>
{fhtml(WHQ)}{srcl([S_NWS_HURR,S_NHC])}</article>'''
page(WH+"index.html","Atlantic hurricane season: June 1 to November 30","When Atlantic hurricane season runs, Eastern and Central Pacific dates from the National Weather Service, and where to check National Hurricane Center alerts.",whbody,ld=[_hc_art("Atlantic hurricane season: June 1 to November 30","When Atlantic hurricane season runs and where to check official alerts.",WH,[S_NWS_HURR,S_NHC],"Atlantic hurricane season"),faqld(WHQ),crumbs([("Home",""),("Weather","weather/"),("Atlantic hurricane season",WH)])],article=False,cat="weather")

# ===================== Solstices and equinoxes =====================
WS="weather/solstices-equinoxes/"
KEYPH[WS]="no-ai-caption"
WSQ=[("Where do these times come from?","The U.S. Naval Observatory publishes Earth's seasons (equinoxes, solstices, perihelion and aphelion) in Universal Time for each year."),
("Do the calendar dates change by U.S. time zone?","The UT moment is fixed. Local clock date can shift near midnight UT depending on your zone. We list UT from USNO and note northern-hemisphere season names."),
("Is the first day of summer always June 21?","In 2026 and 2027 the June solstice falls on June 21 UT. Other years can fall on June 20 or 21 depending on the exact UT moment."),
("How is this different from meteorological seasons?","Meteorological summer is June–August by month. Astronomical seasons start at the equinoxes and solstices.")]
wsbody=f'''<article><p class="by"><a href="../">🍂 Weather</a> › Solstices and equinoxes</p><span class="pill">Evergreen · {CHKH}</span>
<h1>Solstices and Equinoxes: 2026 and 2027 Dates (USNO)</h1><p class="by">{BY} · Published {PUBH} · Last updated {PUBH}</p>
<p><b>Short answer:</b> Astronomical seasons start at the equinoxes and solstices. The times below are from the U.S. Naval Observatory in Universal Time (UT). We do not invent dates; refresh USNO if you need another year.</p>
<h2>2026 (Universal Time)</h2>
<table><tr><th>Event (northern hemisphere name)</th><th>Date (UT)</th><th>Time (UT)</th></tr>
<tr><td>March equinox (start of spring)</td><td>March 20, 2026</td><td>14:46</td></tr>
<tr><td>June solstice (start of summer)</td><td>June 21, 2026</td><td>08:24</td></tr>
<tr><td>September equinox (start of fall)</td><td>September 23, 2026</td><td>00:05</td></tr>
<tr><td>December solstice (start of winter)</td><td>December 21, 2026</td><td>20:50</td></tr></table>
<p class="src">Source: USNO Earth's Seasons for 2026, checked {FCH}.</p>
<h2>2027 (Universal Time)</h2>
<table><tr><th>Event (northern hemisphere name)</th><th>Date (UT)</th><th>Time (UT)</th></tr>
<tr><td>March equinox (start of spring)</td><td>March 20, 2027</td><td>20:25</td></tr>
<tr><td>June solstice (start of summer)</td><td>June 21, 2027</td><td>14:11</td></tr>
<tr><td>September equinox (start of fall)</td><td>September 23, 2027</td><td>06:02</td></tr>
<tr><td>December solstice (start of winter)</td><td>December 22, 2027</td><td>02:42</td></tr></table>
<p class="src">Source: USNO Earth's Seasons for 2027, checked {FCH}.</p>
<h2>Daylight saving time is separate</h2>
<p>U.S. clocks still change on the second Sunday in March and the first Sunday in November under current federal law (NIST). That schedule is not the same as the solstices. See our <a href="../../science/daylight-saving-time-ends-2026/">2026 fall-back guide</a>.</p>
<h2>Related on Trends Incoming</h2>
<ul><li><a href="../../hubs/weather-seasons/">Weather and seasons hub</a></li>
<li><a href="../../weather/hurricane-season-atlantic/">Atlantic hurricane season</a></li>
<li><a href="../../blog/federal-holidays-2026-2027-list/">Federal holidays 2026 and 2027</a></li></ul>
{fhtml(WSQ)}{srcl([S_USNO_2026,S_USNO_2027,S_NIST_DST])}</article>'''
page(WS+"index.html","Solstices and equinoxes 2026 and 2027 (USNO dates)","U.S. Naval Observatory Universal Time dates for the 2026 and 2027 equinoxes and solstices, plus how they differ from daylight saving time.",wsbody,ld=[_hc_art("Solstices and equinoxes 2026 and 2027 (USNO dates)","USNO Universal Time dates for equinoxes and solstices.",WS,[S_USNO_2026,S_USNO_2027,S_NIST_DST],"Solstices and equinoxes"),faqld(WSQ),crumbs([("Home",""),("Weather","weather/"),("Solstices and equinoxes",WS)])],article=False,cat="weather")

# ===================== Peak travel dates =====================
TP="travel/peak-travel-dates/"
KEYPH[TP]="no-ai-caption"
TPQ=[("When are the busiest U.S. travel days?","Holiday corridors around Thanksgiving, Christmas and New Year's, plus summer weekends and school-break weeks, are repeatedly the busiest in AAA and transportation reporting. Exact peak days change each year; use AAA's current holiday forecast when it posts."),
("Does Trends Incoming invent this year's peak day?","No. This page explains how peak travel works and links official calendars and AAA's newsroom. We only list a specific peak day after an official forecast publishes it."),
("What should I check before I drive or fly?","Federal holiday closings, your school calendar for break weeks, and the latest AAA or airline holiday travel note for that holiday."),
("Where do school breaks fit in?","District calendars drive local road and airport crowds even when a day is not a federal holiday. See our school calendars hub.")]
tpbody=f'''<article><p class="by"><a href="../">✈️ Travel</a> › Peak travel dates</p><span class="pill">Evergreen · {CHKH}</span>
<h1>U.S. Peak Travel Dates: How Holiday Crowds Work</h1><p class="by">{BY} · Published {PUBH} · Last updated {PUBH}</p>
<p><b>Short answer:</b> The busiest U.S. travel periods cluster around Thanksgiving, Christmas/New Year's, summer weekends and school-break weeks. AAA publishes holiday-by-holiday forecasts with projected peak days. Trends Incoming does <b>not</b> invent those dates. Use this page for the calendar logic, then open AAA's newsroom and our holiday and school guides for the current year.</p>
<div class="warn"><b>No invented peaks.</b> When AAA or another official outlet posts a 2027 (or later) holiday travel forecast, we will cite it. Until then, plan from the patterns below and the live sources linked here.</div>
<h2>Recurring peak corridors</h2>
<table><tr><th>Period</th><th>What usually spikes</th><th>Start here</th></tr>
<tr><td>Thanksgiving week</td><td>Wed before Thanksgiving and the Sunday after are repeatedly called out in AAA holiday travel coverage</td><td><a href="../../shopping/thanksgiving-black-friday-store-hours-2026/">Thanksgiving / Black Friday hours</a>, <a href="../../blog/federal-holidays-2026-2027-list/">federal holidays</a></td></tr>
<tr><td>Christmas and New Year's</td><td>Multi-day road and air peaks around Dec 23–26 and Dec 30–Jan 2 in typical AAA holiday notes</td><td><a href="../../pop-culture/times-square-new-years-eve-2027/">Times Square NYE</a>, federal holidays list</td></tr>
<tr><td>Summer weekends</td><td>Friday departures and Sunday returns on holiday weekends (Memorial Day, July 4 corridor, Labor Day)</td><td>Federal holidays list</td></tr>
<tr><td>School breaks</td><td>Local airport and highway peaks track district first day, winter break, spring break and last day</td><td><a href="../../hubs/school-calendars/">School calendars hub</a></td></tr></table>
<h2>How to plan without a guess</h2>
<ol><li>Confirm whether the day is a <a href="../../blog/federal-holidays-2026-2027-list/">federal holiday</a> (banks, mail, many offices).</li>
<li>Check your district on the <a href="../../education/school-calendars-2026-27/">school calendars hub</a> for break weeks.</li>
<li>Open <a href="https://newsroom.aaa.com/">AAA Newsroom</a> for the latest holiday travel forecast when it publishes.</li>
<li>For Florida launch trips, use the <a href="../../science/space-coast-rocket-launches/">Space Coast viewing guide</a> (traffic is mission-driven, not a fixed holiday).</li></ol>
<h2>Related on Trends Incoming</h2>
<ul><li><a href="../../hubs/travel-peak-dates/">Travel peak dates hub</a></li>
<li><a href="../../hubs/holidays-observances/">Holidays and observances</a></li>
<li><a href="../../hubs/school-calendars/">School calendars</a></li>
<li><a href="../../travel/">Travel section</a></li></ul>
{fhtml(TPQ)}{srcl([S_AAA_NR,S_OPM_HOL,S_BTS])}</article>'''
page(TP+"index.html","U.S. peak travel dates: how holiday crowds work","How U.S. peak travel periods work around Thanksgiving, Christmas, summer weekends and school breaks, with links to AAA forecasts and federal holiday calendars. No invented peak days.",tpbody,ld=[_hc_art("U.S. peak travel dates: how holiday crowds work","How holiday and school-break travel peaks work, with links to official forecasts.",TP,[S_AAA_NR,S_OPM_HOL,S_BTS],"Peak travel dates"),faqld(TPQ),crumbs([("Home",""),("Travel","travel/"),("Peak travel dates",TP)])],article=False,cat="travel")
