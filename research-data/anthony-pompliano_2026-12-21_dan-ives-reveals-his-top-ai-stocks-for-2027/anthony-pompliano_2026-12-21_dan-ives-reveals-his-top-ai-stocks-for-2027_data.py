def n(name, blurb, stance="POSITIVE VIEW", conviction="Medium", horizon=None):
    return {"name": name, "blurb": blurb, "stance": stance, "conviction": conviction, "horizon": horizon}

META = {
    "title": "Dan Ives Reveals His Top AI Stocks For 2027",
    "channel": "Anthony Pompliano",
    "speakers": "Dan Ives (guest), Anthony Pompliano (host)",
    "date": "2026-12-21",
    "video_url": "https://youtu.be/RaVBwRr_y84",
    "thread_line": "6 threads · growth scare vs bear market, hyperscaler capacity, cyber and software, Anthropic vs open models, SpaceX-Tesla, regulation",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "**Dan Ives** (Yorkville Ives) calls the sell-off a *massive growth scare in a continued tech bull market*, and admits his team underestimated the perfect storm behind it.",
    "**What turns it:** Jensen Huang stays at Nvidia, hyperscalers confirm about $1.4-1.5T of capex in late January, and regulation stays bearable. He sees the market coming out of it around **February-March 2027**.",
    "**Top of the 2027 list:** Amazon, Meta, Microsoft and Google, which he calls the most undervalued relative to the capacity they own.",
    "**Next:** cybersecurity, with budgets doubling in 3-4 years, then a software comeback in Snowflake, Palantir, ServiceNow and Salesforce.",
    "**Demand case:** 160 GW in the pipeline against 40-50 GW of capacity today, so losing 20% of projects still leaves a shortage.",
    "**Anthropic** has a lot of runway, but enterprises moving to open-weight models they control are its biggest headwind.",
    "**SpaceX-Tesla** broke on price, in his view, and still has a good chance of happening at a lower one.",
    "**Biggest worry:** big tech's own PR triggering a regulatory and data-center backlash, with Fed hikes on top.",
]

