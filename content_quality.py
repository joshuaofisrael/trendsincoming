# Long form pages and original guides for the content quality pass. Exec'd from build.py.
# Copy rules: no em dashes, en dashes, or spaced hyphens. No invented stats. Brand is Trends Incoming.

def _ps(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)

ABOUT_LONG = '''<p><b>Trends Incoming is your curator for what is trending right now.</b> The internet throws a thousand things at you every day. We pick the ones that actually matter: the drop, the trailer, the chart topper, the deadline, the meme a group chat is about to forward. We are a small editorial desk, and we publish under the name Trends Incoming. We are not a wire service, a studio, a league, a campaign, or a broker.</p>
<p>The site is built for a reader in the United States. Times are usually Eastern unless a page says otherwise. Schedules, prices and on sale times can be local to a stadium or a state, and when that is true the page says so. If you are reading from somewhere else, the dates still help, but the broadcast and the price may not match your country.</p>
<h2>What the site is</h2>
<p>You will find three kinds of pages. Trend cards are short takes on why something is being talked about, with links to the original source and to the conversation on TikTok, Instagram, X, YouTube and the other places people actually post. Explainers walk through one story: what it is, why it is moving, and what is still unknown. Guides are the pages we expect to stay useful after the group chat moves on. A release date, a ticket sale, a tax figure, a holiday calendar, a where to watch table. Those guides are the pages we correct when an agency or a company updates a number.</p>
<p>The homepage is a curated front, not a firehose. Category pages collect the cards for one beat, such as music, sports, money or games. Hubs group the longer guides by the job they do: a holiday week, a season of benefits deadlines, a stack of release dates. Search runs in your browser. It does not send your query to us.</p>
<h2>How a page is made</h2>
<p>Someone on the desk notices a topic because an official account posted it, a chart moved, a deadline is coming up, or people are searching for it. We open the primary source first. For a game, that is the publisher. For a tax figure, that is the IRS release. For a benefit, that is the Social Security Administration or the Centers for Medicare and Medicaid Services. For a score, that is the league. Established news outlets come next, and we name them on the page. We do not treat a screenshot in a reply as a source when the company, the league or the agency has a page of its own.</p>
<p>If a number is a projection rather than a final figure, the page says projection, and it says whose estimate it is. If a detail is not settled, the page says that in plain language. We would rather leave a blank than fill it with a rumor. Quotes stay short, and they stay attached to the outlet or the person who said them. We do not write dialogue, and we do not invent a private experience and present it as reporting.</p>
<p>A trend card is allowed to be brief, because the useful thing is often one date and one link. A guide is not allowed to be a card with the nouns swapped. If we publish a guide, it has to teach you how to use the information: which date matters, which source to trust when two pages disagree, and what is still missing.</p>
<h2>How a page is reviewed</h2>
<p>Before a page goes up, we read the dates, prices, scores and quotations against the links on that page. Articles carry an author note that says this out loud. The byline is "The Trends Incoming team" because the desk edits as a group. We do not invent staff biographies, and we do not claim a credential the page cannot show.</p>
<p>Every page shows the day it was last updated. When that day is different from the first day we published it, you see both. A fast story, a score, a storm, an outage, can be updated more than once. A quiet guide may sit still until the agency posts a new release. The date is the promise. If the date is old and the topic is a price or a deadline, check the linked source before you act.</p>
<p>When we change a fact that would have misled you, a wrong date, a wrong price, a wrong name, we correct the page. We do not quietly pretend the old sentence was always there. Significant corrections get a short note on the page saying what changed. The <a href="../corrections/">corrections policy</a> explains how to tell us about a mistake. The <a href="../contact/">contact form</a> is the shortest path. We usually reply within two business days.</p>
<h2 id="editorial-policy">How we edit, the short version</h2>
<p>The full rules live on the <a href="../editorial-policy/">editorial policy</a>. The short version is this. Sources come first. Unconfirmed details are labeled. Politics pages do not endorse anyone. Money, health and legal pages are general information, not personal advice. Ads and affiliate links, when we use them, do not pick the topic or the sentence. The <a href="../advertising-disclosure/">advertising disclosure</a> and the <a href="../privacy/">privacy policy</a> explain the commercial side, including cookies used for ads.</p>
<h2>Honest scope</h2>
<p>We cover what is trending for a US reader across pop culture, music, games, sports, tech, food, internet culture, and the practical deadlines that ride along with the news, such as enrollment windows and tax figures. We do not cover every story in the world. A quiet Tuesday can have fewer cards than a Friday with a premiere and a playoff game. Some topics get a card and a link, not a long feature, because the announcement itself was short. The guide around that announcement should still tell you how to read it.</p>
<p>We will miss things. A trend can peak between updates. A local on sale time can differ from the national note we saw first. When that happens, the correction path above is the right one. We would rather fix a page than defend it.</p>
<p>Images on articles are AI generated illustrations unless a caption says otherwise. They are not photographs of the event, the person, or the place. Each one is labeled, and the <a href="../image-policy/">image policy</a> explains the rule.</p>
<p>If you want the longer version of how we edit, read the editorial policy. If you want to see what we are watching this month, start with the hubs on the homepage. If you want to send a tip, use the contact form and include a link to where you saw it.</p>'''

