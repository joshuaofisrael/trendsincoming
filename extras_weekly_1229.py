# --- Weekly stale-information pass, 29 Dec 2026. exec'd from build.py after extras_partd_1121.py ---
# Earnings and deals hubs, three dated explainers, and FAQ copy. URLs and first-publish dates stay put.

def _repost(slug, title=None, desc=None, body=None, src=None, faq=None):
    for i, p in enumerate(POSTS):
        if p[0] != slug:
            continue
        L = list(p)
        if title is not None: L[1] = title
        if desc is not None: L[2] = desc
        if src is not None: L[7] = src
        if body is not None: L[8] = body
        POSTS[i] = tuple(L)
        if faq is not None: FAQ[slug] = faq
        return
    raise KeyError(slug)

# ----- Earnings hub -----
STITLE["earnings"] = "Earnings reports: October 2026 results and how to read them"
SDESC["earnings"] = "October 2026 results from GM, Netflix, Tesla, Meta and P&G, how to read an earnings report, and company-confirmed January dates."
_subrep("earnings", ("business", "earnings", "Earnings",
    "How to read an earnings report, what GM, Netflix, Tesla, Meta and Procter & Gamble reported in October 2026, and company-confirmed dates still ahead.",
    ["earnings", "Earnings", "outlook", "hold,"],
    [("GM Q3 2026 results", "https://investor.gm.com/news-releases/news-release-details/gm-releases-2026-third-quarter-results-and-updates-full-year/"),
     ("Netflix Q3 2026 shareholder letter", "https://www.sec.gov/Archives/edgar/data/1065280/000106528026000290/ex991_q326.htm"),
     ("Tesla Q3 2026 update", "https://www.sec.gov/Archives/edgar/data/1318605/000162828026066738/exhibit9914.htm"),
     ("Meta Q3 2026 results", "https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/"),
     ("P&G fiscal 2027 Q1 results", "https://www.pginvestor.com/news/news-details/2026/PG-Announces-Fiscal-Year-2027-First-Quarter-Results/"),
     ("Nasdaq earnings calendar", "https://www.nasdaq.com/market-activity/earnings")]))
