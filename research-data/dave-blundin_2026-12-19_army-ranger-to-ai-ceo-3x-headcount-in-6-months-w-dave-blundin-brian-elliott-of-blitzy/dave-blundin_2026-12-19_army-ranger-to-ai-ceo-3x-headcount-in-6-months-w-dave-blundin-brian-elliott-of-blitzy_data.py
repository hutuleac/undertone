META = {
    "title": "Army Ranger to AI CEO: 3x Headcount in 6 Months | w/ Dave Blundin & Brian Elliott of Blitzy",
    "channel": "Dave Blundin",
    "speakers": "Brian Elliott, Dave Blundin",
    "date": "2026-12-19",
    "video_url": "https://www.youtube.com/watch?v=h-O1SQfJgy4",
    "thread_line": "6 threads · Blitzy and legacy code · Cursor and Cognition valuations · AI security fixes · managing agents like an army",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Blitzy CEO Brian Elliott says the firm went from 80 people in May to **250+**, a pace investor Dave Blundin calls unprecedented.",
    "The product hands whole software projects to agents: a median run is **100,000 turns**, against 40 to 80 daily prompts for an elite Claude Code user.",
    "The hard part is not orchestration but a persistent model of the codebase, built in two to three days of compute.",
    "Elliott says even best-in-class enterprises realize only about **10%** on the P&L while claiming 40% productivity, because they only speed up people.",
    "Security fixes are the most requested new use: banks face tens of thousands of known flaws after the Mythos moment.",
    "On valuations: Cursor and Cognition are good businesses in Elliott's view, and investors chasing daily active users misread Blitzy.",
    "Blundin argues AI will mostly reach the world through **enterprise relationships**, a skill few startups have; many hide behind AI instead of managing people.",
]