EDITORIAL_HTML = '''<p class="by">Last updated 6 December 2026.</p>
<p>This is how Trends Incoming chooses, checks and corrects what it publishes. The site is a US trend desk. The publisher name on the pages is Trends Incoming. This policy applies to trend cards, explainers, guides, category pages and hubs.</p>
<h2>What we publish</h2>
<p>We publish pages about things people are actively trying to understand: a release, a tour, a chart, a sports series, a benefit deadline, a tax figure, a holiday, a viral format. We also publish evergreen guides that explain how to read those pages, because a date without context is not very useful.</p>
<p>We do not publish a page just because a keyword is popular. A topic needs a reason a reader would open it today, and it needs a source we can link. If the only "source" is an unlabeled repost, we wait.</p>
<h2>Sourcing</h2>
<p>Dates, prices, scores, schedules and quotations come from a source we can point to. The order we prefer is simple. Start with the body that owns the fact: the company, the league, the studio, the agency, the court docket, the election office. Then use established news outlets that reported the fact and named where they got it. Social posts are useful as a sign that people are talking, and as a primary source when the person or the company posted the news themselves. They are not a substitute for a figure an agency has published.</p>
<p>Every card and guide should show its links. If we cannot link it, we do not state it as fact. A sentence that starts from a rumor stays labeled as unconfirmed, or it stays off the page.</p>
<h2>Figures that are final, and figures that are not</h2>
<p>Some numbers are final because an agency posted them. Some numbers are estimates from a newsroom, a tracker, or a model. We do not mix those up. A projection is labeled as a projection, with whose estimate it is. A page about a tax year says whether the IRS has posted the figure or whether the page is still waiting. When the final release arrives, we update the page and the updated date.</p>
<p>Rounded figures stay rounded. If a source says "about" or "estimated," we keep that word. We do not turn a range into a single dramatic number.</p>
<h2>What we label</h2>
<p>We label allegations as allegations. We do not write that a person did a thing because a headline implied it. We label early box office figures, tracking numbers and first night reactions as what they are. We say when a show time, a price list, or a streaming date has not been announced. "Not announced yet" is a complete sentence, and we use it.</p>
<p>We also label the limits of a page. A stock note is not a recommendation. A vaccine note is not medical advice. A tax note is not a return. Those pages point at the disclaimer and at the official source.</p>
<h2>Politics</h2>
<p>We cover elections, Congress and courts as news. We do not endorse a candidate, a party, or a ballot measure. We link the document or the official calendar when we describe how voting works, and we send readers to their own state for the rule that applies to them. Polls are snapshots. We do not treat a poll as a result.</p>
<h2>No personal advice</h2>
<p>Nothing on the site is personal financial, investment, tax, legal, medical, or insurance advice. We explain public information and we link the source. What you do with it is your decision. Pages about securities carry a fuller warning, including that the desk may hold positions in names it mentions. That warning is there so a reader does not mistake a news note for a tip.</p>
<h2>Corrections</h2>
<p>If a fact is wrong, we fix the page once we confirm the correction against a reliable source. The updated date changes. If the error was a wrong date, number, or name that changed the meaning, we add a short note on the page saying what changed. We do not scrub the record and hope nobody notices.</p>
<p>Please tell us. Use the <a href="../contact/">contact form</a> or the address on the <a href="../corrections/">corrections policy</a>. Include the page link, what is wrong, and a source for the right information if you have one. We read every message. A correction does not have to be polite to be useful, but we do need enough detail to find the sentence.</p>
<h2>Updates and dates</h2>
<p>Each page shows when it was last updated, and when it was first published if those differ. We update a page when the underlying fact changes, not on a timer for its own sake. A live sports night or a breaking outage may be updated several times. A holiday calendar may not change until the next official schedule.</p>
<p>Old trend cards can stay up, because the point of the site is also a record of what was trending. The date tells you whether you are reading a fresh check or an archive of that week. Guides that track a number, a deadline, or a release are the ones we intend to keep current.</p>
<h2>Independence, ads and affiliate links</h2>
<p>We are not affiliated with the brands, teams, leagues, studios, platforms, or agencies we cover. A link is not an endorsement. Trademarks belong to their owners and appear so you can tell what we are talking about.</p>
<p>The site may show ads, including ads that use cookies, and it may use an affiliate or sponsored link. Advertising does not decide what we cover or how we describe it. We do not take payment to change a story. Cookie choices, including ad cookies, are explained in the <a href="../privacy/#advertising">privacy policy</a> and in the consent banner. The <a href="../advertising-disclosure/">advertising and affiliate disclosure</a> is the longer commercial note. Rejecting cookies on the banner does not turn the journalism off. It turns off the optional storage the banner describes.</p>
<h2>Images</h2>
<p>Article photos are AI generated illustrations unless a caption says otherwise. They are not photos of a real event, and they are not pictures of the people in the story. Every article image carries a small label that says it is AI generated and links to the <a href="../image-policy/">image policy</a>. We do not paste unlicensed photographs into a story.</p>
<h2>Bylines</h2>
<p>The byline on articles is the Trends Incoming team. That is the desk, not a fictional person and not a borrowed expert. We do not attribute a sentence to a reporter we do not have, and we do not describe a personal anecdote as if a named individual on staff lived it. If a quotation appears, it is from the source we link.</p>
<h2>Tips from readers</h2>
<p>Tips are welcome. A useful tip has a link, a date, and a sentence about why it matters. We do not promise to cover every tip. If we do, we still check it against a source we can cite. Sending a tip does not make you a coauthor, and it does not put your name on the page unless you asked for that and we agreed.</p>
<h2>What we will not publish</h2>
<p>We will not publish a fabricated quote, a fabricated statistic, or a number we cannot trace. We will not present a rumor as a settled fact. We will not write a health, money, or legal instruction aimed at one person's situation. We will not scrape another site and call it our reporting. Short quotations for commentary stay short, attributed, and linked.</p>
<h2>How to reach the desk</h2>
<p>Corrections, tips, and partnership notes go through the <a href="../contact/">contact form</a>. The <a href="../about/">about page</a> explains what the site is for in plainer language. The <a href="../terms/">terms</a> and <a href="../disclaimer/">disclaimer</a> are the legal boundaries. This policy is the editorial one.</p>'''