SUBDEEP["earnings"] = dict(
    intro="Earnings season is the stretch when public companies report revenue, profit and an outlook. The October 2026 reports below are finished. Use them as a record of what those companies said, then check the company's investor site for the next date. Two fourth-quarter dates are already on company calendars: <b>Delta Air Lines on January 12, 2027</b>, and <b>JPMorganChase on January 14, 2027</b>.",
    facts=[
        ("GM, Oct 20", "Revenue $50.0 billion; diluted EPS $3.73; adjusted EPS $3.70. Full-year adjusted EPS guidance narrowed to $12.75 to $13.75."),
        ("Netflix, Oct 20", "Revenue $12.874 billion, up 11.8%; diluted EPS $0.87. Q4 revenue forecast $13.442 billion and EPS $0.67. 2026 ad revenue outlook about $2.7 billion."),
        ("Tesla, Oct 21", "Revenue $28.046 billion; GAAP diluted EPS $0.22; non-GAAP diluted EPS $0.48. Deliveries 486,532."),
        ("Meta, Oct 21", "Revenue $64.601 billion, up 26%; diluted EPS $3.83, including a $9.89 billion legal charge. Excluding that charge, Meta said EPS would have been $7.40. Q4 revenue outlook $73 billion to $76 billion."),
        ("Procter & Gamble, Oct 22", "Fiscal 2027 first-quarter net sales $23.3 billion, up 4%; diluted EPS $1.97; core EPS $2.00."),
        ("Delta Air Lines", "December-quarter and full-year 2026 results webcast Tue Jan 12, 2027, 10 a.m. ET, per Delta."),
        ("JPMorganChase", "Fourth-quarter and full-year 2026 results Thu Jan 14, 2027, about 7:00 a.m. ET; call 8:30 a.m. ET."),
    ],
    body=f'''<h2>Past results: October 20 to 22, 2026</h2>
<p>These five reports opened the October earnings stretch. The figures are from each company's own release. Consensus comparisons, where shown, are the LSEG estimates CNBC published that day. Not financial advice.</p>
<table>
<tr><th>GM, Oct 20</th><td>GM reported third-quarter revenue of $50.0 billion, net income of $3.3 billion and diluted EPS of $3.73. Adjusted EPS was $3.70, up from $2.80 a year earlier. CNBC said analysts expected $3.63 adjusted and $48.7 billion of revenue. GM narrowed 2026 adjusted EPS guidance to $12.75 to $13.75 and approved a new $20 billion repurchase authorization.</td></tr>
<tr><th>Netflix, Oct 20</th><td>Netflix reported Q3 revenue of $12.874 billion, up 11.8%, and diluted EPS of $0.87, up from $0.59. Operating margin was 34.6%. The company forecast Q4 revenue of $13.442 billion and EPS of $0.67, and full-year 2026 revenue of $51.1 billion. It cut its 2026 advertising-revenue outlook to about $2.7 billion from about $3 billion. CNBC said EPS beat an 82-cent estimate and shares fell about 6% after hours.</td></tr>
<tr><th>Tesla, Oct 21</th><td>Tesla reported Q3 revenue of $28.046 billion, GAAP diluted EPS of $0.22 and non-GAAP diluted EPS of $0.48. It delivered 486,532 vehicles and produced 464,391. Automotive revenue was $20.560 billion. CNBC said adjusted EPS beat a 43-cent estimate and the stock slid more than 3% after hours. Our <a href="../tesla-q3-2026-earnings/">Tesla Q3 page</a> has the rest of the print.</td></tr>
<tr><th>Meta, Oct 21</th><td>Meta reported Q3 revenue of $64.601 billion, up 26%, and diluted EPS of $3.83. Costs included a $9.89 billion charge tied to an August agreement with state attorneys general. Meta said that excluding the charge, diluted EPS would have been $7.40. It guided Q4 revenue to $73 billion to $76 billion. AP said revenue beat a $63.34 billion estimate.</td></tr>
<tr><th>Procter &amp; Gamble, Oct 22</th><td>P&amp;G reported fiscal 2027 first-quarter net sales of $23.3 billion, up 4%, with organic sales also up 4%. Diluted EPS was $1.97 and core EPS was $2.00. CNBC said core EPS beat a $1.88 estimate and sales beat $22.8 billion. The company kept its fiscal-year organic sales and core EPS growth ranges.</td></tr>
</table>
<h2>Confirmed dates still ahead</h2>
<p>Only dates the companies have posted are listed. Other January reports may be scheduled later; check the company's investor page rather than an unofficial calendar.</p>
<table>
<tr><th>Delta Air Lines</th><td>Tuesday, January 12, 2027, conference call and webcast at 10 a.m. ET, for December-quarter and full-year 2026 results. <a href="https://news.delta.com/delta-air-lines-announces-webcast-december-quarter-and-full-year-2026-financial-results" {EXT}>Delta News Hub, Dec 22, 2026</a>.</td></tr>
<tr><th>JPMorganChase</th><td>Thursday, January 14, 2027. Results scheduled for about 7:00 a.m. ET, call at 8:30 a.m. ET. <a href="https://www.jpmorganchase.com/ir/news/2026/jpmc-to-host-fourth-quarter-and-full-year-2026-earnings-call" {EXT}>JPMorganChase, Dec 18, 2026</a>.</td></tr>
</table>
<h2>How to read an earnings report</h2>
<p>Companies report revenue and profit per share, then compare with what analysts expected and update their outlook. Stocks often move more on the outlook than on the quarter itself, and big after-hours swings can reverse by the next morning. A one-time charge, like Meta's legal accrual, can make GAAP profit look weaker than the underlying quarter. Our <a href="{R2}finance/trending-stocks/">trending stocks page</a> is a separate snapshot, not a live earnings calendar.</p>
<h2>Related</h2>
<ul><li><a href="../deals/">Deals and M&amp;A</a></li><li><a href="{R2}finance/">Finance trends</a></li><li><a href="{R2}finance/fed-decision-october-2026/">Fed decision, October 28, 2026</a></li><li><a href="{R2}money/">Money and personal finance</a></li></ul>''' + follow("earnings"),
    faq=[
        ("What did Netflix report for Q3 2026?", "On October 20, 2026, Netflix reported revenue of $12.874 billion, up 11.8%, and diluted EPS of $0.87. It forecast Q4 revenue of $13.442 billion."),
        ("What did Tesla report for Q3 2026?", "On October 21, 2026, Tesla reported revenue of $28.046 billion, GAAP diluted EPS of $0.22 and non-GAAP diluted EPS of $0.48, with 486,532 deliveries."),
        ("What did Meta report for Q3 2026?", "On October 21, 2026, Meta reported revenue of $64.601 billion and diluted EPS of $3.83, after a $9.89 billion legal charge. Meta said EPS would have been $7.40 without that charge."),
        ("Which earnings dates are confirmed next?", "Delta Air Lines scheduled its December-quarter webcast for January 12, 2027, at 10 a.m. ET. JPMorganChase scheduled fourth-quarter results for January 14, 2027, with a call at 8:30 a.m. ET."),
        ("Is this financial advice?", "No. This page is general information only. Do your own research or talk with a licensed advisor."),
    ],
)