THEMES = [
    {
        "id": "growth-scare", "tags": ["ai-infra", "macro-rates", "geopolitics"], "color": "amber",
        "badge": "Contested", "status": "CRITICAL NEXT THREE MONTHS · TURN SEEN FEB-MARCH 2027",
        "title": "A growth scare with five things to clear, starting with Jensen",
        "lead": "Ives sees a perfect storm rather than a broken thesis, and expects it to lift data point by data point instead of in one clearing event.",
        "bullets": [
            "**The storm:** peak-growth nerves in the fall, the blue wave and anti-data-center politics, the Jensen saga, circular-financing fears, Fed hikes, then export controls.",
            "**Jensen stays:** Ives says the odds rose dramatically after the Lutnick hearing because of the Megaspeed timeline, which helped the market rally. Even a \"damaged Jensen\" beats the alternative, with no 1A or 1B behind him.",
            "**Capex:** hyperscalers need to lay out a firm $1.4-1.5T in January. He has capex peaking in 2027, a call he moved up from 2028 after the election.",
            "**Congress:** the new Congress's first three months should separate politics from reality. More cases like Nscale in West Virginia would become a real problem.",
            "**Monetization:** enterprises need to go from spending $2M on a project to $4-6M because they see the return.",
            "**US-China:** the biggest variable. If the truce running to about January 10 is not extended and export controls tighten, Beijing could restrict rare earths, where he puts China's share at 90%+ of chip materials.",
            "**Own mistake:** he says they should have been more cautious once they pulled the capex peak forward.",
        ],
        "quote": {"text": "It's a massive growth scare in a continued tech bull market.", "cite": "— Dan Ives"},
        "watch": "He agrees with bears that the build-out leans heavily on one man: lose Jensen and it is unclear whether planned projects, especially at the neoclouds, still get built.",
        "names": [n("Nvidia (NVDA)", "Architect of the AI build-out; the thesis needs Jensen Huang to stay.", "POSITIVE VIEW", "Medium", "early 2027")],
    },
    {
        "id": "hyperscalers", "tags": ["ai-infra", "semis"], "color": "green",
        "badge": "High conviction", "status": "TOP OF THE 2027 LIST",
        "title": "Whoever already owns capacity wins: hyperscalers are his most undervalued group",
        "lead": "Demand outruns supply even after project cancellations, so existing capacity gets more valuable as new builds stall.",
        "bullets": [
            "**The math:** 160 GW of pipeline demand versus 40-50 GW of capacity now and another 40 GW due online. Cut demand by 20% and it still exceeds supply.",
            "**Cancellations:** he expects 10-20% of data centers not to be built or to be significantly delayed by power, energy and local rules. But 75%, including Texas, are already permitted.",
            "**Memory and chips:** the market prices a sharp drop-off in 2028. He disagrees based on what he sees in Korea and Taiwan, and calls 20-30% estimate cuts \"playing darts\".",
            "**Who sets the price of money:** fixed income investors, not equity investors, now run the AI trade because projects need debt. They model every scenario, and cost of capital keeps rising.",
            "**Google:** the stock's fear is AI's hit to advertising. 2027 is about showing that model is not in terminal decline; Cloud is a huge success, while the personal assistant has been muted and disappointing.",
            "**Stock picking:** he prefers names he is comfortable with (cyber, hyperscalers, Apple, Palantir) over crushed edge names that may have lost access to capital.",
        ],
        "quote": {"text": "That capacity is so much more valuable than it was 6 weeks ago.", "cite": "— Dan Ives"},
        "watch": "Oracle is the exception among the big builders: heavily tied to OpenAI and carrying so much debt for it that it is more constrained than its peers.",
        "names": [
            n("Amazon (AMZN)", "Named among the most undervalued relative to capacity owned.", "POSITIVE VIEW", "High", "2027"),
            n("Meta (META)", "Same capacity case; calls its Muse work super impressive.", "POSITIVE VIEW", "High", "2027"),
            n("Microsoft (MSFT)", "Same capacity and install-base case.", "POSITIVE VIEW", "High", "2027"),
            n("Alphabet (GOOGL)", "Undervalued on capacity; must prove ads survive the AI shift.", "POSITIVE VIEW", "High", "2027"),
            n("Apple (AAPL)", "Named as one he would rather own than beaten-down edge names.", "POSITIVE VIEW", "Medium", "2027"),
            n("Oracle (ORCL)", "More constrained: OpenAI exposure and debt.", "UNCERTAIN", "Medium"),
            n("Micron (MU)", "Thinks the market is too bearish on memory's 2028 growth.", "POSITIVE VIEW", "Medium", "2028"),
            n("TSMC (TSM)", "Listed among the chip players beyond Nvidia.", "CASUAL MENTION", None),
            n("AMD (AMD)", "Listed among the chip players beyond Nvidia.", "CASUAL MENTION", None),
            n("Bloom Energy (BE)", "Listed as a power play in the build-out.", "CASUAL MENTION", None),
        ],
    },
    {
        "id": "cyber-software", "tags": ["software"], "color": "green",
        "badge": "High conviction", "status": "BUDGETS SEEN DOUBLING IN 3-4 YEARS",
        "title": "Cybersecurity first, software comeback second, quantum last",
        "lead": "Agents raise the threat level faster than defenses improve, and he does not think the security stocks reflect the growth ahead.",
        "bullets": [
            "**Cyber budgets** should double in the next three to four years, so he sees the group's strong run as warranted. Security infrastructure is way behind the level of attacks.",
            "**Scarcity:** he counts the players in this theme on two hands.",
            "**Doom talk** about secret meetings only creates fear, he says, and is separated from reality.",
            "**Quantum:** less conviction. He would rather own software and cyber because he can already see the threat and the spending.",
            "**Software:** Snowflake, Palantir and comebacks at ServiceNow and Salesforce hinge on use cases and monetization in 2027.",
            "**Productivity:** citing Apollo's Torsten Slok, he says the gains are not in the numbers yet. Once they show up, growth and multiples enter acceleration mode.",
        ],
        "quote": {"text": "I think cyber security budgets are going to double in next three to four years.", "cite": "— Dan Ives"},
        "watch": None,
        "names": [
            n("CrowdStrike (CRWD)", "Core name in the cyber leg of the AI trade.", "POSITIVE VIEW", "High", "3-4 years"),
            n("Palo Alto Networks (PANW)", "Core name in the cyber leg of the AI trade.", "POSITIVE VIEW", "High", "3-4 years"),
            n("Fortinet (FTNT)", "Stock does not reflect the growth he sees.", "POSITIVE VIEW", "Medium", "3-4 years"),
            n("Check Point (CHKP)", "Stock does not reflect the growth he sees.", "POSITIVE VIEW", "Medium", "3-4 years"),
            n("Tenable (TENB)", "Stock does not reflect the growth he sees.", "POSITIVE VIEW", "Medium", "3-4 years"),
            n("Rubrik (RBRK)", "Stock does not reflect the growth he sees.", "POSITIVE VIEW", "Medium", "3-4 years"),
            n("Palantir (PLTR)", "A comfort name; its AIPCon showed 80-90 use cases across industries.", "POSITIVE VIEW", "High", "2027"),
            n("Snowflake (SNOW)", "On the 2027 software list.", "POSITIVE VIEW", "Medium", "2027"),
            n("ServiceNow (NOW)", "Comeback candidate for 2027.", "POSITIVE VIEW", "Medium", "2027"),
            n("Salesforce (CRM)", "Comeback candidate for 2027.", "POSITIVE VIEW", "Medium", "2027"),
            n("Quantinuum", "A quantum play with less conviction than cyber.", "WATCHING", "Low"),
        ],
    },
    {
        "id": "labs-open-models", "tags": ["software", "ai-infra"], "color": "amber",
        "badge": "Contested", "status": "ANTHROPIC PUBLIC · OPENAI IPO SEEN IN 2027",
        "title": "Anthropic has the runway, open-weight models are the threat",
        "lead": "Frontier labs are the training wheels: once enterprises can ride, they want control of their own data and lower costs.",
        "bullets": [
            "**Anthropic:** if it is even half right on the enterprise market it can address, the stock has a lot of runway. Pompliano puts it about 50% above its IPO price.",
            "**How to own it:** earnings or valuation cannot justify it over the next year, much like early Meta, Tesla or Amazon. The debate is when it reaches $600-700B of annual revenue.",
            "**Thin margin for error:** one or two quarters of missed growth and these stocks \"get torpedoed\". That was his answer when Pompliano asked about a $1,000 share price in 2027.",
            "**Open and sovereign AI:** enterprises want data inside their own walls, on cheaper open-weight models. Anthropic is hiring software salespeople to build an enterprise moat first.",
            "**Bifurcation:** Pompliano says Navan built its AI on open-source models, and that specialized systems can be faster, cheaper and more accurate.",
            "**OpenAI** is in the \"penalty box\" with public investors over growth issues. Ives still expects an IPO sometime in 2027.",
        ],
        "quote": {"text": "the training wheels that companies use are the Anthropics and the OpenAIs and the Frontier models.", "cite": "— Dan Ives"},
        "watch": "Pompliano's case for specialized models draws on Silvia, his own product.",
        "names": [
            n("Anthropic (ANT)", "Bullish on enterprise runway; open-weight models are its biggest headwind.", "POSITIVE VIEW", "High", "2-5 years"),
            n("OpenAI", "Penalty box with investors; a pivotal stretch to prove itself.", "UNCERTAIN", "Medium", "2027"),
            n("Navan (NAVN)", "Pompliano's example of a company running its own open-source AI stack.", "CASUAL MENTION", None),
        ],
    },
    {
        "id": "spacex-tesla", "tags": ["space", "robotics", "ai-infra"], "color": "green",
        "badge": "Medium conviction", "status": "MERGER CALLED OFF · IVES EXPECTS ANOTHER TRY",
        "title": "SpaceX-Tesla failed on price, and the poker game is not over",
        "lead": "Ives thinks SpaceX walked away to take the premium out of Tesla's stock and may return at a lower number.",
        "bullets": [
            "**The gap:** a deal needed Tesla at $475-500 a share, which SpaceX could not validate as a merger of equals. He floats $425, $430 or $440 as prices that may now look more attractive.",
            "**SpaceX:** becoming the next big hyperscaler, with AI and data converging alongside Starlink and space. The payoff is two to five years out, not 6-12 months.",
            "**Tesla:** a brutal transition from EV maker with no new model launches to physical AI, with autonomy and Optimus still in the works and \"less meat on the bone\" than hoped.",
            "**Standalone:** Tesla still gets there, but it is tougher alone. Combined is the dream scenario, above all for Tesla shareholders.",
            "**Stocks:** Pompliano has Tesla down 2% and SpaceX down 18% over six months, partly the IPO pop deflating.",
        ],
        "quote": {"text": "SpaceX is building themselves into the next biggest hyper scaler.", "cite": "— Dan Ives"},
        "watch": None,
        "names": [
            n("SpaceX (SPCX)", "Huge runway as an emerging hyperscaler.", "POSITIVE VIEW", "High", "2-5 years"),
            n("Tesla (TSLA)", "Physical AI promise intact; best path is a SpaceX merger.", "POSITIVE VIEW", "Medium"),
        ],
    },
    {
        "id": "regulation", "tags": ["policy", "ai-infra", "macro-rates"], "color": "red",
        "badge": "Top risk", "status": "HIS BIGGEST WORRY FOR 2027",
        "title": "Big tech could trip itself: regulation is the risk, not demand",
        "lead": "Telling people AI will take their jobs and raise their bills invites the backlash that could slow the build-out while China accelerates.",
        "bullets": [
            "**Bad PR:** a message of 50% of white-collar jobs gone, higher electricity bills and water issues puts data centers under scrutiny locally and nationally.",
            "**Rare consensus:** the Jensen affair united Democrats and Republicans against AI and tech, which is what scared the investors he talks to.",
            "**Guardrails now** would be healthy, especially for cyber and agents. Without them, a serious incident could bring a framework that derails much of the growth.",
            "**Trump's line,** as Ives reads it: no AI regulation unless China does it too.",
            "**Cherry on top:** a hawkish Fed raising rates makes capital scarcer and more expensive.",
            "**What is at stake:** he puts this at year three of an 8-10 year build-out, with the US ahead of China for the first time in 30 years.",
        ],
        "quote": {"text": "big tech companies have done one of the worst PR jobs that I've ever seen", "cite": "— Dan Ives"},
        "watch": None,
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F4C5", "tag": "Markets", "title": "Judge the turn on late-January hyperscaler guidance: a firm $1.4-1.5T supports his view, a cut breaks it."},
    {"icon": "\U0001F50D", "tag": "Portfolio", "title": "Sort AI holdings by who already owns capacity and who still needs to borrow for it."},
    {"icon": "\U0001F30F", "tag": "Geopolitics", "title": "Track the January US-China truce deadline for rare-earth fallout before adding chip exposure."},
    {"icon": "\U0001F9E0", "tag": "AI labs", "title": "Size newly listed AI labs for a multi-year hold, since one weak quarter can hit them hard."},
    {"icon": "\U0001F3E2", "tag": "Enterprise AI", "title": "Watch whether enterprises shift production use cases to open-weight models in 2027."},
]

HOT_TAKES = [
    {"take": "the hyperscalers are the most undervalued relative capacity that they owned, the Amazons, the Metas, the Microsofts, the Googles.", "cite": "— Dan Ives", "why": "Ranking call mid-drawdown"},
    {"take": "equity investors no longer are like running the AI trade. Right now, it's fixed income investors that are running the AI trade", "cite": "— Dan Ives", "why": "Contrarian on who sets prices"},
    {"take": "I would rather be playing software and cyber security over quantum names", "cite": "— Dan Ives", "why": "Relative call"},
    {"take": "The reality is like Jensen is the one that basically put the city together.", "cite": "— Dan Ives", "why": "Concedes key-man risk"},
    {"take": "we definitely been like wrong in terms of like underestimating the perfect storm and what it was going to do to stocks.", "cite": "— Dan Ives", "why": "Public admission"},
    {"take": "just as fast as we went from euphoria to panic, we can go right back to euphoria with, you know, one earnings report", "cite": "— Anthony Pompliano", "why": "Calls the fear overblown"},
]

def c(claim, metric, target, by, condition, entity):
    return {"who": "Dan Ives", "claim": claim, "metric": metric, "target": target, "by": by, "condition": condition, "entity": entity}

CLAIMS = [
    c("The market starts coming out of the AI drawdown in February-March 2027", "AI/tech drawdown", "recovery under way", "2027-03", "Jensen stays, capex is confirmed and regulation is not too onerous", None),
    c("Hyperscalers need to lay out firm capex of about $1.4-1.5T in January", "hyperscaler capex", "$1.4-1.5T", "2027-01", None, None),
    c("Hyperscaler capex peaks in 2027", "capex peak year", "2027", "2027-12", None, None),
    c("Jensen Huang appears at CES as Nvidia CEO in early January", "Jensen Huang at CES", "appears", "2027-01", None, "Nvidia (NVDA)"),
    c("The US-China truce runs to about January 10 and needs an extension", "US-China truce", "extended", "2027-01", None, None),
    c("10-20% of planned data centers are not built or are significantly delayed", "data centers unbuilt or delayed", "10-20%", None, None, None),
    c("Cybersecurity budgets double in the next three to four years", "cybersecurity budgets", "2x", "3-4 years", None, None),
    c("OpenAI's IPO happens sometime in 2027", "OpenAI IPO", "completed", "2027-12", None, "OpenAI"),
    c("A SpaceX-Tesla merger still has a good chance, at a lower price than the $475-500 first needed", "Tesla price in a deal", "about $425-440", None, "SpaceX returns to the table", "Tesla (TSLA)"),
]

RELATIONS = [
]

OTHER_NEWS = [
    {"icon": "\U0001F510", "title": "Pompliano notes Google now limits third-party apps to keeping Gmail, Drive and Calendar data for 30 days, and asks why it has no personal assistant of its own to match.", "tag": "AI products"},
    {"icon": "\U0001FAAA", "title": "Pompliano objects to politicians' idea of identity checks for downloading open-source models.", "tag": "Policy"},
    {"icon": "\U0001F402", "title": "Ives says he seeks out bears and people who disagree with him: a bull needs to understand the other side of the trade.", "tag": "Investing"},
]

GLOSSARY = [
    {"term": "Growth scare", "def": "A sell-off driven by fear that growth will slow, without the underlying thesis breaking."},
    {"term": "Terminal growth rate", "def": "The long-run growth assumed after the forecast period; small changes move valuations a lot."},
    {"term": "Circular financing", "def": "Suppliers funding customers who then buy their products, which can inflate apparent demand."},
    {"term": "Open-weight model", "def": "An AI model whose trained parameters can be downloaded and run on a company's own systems."},
    {"term": "Sovereign AI", "def": "AI that a country or company runs under its own control, with its own data and infrastructure."},
    {"term": "RSI", "def": "Recursive self-improvement: AI systems that help build better versions of themselves."},
]