_GSRC = [
("Google Trends: how the data is gathered","https://support.google.com/trends/answer/4365533?hl=en"),
("Wikimedia pageview API notes","https://wikitech.wikimedia.org/wiki/Analytics/AQS/Pageviews"),
]
_TS = [
("Zach Bryan","https://www.zachbryan.com/"),
("FTC: ticket buying tips","https://consumer.ftc.gov/articles/buying-tickets"),
]
_DS = [
("SSA COLA","https://www.ssa.gov/cola/"),
("Medicare open enrollment","https://www.medicare.gov/health-drug-plans/open-enrollment"),
("HealthCare.gov dates","https://www.healthcare.gov/quick-guide/dates-and-deadlines/"),
("OPM federal holidays","https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/"),
]

POSTS[0:0] = [
("how-to-read-a-trend","How to tell a real trend from a one day spike","A practical guide to reading Trends Incoming: what counts as a trend, which sources matter, and how to ignore a spike that will be gone by tomorrow.","internet-culture","","","trends",_GSRC,
_ps(
"A trend is not the same thing as a post that got a lot of likes before lunch. A post can be funny, wrong, or both, and still flood a feed for six hours. A trend, the kind this site is built to track, is a topic that keeps showing up in more than one place, with a reason a stranger would need the facts. This guide is how we tell those apart, and how you can do it without waiting for us.",
"Trends Incoming is a curated desk, not a counter that prints every rising word. The <a href=\"/editorial-policy/\">editorial policy</a> is the rulebook. This page is the field version: what to look at, what to ignore, and when a topic deserves a page instead of a shrug.",
)
+"<h2>Start with the thing people can do</h2>"
+_ps(
"The strongest trends on this site have a verb attached. You can buy the ticket, watch the game, file the form, see the movie, change the clock, or check a price. A topic with a date is easier to verify, because the date either matches the source or it does not. A topic that is only a mood, \"everyone is tired,\" is harder to source and usually does not earn a guide.",
"When we look at a candidate topic, the first question is practical. Will a reader who arrives from search learn the date, the price, the channel, or the status, and will they get a link to the people who actually decided it? If the honest answer is no, a card might still be fair. A long page would be padding.",
)
+"<h2>One spike is not a trend</h2>"
+_ps(
"A single celebrity post, a single game clip, or a single angry thread can dominate a tab for an afternoon. That is a spike. Spikes are real, and we sometimes note them, but they are a bad foundation for a guide. The check is whether the topic shows up again the next day in a second place: a company blog, a league site, a second outlet, a chart, a search tool.",
"Google's own help page for Trends says the numbers are a sample of searches, scaled from 0 to 100 against the peak in the chart you asked for. They are not a head count of people. A line that shoots up and falls back to nothing is a spike. A line that rises and stays high, or rises in several regions, is closer to a trend. We treat that chart as a clue, not as a census. The help page is the right place to read the limits before you quote a number from it.",
"Wikipedia pageviews are the other public clue we use, including on our Trend Data notes. The Wikimedia pageview API counts requests for an article. A page about a tour, a film, or a storm often gets busier when the public gets busier. It misses anything that does not have a Wikipedia article, and it counts curiosity, not approval. We use it as a clock, not as a verdict.",
)
+"<h2>Primary source, then the chorus</h2>"
+_ps(
"Order matters. If Nintendo, the IRS, the league, or the airline has posted the fact, that page outranks a recap. The recap is still useful, because it may explain a detail the press release skipped, and it may be where the conversation actually is. We link both when we have both. We do not link ten recaps that all quote the same press release and call that ten sources.",
"A quotation has to be traceable. If we cannot find the sentence on the page we are citing, it does not go in our piece. Short excerpts are for a reason: a reader should click through. A paraphrase we cannot check is just a rumor with better grammar.",
"Social platforms tell you the topic is alive. They are a weak place to settle a number. A view count on a video changes, a caption can be a joke, and a screenshot can be old. When the fact is a date or a price, we want the page that would be embarrassed if the number were wrong.",
)
+"<h2>Three tests we actually use</h2>"
+_ps(
"First, can we name the source in one line a reader can click? \"Per the league\" is not a source. A link is a source. Second, is there a second home for the fact, or is the entire internet repeating one post? Third, is there anything left to say after the source is linked? If the source is a one line announcement and the rest would be adjectives, we keep the page short and spend the words on how to use the announcement.",
"We also ask what would falsify the item. A release date can slip. A price can be a leak. An injury report can be updated, and we are careful with health details about named people in the first place. If the page cannot survive the next official update, it should say what is still open.",
)
+"<h2>What we leave out on purpose</h2>"
+_ps(
"We leave out rumors we cannot anchor. We leave out engagement numbers we did not read on a cited page. We leave out advice that pretends to know your money, your health, or your vote. We leave out fake certainty. \"Everyone is talking about this\" is not a finding. \"Here is the post, here is the company page, here is what is still missing\" is a finding.",
"We also leave out other people's lives when the story does not need them. A trend about a show does not need a stranger's medical history. A trend about a game does not need a pile of insults from a comment thread. The <a href=\"/about/\">about page</a> describes that scope in plain language.",
)
+"<h2>How to use this site while you check</h2>"
+_ps(
"Read the date at the top of the page before you read the bold sentence. If the topic is a price, a deadline, or a score, open one source link before you repeat the number. If the page says a figure is a projection, do not drop the word when you retell it. If you think we are wrong, the <a href=\"/contact/\">contact form</a> is faster than a quote tweet, and the corrections policy says what we do next.",
"The cards on the homepage are the spike detector. The guides are the pages that should still help next week. If you only have a minute, use the card. If you have to make a plan, use the guide and then the source.",
)
+"<h2>A last filter</h2>"
+_ps(
"Ask what you would tell a friend who has not seen the feed. If the answer is a date, a name, a channel, and a link, you have a trend worth keeping. If the answer is \"you had to be there at 11 a.m.,\" you have a spike. Both can be entertaining. Only one of them belongs in a guide we expect someone to find in search a month from now.",
"That is the whole method. It is slower than reposting. It is also the reason a page on this site has a source list instead of a vibe.",
)
),
("how-ticket-onsales-work","How concert and sports ticket sales actually work","Presales, local time, official sellers and what to do when a show looks sold out. A plain guide, with the Zach Bryan 2027 stadium tour as the worked example.","music","","","tickets",_TS,
_ps(
"Ticket pages on the internet are a mess of clocks. One post says 10 a.m. Another says the presale was yesterday. A third is a reseller with a price that has nothing to do with the seat. This guide is the version we wish every tour page started with: what the stages are, whose clock matters, and how to avoid paying a stranger for a promise.",
"It is general information about how onsales are usually structured in the United States, plus one worked example from our own <a href=\"/music/zach-bryan-2027-tour-tickets/\">Zach Bryan 2027 tour guide</a>. It is not a promise that any show still has seats, and it is not an instruction to buy anything.",
)
+"<h2>The usual order of a sale</h2>"
+_ps(
"Big tours often open in layers. An artist or fan presale comes first, sometimes with a code that was sent to people who registered. A venue or local presale can follow, aimed at people near the building. The general on sale is the one without a special code, on the seller the tour names. Not every tour uses every layer. If the artist does not list a layer, do not invent one from a fan account.",
"On the Zach Bryan stadium run, the artist presale was Wednesday, October 21, 2026, the local presale was Thursday, October 22, and the general on sale was Friday, October 23, at 10 a.m. in the stadium's own time zone, through ZachBryan.com. That pattern is a clean example because the tour published the sequence. Your show may not match it. Read the page that belongs to the artist, not a copy of this paragraph with the names swapped.",
)
+"<h2>Whose 10 a.m. is it</h2>"
+_ps(
"\"10 a.m. local\" means the clock on the wall at the venue, not the clock on your phone if you live in another zone. A show in Seattle and a show in New York do not go on sale at the same minute just because both say 10 a.m. If you are buying for a friend in another zone, convert before you sit down. Refreshing at the wrong hour is how people miss the face value window and then blame the website.",
"Our tour guide includes a zone table for that reason. Eastern, Central, Mountain and Pacific do not share a button. Arizona is its own footnote in the fall because it does not move with daylight saving the way its neighbors do. If a page does not mention the zone, look up the venue's city before you guess.",
)
+"<h2>The seller is part of the fact</h2>"
+_ps(
"The official seller is whoever the artist or the venue sends you to. On a US stadium tour that is often Ticketmaster, AXS, or SeatGeek, and it can differ by building. The Zach Bryan onsale pointed buyers to ZachBryan.com so the link could hand off to the right seller for that date. In Australia, the same tour sold through AXS, with Frontier Touring listing the dates. A different country can mean a different seller and a different currency. Canadian stops on that tour were priced in Canadian dollars.",
"Sign in to the seller before the clock hits, with the payment method already stored if you are comfortable doing that. The minutes after an on sale starts are a bad time to reset a password. If the artist page and a random shop disagree about who the seller is, trust the artist page.",
)
+"<h2>Codes, caps and the fine print you already agreed to</h2>"
+_ps(
"A presale code is not a ticket. It is permission to shop early, and it can be limited to a number of seats. The Zach Bryan FAQ we cited said presale codes allowed up to eight tickets a show. That cap is a fact about that tour, not a law of tickets. Your tour's FAQ is the one that counts.",
"Many onsales are final sale. The same FAQ said North American sales on that tour were final, with no refunds or exchanges. Read that line before you buy for a date you are not sure you can attend. A refund policy is not something a fan account can grant you after the fact.",
"Face value prices are often missing from the announcement and present only at checkout. If a guide says there is no public price list, that is a finding, not a tease. Do not trust a blog that invents a range to fill the gap.",
)
+"<h2>When the map says sold out</h2>"
+_ps(
"Sold out at the original seller does not always mean every seat is gone forever. Holds get released. The seller may post more seats. A verified resale market run by that same seller is a different product from a stranger in your messages. The Federal Trade Commission publishes plain language ticket buying tips, including a warning about offers that pressure you to pay in ways you cannot reverse. Read that page before you answer a \"I have two seats, send a wire\" note. We are not quoting it line by line here because the FTC page can change, and you should read it there.",
"A useful personal rule: if you cannot get the ticket from a seller you reached through the artist's or the venue's site, slow down. A price that is far above face value is a choice, not an emergency. A seller who will only take a gift card or a transfer to a person is a reason to close the tab.",
)
+"<h2>What a good ticket guide includes</h2>"
+_ps(
"Date, building, city, openers if they have been named, the sale time with a zone, the seller, and an honest list of what is still missing. Show time and door time are often announced later than the on sale. Bag rules and parking live on the venue site and change. A guide that pretends to know the set time six months out is guessing.",
"Openers can differ by leg. On the 2027 Zach Bryan run, spring dates listed John Fogerty and Fey Fili, summer dates listed Ryan Bingham and The Texas Gentlemen plus Gabriella Rose, and Australia listed Vance Joy and Emma Ogier. That is why a single \"who is opening\" sentence for a whole tour is sloppy. Ask which date.",
)
+"<h2>Sports tickets are the same machinery</h2>"
+_ps(
"A playoff onsale and a concert onsale share the clock problem and the seller problem. The league or the team site is the primary source for the opponent, the time, and the channel. A secondary market is not the place to learn the tip time. Our sports guides, such as the NBA where to watch pages, separate \"when it is on\" from \"how to buy a seat.\" Keep that split in your own notes. A national TV listing does not mean the building has seats, and a sold out building does not change the channel.",
)
+"<h2>What we will not do in a ticket story</h2>"
+_ps(
"We will not invent a price. We will not tell you a show will sell out. We will not rank resellers. We will not tell you to buy now. The desk can hold the same curiosity you have and still refuse to turn it into a command. If a fact on our tour guide goes stale, the updated date should move, and you can <a href=\"/contact/\">tell us</a> if it does not.",
"Use the artist site for the button. Use a guide like this for the clock. Use the FTC's ticket page before you pay anyone you cannot identify. That is the whole routine.",
)
),
("household-deadline-calendar","A household calendar for benefits, taxes and holidays","How to line up Medicare, HealthCare.gov, Social Security, FAFSA, IRS figures and federal holidays without mixing up programs that only share a season.","money","","","deadlines",_DS,
_ps(
"Every fall the same pile of dates lands on people who are not tax lawyers and do not want to become one. Medicare has a window. The HealthCare.gov marketplace has a different window. Social Security posts a cost of living adjustment. The IRS posts figures for the next tax year. Schools talk about the FAFSA. The federal holiday list decides which Mondays are quiet. None of these are the same program. Mixing them up is how a household misses the date that actually applied.",
"This page is a map of the dates Trends Incoming already tracks, with the source each one comes from. It is general information, not tax, insurance, or enrollment advice. Your state, your plan, and your employer can add a rule this page does not know. When a number matters to your paperwork, open the agency link, not just our sentence.",
)
+"<h2>Two enrollments that share a season and nothing else</h2>"
+_ps(
"Medicare open enrollment and the HealthCare.gov marketplace are different programs. People mix them up because both use the word enrollment and both happen in the fall.",
"Medicare's open enrollment, for Medicare Advantage and Part D drug plans, ran from October 15 to December 7, 2026, for coverage that starts January 1, 2027. That is the window on Medicare.gov. It is not the window for people shopping on the Affordable Care Act marketplace.",
"HealthCare.gov's open enrollment for 2027 coverage started November 1, 2026 and ran through January 15, 2027. December 15, 2026 was the deadline on that calendar for coverage that starts January 1. People who signed up from December 16 through January 15 were looking at a February 1 start, which is how the federal marketplace described the split. Some states run their own marketplaces and can set different dates. Medicaid and CHIP are not limited to that window.",
"If you are not sure which door is yours, do not guess from a headline that says \"open enrollment.\" Ask which program the sentence is about, then use that program's site. Our <a href=\"/money/medicare-open-enrollment-2027/\">Medicare open enrollment guide</a> and our <a href=\"/money/open-enrollment-2027/\">HealthCare.gov dates</a> are written as separate pages on purpose.",
)
+"<h2>Social Security and the Medicare premium are linked, not identical</h2>"
+_ps(
"The Social Security Administration posted a 3.6 percent cost of living adjustment for 2027. That figure lives on SSA's COLA page, which is the right citation, not a cable chyron. The raise does not arrive as a mystery bonus. It shows up in the monthly benefit, and the payment calendar still depends on which day of the month you are paid. Our <a href=\"/money/social-security-2027/\">Social Security 2027 page</a> is the explainer we keep next to the SSA link.",
"The Medicare Part B premium is a different announcement, from the Centers for Medicare and Medicaid Services. For 2027 the standard premium on our tracker is $209.40 a month, up from $202.90, from the CMS release dated November 17, 2026. A higher benefit and a higher premium can land in the same season. They are not the same decision, and one does not cancel the other. Read both pages before you assume the COLA is \"what you will see.\"",
"Part D, the drug benefit, has its own figures. Our <a href=\"/money/medicare-part-d-out-of-pocket-cap-2027/\">Part D page</a> records a $2,400 out of pocket threshold and a $700 standard deductible for 2027, from the CMS rate material cited there. Those are not Part B numbers. If a chart on social media blends them into one \"Medicare costs this much\" line, split them back apart.",
)
+"<h2>Tax figures, only after the IRS posts them</h2>"
+_ps(
"The IRS posts inflation adjustments in news releases and revenue procedures. Until that document exists, a number is an estimate, and a careful page says whose estimate. After it exists, we retire the guess.",
"For 2027, the pages on this site that cite the IRS directly include the standard deduction ($16,600 single, $33,200 married filing jointly, $24,925 head of household, from the release we cite on that guide), the 401(k) employee deferral of $25,500 and the IRA limit of $7,500 (IR-2026-136, November 12, 2026), HSA limits of $4,500 self only and $9,000 family, and the gift and estate figures in IR-2026-133, including a $20,000 annual gift exclusion and a $15,480,000 estate tax exemption. Those sentences are summaries. The <a href=\"/money/2027-tax-numbers/\">2027 numbers tracker</a> is where we keep the citation next to the figure. If you are filing, the IRS document beats our table.",
"A mileage rate, a bracket, and a deduction are different tools. Do not lift one number into a conversation about another. The tracker exists so you can see which release each row came from.",
)
+"<h2>FAFSA is a school calendar, not a tax calendar</h2>"
+_ps(
"The 2027 to 2028 FAFSA is its own clock. The Education Department's launch notes, which we cite on the <a href=\"/money/fafsa-deadlines/\">FAFSA page</a>, put the form's opening in the week of September 23 to 24, 2026, with a federal deadline of June 30, 2028. States and campuses can set earlier deadlines, and some aid is first come. A federal deadline is the last door, not the smart door. If a student is in your house, the campus financial aid page outranks a national roundup, including ours.",
)
+"<h2>Federal holidays are a work calendar, not a store calendar</h2>"
+_ps(
"The Office of Personnel Management publishes the federal holiday schedule. It binds federal employees. It does not automatically close your bank, your school, or your grocery store, though many of them follow it. For the rest of 2026, OPM's list has Veterans Day on Wednesday, November 11, Thanksgiving on Thursday, November 26, and Christmas on Friday, December 25. Thanksgiving 2027 falls on Thursday, November 25. Our <a href=\"/blog/federal-holidays-2026-2027-list/\">holiday list</a> and the <a href=\"/blog/thanksgiving-2026-black-friday-cyber-monday-dates/\">Thanksgiving week page</a> spell out the retail days that are not federal holidays: Black Friday, Small Business Saturday, Cyber Monday, Giving Tuesday. Those move because Thanksgiving moves. They are not extra days off in the statute.",
"When a holiday lands on a weekend, OPM's observed day can be the Friday before or the Monday after. That is why a guide has to say \"observed\" instead of repeating the calendar date of the holiday itself. Read the row, not the headline.",
)
+"<h2>How to keep one list on the fridge</h2>"
+_ps(
"Write the program name next to the date. \"December 7, Medicare plans\" is useful. \"December 7, enrollment\" is how you miss the marketplace date that is not December 7. Add the source in four letters if you want to be fussy: SSA, CMS, IRS, OPM, FSA. When two dates collide, the one with your name on the account wins. A national average is not your premium.",
"Check the updated line on our guide, then click the agency. Agencies revise pages. We revise ours when we see the revision. The gap between those two moments is why the link is on the page.",
"If a figure here disagrees with the PDF you downloaded from the agency this morning, believe the PDF and <a href=\"/contact/\">tell us</a>. The corrections policy is how that note becomes a change, not a comment that sits forever.",
)
+"<h2>What this calendar will not do</h2>"
+_ps(
"It will not tell you which plan to pick, how much to withhold, or whether to file early. It will not guess a state deadline we have not opened. It will not treat a television segment as a substitute for Medicare.gov or IRS.gov. The job is smaller and more useful: keep the programs from blurring together, and keep each number next to the office that published it.",
"Start with the program you actually use. Open that one guide. Open that one official page. Then put the date where you will see it before the window closes. The rest of the pile can wait its turn.",
)
),
]