# ----- Deals hub -----
_subrep("deals", ("business", "deals", "Deals & M&A",
    "October 2026 deal history: Bumble's $1.3 billion cash sale to Ithaca Holdings, and the Tesla and SpaceX merger talks that ended December 7. Plus how to read a deal headline.",
    ["acquire", "Acquire", "buying", "Bumble", "merger"],
    [("Bumble: agreement to be acquired, Oct 13, 2026", "https://ir.bumble.com/news/news-details/2026/Bumble-Inc--to-Be-Acquired-by-Ithaca-Holdings-the-Long-Term-Holding-Company-for-Enduring-Technology-Businesses/default.aspx"),
     ("Bumble information statement, SEC, Dec 18, 2026", "https://www.sec.gov/Archives/edgar/data/1830043/000119312526502443/d138441ddefm14c.htm"),
     ("Tesla Form 8-K, Dec 7, 2026", "https://www.sec.gov/Archives/edgar/data/1318605/000162828026077532/tsla-20261207.htm"),
     ("SpaceX: evaluation discontinued, Dec 7, 2026", "https://ir.spacex.com/updates/releases-details/2026/SpaceX-Discontinues-Evaluation-of-Potential-Tesla-Combination-2026-kr83nkXnmc/default.aspx"),
     ("SEC EDGAR full-text search", "https://efts.sec.gov/LATEST/search-index?q=%22merger%20agreement%22")]))
