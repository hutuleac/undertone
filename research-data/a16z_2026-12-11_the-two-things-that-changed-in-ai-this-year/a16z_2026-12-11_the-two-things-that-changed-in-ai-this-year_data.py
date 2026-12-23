META = {
    "title": "The Two Things That Changed in AI This Year",
    "channel": "a16z",
    "speakers": "Benedict Evans, Steven Sinofsky, Erik Torenberg (host)",
    "date": "2026-12-11",
    "video_url": "https://www.youtube.com/watch?v=RN0RgOeBXNE",
    "thread_line": "6 threads · capex vs cash flow, shallow adoption, which industries change, jobs and the verification glut, the limits of chat, new questions over automation",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Evans' two changes of the year: **agentic coding** made everything work, and AI capex outgrew the hyperscalers' cash flows.",
    "Three of the big four platform companies are at or about 50% capex to sales, so AI funding is now a Wall Street and credit-analyst conversation.",
    "Evans' warning from telecoms: mobile networks earn about $1 trillion a year, changed the world, and still captured little of the value built on them.",
    "Use is broad but shallow: in Ramp's data the top 1% of customers spend about $10,000 a month per employee on AI, the median $15.",
    "Sinofsky compares weak agent shopping to 1998, when online orders were dismissed for having **only doubled**.",
    "Sinofsky expects more jobs overall, including more doctors and lawyers, because someone must verify and answer for AI's output.",
    "Both see **chat** as the wrong end state: it leaves users to imagine what to ask, with no built-in domain knowledge.",
    "The opening for founders is asking questions nobody could ask before, as **Spotify** did, rather than automating the old workflow.",
]

