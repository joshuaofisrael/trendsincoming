# --- Space Coast rocket launch guide + US school calendars 2026-27 (added 2026-12-31).
# exec'd from build.py after extras_partd_1121.py (uses srcl, art19/crumbs/faqld/fhtml from earlier extras).
PUB31="2026-12-31"; FC31="Dec 31, 2026"; CHK31=f"checked {FC31}"

# Skip auto photo injection (and its "AI-generated image" caption) on these evergreen guides.
PHOTO["no-ai-caption"]="unused placeholder so photo_for can fail closed without a caption"

# ===================== Space Coast rocket launches =====================
RK="science/space-coast-rocket-launches/"
RKV=RK+"viewing-spots/"; RKT=RK+"how-to-find-launch-times/"; RKE=RK+"what-to-expect/"; RKS=RK+"upcoming-schedule/"
for _p in (RK,RKV,RKT,RKE,RKS): KEYPH[_p]="no-ai-caption"

S_NASA_VIEW=("NASA Kennedy: see a launch up close","https://www.nasa.gov/kennedy/see-a-launch-up-close/")
S_KSC_VIEW=("Kennedy Space Center Visitor Complex: launch viewing","https://www.kennedyspacecenter.com/launches-and-events/see-a-launch/launch-viewing/")
S_SPACEX=("SpaceX launches","https://www.spacex.com/launches/")
S_NASA_SCHED=("NASA launch schedule","https://www.nasa.gov/event-type/launch-schedule/")
S_SPACEFL=("Space Florida","https://www.spaceflorida.gov/")
S_SFN=("Spaceflight Now launch schedule","https://spaceflightnow.com/launch-schedule/")
S_JETTY=("Port Canaveral: Jetty Park","https://www.portcanaveral.com/park-services/jetty-park")
S_PC_SCHED=("Port Canaveral: launch schedule","https://www.portcanaveral.com/port-operations/space-operations/launch-schedule")
S_KSC_EVENTS=("Kennedy Space Center Visitor Complex: events calendar","https://www.kennedyspacecenter.com/launches-and-events/")

def rknav(r,cur):
    L=[(RK,"🚀 Hub: Space Coast rocket launches"),(RKV,"📍 Viewing spots"),(RKT,"🕒 Find launch times"),(RKE,"👀 What to expect"),(RKS,"📅 Upcoming schedule")]
    return '<div class="cats" style="margin:14px 0">'+"".join(f'<a href="{r}{p}">{esc(t)}</a>' for p,t in L if p!=cur)+'</div>'
def rkrel(r):
    return f'<h2>Related on Trends Incoming</h2><ul><li><a href="{r}hubs/space-and-launches/">Space and launches hub</a></li><li><a href="{r}science/">Science trends</a></li><li><a href="{r}travel/peak-travel-dates/">Peak travel dates</a></li><li><a href="{r}science/mmx-phobos-mission/">Japan\'s MMX mission to Phobos</a></li><li><a href="{r}hubs/coming-up/">Coming Up calendar</a></li></ul>'