STITLE["deals"] = "Deals and M&A: Bumble's $1.3B sale and the Tesla-SpaceX talks"
SDESC["deals"] = "Bumble agreed to a $1.3B cash sale to Ithaca Holdings. Tesla and SpaceX ended merger talks on Dec 7. How to read a deal headline."
SUBDEEP["deals"] = dict(
    intro="This page keeps two October 2026 deal stories as dated history, then explains how to read the next headline. <b>Bumble agreed on October 13 to be acquired by Ithaca Holdings</b> for $6.05 a share in cash, valuing the company at about $1.3 billion. Separately, <b>Tesla and SpaceX explored a combination and ended those talks on December 7</b>, after they could not agree on terms, including valuation. Nothing in the October chatter was a signed Tesla-SpaceX merger.",
    facts=[
        ("Bumble, Oct 13", "Definitive agreement with Ithaca Holdings. $6.05 a share in cash, about a 138% premium to the Oct 9 close. Deal value about $1.3 billion."),
        ("Bumble approval", "Blackstone affiliates and founder Whitney Wolfe Herd approved the deal by written consent on Oct 13. No further stockholder vote is required."),
        ("Bumble timing", "The Dec 18 information statement says completion is currently expected in the first half of 2027. Either side may terminate if the mergers have not closed by July 12, 2027."),
        ("Tesla and SpaceX", "October reports were analyst and company talk, not a signed deal. On Dec 7 both companies said discussions ended and the special committees were dissolved."),
        ("Where deals get filed", "SEC EDGAR, usually an 8-K within four business days of a material agreement."),
        ("What happens next on a signed deal", "Remaining closing conditions, often including regulatory review, can take months."),
    ],
    body=f'''<h2>Past deal: Bumble and Ithaca Holdings</h2>
<p>Bumble's October 13 release says Ithaca Holdings agreed to acquire the company in an all-cash deal. Class A shareholders are to receive $6.05 a share, which Bumble described as about a 138% premium to the unaffected closing price on October 9. The company valued the transaction at about $1.3 billion. Founder Whitney Wolfe Herd recused herself from the board vote, then joined Blackstone affiliates in a written consent that supplied the required shareholder approval the same day.</p>
<p>The deal had not closed as of Bumble's December 18, 2026 information statement. That filing says completion is currently expected in the first half of 2027, and that Bumble cannot assure completion by any particular date. The merger agreement's end date is July 12, 2027. Ithaca deposited $102 million in escrow. Check Bumble's investor site and SEC filings for a closing notice before treating the sale as finished.</p>
<h2>Past talk: Tesla and SpaceX</h2>
<p>In October, a Barclays note and public comments put a possible Tesla and SpaceX combination in the news. That was not an announced merger. At Tesla's December 3 shareholder meeting, chair Robyn Denholm said the companies had not reached an agreement. On December 7, Tesla filed an 8-K saying the special committees were unable to agree on terms, including valuation, that discussions were terminated, and that Tesla's special committee was dissolved. SpaceX said the same day that its special committee discontinued the evaluation and that SpaceX would keep focusing on its stand-alone strategy.</p>
<h2>How to read a deal headline</h2>
<p>"Agreed to be acquired" means a signed deal that still needs any remaining approvals and closing conditions. "In talks" or "exploring" means it may never happen. An analyst note is an opinion, not a filing. A later 8-K can end talks that earlier stories treated as likely. The company's own SEC filing is the source to trust.</p>
<p class="warn">General information, not investment advice.</p>
<h2>Related</h2>
<ul><li><a href="../earnings/">Earnings reports</a></li><li><a href="{R2}finance/trending-stocks/">Trending stocks</a></li><li><a href="{R2}relationships/dating-apps/">Dating apps: what the Bumble deal means</a></li><li><a href="../">Everything trending in business</a></li></ul>''' + follow("MergersAndAcquisitions"),
    faq=[
        ("Who agreed to buy Bumble?", "Ithaca Holdings, in an all-cash deal at $6.05 a share, about $1.3 billion, per Bumble's October 13, 2026 announcement."),
        ("Has the Bumble sale closed?", "Not as of Bumble's December 18, 2026 information statement, which says completion is currently expected in the first half of 2027."),
        ("Did Tesla and SpaceX merge?", "No. On December 7, 2026, Tesla and SpaceX said they ended discussions after they could not agree on terms, including valuation."),
        ("Where can I read merger filings?", "On SEC EDGAR. Public companies usually file an 8-K within four business days of signing a material deal, and they file again if talks end."),
    ],
)

# Related-link wording that still said "Earnings this week"
for _slug, _x in list(SUBDEEP.items()):
    if isinstance(_x, dict) and "body" in _x and "Earnings this week" in _x["body"]:
        _x["body"] = _x["body"].replace("Earnings this week", "Earnings reports")

