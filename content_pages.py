# Unique desk notes for templated or thin pages. Exec'd from content_quality.py.
# No em dashes, en dashes, or spaced hyphens. No new statistics.

def _n(words):
    return len(re.findall(r"[A-Za-z0-9']+", re.sub(r"<[^>]+>", " ", words)))

def D(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)

EXPAND["politics/"] = "<h2>How to read this section</h2>"+D(
"Politics on Trends Incoming is a calendar and a stack of documents, not a cheering section. The pages in this category cover elections, Congress, and the courts when those stories are what people are searching. We do not endorse a candidate, a party, or a measure. If a page describes how an election works, it should send you to a government site for the rule that applies where you live, because states do not share one set of deadlines.",
"A useful politics card answers a narrow question. What is on the ballot. What day it is. What a bill actually funds. What a court agreed to hear. It does not tell you who ought to win, and it does not treat a poll as a result. Polls are snapshots of the people who were asked, in the window when they were asked. We say that on the page when we cite one.",
"When two outlets disagree about a quote or a vote count, we would rather link both and describe the disagreement than sand it into one smooth sentence. Allegations stay labeled as allegations. A hearing is not a verdict. A press conference is not a statute. If you only have time for one click, make it the government page named on the card, then come back for the context.",
"The nonpartisan line at the top of this category is the assignment, not a slogan. Tips and corrections go through the contact form. If we got a date wrong, say which date and which source has the right one.",
)
EXPAND["world/"] = "<h2>How we handle news from outside the United States</h2>"+D(
"World pages are for stories people in the US are suddenly trying to follow: a conflict that moves a price, an election result readers are comparing, a disaster with a death toll that is still being revised. Distance makes rumors travel faster. Our rule is to name the wire or the outlet on the sentence that carries the number, and to update the page when that outlet updates the number.",
"We do not pretend to have a correspondent in every city. The desk reads the same public reports you can open. That is a limit, and it belongs in the open. What we can do is keep the sequence straight: what was confirmed by whom, what is still described as an allegation, and which earlier sentence on our page is now out of date.",
"Casualty figures and damage claims change by the hour. If a page quotes a count, look at the updated line and at the source before you repeat it. We would rather be a day behind a careful account than an hour ahead of a rumor. Maps, videos, and social posts can show that something happened. They are a weak way to settle a number.",
"If you live in the country we are writing about and a detail is wrong, tell us. Local knowledge plus a link is the most useful correction we get.",
)
EXPAND["business/"] = "<h2>Earnings, deals, and what we will not imply</h2>"+D(
"Business coverage here is about events that hit a feed: an earnings release, a merger rumor that a bank put in a note, a company cutting its own outlook. The point of the page is to say what the company or the filing actually stated, and what the stock did that day according to the source we link. It is not a view on whether you should own the shares.",
"A deal that is \"reported\" or \"discussed\" is not a deal that has closed. We keep those verbs. A price target from one desk is one desk. When we mention it, we say whose note it was. We do not average a handful of notes into a false consensus.",
"Read the disclaimer on finance pages before you treat a paragraph as a plan. The desk may hold positions in names it mentions. That sentence is there so a news note is not mistaken for a recommendation. The primary document, when one exists, is the company release or the SEC filing. News stories come second.",
"If a figure on a card was the after hours move and the regular session reversed it, the updated date should move. Send the page link if we are still showing yesterday's verb.",
)
EXPAND["pop-culture/"] = "<h2>What belongs in pop culture here</h2>"+D(
"This section is the part of the culture that has a date on it. A costume ranking tied to Halloween, a parade with a start time, a red carpet, a reunion people are planning around. We are less interested in a vague mood than in the list, the broadcast, or the search term a reader can check.",
"Two lists can both be \"true\" and still disagree, because they measure different things. A survey of what people say they will wear is not the same as a ranking of searches that are rising fastest. When we put those side by side, the page should say which is which. Google's Frightgeist and a retail association survey are not substitutes for each other. We link them so you can see the method.",
"Pop culture moves faster than a tax table and goes stale faster too. A costume list from early October is a bad guide on October 30. Look at the updated line. If the event has a ticket or a start time, that fact should come from the organizer, not from a reply under a trailer.",
"We do not rank your taste. We describe what is being searched, watched, or scheduled, and we send you to the source that made the list.",
)
EXPAND["music/"] = "<h2>Charts, tours, and release days</h2>"+D(
"Music pages here answer questions with a deadline. When do tickets go on sale. When do nominations drop. What is on the chart this week, according to the chart publisher we link. A song can be everywhere on your phone and still not be the story if there is no fact to check. We look for the fact.",
"Charts are owned by the people who compile them. We do not invent a rank, and we do not treat a fan vote as the Hot 100. If we say a record debuted at a number, the citation is the chart or the outlet that published the chart news. The next week can move the song. The page date tells you which week we mean.",
"Tours get their own care because the clock is local and the seller can change by building. The long version of that is our guide to how ticket sales work, and the worked example is the Zach Bryan stadium run, which now lives on one page instead of a stack of near duplicate city pages. If you followed an old city link, it should land on that guide.",
"A remix, a video, and a late night performance are different artifacts. Say which one you mean. The label's release note is the cleanest source for the day a song actually came out.",
)
EXPAND["tv-streaming/"] = "<h2>Where to watch, without the guesswork</h2>"+D(
"A streaming page is only useful if it names the service, the date, and whether the episodes arrived all at once or on a weekly clock. \"Streaming now\" is not a location. Peacock, Disney+, Netflix, and a broadcast network are not interchangeable, and a show can leave one of them on a date the last article did not mention.",
"We pull premiere dates from the service or the network when we can, and from a trade publication when the service has not posted a page. Episode titles, ratings, and reviews are labeled as what they are. A Rotten Tomatoes score is a snapshot. We date it. It will move.",
"Holiday programming, a Marvel series, and a New Year's Eve broadcast can share this category and still need different facts. A parade or a ball drop has a start time in Eastern and a different clock in every other zone. A binge has a drop time. Do not mix those sentences.",
"If a page says a season is on one service, check that service before you cancel another. Availability is a contract, and contracts end. The link on our page is the check, not a lifetime promise.",
)
EXPAND["movies/"] = "<h2>Release dates, tickets, and the box office weekend</h2>"+D(
"Movie pages here are built around a decision: when it opens, where you buy a seat, how long it runs, and what the weekend numbers were according to the outlet that published them. A trailer is a marketing object. The release is the fact. We try not to confuse the two.",
"Opening weekends are estimates until the studios and the tracking services settle them. Early paragraphs on a Sunday morning can be wrong by Monday. If we quote a gross, we name who estimated it and we expect the page to be updated if the official weekend chart differs. A per screen average is not the same as a total. A limited opening is not a wide one.",
"Runtime and rating sometimes appear on a ticketing site before the studio prints them on a poster. When that happens we say the listing is the source, not that the studio has confirmed every minute. \"Not officially confirmed\" is allowed to stand.",
"Watch order guides, like the one we keep for the Hunger Games films, are only helpful if the streaming home is dated. Films move between services. Recheck the service before movie night, and treat our table as a map from the week it was written.",
)
EXPAND["gaming/"] = "<h2>Release dates without the rumor layer</h2>"+D(
"Gaming coverage on this site sticks to what the publisher has said. A date, a price, a platform, a preload window. Leaks and \"trust me\" posts are how readers get burned, so they do not become sentences on our guides unless we can point at the company that would have to retract them.",
"November piles up on purpose in the way publishers schedule big games. A Zelda hardware drop, an Ocarina remake, and GTA VI can land in the same month and still be three different purchases. The pages should not blur into one \"buy everything\" note. Each guide says what is in the box and what is sold separately. The Zelda console does not include the remake. GTA's physical box, on the facts Rockstar and Take-Two have posted, is a download code. Those are the kinds of details that save people money, and they have to stay attached to the source.",
"Player counts and review scores change. If we cite a Steam peak, the chart is the source and the day is part of the sentence. An invite only game is not a game you can walk into a store and buy. Say so.",
"The Game Awards and a release date are related and not the same. Eligibility cutoffs live on the show's own rules. We link them instead of paraphrasing from memory.",
)
EXPAND["sports/"] = "<h2>How to follow a series without living in the thread</h2>"+D(
"Sports pages here are built for the person who wants the time, the channel, and the score, in that order. A national broadcast and a local blackout are different problems. Our where to watch guides separate the network schedule from the rumor about who is injured. Health details about a named player stay tied to the team or the league report, and they stay short.",
"A best of seven is not over when a team leads. We keep a series page and we update game notes, rather than asking you to reconstruct the series from five separate posts. When a one night recap is short, it should still point at the hub that has the schedule. FOX, ESPN, NBC, Prime Video, and a league app are not the same click. The page should say which one has that game.",
"Standings and series scores go stale overnight. Read the updated line before you quote a lead. If we say a team has never won a title, that is a historical claim and it should survive a look at the league site. If we are wrong, it is a correction, not a quibble.",
"We do not pick winners. A preview can explain why a matchup is being talked about. It cannot know the game.",
)
EXPAND["tech-ai/"] = "<h2>Models, outages, and security notes</h2>"+D(
"Tech pages have to survive contact with the company's own blog. A model launch, a price per million tokens, an outage, a security note: the primary source is the company that shipped it, then a newsroom that covered it. We do not review a model we have not described from those sources, and we do not invent benchmark numbers.",
"Prices for API models change on a schedule the company sets. If a page says a promotional rate lasts through a date, that date is the whole story. After it, the older sentence is wrong. Check the date at the top.",
"An outage at a cloud provider and a problem inside one app are not the same incident. If a bank's app fails because a region lost power, the page should say what the company said about customer data, and it should not upgrade a vague status post into a breach. Security writeups on this site stay with what the company has confirmed and what the reporting adds, clearly separated.",
"Open weight models and closed frontier models are different products. A page that treats them as one race is allowed to say they are both in the news. It is not allowed to claim they are the same license.",
)
EXPAND["fashion-beauty/"] = "<h2>Shows, trends, and who actually said it</h2>"+D(
"Fashion pages here are about a show you can watch or a trend report you can open. A runway livestream has a time and a channel. A beauty report from a platform has a method, even if the method is \"what people searched.\" We name that, because a magazine list and a search list answer different questions.",
"The Victoria's Secret show is a useful example of the job. The facts that matter are the start time, the city, the performers the brand listed, and where the stream is free. Casting rumors that are not on the brand's list stay off the page or stay labeled. A price attached to a piece of jewelry on a runway should come from the publication that reported the maker's figure, not from a caption.",
"Hair and makeup trends are descriptive. We are not telling you to dye anything. If a look is \"everywhere,\" the evidence is the report or the runway we link, not our adjective.",
"Beauty advice that sounds medical does not belong here. A trend note is not a clinic.",
)
EXPAND["food/"] = "<h2>Limited menu drops, read like a label</h2>"+D(
"Food pages on this site are about items with a start date, a price, and a place you can actually look them up. A collaboration between a chain and a bakery, a holiday donut, a wing flavor: the chain's own release is the source for what is in it and what it costs. A review is a separate thing, and it should be labeled as someone's taste.",
"National availability is a claim. If the company says nationwide, we can repeat that and link it. If fans in one city say they cannot find it, that is a local report, not a retraction, until the company says the rollout is partial. We do not turn a single store check into a national fact.",
"Prices move with the city and with later promotions. The number on our page is the number in the source on the day we cited. It is not a quote you can take to the register months later. Look at the date.",
"We are not dietitians. A page can say what the item is. It should not tell you it fits your kitchen or your health. Whether it is \"worth it\" is a joke we can make and a verdict we should not pretend to settle.",
)
EXPAND["memes-viral/"] = "<h2>A format is not a fact about a person</h2>"+D(
"Viral pages are about a format: a dance, a costume gag, a caption people are copying. The useful description says what you do, what sound is attached, and where the earliest clear examples showed up, with a link. The useless description is \"everyone is doing this\" with no example.",
"Counts of views go stale and get inflated in reposts. If we cite a view count, it is tied to the report that published it and the day we saw it. We do not add a new number because a video feels big. A format can be huge and still be a bad thing to force onto a stranger. We describe the trend. We do not dare you.",
"Some viral posts are cruel. We do not need to reproduce the cruelty to explain that a format exists. A dance count and a pile of insults are not the same story. We keep the first when it is what people are searching, and we leave the second out.",
"These pages age in days, not seasons. If you land here from a search next month, believe the date stamp. The sound may already be gone.",
)
EXPAND["shopping/"] = "<h2>Deals with a date range, not a vibe</h2>"+D(
"Shopping pages are calendars. Black Friday is a Friday. A gift card bonus has a buy window and a redeem window, and they are not the same. A store hour guide is useless if it does not say which chain and which day. We write those as tables for that reason.",
"A national ad is not a promise that your store has stock. The company page and the store locator outrank a roundup, including ours. When we compare meal bundles or gift card offers, the price should be the one in the retailer's own materials, and the page should say if a deal is online only or in a club warehouse.",
"We do not rank \"best gifts\" from a sponsor list. If a link is an affiliate link, the disclosure says so. Most of the shopping links on the site are ordinary citations to a retailer or a news story about a retailer. Do not assume a mention is an ad. Check the disclosure if money is involved.",
"Holiday timing changes with Thanksgiving. If you are planning a week off, start from the federal holiday date and then read the store's own hours. Those are different documents.",
)
EXPAND["finance/"] = "<h2>Read this category with the disclaimer open</h2>"+D(
"Finance pages are news about prices and filings. They are not a portfolio. A stock can be \"trending\" because it fell, because it reports earnings tonight, or because a product was certified. None of those is a recommendation to buy or sell. The disclaimer on these pages says the desk may hold positions. Believe that sentence.",
"Numbers need a session. A close, an after hours print, and a midday move are different facts. We try to say which one a source reported. Percentages without a day attached are how people lose the plot. If the page says \"as of\" a date, that date is part of the fact.",
"Earnings calendars come from the company or from a market calendar we link. We do not predict the quarter. If we mention what analysts expected, we say it was an expectation and we cite the source of that expectation. A beat or a miss is a comparison to that figure, not a moral judgment.",
"If you want advice, this is the wrong site. If you want the document and the day's move, with the link, you are in the right section. Then go read the filing.",
)
EXPAND["news/"] = "<h2>What counts as news on a trends site</h2>"+D(
"The news category is for items with a clock and a public source: an enrollment window, a storm, a certification, a launch. It overlaps the other sections on purpose. A Medicare date is news and it is also a money guide. We file it where a reader is most likely to look, and we link the rest.",
"A news card should be replaceable by the source. If our sentence cannot point at a document, a release, or a named outlet with a reporter on it, it is not ready. Breaking news is where the desk is most likely to be wrong, because the first number moves. The updated line is the correction in miniature. Read it.",
"We do not write crime blotters for sport, and we do not add graphic detail a reader does not need in order to understand what happened. When a story involves allegations, the word stays on the page. When a story involves official instructions, like a weather warning, we send you to the agency and we tell you our page is not the warning.",
"The archive can stay up after the event. The date tells you it is an archive.",
)
EXPAND["science/"] = "<h2>Agencies first</h2>"+D(
"Science pages here are mostly public events: a launch, a clock change, a mission timeline an agency posted. The agency site is the source. A news recap is the explainer. We do not add a wonder adjective in place of the date.",
"Daylight saving is a good example of a \"science\" page that is really a rule. The time it happens, the date it returns, and who published the rule belong in the first paragraph. Phone clocks usually update on their own. The page should still say when, because alarms and shifts are how people get surprised. We cite NIST for the US change we have covered, and we do not freelance a date for a country we have not checked.",
"Spaceflight dates slip. A launch window is not a launch. If a mission page gives an arrival year, that year is a plan. We keep the verb \"planned\" until the agency says the thing happened.",
"We do not explain your health in this section. A study in the news is not a personal instruction. If we ever cover one, it will say what the paper claimed and where to read it, and it will stop there.",
)
EXPAND["travel/"] = "<h2>Flights, certifications, and the page that can change overnight</h2>"+D(
"Travel pages are for disruptions and hardware news a traveler might actually use. A region where airlines have paused flights. A jet that just received a certification. The useful sentence names the airline or the regulator and tells you to check your own booking, because a roundup cannot see your ticket.",
"We do not monitor every airport. If a page says carriers suspended service after a security event, the list is the list in the source we cited that day. Airlines restart on their own schedule. The page date matters more here than in almost any other category. If you are traveling, the airline's app is the status. We are the context.",
"Aircraft certification is a regulatory fact. The FAA's own notice is the source for what was certified and when. A manufacturer's release can add the seat count and the customer. Delivery dates are plans until a plane is handed over. We keep those words apart.",
"Nothing here is a safety instruction. Follow the airline and the local authorities. Our job is to point at them and to say what they had said at the time we updated.",
)
EXPAND["celebrities/"] = "<h2>Public events, not private lives</h2>"+D(
"Celebrity pages cover things that happened in public and that people are searching: a performance, an engagement announced by the people involved, a red carpet, a show. We are not a rumor mill. A blind item is not a story. A photograph at an event is a better start than a \"source says\" with no source.",
"Names are easy to get wrong, and a wrong name is a correction, not a style choice. We match the spelling to the outlet or the public post we cite. Relationships are described the way the people or the report described them. We do not diagnose anyone, and we do not repeat clinical claims about a stranger for color.",
"A wedding, a proposal, and a performance are different events. Say which one the link supports. If the only confirmation is a nightclub video, the page should sound like that, not like a wire story with three documents behind it.",
"If you are the person on the page and a fact is wrong, use the contact form. That path exists for this exact case, and it is described on the corrections policy.",
)
EXPAND["internet-culture/"] = "<h2>Formats, searches, and the weekly churn</h2>"+D(
"Internet culture on this site means a repeatable format: a caption, a review gimmick, a way of filming. The long guide on how to tell a trend from a one day spike is the method. This category is the notebook.",
"A format is describable. You can tell a friend the steps. A mood is not. We prefer the first. When a report counts videos or names a sound, we cite the report and we do not add a rounder, bigger number of our own. Platforms change counts. Our sentence should still be true if the count moves, because it names the source and the day.",
"Attribution matters even for jokes. If a sound belongs to a songwriter, the trend note should not imply the meme invented the song. Link the tracker or the artist. Readers arrive from search trying to find the original, not another paraphrase.",
"These pages expire. A format that dominated a weekend can be unreadable a month later. The date stamp is the warning label. Use the method guide if you want the part that stays true.",
)
EXPAND["relationships/"] = "<h2>What the dating app numbers mean, and what they do not</h2>"+D(
"Relationship pages here are about products and public research, not about your relationship. When we say one app's paying users moved and another's did not, that sentence comes from a company report or a news story about that report. It is not a recommendation to download anything, and it is not a comment on anyone's personal life.",
"App fatigue is a phrase people use, and it only belongs on a page if we can point at who measured what. A reviewer saying singles want fewer swipes is a review. A company filing is a filing. We keep the labels. Surveys of users are not the same as revenue.",
"We do not give dating advice, and we do not rank people. Safety questions belong to the app's own policy and, when something has gone wrong, to local authorities. A trends page is the wrong tool for that.",
"If a statistic on a card is from a quarter, say the quarter. Next quarter can reverse the sentence. The updated line is how you know we have not looked again.",
)
EXPAND["health/"] = "<h2>Seasonal information, not a clinic</h2>"+D(
"Health pages on Trends Incoming are general notes about public guidance, mostly seasonal vaccines and the agencies that publish the schedule. They are not medical advice, not a diagnosis, and not a reason to skip a clinician. The author note and the line at the top of a health page exist because this topic can hurt people when it is sloppy.",
"The CDC page is the source for who the agency says should get a flu shot and when. We can summarize that and link it. We cannot know your history. Shared clinical decision making, which is how some COVID guidance has been framed, is a phrase with a specific meaning. We do not flatten it into \"everyone\" or \"no one.\"",
"Ages, doses, and products change with the season's official bulletin. If you are reading this in a later month, open the agency link before you act. Our sentence is a pointer with a date on it.",
"We do not cover individual medical crises for color, and we do not repeat graphic details. A public health calendar is the job. Your clinician is the other job, and we are not them.",
)
EXPAND["money/"] = "<h2>Benefits and taxes, kept in separate piles</h2>"+D(
"Money pages are where the practical deadlines live: Social Security, Medicare, marketplace enrollment, FAFSA, IRS inflation adjustments, gas prices. The long map of those dates is our household calendar guide. This category is the shelf those guides sit on.",
"The mistake we most want to prevent is blending programs that share a season. Medicare open enrollment is not HealthCare.gov. A COLA is not a Part B premium. An HSA limit is not a standard deduction. Each page should say the agency in the first screen. If it does not, it is not finished.",
"Every figure is informational. It is not a tax return and not a plan choice. IRMAA, subsidies, and state supplements can change what you personally pay. We do not calculate that for you. We show the published base figure and the link.",
"Gas prices are a different kind of money story. They move because of oil, and the national average is not your corner station. AAA and the EIA are the citations we use. Check the day. Then check the sign at the station, which is the only price that applies to your tank.",
)
EXPAND["cars/"] = "<h2>Concepts, recalls, and the VIN lookup</h2>"+D(
"Car pages split into two jobs. One is a vehicle the company just showed, with what is known and what is not: power, price, and production can all be unannounced on the day of a concept. We say unannounced rather than filling the blank. The other job is a recall, where the only responsible next step is the NHTSA lookup for a specific VIN. A headline count of vehicles is not your car. The lookup is your car.",
"We cite the manufacturer for the product and NHTSA or the company recall notice for the defect. A blog that restates the recall is not a better source than the notice. We link the notice.",
"Range, horsepower, and price are easy to invent and easy to get wrong. If they are not in the press kit, they are not on our page. A concept shown on a pier is not a car you can order. The verb stays \"shown\" until there is an order page.",
"Nothing here is mechanical advice. If a warning light is on, the manual and the dealer beat a trends article.",
)
EXPAND["home/"] = "<h2>Seasonal stuff people are actually buying</h2>"+D(
"Home, on this site, means the objects and rituals that show up every fall and get searched again: the giant skeleton, the wreath, the store that sells them. It is not a renovation guide and not interior design advice. A product page should name the retailer, the price the retailer published, and the year, because next year's version can cost a different amount.",
"The Home Depot skeleton is the kind of item that returns with a new feature and a new price. We cite the company's own materials for those numbers. A photo of a yard is not a price. If we mention two prices, one for the original and one for an upgraded version, both need a source. We do not guess which one your store has in stock.",
"Seasonal decor is local. A regional home chain and a national warehouse do not share an inventory. Call the store or check the site. Our page is the reason the item is being talked about, not a stock check.",
"We do not tell you how to decorate. We tell you what the retailer said and when.",
)
EXPAND["pets/"] = "<h2>Surveys about animals, read slowly</h2>"+D(
"Pet pages here are about surveys and clinic data that crossed into the wider conversation, not about your animal. When a veterinary association publishes a count of dogs and cats, that count has a method and a year. We keep both. A round number in a social post is not a replacement for the table.",
"Clinic visit trends, up for cats and down for dogs in a quarter someone cited, are a business statistic about appointments. They are not a health ranking of species, and they are not advice about whether your pet needs a visit. The clinic that knows your animal is the right call for that. We can explain why the statistic was in the news.",
"Ownership surveys and medical records measure different populations. A household survey and a chain of clinics will not match, and they do not have to. The page should say which one it is quoting.",
"We do not sell food, and we do not diagnose. A cute video is not a source for a medical claim. If it is only cute, it might be a viral note, not a pet health note.",
)
EXPAND["education/"] = "<h2>The FAFSA clock, and whose deadline counts</h2>"+D(
"Education coverage on this site is mostly the federal student aid calendar, because that is the education story people search in a panic. The FAFSA has a federal open date and a federal final date, and then a stack of earlier dates set by states and by campuses. The federal date is the last door. Aid that is first come can be gone long before that door.",
"Our FAFSA guide cites the Education Department for the launch and the form itself for the federal deadline. It cannot list every scholarship. If you are applying, the financial aid office at the campus is the deadline that can surprise you. Write that one down next to the federal one. They are allowed to be different.",
"We do not estimate what a family will pay. The aid formula is the government's, and the result is on the form, not in a trends article. We also do not rank colleges here. That is a different product, and it is not this one.",
"Application season language gets sloppy online. \"The FAFSA is open\" can be true while a state grant deadline is ten days away. Read the noun in the sentence. If the noun is missing, the sentence is not done.",
)
EXPAND["weather/"] = "<h2>Forecasts belong to the forecast office</h2>"+D(
"Weather pages point at the National Weather Service, the hurricane center, and local emergency offices. We are not a forecast. A red flag warning, a flood watch, and an evacuation order are different words with different instructions, and the instructions come from the local agency. If our sentence and the warning disagree, follow the warning. Then tell us, so we can fix the sentence.",
"Seasonal pieces, like fall color, are softer. They cite the almanac or the forest service style maps we actually opened, and they should admit that a warm week moves the peak. A foliage map is a sketch. A warning is not.",
"We do not dramatize a fire or a flood with details we do not have. Containment percentages and acre counts change. Quote them with the agency and the time. Evacuation orders get lifted. A page that still says \"leave\" after the sheriff has said \"return\" is a bad page, and it is the kind of error we want in the inbox immediately.",
"The Santa Ana and storm notes on this site are examples of that job. They are not a substitute for the forecast discussion, which is linked for a reason.",
)
exec(open('content_pages_b.py').read())