FAQ["how-to-read-a-trend"] = [
("What is the difference between a spike and a trend?","A spike is attention that flares in one place and fades. A trend keeps showing up across sources, usually with a date or a fact a reader can check."),
("Are Google Trends numbers a count of searches?","No. Google says Trends scores are scaled from 0 to 100 against the peak of the chart you requested. They are a sample, not a census."),
("Where does Trends Incoming explain its rules?","On the editorial policy page, with a shorter version on the about page."),
]
FAQ["how-ticket-onsales-work"] = [
("What does 10 a.m. local mean for a ticket sale?","It means 10 a.m. in the time zone of the venue, not necessarily 10 a.m. where you live."),
("Where should I start when I want face value tickets?","On the artist's or team's own site, which should hand you to the seller for that date."),
("Does a sold out map mean there is no safe way to buy?","Seats can be released later, and the original seller may run a verified resale. A person who will only take a wire or a gift card is a reason to stop."),
]
FAQ["household-deadline-calendar"] = [
("Is Medicare open enrollment the same as HealthCare.gov open enrollment?","No. They are different programs with different dates. Medicare's fall window and the marketplace window should not be treated as one deadline."),
("Where do 2027 tax figures on this site come from?","From IRS releases cited on the 2027 numbers tracker. If the IRS page and our table ever disagree, use the IRS page."),
("Do federal holidays close every store?","No. The OPM list is the federal employee schedule. Private employers, schools and stores set their own calendars."),
]

exec(open('content_pages.py').read())