# ----- Fed explainer -----
_repost(
    "fed-decision-today-explained-oct-2026",
    title="Fed decision October 28, 2026: rates held at 3.75% to 4%",
    desc="The Fed held its target range at 3.75% to 4% on October 28, 2026, on a 10-2 vote. What the statement said, and the preview from that morning.",
    src=[
        ("Federal Reserve: FOMC statement, Oct 28, 2026", "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm"),
        ("Federal Reserve: implementation note, Oct 28, 2026", "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a1.htm"),
        ("CNBC: Fed holds rates, Oct 28", "https://www.cnbc.com/2026/10/28/fed-interest-rate-decision-october-2026.html"),
        ("Federal Reserve: October 2026 calendar", "https://www.federalreserve.gov/newsevents/2026-october.htm"),
        ("CNBC: stock market Monday, Oct 26", "https://www.cnbc.com/2026/10/25/stock-market-today-live-updates.html"),
        ("CNBC: stock market Tuesday, Oct 27", "https://www.cnbc.com/2026/10/26/stock-market-today-live-updates.html"),
    ],
    body="""<p>The Federal Reserve held interest rates on <b>Wednesday, October 28, 2026</b>. This page keeps the morning preview as a dated record, then the decision itself.</p>
<h2>The decision</h2>
<p>The Federal Open Market Committee kept the target range for the federal funds rate at <b>3.75% to 4%</b>, on a <b>10-2 vote</b>, according to the <a href="https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm" rel="noopener" target="_blank">FOMC statement</a> released at 2:00 p.m. EDT. The statement said economic activity was expanding at a strong pace, domestic spending had been resilient, and inflation remained elevated. It said the Committee would deliver price stability.</p>
<p>Lisa D. Cook and Beth M. Hammack voted against the action. They preferred to raise the target range by a quarter percentage point. The <a href="https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a1.htm" rel="noopener" target="_blank">implementation note</a> kept the interest rate paid on reserve balances at 3.90%, effective October 29. Not financial advice.</p>
<table><tr><th>Decision</th><td>Hold at 3.75% to 4%</td></tr><tr><th>Vote</th><td>10-2. Cook and Hammack preferred a quarter-point increase</td></tr><tr><th>Statement</th><td>Oct 28, 2026, 2:00 p.m. EDT</td></tr><tr><th>Reserve balances</th><td>3.90%, effective Oct 29</td></tr></table>
<h2>What the morning preview said</h2>
<p>Before the statement, this page was a one-minute preview. The meeting was set for October 27 to 28, with the statement at 2 p.m. ET and a press conference at 2:30 p.m. with Chairman Kevin Warsh, per the <a href="https://www.federalreserve.gov/newsevents/2026-october.htm" rel="noopener" target="_blank">Fed's October calendar</a>. The range going in was 3.75% to 4%. CNBC reported that futures priced about a 90% chance of a hold. Alphabet and Microsoft were due after that day's close, and Amazon on Thursday. Stocks had risen Tuesday, with the Nasdaq up 1.18%, CNBC reported.</p>
<h2>Where to read more</h2>
<p>The statement is on federalreserve.gov. Our <a href="/finance/fed-decision-october-2026/">Fed decision guide</a> and <a href="/finance/big-tech-earnings-fed-week-oct-2026/">Big Tech earnings week</a> have the surrounding market notes. Follow #Fed and #FOMC for the conversation. Not financial advice.</p>""",
    faq=[
        ("What did the Fed decide on October 28, 2026?", "It held the federal funds target range at 3.75% to 4%, on a 10-2 vote."),
        ("Who dissented at the October 2026 Fed meeting?", "Lisa D. Cook and Beth M. Hammack, who preferred to raise the range by a quarter percentage point."),
        ("What time was the October 28, 2026 Fed statement?", "2:00 p.m. EDT, with the press conference scheduled for 2:30 p.m. ET."),
    ],
)