def rkart(title,desc,path,cites,about):
    return {"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"datePublished":PUB31,"dateModified":PUB31,"mainEntityOfPage":B+"/"+path,"author":{"@type":"Organization","name":"The Trends Incoming team","url":B+"/about/"},"publisher":pub,"citation":[u for _,u in cites],"about":{"@type":"Thing","name":about}}
RKCR=[("Home",""),("Science","science/"),("Space Coast rocket launches",RK)]
RKNOTE='<div class="warn"><b>Dates move.</b> Launch times slip for weather, range and vehicle issues. Confirm the pad, the window and any road or park closures with the official sources the morning of the attempt. Trends Incoming does not invent launch dates.</div>'

# ---- hub ----
RKQ=[("Where is the best place to watch a rocket launch on the Space Coast?","It depends on the pad. Titusville riverfront parks face Kennedy Space Center pads 39A and 39B. Port Canaveral and Cocoa Beach are often better for Cape Canaveral pads. Kennedy Space Center Visitor Complex offers the closest paid public viewing when tickets are offered."),
("Do I need a ticket to watch a launch?","No for most public parks and beaches. Kennedy Space Center Visitor Complex requires admission, and some launches need an add-on Launch Transportation Ticket or package. Jetty Park needs a pre-purchased vehicle pass."),
("Where do I find the real launch time?","Start with SpaceX, NASA, Space Florida, Spaceflight Now and Port Canaveral's launch schedule. Net times move; recheck the morning of the attempt."),
("Is this page a live launch schedule?","No. Our upcoming-schedule page links official sources and does not invent dates. Use those sources for the current NET.")]
rkbody=f'''<article><p class="by"><a href="../">🚀 Science</a> › Space Coast rocket launches</p><span class="pill">Evergreen viewing guide · {CHK31}</span>
<h1>Florida Space Coast Rocket Launch Viewing Guide</h1><p class="by">{BY} · Published {PUB31} · Last updated {PUB31}</p>
<p><b>Short answer:</b> You can watch most Florida launches from public parks and beaches for free. Pick your spot by pad, arrive early, and get the launch window from official sources. This hub covers viewing spots, how to find times, what to expect on launch day, and an updatable schedule page that only links to official NET times.</p>
{RKNOTE}{rknav("../../",RK)}
<div class="grid">
<div class="card"><span class="pill">Free + paid</span><h3>📍 Best public viewing spots</h3><p>Titusville riverfront, Jetty Park, Cocoa Beach parks and Kennedy Space Center Visitor Complex.</p><div class="links"><a class="in" href="../../{RKV}">Read →</a></div></div>
<div class="card"><span class="pill">Official only</span><h3>🕒 How to find launch times</h3><p>Where SpaceX, NASA, Space Florida and Spaceflight Now post windows, and how NET times move.</p><div class="links"><a class="in" href="../../{RKT}">Read →</a></div></div>
<div class="card"><span class="pill">Launch day</span><h3>👀 What to expect</h3><p>Traffic, sound delay, scrubs, what to bring and how long to stay after liftoff.</p><div class="links"><a class="in" href="../../{RKE}">Read →</a></div></div>
<div class="card"><span class="pill">No invented dates</span><h3>📅 Upcoming launch schedule</h3><p>Links to official schedules you can refresh. We never invent a launch date on this site.</p><div class="links"><a class="in" href="../../{RKS}">Open →</a></div></div>
</div>
<h2>How to use this guide</h2>
<ol><li>Confirm the launch pad and window on an official schedule (see <a href="../../{RKS}">upcoming schedule</a>).</li>
<li>Match the pad to a viewing area on the <a href="../../{RKV}">viewing spots</a> page.</li>
<li>Plan traffic, parking and a scrub backup with <a href="../../{RKE}">what to expect</a>.</li></ol>
{fhtml(RKQ)}{rkrel("../../")}{srcl([S_NASA_VIEW,S_KSC_VIEW,S_SPACEX,S_NASA_SCHED,S_SPACEFL,S_SFN,S_JETTY,S_PC_SCHED])}</article>'''
page(RK+"index.html","Florida Space Coast Rocket Launch Viewing Guide","Where to watch rocket launches on Florida's Space Coast, how to find official launch times, what to expect, and links to SpaceX, NASA, Space Florida and Spaceflight Now schedules.",rkbody,ld=[rkart("Florida Space Coast Rocket Launch Viewing Guide","Where to watch rocket launches on Florida's Space Coast, how to find official launch times, what to expect, and links to official schedules.",RK,[S_NASA_VIEW,S_KSC_VIEW,S_SPACEX,S_NASA_SCHED,S_SPACEFL,S_SFN,S_JETTY,S_PC_SCHED],"Space Coast rocket launch viewing"),faqld(RKQ),crumbs(RKCR)],article=False,cat="science")

# ---- viewing spots ----
VSRC=[S_NASA_VIEW,S_KSC_VIEW,S_JETTY,S_PC_SCHED]
VQ=[("Is Space View Park free?","Yes. NASA lists Space View Park and other Titusville riverfront parks as primary public viewing locations. Parking can fill early on big launch days."),
("Do I need a pass for Jetty Park?","Vehicles need a pre-purchased day or annual pass from Port Canaveral. The park advertises launch views from the beach and pier."),
("Can I watch from Kennedy Space Center Visitor Complex?","Yes when the complex offers viewing. Some launches are included with admission; others need Launch Transportation Tickets or packages. Buying a ticket does not guarantee the launch will fly.")]
vbody=f'''<article><p class="by"><a href="../../">🚀 Science</a> › <a href="../">Space Coast rocket launches</a> › Viewing spots</p><span class="pill">{CHK31}</span>
<h1>Best Public Spots to Watch a Rocket Launch on Florida's Space Coast</h1><p class="by">{BY} · Published {PUB31} · Last updated {PUB31}</p>
<p><b>Short answer:</b> Match the spot to the pad. Titusville's riverfront faces Kennedy Space Center. Port Canaveral and Cocoa Beach face many Cape Canaveral pads. Kennedy Space Center Visitor Complex is the closest paid public option when tickets are sold.</p>
{RKNOTE}{rknav("../../../",RKV)}
<h2>Quick map by pad</h2>
<table><tr><th>If the pad is…</th><th>Start with…</th></tr>
<tr><td>Kennedy LC-39A or LC-39B</td><td>Space View Park, Sand Point Park, Parrish Park / Max Brewer Bridge area, Kennedy Point Park (Titusville)</td></tr>
<tr><td>Cape Canaveral (for example SLC-40 / SLC-41 area)</td><td>Jetty Park (Port Canaveral), Cocoa Beach Pier, Alan Shepard Park, Lori Wilson Park</td></tr>
<tr><td>You want the closest paid public view</td><td>Kennedy Space Center Visitor Complex (admission or add-on tickets by launch)</td></tr></table>
<p class="src">Pad names and viewing options change by mission. Confirm the pad on the official schedule before you drive.</p>
<h2>Titusville riverfront (Kennedy pads)</h2>
<p>NASA's Kennedy Space Center page lists these primary public viewing locations north of the pads, including Marina Park, Sand Point Park, Space View Park, Manzo Park, Rotary Riverfront Park and Kennedy Point Park. Space View Park sits on the Indian River in downtown Titusville with the U.S. Space Walk of Fame monuments nearby. Arrive early for parking on high-interest launches.</p>
<ul><li><b>Space View Park:</b> downtown Titusville riverfront; classic pad-and-liftoff view on clear days.</li>
<li><b>Sand Point Park / Max Brewer Bridge area:</b> open sightlines across the water; city traffic plans can change after big launches.</li>
<li><b>Kennedy Point Park:</b> farther south along U.S. 1 with restrooms and parking listed by NASA.</li></ul>
<h2>Port Canaveral and Cocoa Beach (Cape pads)</h2>
<p>Port Canaveral markets Jetty Park for beach, pier and rocket-launch views. Day and annual vehicle passes are sold online; walk-up vehicle cash payment is not the plan. Cocoa Beach options NASA lists include Cocoa Beach Pier, Alan Shepard Park, Fischer Park and Lori Wilson Park.</p>
<ul><li><b>Jetty Park:</b> at the east end of Port Canaveral; beach and fishing pier; purchase passes ahead.</li>
<li><b>Cocoa Beach parks:</b> free beachfront viewing with restrooms and parking noted by NASA; expect crowds and A1A traffic.</li></ul>
<h2>Kennedy Space Center Visitor Complex</h2>
<p>The visitor complex offers the closest public viewing when a launch is supported. Per the complex, viewing may be included with admission during operating hours, sold as Launch Transportation Tickets that bus guests through NASA gates, or sold as packages for crewed and milestone missions. Bleacher seating is typically first come, first served, with live commentary when offered. A ticket does not guarantee liftoff.</p>
{fhtml(VQ)}{rkrel("../../../")}{srcl(VSRC)}</article>'''
page(RKV+"index.html","Best Public Spots to Watch a Rocket Launch on Florida's Space Coast","Titusville riverfront parks, Jetty Park, Cocoa Beach and Kennedy Space Center Visitor Complex: which Space Coast viewing spots fit which launch pads.",vbody,ld=[rkart("Best Public Spots to Watch a Rocket Launch on Florida's Space Coast","Titusville, Jetty Park, Cocoa Beach and Kennedy Space Center Visitor Complex viewing spots by pad.",RKV,VSRC,"Space Coast launch viewing spots"),faqld(VQ),crumbs(RKCR+[("Viewing spots",RKV)])],article=False,cat="science")

# ---- find launch times ----
TSRC=[S_SPACEX,S_NASA_SCHED,S_SPACEFL,S_SFN,S_PC_SCHED,S_KSC_EVENTS]
TQ=[("What does NET mean?","No Earlier Than. It is the earliest the launch team currently plans to try, not a promise. Windows can move by minutes, hours or days."),
("Which source should I trust first?","The operator for that mission: SpaceX for Falcon and Starship flights it posts, NASA for NASA-managed missions, plus range and port notices. Cross-check Spaceflight Now and Port Canaveral."),
("Why did the time change overnight?","Weather, range conflicts, vehicle work and recovery shipping all move windows. Recheck official pages the morning of the attempt.")]
tbody=f'''<article><p class="by"><a href="../../">🚀 Science</a> › <a href="../">Space Coast rocket launches</a> › Find launch times</p><span class="pill">{CHK31}</span>
<h1>How to Find Official Rocket Launch Times for Florida's Space Coast</h1><p class="by">{BY} · Published {PUB31} · Last updated {PUB31}</p>
<p><b>Short answer:</b> Use the operator and range sources, not a rumor screenshot. Start with SpaceX and NASA, then confirm with Space Florida, Spaceflight Now, Port Canaveral and the Kennedy Space Center Visitor Complex events calendar. Treat every time as NET until the countdown is live.</p>
{RKNOTE}{rknav("../../../",RKT)}
<h2>Official sources to bookmark</h2>
<table><tr><th>Source</th><th>What it's best for</th></tr>
<tr><td><a href="{S_SPACEX[1]}" rel="noopener" target="_blank">SpaceX launches</a></td><td>SpaceX-operated missions and webcasts the company posts</td></tr>
<tr><td><a href="{S_NASA_SCHED[1]}" rel="noopener" target="_blank">NASA launch schedule</a></td><td>NASA missions and agency updates</td></tr>
<tr><td><a href="{S_SPACEFL[1]}" rel="noopener" target="_blank">Space Florida</a></td><td>Florida spaceport context and agency news</td></tr>
<tr><td><a href="{S_SFN[1]}" rel="noopener" target="_blank">Spaceflight Now launch schedule</a></td><td>Widely used NET tracker that cites operators; still verify against the operator</td></tr>
<tr><td><a href="{S_PC_SCHED[1]}" rel="noopener" target="_blank">Port Canaveral launch schedule</a></td><td>Local port and Jetty Park planning around Cape launches</td></tr>
<tr><td><a href="{S_KSC_EVENTS[1]}" rel="noopener" target="_blank">KSC Visitor Complex events</a></td><td>Whether paid viewing tickets are offered for a specific attempt</td></tr></table>
<h2>A simple check routine</h2>
<ol><li>Find the mission name and pad on SpaceX or NASA.</li>
<li>Note the NET date and window in Eastern Time.</li>
<li>Check Port Canaveral and KSC Visitor Complex for local access or ticket notes.</li>
<li>Recheck the morning of the attempt, then again an hour before the window opens.</li></ol>
<p>Our <a href="../upcoming-schedule/">upcoming schedule page</a> keeps these links in one place and does not invent dates.</p>
{fhtml(TQ)}{rkrel("../../../")}{srcl(TSRC)}</article>'''
page(RKT+"index.html","How to Find Official Rocket Launch Times for Florida's Space Coast","Bookmark SpaceX, NASA, Space Florida, Spaceflight Now and Port Canaveral for NET launch times. How windows move and how to double-check before you go.",tbody,ld=[rkart("How to Find Official Rocket Launch Times for Florida's Space Coast","Official sources for Space Coast launch windows and NET times.",RKT,TSRC,"rocket launch times Space Coast"),faqld(TQ),crumbs(RKCR+[("Find launch times",RKT)])],article=False,cat="science")

# ---- what to expect ----
ESRC=[S_NASA_VIEW,S_KSC_VIEW,S_JETTY]
EQ=[("How early should I arrive?","For popular launches, plan on heavy traffic an hour or more before the window. NASA notes high attendance and increased traffic before and after launches."),
("Will I hear the launch right away?","Sound travels slower than light. You often see liftoff before the crack and rumble arrive, especially from across the river or farther beaches."),
("What if it scrubs?","Delays are normal. Have a backup hour in your day, check whether park passes or KSC tickets allow a return attempt, and do not assume a next-day NET until an official source posts it.")]
ebody=f'''<article><p class="by"><a href="../../">🚀 Science</a> › <a href="../">Space Coast rocket launches</a> › What to expect</p><span class="pill">{CHK31}</span>
<h1>What to Expect Watching a Rocket Launch on the Space Coast</h1><p class="by">{BY} · Published {PUB31} · Last updated {PUB31}</p>
<p><b>Short answer:</b> Expect traffic, a possible delay, a bright ascent and a delayed boom. Bring sun or rain cover, water and a full charge on your phone. Stay for the landing broadcasts when a booster returns downrange or to Florida, but do not block roads or dunes to chase a photo.</p>
{RKNOTE}{rknav("../../../",RKE)}
<h2>Launch-day timeline</h2>
<ul><li><b>Hours before:</b> parking fills at river and beach parks; A1A and causeways slow down.</li>
<li><b>Inside the window:</b> holds are common. Follow an official webcast audio feed if you can.</li>
<li><b>Liftoff:</b> a bright plume, then sound. From Titusville you may see the vehicle climb over the water before the roar arrives.</li>
<li><b>After:</b> traffic leaving can be as slow as traffic arriving. NASA notes congestion after launches too.</li></ul>
<h2>What to bring</h2>
<ul><li>Water, sunscreen, hat or rain jacket depending on the season</li>
<li>Camp chairs if the spot allows them; check park rules</li>
<li>Binoculars help more than a phone zoom for distant pads</li>
<li>Offline maps and a downloaded pass or ticket screenshot</li></ul>
<h2>Scrubs and safety</h2>
<p>A scrub can move the attempt later the same day or to a new NET. Jetty Park and other paid venues set their own refund and return rules. Kennedy Space Center Visitor Complex says purchasing viewing does not guarantee the launch will occur. Stay out of restricted areas, obey law enforcement and range closures, and never cross barriers for a closer look.</p>
{fhtml(EQ)}{rkrel("../../../")}{srcl(ESRC)}</article>'''
page(RKE+"index.html","What to Expect Watching a Rocket Launch on the Space Coast","Traffic, sound delay, scrubs, what to bring and safety tips for watching Florida Space Coast rocket launches from public parks or Kennedy Space Center.",ebody,ld=[rkart("What to Expect Watching a Rocket Launch on the Space Coast","Launch-day traffic, sound delay, scrub planning and safety tips.",RKE,ESRC,"watching a rocket launch"),faqld(EQ),crumbs(RKCR+[("What to expect",RKE)])],article=False,cat="science")

# ---- upcoming schedule (no invented dates) ----
SSRC=[S_SPACEX,S_NASA_SCHED,S_SPACEFL,S_SFN,S_PC_SCHED,S_KSC_EVENTS,S_KSC_VIEW]
SQ=[("Why isn't there a dated table of launches here?","Because NET times change constantly. We refuse to invent or freeze dates. Follow the official links below for the current list."),
("How often should I refresh those links?","The night before and the morning of an attempt. For a tight window, refresh again about an hour before it opens."),
("Can Trends Incoming text me a launch alert?","Not yet. Use the operator webcast pages and local port or visitor-complex notices.")]
sbody=f'''<article><p class="by"><a href="../../">🚀 Science</a> › <a href="../">Space Coast rocket launches</a> › Upcoming schedule</p><span class="pill">Official links only · {CHK31}</span>
<h1>Upcoming Space Coast Launch Schedule: Official Sources Only</h1><p class="by">{BY} · Published {PUB31} · Last updated {PUB31}</p>
<p><b>Short answer:</b> We do <b>not</b> invent launch dates. Use the official schedules below for the current NET times, then come back to our <a href="../viewing-spots/">viewing spots</a> guide once you know the pad.</p>
{RKNOTE}{rknav("../../../",RKS)}
<h2>Check these schedules (refresh for live NET times)</h2>
<table><tr><th>Official source</th><th>Use it for</th><th>Link</th></tr>
<tr><td>SpaceX</td><td>Company launch list and mission pages</td><td><a href="{S_SPACEX[1]}" rel="noopener" target="_blank">spacex.com/launches</a></td></tr>
<tr><td>NASA</td><td>Agency launch schedule</td><td><a href="{S_NASA_SCHED[1]}" rel="noopener" target="_blank">nasa.gov launch schedule</a></td></tr>
<tr><td>Space Florida</td><td>Florida spaceport news and context</td><td><a href="{S_SPACEFL[1]}" rel="noopener" target="_blank">spaceflorida.gov</a></td></tr>
<tr><td>Spaceflight Now</td><td>Launch schedule tracker that cites operators</td><td><a href="{S_SFN[1]}" rel="noopener" target="_blank">spaceflightnow.com/launch-schedule</a></td></tr>
<tr><td>Port Canaveral</td><td>Local launch schedule around the port</td><td><a href="{S_PC_SCHED[1]}" rel="noopener" target="_blank">Port Canaveral launch schedule</a></td></tr>
<tr><td>KSC Visitor Complex</td><td>Whether public viewing tickets are offered</td><td><a href="{S_KSC_EVENTS[1]}" rel="noopener" target="_blank">Visitor Complex events</a></td></tr></table>
<h2>How we keep this page honest</h2>
<ul><li>No guessed dates, no unsourced screenshots, no "expected" times without an official link.</li>
<li>When we add a dated row later, it will cite a primary operator or agency page and show a checked date.</li>
<li>If a source conflicts, prefer the mission operator, then recheck before you travel.</li></ul>
<p>Next: pick a spot on the <a href="../viewing-spots/">viewing spots</a> page and skim <a href="../what-to-expect/">what to expect</a> for traffic and scrub planning.</p>
{fhtml(SQ)}{rkrel("../../../")}{srcl(SSRC)}</article>'''
page(RKS+"index.html","Upcoming Space Coast Launch Schedule: Official Sources Only","Links to SpaceX, NASA, Space Florida, Spaceflight Now and Port Canaveral launch schedules. Trends Incoming never invents rocket launch dates.",sbody,ld=[rkart("Upcoming Space Coast Launch Schedule: Official Sources Only","Official schedule links for Florida Space Coast launches; no invented dates.",RKS,SSRC,"Space Coast launch schedule"),faqld(SQ),crumbs(RKCR+[("Upcoming schedule",RKS)])],article=False,cat="science")

T[0:0]=[("science","Space Coast rocket launch viewing","Where to watch Florida launches from Titusville, Jetty Park and Kennedy Space Center, plus official schedule links only.","Evergreen",[S_NASA_VIEW,S_KSC_VIEW,S_SPACEX,S_SFN],"RocketLaunch",RK,1)]

# ===================== School calendars 2026-27 =====================
SC="education/school-calendars-2026-27/"
for _p in [SC]: KEYPH[_p]="no-ai-caption"

# slug, short name, state, first, last, thanksgiving, winter, spring, other breaks note, source label, source url, faq extras
# Only districts whose 2026-27 calendars we verified from official district sources.
DISTRICTS=[
("nyc","New York City Public Schools","NY","Thursday, September 10, 2026","Monday, June 28, 2027","November 26–27, 2026","December 24, 2026 – January 1, 2027","April 22–30, 2027","Also closed for Midwinter Recess February 15–19, 2027. Election Day (November 3, 2026) is remote for students.","NYC Public Schools: 2026-2027 school year calendar","https://www.schools.nyc.gov/calendar/2026-2027-school-year-calendar"),
("lausd","Los Angeles Unified (LAUSD)","CA","Wednesday, August 12, 2026","Friday, June 4, 2027","November 26–27, 2026","December 21, 2026 – January 8, 2027","March 22–26, 2027","Board-approved instructional calendar (March 11, 2025). Second semester begins January 11, 2027.","LAUSD school site posting of the 2026–27 Instructional School Calendar","https://phoenixchs.lausd.org/apps/news/article/2215749"),
("chicago","Chicago Public Schools","IL","Monday, August 24, 2026","Friday, June 11, 2027","November 26–27, 2026","December 21, 2026 – January 1, 2027","March 22–26, 2027","K-12 first/last days are full student days. Pre-K starts August 25, 2026 and ends June 10, 2027.","CPS Board action adopting the 2026–27 family calendar","https://www.cpsboe.org/content/actions/2026_02/26-0226-ED1.pdf"),
("miami-dade","Miami-Dade County Public Schools","FL","Thursday, August 13, 2026","Thursday, June 3, 2027","November 26–27, 2026 (Thanksgiving holiday plus recess day)","December 21, 2026 – January 1, 2027","March 22–26, 2027","November 23–25 are also recess days for students. Official elementary/secondary calendar PDF.","Miami-Dade County Public Schools 2026-2027 elementary and secondary calendar","https://mainapi.dadeschools.net/392/calendars/25-26/School-Calendars-2026-2027-Elementary.pdf"),
("clark-county","Clark County School District (Las Vegas)","NV","Monday, August 10, 2026","Thursday, May 20, 2027","November 26–27, 2026","December 21, 2026 – January 1, 2027","March 15–19, 2027","Classes resume January 5, 2027 after winter break. Calendar marked subject to change.","Clark County School District 2026-2027 student calendar (PDF)","https://resources.finalsite.net/images/v1771515926/ccsdnet/e5yukm8hqks6yjhygzrw/2026-2027-school-calendar-students-updated-final.pdf"),
("houston-isd","Houston ISD","TX","Monday, August 10, 2026","Friday, May 28, 2027","November 23–27, 2026","December 21–31, 2026","March 8–12, 2027","District yearly calendar PDF updated January 29, 2026.","Houston ISD 2026-2027 yearly calendar (English PDF)","https://resources.finalsite.net/images/v1771011921/houstonisdorg/lbe48uuitkm4zvhfb2nc/2026-2027YearlyCalendarFinal1_29_26English.pdf"),
("broward","Broward County Public Schools","FL","Monday, August 10, 2026","Friday, May 28, 2027","November 23–27, 2026","December 21, 2026 – January 1, 2027","March 22–26, 2027","Accessible district calendar; severe weather make-up days are built in.","Broward County Public Schools 2026/27 accessible school calendar","https://www.browardschools.com/bcps-departments/office-of-communications/accessible-school-year-calendar/202627-school-calendar"),
("fairfax","Fairfax County Public Schools","VA","Monday, August 24, 2026","Wednesday, June 16, 2027","November 25–27, 2026","December 21, 2026 – January 3, 2027","March 22–26, 2027","Last day is early release. Standard School Year Calendar on fcps.edu; dates subject to change.","Fairfax County Public Schools standard school year calendars","https://www.fcps.edu/calendars"),
]

def scnav(r,cur):
    L=[(SC,"🎓 Hub: school calendars 2026-27")]+[(SC+d[0]+"/",f"📍 {d[1]}") for d in DISTRICTS]
    return '<div class="cats" style="margin:14px 0">'+"".join(f'<a href="{r}{p}">{esc(t)}</a>' for p,t in L if p!=cur)+'</div>'
def screl(r):
    return f'<h2>Related on Trends Incoming</h2><ul><li><a href="{r}hubs/school-calendars/">School calendars hub</a></li><li><a href="{r}travel/peak-travel-dates/">Peak travel dates</a></li><li><a href="{r}money/fafsa-deadlines/">FAFSA 2027-28 deadlines</a></li><li><a href="{r}education/">Education trends</a></li><li><a href="{r}blog/federal-holidays-2026-2027-list/">Federal holidays 2026 and 2027</a></li><li><a href="{r}hubs/holidays-observances/">Holidays and Observances hub</a></li></ul>'
def scart(title,desc,path,cites,about):
    return {"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"datePublished":PUB31,"dateModified":PUB31,"mainEntityOfPage":B+"/"+path,"author":{"@type":"Organization","name":"The Trends Incoming team","url":B+"/about/"},"publisher":pub,"citation":[u for _,u in cites],"about":{"@type":"Thing","name":about}}
SCCR=[("Home",""),("Education","education/"),("School calendars 2026-27",SC)]
SCNOTE=f'<div class="warn"><b>Confirm with your school.</b> District calendars can change for weather, bargaining or board action. Charter, private and individual school calendars may differ. Every date below links to the district source we checked on {FC31}.</div>'

hub_rows=""
for slug,name,st,first,last,tg,winter,spring,note,sl,su in DISTRICTS:
    hub_rows+=f'<tr><td><a href="{slug}/"><b>{esc(name)}</b></a> ({st})</td><td>{esc(first)}</td><td>{esc(last)}</td><td><a href="{su}" rel="noopener" target="_blank">Official calendar</a></td></tr>'
SCQ=[("Which districts are included?","Only large districts whose 2026–27 calendars we could verify from an official district page or PDF. If we could not open a primary source, we left the district out."),
("Do charter schools follow these dates?","Not always. NYC's calendar page says private, parochial and charter schools set their own calendars. Check your school."),
("What if my district is missing?","We will add districts when an official 2026–27 calendar is published and we can cite it. Email a link via the contact page if you spot one.")]
scbody=f'''<article><p class="by"><a href="../">🎓 Education</a> › School calendars 2026-27</p><span class="pill">Verified districts only · {CHK31}</span>
<h1>US School Calendars 2026–27 by District</h1><p class="by">{BY} · Published {PUB31} · Last updated {PUB31}</p>
<p><b>Short answer:</b> First day, major breaks and last day for some of the largest U.S. public school districts, each taken from that district's official 2026–27 calendar. We only list districts we could verify. Open a district page for the full break list and the source link.</p>
{SCNOTE}{scnav("../../",SC)}
<h2>Districts at a glance</h2>
<table><tr><th>District</th><th>First day</th><th>Last day</th><th>Source</th></tr>{hub_rows}</table>
<p class="src">{len(DISTRICTS)} districts included. Sorted roughly by size among those we verified.</p>
<div class="grid">'''+"".join(
f'<div class="card"><span class="pill">{d[2]}</span><h3>{esc(d[1])}</h3><p>First day {esc(d[3])}. Last day {esc(d[4])}.</p><div class="links"><a class="in" href="{d[0]}/">District page →</a><a href="{d[10]}" rel="noopener" target="_blank">Official calendar</a></div></div>'
for d in DISTRICTS)+f'''</div>
{fhtml(SCQ)}{screl("../../")}{srcl([(d[9],d[10]) for d in DISTRICTS])}</article>'''
page(SC+"index.html","US School Calendars 2026–27 by District","First day, breaks and last day for the largest U.S. school districts we could verify from official 2026–27 calendars, with a source link on every page.",scbody,ld=[scart("US School Calendars 2026–27 by District","Verified first day, breaks and last day for large U.S. districts, each linked to the official calendar.",SC,[(d[9],d[10]) for d in DISTRICTS],"US school calendars 2026-27"),{"@context":"https://schema.org","@type":"ItemList","name":"School district calendars 2026-27","itemListElement":[{"@type":"ListItem","position":i+1,"url":B+"/"+SC+d[0]+"/","name":d[1]} for i,d in enumerate(DISTRICTS)]},faqld(SCQ),crumbs(SCCR)],article=False,cat="education")

for slug,name,st,first,last,tg,winter,spring,note,sl,su in DISTRICTS:
    path=SC+slug+"/"; KEYPH[path]="no-ai-caption"
    srcs=[(sl,su)]
    faq=[(f"When is the first day of school for {name} in 2026–27?",first+"."),
         (f"When is the last day of school for {name} in 2026–27?",last+"."),
         (f"When is winter break for {name} in 2026–27?",winter+"."),
         (f"When is spring break for {name} in 2026–27?",spring+".")]
    body=f'''<article><p class="by"><a href="../../">🎓 Education</a> › <a href="../">School calendars 2026-27</a> › {esc(name)}</p><span class="pill">{st} · {CHK31}</span>
<h1>{esc(name)} Calendar 2026–27: First Day, Breaks and Last Day</h1><p class="by">{BY} · Published {PUB31} · Last updated {PUB31}</p>
<p><b>Short answer:</b> <b>{esc(name)}</b> starts <b>{esc(first)}</b> and ends <b>{esc(last)}</b> for the 2026–27 school year, per the district's official calendar. Major breaks are listed below. Always confirm on the source linked at the bottom.</p>
{SCNOTE}{scnav("../../../",path)}
<table><tr><th>Milestone</th><th>Date</th></tr>
<tr><td>First day</td><td><b>{esc(first)}</b></td></tr>
<tr><td>Thanksgiving break</td><td>{esc(tg)}</td></tr>
<tr><td>Winter break</td><td>{esc(winter)}</td></tr>
<tr><td>Spring break</td><td>{esc(spring)}</td></tr>
<tr><td>Last day</td><td><b>{esc(last)}</b></td></tr></table>
<p>{esc(note)}</p>
<p><b>Official source:</b> <a href="{su}" rel="noopener" target="_blank">{esc(sl)}</a></p>
{fhtml(faq)}{screl("../../../")}{srcl(srcs)}</article>'''
    title=f"{name} Calendar 2026–27: First Day, Breaks and Last Day"
    desc=f"{name} 2026–27 first day {first}, winter and spring breaks, and last day {last}, sourced from the district's official calendar."
    page(path+"index.html",title,desc,body,ld=[scart(title,desc,path,srcs,f"{name} 2026-27 school calendar"),faqld(faq),crumbs(SCCR+[(name,path)])],article=False,cat="education")

T[0:0]=[("education","School calendars 2026–27 by district","First day, breaks and last day for large U.S. districts we could verify from official calendars, each with a source link.","2026–27",[("NYC Public Schools calendar","https://www.schools.nyc.gov/calendar/2026-2027-school-year-calendar"),("CPS 2026–27 calendar PDF","https://www.cpsboe.org/content/actions/2026_02/26-0226-ED1.pdf")],"SchoolCalendar",SC,1)]

if "LM" in globals():
    LM.update({B+"/"+p:PUB31 for p in [RK,RKV,RKT,RKE,RKS,SC]+[SC+d[0]+"/" for d in DISTRICTS]})