THEMES = [
    {
        "id": "capex-infrastructure",
        "tags": ["ai-infra", "finance"],
        "color": "amber",
        "badge": "Contested",
        "status": "CAPEX NOW EXCEEDS HYPERSCALER CASH FLOW",
        "title": "AI capex has outgrown cash flow, and big infrastructure does not guarantee profit",
        "lead": "Evans argues that building the most efficient token factory is a commodity race, and value may land with companies further up the stack.",
        "bullets": [
            "Evans: until 2024, and arguably well into 2025, the build-out was funded from cash flow; now three of the big four platform companies are at or about 50% capex to sales and must go to Wall Street.",
            "Evans says it is time to worry when you are reading what **credit analysts** think of your industry.",
            "Evans' telecoms parallel: mobile networks take about $1 trillion in revenue and spend about $200 billion a year on capex; traffic grew roughly 1,500x in 10-15 years while the stocks went nowhere for 20.",
            "ISPs and PCs followed the same pattern: most of what people do on a PC was not created by **Dell, Intel or Microsoft**. Talk of speed to power and dollars per token recalls oil, electricity and telecom companies.",
            "Sinofsky: a lack of **public-market vehicles** concentrates attention on three or four companies' capex and on chips, which is not where software economics ended up historically.",
            "Sinofsky separates **token consumption from token spend**, and finds the centralized view of AI odd when computing's history is about scaling out.",
        ],
        "quote": {"text": "You can build something very big and very expensive and very sophisticated and very clever that changes the world and make no money because all the cool stuff that we all do all day that you're talking about gets built by other people further up the stack.", "cite": "— Benedict Evans"},
        "watch": "How much value the models capture themselves is still an open question for Evans. The show is published by a16z, a venture firm that funds the companies further up the stack.",
        "names": None,
    },
    {
        "id": "broad-shallow",
        "tags": ["software", "consumer"],
        "color": "amber",
        "badge": "Early adoption",
        "status": "HEAVY USE CONCENTRATED IN SOFTWARE DEVELOPMENT",
        "title": "Half the public has tried AI, but few use it daily",
        "lead": "Access came instantly because ChatGPT was just a website; the products, connections and habits around it still take years.",
        "bullets": [
            "Evans on Ramp's tech-heavy sample: the top 1% spend about $10,000 a month per employee on AI, the median $15. In surveys 50-60% say they use AI, but only 5-15% daily.",
            "Torenberg puts Stripe's token spend at about 1%, against double digits at the AI labs, and cites METR on Anthropic's development pace roughly doubling (2x) this year.",
            "Sinofsky on this year's **Cyber Monday** agent-shopping disappointment, prompted by a Stripe blog post: the web dates from 1991, the browser from 1994, shopping from about 1996. Early buyers phoned in a card number for a Pez dispenser, or faxed it to Amazon.",
            "Sinofsky found a 1998 **Wall Street Journal** story saying the web was not taking off: 7 million holiday orders, up from 3 million.",
            "Earlier shifts waited for $2,000-3,000 PCs, $1,000 smartphones, broadband and 3G/4G. AI could reach a billion people fast, but building blocks such as MCP and shopping through Muse still need working out.",
            "Most workers are not builders: an accounts-payable manager at **JPMorgan** cannot rewire a 1,000-person team over a weekend. A new AI icon on the desktop is like giving Walmart staff Netscape in 1997 and calling it an internet company.",
            "Sinofsky: **PowerPoint** took about 15 years to become the way staff meetings run (Mad Men's Kodak carousel pitch was a novelty), and Salesforce-style CRM needed browser, mobile, SaaS and company-wide change management.",
        ],
        "quote": {"text": "It's kind of the opposite of the Hemingway line about how did you go bankrupt gradually and then suddenly?", "cite": "— Benedict Evans"},
        "watch": None,
        "names": [
            {"name": "Ramp", "blurb": "Source of the spending split: top 1% at about $10,000 a month per employee, median $15.", "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
            {"name": "Stripe", "blurb": "About 1% of spend goes on tokens, per Torenberg; its blog post fed the Cyber Monday agent debate.", "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
            {"name": "Salesforce (CRM)", "blurb": "Sinofsky's model for AI rollout: the product needed organization-wide change management.", "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
        ],
    },
    {
        "id": "which-industries",
        "tags": ["software", "policy"],
        "color": "gray",
        "badge": "Open question",
        "status": "NO KNOWN CEILING, NO KNOWN TIMELINE",
        "title": "AI will remake some industries and barely touch others, and nobody can yet prove which",
        "lead": "Evans' test is whether AI changes a fundamental point of leverage in the business or just makes the same business run better.",
        "bullets": [
            "Companies face three layers of question: how to **deploy** it (build or buy, training, auditing, fear for jobs), how it changes the company, and how it changes the industry.",
            "The internet back-test: **newspapers** were demolished, steel and oil refining barely changed, and banks and airlines got new competitors and margins but kept the same core business. A sand quarry with self-driving trucks still sells sand.",
            "What makes AI different: with 3G, 4G, 5G, Moore's Law or the next iPhone, the **physical limits** were understood. There is no equivalent theory for what AI can do in three years.",
            "Evans calls \"it'll be able to do it next year\" unfalsifiable, likening it to **Marxism** and to turtles all the way down: assume AI does everything and of course no jobs remain.",
            "Sinofsky says 10-year cure promises are falsifiable: a cure handed over today would still take 10 years to deploy. The fast COVID vaccine rested on 30 years of research; Evans calls this the **Theranos** point.",
            "Sinofsky on that week's scare about AI breaking encryption: it still needs a **quantum computer** that does not exist.",
            "Evans' **Cuban Missile Crisis** legend: a trader buys on rumors of launch because the outcome is binary. Either AI does everything and nothing matters, or it does not and you should start a company.",
        ],
        "quote": {"text": "The only way you can find out is to wait 10 years and see what happens.", "cite": "— Benedict Evans"},
        "watch": None,
        "names": None,
    },
    {
        "id": "jobs-verification",
        "tags": ["career", "macro-rates"],
        "color": "green",
        "badge": "Clear view",
        "status": "MORE OUTPUT, SAME NUMBER OF ACCOUNTABLE READERS",
        "title": "AI multiplies output faster than people can check it, which keeps people employed",
        "lead": "Sinofsky expects a net gain in jobs, as with the internet, because accountability and verification do not automate away.",
        "bullets": [
            "Sinofsky reads the latest jobs report as the US being basically at **full employment**, with companies still unable to hire enough people.",
            "Geoffrey Hinton said **radiologists** would not be needed; instead more scans are ordered, US scan centers are at capacity, and doctors stay in the process.",
            "In law, AI can generate a **200-page contract** the other side will not sign. Substantive deals still need a lawyer, and only people can be held accountable.",
            "The overload is already visible: a teacher grading 40 **four-page papers** instead of one-pagers, and a tiny company's acquisition papers running to 250 pages. Sinofsky expects judges to enforce page limits rather than read 10,000 pages of briefs.",
            "Evans credits Shopify's Tobi Lütke with the term **slop grenade**: a thousand-page document its sender never read but others must.",
            "Evans: Excel did not send **Goldman** associates home at lunch on Fridays. Cheaper work meant more and different work; a third of Goldman staff are now software developers, and a KPMG 30-year-old does not do the 1975 job at greater volume.",
        ],
        "quote": {"text": "AI can do all this stuff and generate all this work, but we can't absorb the verification of that work", "cite": "— Steven Sinofsky"},
        "watch": "Evans leaves open what consultancies and the big four accounting firms will look like, and discloses a spouse who works for a consultancy.",
        "names": [
            {"name": "Goldman Sachs (GS)", "blurb": "Evans' example of technology changing the work: about a third of staff are software developers.", "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
        ],
    },
    {
        "id": "chat-interface",
        "tags": ["software", "dev-workflow"],
        "color": "red",
        "badge": "Structural critique",
        "status": "DOMAIN-SPECIFIC APPLICATIONS ARE THE MISSING LAYER",
        "title": "Chat is the wrong interface for most work because it carries no context",
        "lead": "Chat asks everyone to be good at delegating and asking questions, two skills managers spend whole careers learning.",
        "bullets": [
            "Sinofsky: the missing layer is **domain-specific applications**. The spreadsheet worked because finance people already thought in rows, columns and formulas.",
            "A Procter & Gamble ad manager cannot run **10 campaigns** and keep the best one, so tools must know the budget, goals and people. Sinofsky points to Aaron Levie's constant posts on context.",
            "Evans: a **GUI** is institutional knowledge about what users should be doing. A blank prompt, or a generated interface, asks the user or the model to work that out from first principles.",
            "Evans on where AI improves fastest: **closed loops** such as maths and code, where the machine can test itself. Medicine is not one, because the body cannot be fully simulated. The interesting cases are in between.",
            "**Tinder** replaced 50-stage profiles with a new mechanic, and Google's PageRank turned people into the signal. Evans expects similar tricks to capture what is not in training data.",
            "A deck or an audit file is the work product, not the job: **McKinsey** and PwC teams do much that is never recorded.",
            "Sinofsky dropped a floor plan into **Claude** for a 3D walkthrough and got an apartment with no doors. The same mistake at Microsoft: telling teams a five-tag HTML site had replaced them, before learning what they did all day.",
        ],
        "quote": {"text": "if you had to dream up an interface that's both the most natural and least effective at the same time it would be chat", "cite": "— Steven Sinofsky"},
        "watch": None,
        "names": None,
    },
    {
        "id": "new-questions",
        "tags": ["software", "consumer"],
        "color": "green",
        "badge": "High conviction",
        "status": "THE FOUNDER OPPORTUNITY",
        "title": "The companies worth building ask new questions instead of automating old tasks",
        "lead": "Evans separates automation from changing the layer of abstraction: stop asking for a dashboard and ask which customers will leave.",
        "bullets": [
            "Automation still matters: software made **10 times faster** moves bottlenecks and lets a company build half a former partner's product.",
            "Cheap work can unlock new things. Paul Kedrosky scans big tech job boards for unannounced strategy and spotted **Amazon** hiring to deploy humanoid robots in retail, a job that once needed a million interns. Evans sees this going beyond the Jevons paradox.",
            "The bigger step is asking **which customers will churn** or how to improve margins, as SQL once changed what managers could ask.",
            "Sinofsky's precedent: an early job meant watching missile sales scroll off a **mainframe** and building a by-country spreadsheet by hand; later software built that in, and demand for reports exploded. AI support can now combine four articles to solve one problem.",
            "A tech CEO told Evans the shift is from information asymmetry to **imagination asymmetry**. Proactive agents could close it by noticing the wrong credit card or booking an HVAC repair unprompted.",
            "Old-format output is a trap: 75 slides in two minutes that **nobody has read**. Pulling tables out of PDFs is useful, but still the old job.",
            "Recorded music revenue fell by about half after 2000, then recovered to about three quarters. The fall was people avoiding $15 for a track; the recovery was $15 a month for all the music there is.",
        ],
        "quote": {"text": "The place where you build companies is having weird, wild, crazy ideas that don't make any sense.", "cite": "— Benedict Evans"},
        "watch": "Evans says consumer agents are only working a little today, and that this tells us nothing about whether they will.",
        "names": [
            {"name": "Spotify (SPOT)", "blurb": "Evans' model of a new question: renting all music seemed wrong at first, then rebuilt the industry's revenue.", "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
            {"name": "Amazon (AMZN)", "blurb": "A job posting for deploying humanoid robots in retail, surfaced by Paul Kedrosky's job-board scan.", "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F4CA", "tag": "Markets", "title": "Track hyperscaler capex against sales and new debt, not just AI revenue growth"},
    {"icon": "\U0001F3D7\uFE0F", "tag": "Value capture", "title": "Ask of any AI infrastructure holding what stops it becoming a well-run utility"},
    {"icon": "\U0001F4C8", "tag": "Adoption", "title": "Judge new AI categories by daily use and growth rate, not by first-year size"},
    {"icon": "\U0001F9ED", "tag": "Strategy", "title": "Identify your industry's real point of leverage before deciding how much AI will change it"},
    {"icon": "\u2702\uFE0F", "tag": "Work", "title": "Read and cut AI output before sending it, so the checking does not fall on someone else"},
    {"icon": "\U0001F4A1", "tag": "Products", "title": "Write down one question your business could never ask before, and build for that first"},
]

HOT_TAKES = [
    {"take": "You always need to be slightly nervous when you realize you're looking at what the credit analysts have to say about your industry.", "cite": "— Benedict Evans", "why": "Warning on debt-funded AI capex"},
    {"take": "very quickly the foundation models look like infrastructure for 2,000 other companies", "cite": "— Benedict Evans", "why": "Against the labs capturing most value"},
    {"take": "it's abundantly clear that there will be more of them, not fewer", "cite": "— Steven Sinofsky, on doctors and lawyers", "why": "Against the AI job-loss consensus"},
    {"take": "AI is almost a denial of service broadly across industries right now", "cite": "— Steven Sinofsky", "why": "AI output as a burden"},
    {"take": "it's not going to be chat anymore than the browser experience, you know, of 1996 was what we use today", "cite": "— Steven Sinofsky", "why": "Dismisses today's dominant AI interface"},
    {"take": "So either AI is going to be able to do absolutely everything for anyone in any possible way, in which case, like why start a company? Or it's not, in which case go go start a company.", "cite": "— Benedict Evans", "why": "Binary framing of AI risk"},
]

CLAIMS = [
    {"who": "Steven Sinofsky", "claim": "AI's net effect will be a lot more jobs, repeating the internet's pattern", "metric": "net employment effect of AI", "target": "a lot more jobs", "by": None, "condition": None, "entity": None},
    {"who": "Steven Sinofsky", "claim": "There will be more doctors and lawyers, not fewer, as AI spreads", "metric": "number of doctors and lawyers", "target": "higher than today", "by": None, "condition": None, "entity": None},
    {"who": "Steven Sinofsky", "claim": "The lasting AI interface will not be chat", "metric": "dominant AI interface", "target": "not chat", "by": None, "condition": None, "entity": None},
    {"who": "Steven Sinofsky", "claim": "Judges will start strictly enforcing page limits as AI inflates legal filings", "metric": "court page limits", "target": "strictly enforced", "by": None, "condition": None, "entity": None},
]

RELATIONS = []

OTHER_NEWS = []

GLOSSARY = [
    {"term": "Capex to sales", "def": "Capital spending as a share of revenue; about 50% at three of the big four platforms, per Evans."},
    {"term": "Layer of abstraction", "def": "The level at which you ask a computer for something: a business goal rather than a specific query or report."},
    {"term": "Closed loop", "def": "A domain where the machine can do the work and test whether the result is right, such as maths or code."},
    {"term": "Slop grenade", "def": "A long AI-written document sent unread by its author, leaving others to read it."},
    {"term": "Jevons paradox", "def": "When something gets cheaper to use, total use of it can rise rather than fall."},
    {"term": "MCP", "def": "Model Context Protocol, a standard for connecting AI models to outside tools and data."},
]