# ----- Big Monday recap -----
_repost(
    "big-monday-world-series-wnba-finals-2026",
    title="October 26, 2026: Brewers win World Series Game 3, Valkyries take Finals Game 5",
    desc="On October 26, 2026, the Brewers beat the Rays 10-1 in World Series Game 3, and the Valkyries beat the Dream 64-55 in WNBA Finals Game 5.",
    src=[
        ("MLB.com: Brewers win World Series Game 3, 10-1", "https://www.mlb.com/news/brewers-win-world-series-game-3-2026"),
        ("Baseball-Reference: 2026 World Series", "https://www.baseball-reference.com/postseason/2026_WS.shtml"),
        ("MLB.com: World Series Game 3 storylines", "https://www.mlb.com/news/2026-world-series-game-3-storylines-brewers-vs-rays"),
        ("WNBA.com: Game 5 recap", "https://www.wnba.com/game/atl-vs-gsv-1042600305"),
        ("Valkyries.WNBA.com: Game 5 preview", "https://valkyries.wnba.com/news/gameday-preview-20261026"),
    ],
    body="""<p>Monday, October 26, 2026, put two championship games at 8 p.m. ET. Both are finished. The preview below is the setup from that afternoon; the results follow.</p>
<h2>Results</h2>
<table>
<tr><th>World Series Game 3</th><td>Brewers 10, Rays 1, at Tropicana Field. Robert Gasser got the win and Freddy Peralta the loss, per Baseball-Reference. Milwaukee took a 3-0 series lead.</td></tr>
<tr><th>WNBA Finals Game 5</th><td>Valkyries 64, Dream 55, at Chase Center. Golden State led the series 3-2. WNBA.com's recap credits Kiah Stokes with 13 points, eight rebounds and three blocks, and Veronica Burton with 13 points, eight rebounds and four blocks. Rhyne Howard scored 20 for Atlanta.</td></tr>
</table>
<h2>The preview from that day</h2>
<table>
<tr><th>World Series Game 3</th><td>Brewers led 2-0. First pitch 8 p.m. ET at Tropicana Field on FOX and FOX One. Robert Gasser vs. Freddy Peralta.</td></tr>
<tr><th>WNBA Finals Game 5</th><td>Series tied 2-2. Dream at Valkyries, 8 p.m. ET / 5 p.m. PT, Chase Center, USA and Peacock.</td></tr>
</table>
<p>Before Game 3, <a href="https://www.mlb.com/news/2026-world-series-game-3-storylines-brewers-vs-rays" rel="noopener" target="_blank">MLB.com</a> asked whether a Brewers coronation was close or a long series was coming. Peralta, the ALCS MVP, was starting against his former team. On the basketball side, the series had become a best-of-three, and the Valkyries said Kiah Stokes already held the Finals record with 14 blocks. Neither WNBA franchise had a title.</p>
<p>Game 3 turned in Milwaukee's favor. The Brewers' later Game 4 loss is in our <a href="/blog/brewers-one-win-from-world-series-sweep-2026/">October 27 recap</a>, and the series ended with Milwaukee's first World Series title. The Valkyries later won the WNBA Finals in Game 7. Schedules and series pages: <a href="/sports/world-series-2026/">World Series 2026</a> and <a href="/sports/wnba-finals-2026/">WNBA Finals 2026</a>.</p>""",
    faq=[
        ("Who won World Series Game 3 on October 26, 2026?", "The Brewers beat the Rays 10-1 at Tropicana Field. Robert Gasser got the win."),
        ("Who won WNBA Finals Game 5 on October 26, 2026?", "The Golden State Valkyries beat the Atlanta Dream 64-55 at Chase Center and led the series 3-2."),
        ("What time were those games?", "Both started at 8 p.m. ET on Monday, October 26, 2026. The World Series game was on FOX; the WNBA game was on USA and Peacock."),
    ],
)