THEMES = [
    {
        "id": "context-limit",
        "tags": ["ai-infra", "software", "dev-workflow"],
        "color": "green",
        "badge": "Founder's thesis",
        "status": "BUILT AROUND THE CONTEXT WINDOW LIMIT",
        "title": "Blitzy is built on the belief that context windows stay the bottleneck",
        "lead": "Blitzy's CEO says models degrade around 120k tokens, so the system keeps a map of the codebase and feeds agents just in time.",
        "bullets": [
            "Elliott puts significant degradation at about **120k tokens**; new hires are told never to use more than a third of the context window.",
            "Models get smarter, but context costs grow quadratically; Elliott's co-founder Sid expects a million lines to fit in **15 years**, against hundreds of millions in a bank.",
            "The first invention was a language and version agnostic representation of software, covering dependencies, business logic and runtime behaviour.",
            "The model of a customer's code improves with use; onboarding a large codebase takes **two to three days** of continuous compute once, then hours for later changes; projects have run 60 days non-stop.",
            "Picking the right model and thinking mode per task is a job for a system, not an engineer choosing by hand.",
            "Blundin says token abuse is why RAM is up 10X, that compaction is like a lobotomy, and that new agents copy the last setting, in Blundin's case Claude Opus 5.5 max fast.",
            "Blundin guesses the world uses maybe **0.1%** of what today's AI could do.",
        ],
        "quote": {"text": "never use more than a third of the context window.", "cite": "— Dave Blundin, relaying Blitzy's first-day rule"},
        "watch": "Elliott runs Blitzy, and Blundin invested in it and says their youngest son interned there; both have a stake.",
        "names": [
            {"name": "Blitzy", "who": "Brian Elliott", "blurb": "Co-founder and CEO; long-horizon multi-model code generation for enterprises", "stance": "OWNS", "conviction": "High", "horizon": "enduring company"},
            {"name": "Blitzy", "who": "Dave Blundin", "blurb": "Early investor who expects it to keep growing", "stance": "OWNS", "conviction": "High", "horizon": "long term"},
        ],
    },
    {
        "id": "big-projects",
        "tags": ["software", "dev-workflow"],
        "color": "green",
        "badge": "Product claim",
        "status": "PROJECTS OF TWO WEEKS TO TWO YEARS",
        "title": "Whole projects go to agents, small tasks stay with developer tools",
        "lead": "Blitzy takes work of two weeks to two years; Elliott sends anything smaller to Claude Code, Devin, Factory or Cursor.",
        "bullets": [
            "A typical run is **100,000+** model calls from spec to output; an elite Claude Code user iterates 40 to 80 times a day.",
            "A customer's framing: a ticket goes to Cursor, a task to Devin, an epic or initiative to Blitzy.",
            "COBOL mainframes get rewritten for insurers, often in about **300,000 agent turns**; Blitzy has also handled PL/1, ColdFusion and MUMPS.",
            "A frontier LLM with human back-and-forth on a legacy system gains maybe 20%, since models do worse closer to the metal.",
            "Performance is tested against the original throughout, with integration, end-to-end and regression runs no human team would repeat that often.",
            "Blundin says Anthropic's COBOL support knocked **$30B** off IBM's market cap in a day; Elliott says IBM Consulting is now glad to partner.",
            "An early proof: Elliott and Sid rebuilt a bakery's app over a weekend, against a dev shop's $300,000, 10-month quote; the app carried 60% of the bakery's revenue.",
        ],
        "quote": {"text": "if you have two weeks of work, it doesn't really make sense for you to give it to Blitzy", "cite": "— Brian Elliott"},
        "watch": None,
        "names": [
            {"name": "IBM (IBM)", "who": "Brian Elliott", "blurb": "Consulting arm partners with Blitzy despite an innovator's dilemma", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "security",
        "tags": ["software", "finance", "policy"],
        "color": "amber",
        "badge": "New product line",
        "status": "PROACTIVE INSIGHTS · MOST REQUESTED BY BANKS",
        "title": "Banks want agents to clear tens of thousands of security flaws",
        "lead": "Since the Mythos moment, banks' top request is fixing flaws at scale; Blitzy lists them, specs the fix and runs it after approval.",
        "bullets": [
            "A bank that thought it had about a hundred issues now sees **58,000**, and faced asking its board for $300M, against perhaps $2M of Blitzy quota.",
            "Blitzy already had a model of the code, so it merges findings from other scanners with its own zero-days, then remediates once an engineer approves the plan.",
            "Elliott says the danger is chains: five linked pieces that fail in one case in 10,000, which models can now find by trying endlessly.",
            "Wiz solved seeing what is exposed to the internet; severity across connected systems is the harder part.",
            "Runs of **15 million lines** target a zero-CVE state across a bank's repositories.",
            "Elliott says Mythos was only the rally cry: rising model intelligence in general, including smaller focused models, opened the attack surface.",
            "Next: keep test coverage and documentation at 100% and, later, fix flaws on development automatically.",
        ],
        "quote": {"text": "I thought I had a hundred, now I have 58,000", "cite": "— Brian Elliott"},
        "watch": "This is a product pitch by the vendor's CEO.",
        "names": None,
    },
    {
        "id": "agents-army",
        "tags": ["ai-infra", "dev-workflow", "finance"],
        "color": "green",
        "badge": "Framework",
        "status": "MANAGING THOUSANDS OF AGENTS",
        "title": "Run agents like a military, and measure gains on the P&L",
        "lead": "A shared operating picture and one spec keep thousands of agents aligned; even best-in-class enterprises realize only about 10%, Elliott says.",
        "bullets": [
            "Like armies before radios: a common operating picture (the map) plus an operations order, which in software is the **spec**.",
            "Sub-agents passing work down with compaction leave lossy shreds of context and no shared picture.",
            "Human working memory is about 2,000 lines of code, small models similar, big ones about **20,000** before quality drops, so org design has to differ.",
            "Enterprises claim 40% productivity, yet even best-in-class ones realize about **10%** on the P&L, since they only make people faster.",
            "Value claims should follow bottlenecks to the financials: save a client $40M for $4M paid and they buy again.",
            "Blitzy gives CIOs a 15-month plan, even for a bank with a 27-step SDLC, starting with three projects and three teams.",
            "Elliott's advice is to keep the team and ship years of roadmap rather than take a PE-style **40% layoff**; as an illustration, a bank like BNY Mellon that did this would out-compete those that did not.",
        ],
        "quote": {"text": "how we've operated thousands of humans and how you operate thousands of agents are exactly the same primitives", "cite": "— Brian Elliott"},
        "watch": "Blundin thinks even 10% efficiency is generous for what people get from agents.",
        "names": None,
    },
    {
        "id": "scaling",
        "tags": ["career", "mindset", "software"],
        "color": "green",
        "badge": "Operating playbook",
        "status": "80 PEOPLE IN MAY, 250+ NOW",
        "title": "Tripling headcount in six months with Army Ranger methods",
        "lead": "Elliott runs Blitzy on one written strategy, four values and daily floor walks, borrowed from the 75th Ranger Regiment.",
        "bullets": [
            "Blundin says no company studied grew headcount more than 2X a year without chaos; Amazon's ceiling was about 40%.",
            "Four values since 2023: move Blitzy fast, championship mindset, passion for invention, work for the customer; used for hiring, promotion and tie-breaks.",
            "A company memo states the direction; teams solve problems with each other directly, within clear left and right limits.",
            "A leader needs working competence in every function, with **no black boxes**, and people better than them in each.",
            "Elliott walks past every employee daily, keeps one-on-ones to a minimum and holds all-hands two weeks after each quarterly board meeting.",
            "Remote hires spend two weeks at headquarters first, then a week in each of months two and three, to avoid culture drift.",
            "Engineering hiring has stopped; new hires are go-to-market, with offices in London, Singapore and Mexico City, and headquarters in Boston.",
        ],
        "quote": {"text": "you can't let any part of the company be an abstraction", "cite": "— Brian Elliott"},
        "watch": None,
        "names": None,
    },
    {
        "id": "valuations",
        "tags": ["finance", "software"],
        "color": "amber",
        "badge": "Contested pricing",
        "status": "PRIVATE AI PRICES, DECEMBER 2026",
        "title": "AI coding prices: Cursor at $60B, Cognition near $60B",
        "lead": "Elliott calls Cursor and Cognition great businesses and says investors who count daily users misprice tools that run unattended.",
        "bullets": [
            "Blundin cites Cursor's sale to SpaceX for **$60B** and Cognition at $48B in September, now theoretically $60B.",
            "Elliott thinks Cursor sold just in time and that it was a good deal for everyone; Cognition is a good bet.",
            "Investors trained on Facebook want daily active users; Blitzy customers run it on Friday and merge days later, replacing months of work.",
            "Blitzy raised $4M, then grew on enterprise revenue until a $200M raise, with nothing in between; it took small strategic cheques since.",
            "Blundin sees non-AI companies near all-time low multiples and AI companies around **100x revenue**.",
            "Elliott says firms have offered more for exclusivity against rivals and Blitzy refuses.",
            "Elliott says it is still AOL-era early, so the Anthropic IPO has not closed the window; Blundin and Flybridge were among the few early believers.",
        ],
        "quote": {"text": "I only want them to use it once a week.", "cite": "— Brian Elliott"},
        "watch": "Elliott says a price is just what someone else will pay, and does not track what the market thinks Blitzy is worth.",
        "names": [
            {"name": "Cursor", "who": "Brian Elliott", "blurb": "Great product; sold to SpaceX just in time", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "Cognition", "who": "Brian Elliott", "blurb": "Good bet at its price", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "Cursor", "who": "Dave Blundin", "blurb": "Uses it daily, only to orchestrate agents", "stance": "UNCERTAIN", "conviction": "Low", "horizon": None},
            {"name": "Anthropic", "who": "Brian Elliott", "blurb": "Can be among the most enduring companies if it keeps innovation talent", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": "long term"},
            {"name": "OpenAI", "who": "Brian Elliott", "blurb": "Same test as Anthropic", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": "long term"},
            {"name": "SpaceX", "who": "Dave Blundin", "blurb": "Buyer of Cursor", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F3AF", "tag": "Agents", "title": "Give a fleet of agents one spec and one shared model of the system before adding more of them."},
    {"icon": "\U0001F4B0", "tag": "Enterprise", "title": "Judge an AI rollout by next year's P&L lines, not by a productivity percentage per person."},
    {"icon": "\U0001F9F0", "tag": "Tools", "title": "Match the tool to the job size: developer assistants for short tasks, long-running systems for projects."},
    {"icon": "\U0001F512", "tag": "Security", "title": "Inventory chained flaws now and plan remediation at scale, not ticket by ticket."},
    {"icon": "\U0001F4C8", "tag": "Investing", "title": "Do not read low daily usage as weak demand for tools built to run unattended."},
]

HOT_TAKES = [
    {"take": "we're using a AI at maybe 0.1% of what it could be doing today", "cite": "— Dave Blundin", "theme": "context-limit", "why": "a number"},
    {"take": "No company has ever grown headcount more than 2X year over year without chaos breaking out.", "cite": "— Dave Blundin", "theme": "scaling", "why": "flat ranking claim"},
    {"take": "with four people and 40 LM calls, I can build an ERP for my enterprise to run on. It's like dude, like get out of here.", "cite": "— Brian Elliott", "theme": "big-projects", "why": "dismissal"},
    {"take": "we are not going to win large scale conflict with bodies.", "cite": "— Brian Elliott", "theme": None, "why": "defence view"},
    {"take": "we will service Blitzy to the US and its allies from a government perspective and like we will not service Blitzy elsewhere", "cite": "— Brian Elliott", "theme": None, "why": "commitment"},
]

CLAIMS = [
    {"who": "Brian Elliott", "claim": "Blitzy building Blitzy will be the first true recursive self-improvement, human-gated today", "metric": "recursive self-improvement", "target": "first in the world", "by": None, "condition": None, "entity": "Blitzy", "theme": "context-limit"},
    {"who": "Brian Elliott", "claim": "Nvidia's rate of acceleration would let a million lines of code fit in one context window, a projection Elliott credits to co-founder Sid", "metric": "context size", "target": "1 million lines of code", "by": "in 15 years", "condition": "Nvidia keeps its current rate of acceleration", "entity": "Nvidia (NVDA)", "theme": "context-limit"},
    {"who": "Dave Blundin", "claim": "Refactoring legacy code is possible now, and AI expands to new functionality and general management", "metric": "AI capability", "target": "new functionality and general management", "by": "6-12 months", "condition": None, "entity": None, "theme": "big-projects"},
    {"who": "Dave Blundin", "claim": "Biology gets its AI moment, as math did six months ago", "metric": "AI capability", "target": "biology breakthrough moment", "by": "about a year out", "condition": None, "entity": None, "theme": "big-projects"},
    {"who": "Brian Elliott", "claim": "Enterprises move their software lifecycle to offloading work to compute", "metric": "share of organisation", "target": "5% rising to 80%", "by": "12-18 months", "condition": None, "entity": None, "theme": "agents-army"},
]

RELATIONS = [
    {"from": "SpaceX", "rel": "acquires", "to": "Cursor", "note": "$60B, as cited by Dave Blundin"},
    {"from": "Blitzy", "rel": "customer_of", "to": "Anthropic", "note": "heavy user of frontier models"},
    {"from": "Blitzy", "rel": "customer_of", "to": "OpenAI", "note": "heavy user of frontier models"},
    {"from": "Blitzy", "rel": "customer_of", "to": "Google", "note": "Gemini"},
    {"from": "IBM (IBM)", "rel": "partners_with", "to": "Blitzy", "note": "IBM Consulting"},
]

LEADS = [
    {"name": "Blitzy", "heard": None, "who": "Dave Blundin", "tie": "invested", "sector": "software",
     "what": "Multi-model agent platform that reverse-engineers large enterprise codebases and builds to a spec over days or weeks.",
     "quote": "Got our deal memo. There was no doubt.", "theme": "context-limit"},
    {"name": "Blitzy", "heard": None, "who": "Brian Elliott", "tie": "founded", "sector": "software",
     "what": "Boston company selling long-running code generation and security remediation to banks, insurers and government.",
     "quote": "Sid and I were just chatting today and we were super grateful that you saw the vision", "theme": "scaling"},
]

REFERENCES = [
    {"kind": "person", "name": "Palmer Luckey", "by": "Dave Blundin", "note": "on stage together; defence tech with more to build than people to build it"},
    {"kind": "person", "name": "Eric Schmidt", "by": "Dave Blundin", "note": "Google decided about 3x faster than peers, government 3x slower than average"},
    {"kind": "person", "name": "Rick Dalzell", "by": "Dave Blundin", "note": "brought West Point management from Walmart to a chaotic early Amazon"},
    {"kind": "book", "name": "Marc Benioff's book on the growth of Salesforce", "by": "Brian Elliott", "note": "how to scale a culture"},
    {"kind": "person", "name": "Elon Musk", "by": "Brian Elliott", "note": "on the floor constantly, finding the next 1% improvement"},
    {"kind": "tool", "name": "Devin", "by": "Brian Elliott", "note": "recommended for short developer tasks, with Claude Code and Factory"},
]

OTHER_NEWS = [
    {"icon": "\U0001F310", "title": "Blundin says AI will reach the world mainly through **enterprise relationships**, rare among startups; many Valley firms are ego-centric and use AI as an excuse not to manage.", "tag": "Startups"},
    {"icon": "\U0001F396", "title": "Elliott's Syria unit was about **100 people** with heavy air support; a platoon leader had to be competent on every weapon system.", "tag": "Military"},
    {"icon": "\U0001F441", "title": "Blundin recalls a friend who ran **Marine One** hiring for situational awareness over raw IQ, the trait Blundin sees in Blitzy's founding timing.", "tag": "Management"},
    {"icon": "\U0001F9F2", "title": "Elliott's recruiting advice: start building and momentum attracts people; retention is high, helped by Boston being less of a hot-thing chase than the Valley.", "tag": "Founding"},
    {"icon": "\U0001F4B8", "title": "Elliott calls copying other investors coherent, since follow-on money marks deals up, but says a price is only what someone else will pay.", "tag": "Investing"},
    {"icon": "\U0001F3EB", "title": "Before Blitzy, Elliott wound down a 2020 therapy-chat startup whose GPT-3 suggestions were too weak; Sid had been chaining **14 models** since 2018 while at Nvidia.", "tag": "Founding story"},
    {"icon": "\U0001F91D", "title": "Elliott saw the inflection at GPT-3.5 while at Harvard Business School; **Chris Harris**, a sales coach there, later joined full time.", "tag": "Founding story"},
    {"icon": "\U0001F3DB", "title": "Blitzy hired a former **State Department** chief data and AI officer; Elliott says government buys risk reduction more than speed, and sells to governments only in the US and allied countries.", "tag": "Government"},
    {"icon": "\U0001F52C", "title": "Blundin cites Anthropic's internal AI use for building itself as up **250X** in six months; Elliott believes Blitzy building Blitzy will be the first true recursive self-improvement in the world, though it is human-gated today.", "tag": "AI"},
    {"icon": "\U0001F3D9", "title": "Anthropic is setting up what Elliott calls its healthcare team next door in Kendall Square; Blundin says about half of Boston-born startups move to San Francisco.", "tag": "Boston"},
    {"icon": "\U0001F4CA", "title": "A weekend Excel or monday.com clone is easy, but years of product decisions and permissions make an ERP like SAP far harder.", "tag": "Software"},
    {"icon": "\U0001F6E1", "title": "Blundin says intelligence now dominates warfare, from drones to software; AeroVironment took off in the US.", "tag": "Defence"},
    {"icon": "\U0001F393", "title": "Blundin criticizes Google's old **20% time** as at odds with urgency; Elliott says it may have suited its consumer era, unlike enterprise firms with SLAs.", "tag": "Management"},
]

GLOSSARY = [
    {"term": "Agent turn", "def": "One model call inside a long agent run, Elliott's preferred measure over tokens."},
    {"term": "Common operating picture", "def": "A shared, complete view every person or agent works from, as maps are for an army."},
    {"term": "Software world model", "def": "Blitzy's persistent representation of a codebase's relationships, logic and runtime behaviour."},
    {"term": "Compaction", "def": "Summarising an agent's context to free space, losing detail."},
    {"term": "CVE", "def": "A publicly catalogued software security flaw."},
]

PLAYBOOK = [
    {"name": "Stay under a third of the context window", "ai": "agents", "kind": "tip", "what": "Feed each agent only what it needs, well before quality drops in a full window", "who": "Brian Elliott", "theme": "context-limit"},
    {"name": "Run agents like an army", "ai": "agents", "kind": "workflow", "what": "Keep many agents aligned on one outcome", "when": "large multi-agent work",
     "steps": ["Build one shared, complete picture of the system", "Write one directive, the spec, and have a human approve it", "Break it into sub-orders that all ladder up to it", "Validate the output against the spec"], "who": "Brian Elliott", "theme": "agents-army"},
]