# ----- Game 4 recap -----
_repost(
    "brewers-one-win-from-world-series-sweep-2026",
    title="World Series Game 4: Rays beat Brewers 4-3 in 12 innings on October 27",
    desc="Tampa Bay beat Milwaukee 4-3 in 12 innings on October 27, 2026. The Brewers still led the World Series 3-1 heading into Game 5.",
    src=[
        ("MLB.com: Rays win World Series Game 4", "https://www.mlb.com/news/rays-win-world-series-game-4-2026"),
        ("Baseball-Reference: 2026 World Series", "https://www.baseball-reference.com/postseason/2026_WS.shtml"),
        ("MLB.com: Brewers win World Series Game 3, 10-1", "https://www.mlb.com/news/brewers-win-world-series-game-3-2026"),
        ("Baseball-Reference: Game 3 box score", "https://www.baseball-reference.com/boxes/TBA/TBA202610260.shtml"),
        ("MLB.com: Game 4 lineups and pitching matchup", "https://www.mlb.com/news/brewers-rays-world-series-game-4-starting-lineups-and-pitching-matchup"),
    ],
    body="""<p>Milwaukee came into <b>Tuesday, October 27, 2026</b>, one win from its first World Series title. Tampa Bay forced a Game 5 instead. The Game 4 preview is kept below as a dated record.</p>
<h2>Result</h2>
<table>
<tr><th>Final</th><td>Rays 4, Brewers 3, 12 innings, Tropicana Field</td></tr>
<tr><th>Series</th><td>Brewers led 3-1 after the loss</td></tr>
<tr><th>Pitching decision</th><td>Ian Seymour won; Shane Drohan took the loss, per Baseball-Reference</td></tr>
<tr><th>Next game</th><td>Game 5 was Wednesday, October 28. Milwaukee won the series 4-1.</td></tr>
</table>
<p>Baseball-Reference lists the October 27 final as Rays 4, Brewers 3 in 12 innings. MLB.com's Game 4 story described the Rays' walk-off. The Brewers had taken a 3-0 lead with the 10-1 Game 3 win the night before.</p>
<h2>The preview from that day</h2>
<table>
<tr><th>Score entering Game 4</th><td>Brewers led 3-0</td></tr>
<tr><th>Game 4</th><td>Tuesday, Oct 27, 8 p.m. ET, Tropicana Field</td></tr>
<tr><th>TV</th><td>FOX, FOX Deportes, FOX One</td></tr>
<tr><th>Rays starter</th><td>Griffin Jax was the listed Rays starter. The Brewers had not named a starter, per MLB.com.</td></tr>
</table>
<p>Game 3 had been the statement win: an eight-run fifth inning and six scoreless innings from Robert Gasser, <a href="https://www.mlb.com/news/brewers-win-world-series-game-3-2026" rel="noopener" target="_blank">MLB.com</a> reported, with four hits from Jackson Chourio. A sweep would have matched the 1976 Reds by sweeping both the LCS and the World Series. That did not happen on October 27. The Brewers still closed the series the next night.</p>
<p>Follow the series pages for the full result: <a href="/sports/world-series-2026/">World Series 2026</a> and <a href="/blog/brewers-win-world-series-2026/">Brewers win the World Series</a>.</p>""",
    faq=[
        ("Who won World Series Game 4 on October 27, 2026?", "The Rays beat the Brewers 4-3 in 12 innings at Tropicana Field."),
        ("What was the World Series score after Game 4?", "The Brewers led the Rays 3-1."),
        ("What channel was World Series Game 4 on?", "FOX, with FOX Deportes in Spanish and streaming on FOX One."),
        ("Did the Brewers win the World Series in Game 4?", "No. Tampa Bay won Game 4. Milwaukee won Game 5 on October 28 and took the series 4-1."),
    ],
)
