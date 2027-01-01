D = "David Ondrej"
C = "— David Ondrej"
META = {
    "title": "AI goes vertical in 2027, get ready",
    "channel": "David Ondrej",
    "speakers": "David Ondrej (founder of Cloudroom)",
    "date": "2027-01-01",
    "video_url": "https://www.youtube.com/watch?v=oIVAH29Vmdk",
    "thread_line": "6 threads · AI agents as the one skill · agent loops and cloud agents · SaaS collapse · Opus 5.6, Gemini 4 Neon and GPT-6.3 Astra compared · zero-dependency rewrites · golden era of software",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "Ondrej's core claim: **knowing how to use AI agents** is the only skill that matters going into 2027, and it applies to marketing, hiring, research and sales as much as to code.",
    "His own evidence: a company that went from zero to a $900,000 annual run rate in about three months, with over 600 changes shipped on a day and fewer than 0.1% reverted.",
    "The gap he sees is among AI users: the median one is on the free ChatGPT plan, while he runs nine paid plans and still has tokens left over.",
    "All software collapses into **inference or hosting**, he argues; anything in between, above all simple tools with subscription pricing, gets destroyed.",
    "He has agents rewrite code from scratch to remove third-party packages, and expects performance and security code to be rewritten monthly, then weekly, daily and hourly.",
    "Make directions, not plans: three months ahead is plannable, maybe six, and the rest is wishful thinking.",
    "Against the view that software is finished, he says it is **entering its golden era**, because the physical world moves too slowly to keep up.",
]

THEMES = [
    {
        "id": "one-skill", "tags": ["dev-workflow", "career"], "color": "amber",
        "badge": "Strong opinion", "status": "THE GAP IS AMONG AI USERS, NOT JUST NON-USERS",
        "title": "Using AI agents well is the only skill that matters in 2027",
        "lead": "Ondrej says someone five times better with agents beats a richer, bigger competitor, and most AI users are still on free plans.",
        "bullets": [
            "The median AI user is on the **free ChatGPT plan**, using GPT-6 Luna with low or no reasoning. Even typical Claude Code and Codex users prompt by hand and run fewer than five agents at once.",
            "His minimum is a $100 a month plan from one or two frontier tools. He pays for two Antigravity, four Claude Code, two Codex plans and one Cursor plan.",
            "With that many tokens the problem flips: it is like getting **50 new great employees** who sit around with nothing to do until you find them work.",
            "Using agents only for code is like using **electricity only for the lights**. He wants them in marketing, hiring, research, sales and customer support.",
            "One prompt and under five minutes of his time scanned over **13,500 research papers** for signs of fraud in data and images. His post got 3 million views, and 67 posts on it passed 10 million; he says many universities then shut down their paper archives.",
            "Within the last week a famous CEO, a founding engineer and an investor were shocked by things his team finds obvious. **Elon Musk, Michael Dell and Jensen Huang** \"get it\"; he means people one or two levels below.",
            "He thinks a viewer who isn't at the frontier can get there in about **a month**, and that an employer who won't pay for a $200 plan is one to leave.",
            "By the end of 2027 he sees people heading one of two ways: a \"wage slave\" in a dying industry, or an independent person with own hardware, local models and hundreds of agents.",
        ],
        "quote": {"text": "If know how to use agents five times better than him, you're going to completely crush him.", "cite": C},
        "watch": "Ondrej founded and sells Cloudroom, a tool for running many agents, so the advice to run more of them is also the case for his product. He says no AI lab pays him.",
        "names": None,
    },
    {
        "id": "software-factory", "tags": ["dev-workflow"], "color": "green",
        "badge": "Working practice", "status": "HIS OWN SETUP, SEPTEMBER TO DECEMBER 2026",
        "title": "Hundreds of cloud agents run in loops while he sleeps",
        "lead": "Ondrej ships over 600 changes on a day with under 0.1% reverted, and reads that as a sign he should use agents more.",
        "bullets": [
            "Over 90% of his threads are **cloud agents**, because a laptop can't handle hundreds at once and cloud ones keep working when it is off.",
            "**Agent loops** start reviews and other work on their own, and a \"director\" agent unblocks the others in his style, so he isn't clearing one agent at a time.",
            "He counted over **33,000 agent sessions** in 2026 across all the tools he uses.",
            "His company went from zero to over $800,000 in annual run rate in under three months and reached $900,000 a day later, his fastest growth in eight and a half years in business.",
            "His answer to \"isn't that slop?\" is measurement: a public changelog, revenue, in-app usage, bug reports, and a graph with **every release** comparing its stability with earlier versions.",
            "Fewer than one in 1,000 changes gets reverted. His conclusion is to give agents **more autonomy** and run more loops, not fewer.",
        ],
        "quote": {"text": "I'm still probably not using agents enough.", "cite": C},
        "watch": "The growth figures are for Cloudroom, the agent tool he founded and runs this setup on.",
        "names": None,
    },
    {
        "id": "rewrite", "tags": ["dev-workflow", "software"], "color": "amber",
        "badge": "Contrarian practice", "status": "ANYTHING OLDER THAN SIX MONTHS IS SUBOPTIMAL",
        "title": "Let agents rewrite your code from scratch and drop third-party packages",
        "lead": "Ondrej built a video engine 2 to 4 times faster than FFmpeg in under 10 prompts, and now has agents strip outside packages from his code.",
        "bullets": [
            "**FFTurbo**, his free open-source video engine for Apple Silicon, beats FFmpeg by two to four times at re-encoding, scaling and cutting. Gemini 4 Neon wrote it in C++ and Objective-C++ with zero dependencies.",
            "Shopify rewrote its storefront from Ruby on Rails into Rust in **90 days**, and he says everything runs about 3x faster.",
            "DHH, creator of Ruby on Rails, one-shotted a Rust rewrite of the Terminal Text Effects library in 11 million tokens: startup fell from **87 milliseconds to 2** and rendering got nearly 10x faster. That was August; Ondrej guesses 2 million tokens today.",
            "The main reason is security: every package is a way in, such as a maintainer whose stolen keys put a **poisoned version on NPM**.",
            "To the objection that you then have to maintain it all, he answers that **agent loops** do the maintenance.",
            "Some old technology survives. Agents like **Rust and Linux**, and NPM and Docker may still be around.",
            "What the person must bring is clarity about the goal and **what to optimize for**, so the agent can keep improving against it.",
        ],
        "quote": {"text": "Now it is irresponsible writing code by hand into production without using AI, okay?", "cite": C},
        "watch": "When he asked why human programmers still exist, a well-known figure replied that they are \"busy building the open source you build on\". The two did not settle it.",
        "names": [
            {"name": "Shopify (SHOP)", "blurb": "Cited as proof that a large company can rewrite its storefront in Rust in 90 days.", "who": D, "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
        ],
    },
    {
        "id": "what-disappears", "tags": ["software", "career"], "color": "red",
        "badge": "Disruption warning", "status": "SAAS LOST OVER HALF A TRILLION IN 2026",
        "title": "Adobe, Salesforce and HubSpot sit in the part of software that gets destroyed",
        "lead": "Ondrej expects all software to end up as either inference or hosting, and anything one good prompt can deliver is already over.",
        "bullets": [
            "**Inference** is what the agent outputs; **hosting** is where it runs: sandboxes, GPUs, virtual machines, databases. Everything between the two \"will get destroyed\".",
            "Ten software companies lost over half a trillion in market value in 2026: Salesforce, Intuit, ServiceNow, Adobe, SAP, Autodesk, Workday, HubSpot, Figma and Atlassian.",
            "Getty Images is down over 95% and Stack Overflow is \"basically dead\". He puts translation apps, stock photos and one-prompt research or consulting in the same group.",
            "He now prices software **in prompts**: a simple CRM is about five, so why pay Salesforce or HubSpot?",
            "**Google Calendar** stays. It is free, reliable and tied to his account; at $100 a month he would build his own.",
            "In job data from Lenny Rachitsky, **forward deployed engineer** grew fastest, then security engineer. Front-end, Android and iOS engineers shrank most.",
            "He wouldn't hire for mobile: a polished Mac app is the example agents copy to Linux, Windows and phones, with tests to catch regressions.",
            "Being anti-AI at work will look like refusing **the internet or electricity**. The fix is to become agent native in your current job, not to find a new one.",
        ],
        "quote": {"text": "All of software will collapse into either inference or hosting.", "cite": C},
        "watch": "He says his own company, Cloudroom, sells both hosting and inference, the two sides he expects to survive.",
        "names": [
            {"name": "Adobe (ADBE)", "blurb": "Going to get \"absolutely demolished\" as people reverse engineer its software.", "who": D, "stance": "NEGATIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "Salesforce (CRM), HubSpot (HUBS)", "blurb": "A simple CRM is about five prompts, so he sees no reason to pay for one.", "who": D, "stance": "NEGATIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "Microsoft (MSFT)", "blurb": "Office 365 is a dying product, but Azure means the company will be fine.", "who": D, "stance": "UNCERTAIN", "conviction": "Low", "horizon": None},
            {"name": "Getty Images (GETY)", "blurb": "Stock photos are over; shares down over 95%.", "who": D, "stance": "NEGATIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "Stack Overflow", "blurb": "Basically dead, his example of a product one prompt replaces.", "who": D, "stance": "NEGATIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "Intuit (INTU), ServiceNow (NOW), SAP (SAP), Autodesk (ADSK), Workday (WDAY), Figma (FIG), Atlassian (TEAM)", "blurb": "On his list of software companies that lost over half a trillion in value in 2026.", "who": D, "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
        ],
    },
    {
        "id": "models", "tags": ["dev-workflow", "software"], "color": "amber",
        "badge": "Hands-on comparison", "status": "OPENAI OVERTAKEN, GEMINI AND GROK 5 CLOSING IN",
        "title": "Opus 5.6 for visuals, Gemini 4 Neon for speed, Astra for reviews",
        "lead": "Ondrej picks a model per task, uses Claude less because it refuses too much, and says OpenAI lost the lead to Anthropic in 2026.",
        "bullets": [
            "**Opus 5.6** is for animation, graphics, interfaces and investigation; **Gemini 4 Neon** for optimization and performance; **GPT-6.3 Astra** for reviews and editing.",
            "Claude Code is still his most used tool, with **Antigravity** rising to second. He says OpenAI went from frontier leader to \"absolutely overtaken by Anthropic\", with Gemini and SpaceX's Grok 5 on its heels.",
            "His refusal example: Opus 5.6 wouldn't paste the lyrics of **Bohemian Rhapsody** over copyright, and an uncensored DeepSeek did. He calls Opus the worst for this, Astra still very bad and Gemini looser.",
            "His principle is the **hammer**: it can build a house or hurt someone, and the person is liable, not the tool.",
            "The costly case is security. Ask for help during an attack and Claude Code drops you to **Opus 4.8**, he says, while the attacker may run 500 unrestricted agents. Codex does the same.",
            "So he keeps uncensored models for defence, private reverse engineering (his example is a **water heater** with bad software) and political questions, where he finds Opus 5.6 far left.",
            "Choose the model and reasoning effort yourself. App builders that **hide the model** keep you from learning what each one can do.",
        ],
        "quote": {"text": "when you're using Claude, it feels like you might need to have a lawyer next to you", "cite": "— David Ondrej, repeating a line from Twitter"},
        "watch": "Cloudroom, his product, offers uncensored models and a one-click switch to them when a closed model refuses.",
        "names": [
            {"name": "OpenAI", "blurb": "Fell from the frontier to being overtaken by Anthropic in 2026.", "who": D, "stance": "NEGATIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "Anthropic (ANT)", "blurb": "Took the lead from OpenAI and makes his most used tool, but refusals push more of his work elsewhere.", "who": D, "stance": "UNCERTAIN", "conviction": "Medium", "horizon": None},
            {"name": "Google DeepMind", "blurb": "Credited for Gemini 4 Neon, strong at optimization and less restrictive.", "who": D, "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "SpaceX (SPCX)", "blurb": "Became a hyperscaler, bought Cursor, and Grok 5 is catching up with OpenAI.", "who": D, "stance": "POSITIVE VIEW", "conviction": "Low", "horizon": None},
        ],
    },
    {
        "id": "why-2027", "tags": ["software", "ai-infra", "mindset"], "color": "gray",
        "badge": "Forecast", "status": "DIRECTIONS, NOT PLANS",
        "title": "2027 is the deciding year, and software is entering its golden era",
        "lead": "Ondrej expects exponential progress, so he tells people to pick a direction, plan three to six months at most, and build software.",
        "bullets": [
            "Claude writes more than 80% of the code at Anthropic, on a chart that ends in the second quarter of 2026. He reads it as **AI building AI**.",
            "Five hyperscalers are expected to spend over a trillion dollars this year, and he says analysts who see that slowing next year are \"completely wrong\".",
            "He credits AI with cracking **Navier-Stokes and the Riemann hypothesis** in 2026, and says news of AI finding weaknesses in cryptography took Bitcoin from 60,000 to about 41,000.",
            "On the **Epoch Capability Index**, which blends dozens of benchmarks, progress has run over twice as fast since October 2025.",
            "Specific plans break because the pace keeps rising: Fable was released and then banned, SpaceX bought Cursor, Gemini recovered with Carbon and Neon. Leaving **newspapers for AI** is the kind of direction that stays right.",
            "Software today is like the **1700s before the Industrial Revolution**, with \"the same boats as Caesar\". One person with 100 agents, each maybe 100 times faster than a developer, gets 10,000x leverage.",
            "The physical world stays slow: servers, data centers and skyscrapers take time. He gives **humanoid robots** five to seven years to catch up.",
            "Pick work that feels like play for **10 plus hours a day**, improves with every model release, and isn't in a dying industry or tied to outdated pricing.",
        ],
        "quote": {"text": "The last 50 years of technological progress will be nothing compared to the next 12 months.", "cite": C},
        "watch": None,
        "names": [
            {"name": "Bitcoin (BTC)", "blurb": "Fell from 60,000 to about 41,000 on news of AI finding cryptographic weaknesses, and has not really recovered, he says.", "who": D, "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
            {"name": "Cursor, Instinct, Lovable, Cognition", "blurb": "His examples that the fastest-growing companies of recent years are all software.", "who": D, "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F50C", "tag": "AI agents", "title": "Move one non-coding job, such as research, hiring or marketing, to an agent this week."},
    {"icon": "\U0001F4CF", "tag": "Quality", "title": "Track your revert rate and bug reports per release before giving agents more autonomy."},
    {"icon": "\U0001F9F9", "tag": "Security", "title": "List your third-party packages and have an agent replace the ones you can do without."},
    {"icon": "\U0001F9EA", "tag": "Models", "title": "Test every new model on your own work, then decide which tasks it gets."},
    {"icon": "\U0001F4B8", "tag": "Software costs", "title": "Estimate each paid tool in prompts, and rebuild only those without real lock-in or reliability value."},
    {"icon": "\U0001F9ED", "tag": "Careers", "title": "Choose a direction you believe in and keep detailed plans to three months."},
]

HOT_TAKES = [
    {"take": "I predict that 2027 will be the craziest year in all of human history.", "cite": C, "theme": "why-2027", "why": "dated superlative"},
    {"take": "If you are not running agent loops, rewriting parts of your codebase every week from scratch to make them more secure and more performant, you are falling behind.", "cite": C, "theme": "rewrite", "why": "most engineers disagree"},
    {"take": "How are there still any human programmers?", "cite": C, "theme": "rewrite", "why": "dismisses a profession"},
    {"take": "AI will increase the gap between the people on the frontier and everybody else.", "cite": C, "theme": "one-skill", "why": "against the democratization line"},
    {"take": "Office 365 is just a dying product.", "cite": C, "theme": "what-disappears", "why": "names a dominant product"},
    {"take": "I think software is entering its golden era.", "cite": C, "theme": "why-2027", "why": "contrarian to the software-is-over view"},
]

CLAIMS = [
    {"who": "Elon Musk (cited by David Ondrej)", "claim": "Digital superintelligence will exceed almost all, maybe all, humans at everything in 2027", "metric": "AI ability versus humans", "target": "exceeds almost all humans at everything", "by": "2027-12", "condition": None, "entity": None, "theme": "why-2027"},
    {"who": D, "claim": "Five hyperscalers spend over a trillion dollars in 2027", "metric": "combined hyperscaler spending", "target": "over $1 trillion", "by": "2027-12", "condition": None, "entity": None, "theme": "why-2027"},
    {"who": D, "claim": "AI spending keeps growing in the years after 2027 until AI is the majority of the world economy", "metric": "AI share of the world economy", "target": "majority", "by": None, "condition": None, "entity": None, "theme": "why-2027"},
    {"who": D, "claim": "The next 12 months bring more technological progress than the last 50 years", "metric": "technological progress", "target": "more than the last 50 years", "by": "2027-12", "condition": None, "entity": None, "theme": "why-2027"},
    {"who": D, "claim": "Humanoid robots catch up and robotics transforms the physical world in five to seven years", "metric": "robotics revolution", "target": None, "by": "5-7 years", "condition": None, "entity": None, "theme": "why-2027"},
    {"who": D, "claim": "Performance and security code gets rewritten monthly, then twice a month, weekly, daily and hourly", "metric": "rewrite frequency", "target": "monthly, moving to hourly", "by": None, "condition": "Each new frontier model can write it better", "entity": None, "theme": "rewrite"},
    {"who": D, "claim": "All software collapses into either inference or hosting", "metric": "surviving software categories", "target": "inference or hosting only", "by": None, "condition": None, "entity": None, "theme": "what-disappears"},
]

RELATIONS = [
    {"from": "SpaceX (SPCX)", "rel": "acquires", "to": "Cursor", "note": "After becoming a hyperscaler"},
    {"from": "Anthropic (ANT)", "rel": "competes_with", "to": "OpenAI", "note": "Overtook it as the frontier lab in 2026, he says"},
    {"from": "SpaceX (SPCX)", "rel": "competes_with", "to": "OpenAI", "note": "Grok 5 is on its heels"},
]

LEADS = [
    {"name": "Cloudroom", "heard": None, "who": D, "tie": "founded", "sector": "software",
     "what": "Open-source app for running many AI coding agents locally or in the cloud; passed a $900,000 annual run rate within about three months.",
     "quote": "went from zero to over $800,000 in annual run rate in less than three months", "theme": "software-factory"},
    {"name": "Vectal", "heard": None, "who": D, "tie": "founded", "sector": "software",
     "what": "His first AI startup, built with Sonnet 3.5 around the end of 2024; the interface took him a week or two and would now be one prompt.",
     "quote": "this was the model that I used to build my first AI startup, Vectal", "theme": "why-2027"},
]

REFERENCES = [
    {"kind": "study", "name": "Epoch Capability Index", "by": D, "note": "Combines dozens of coding, math and science benchmarks; his evidence that progress sped up."},
    {"kind": "person", "name": "Lenny Rachitsky", "by": D, "note": "Lenny's Podcast host, whose post on job demand shows which engineering roles grow and shrink."},
    {"kind": "person", "name": "DHH", "by": D, "note": "Ruby on Rails creator, for his one-shot Rust rewrite of Terminal Text Effects."},
    {"kind": "tool", "name": "FFTurbo", "by": D, "note": "His own free, open-source video engine for Apple Silicon, faster than FFmpeg in his tests."},
    {"kind": "tool", "name": "OpenClaw and Hermes Agent", "by": D, "note": "Personal agents that, from early 2026, could be trusted with email and calendar."},
    {"kind": "show", "name": "Build Anything with ChatGPT", "by": D, "note": "His 2023 video on AI coding, now over a million views."},
]

OTHER_NEWS = [
    {"icon": "\U0001F5D3", "title": "His 2026 timeline of model jumps: **Opus 4.5 and 4.6** made AI coding click, Fable 5 made anything feel buildable, GPT-6 Astra led for three weeks, and Opus 5.5 confirmed there was no slowdown.", "tag": "AI models"},
    {"icon": "\U0001F3AC", "title": "A **Nuremberg movie trailer** made by one person with AI blew up on Twitter, his example that film, audio and art now move at software speed.", "tag": "Culture"},
    {"icon": "\U0001F4AC", "title": "Lab chiefs he quotes from the past month: Sam Altman says we are on the **eve of singularity**, and Dario Amodei says \"this thing really starts to snowball\".", "tag": "AI"},
]

GLOSSARY = [
    {"term": "Agent loop", "def": "An agent task that restarts on its own, so work continues without a new prompt."},
    {"term": "Cloud agent", "def": "An agent running on a remote machine, so it isn't limited by your laptop or stopped when it is off."},
    {"term": "Harness", "def": "The program around a model that lets it act, such as Claude Code, Codex, Antigravity or Cursor."},
    {"term": "Director", "def": "An agent that supervises other agents and unblocks them in the owner's style."},
    {"term": "Revert rate", "def": "The share of shipped changes that later have to be undone."},
    {"term": "Uncensored model", "def": "An open model with its refusals removed, so it answers requests closed models decline."},
    {"term": "Agent native", "def": "Starting every task with an agent, in every part of the business, and writing no code by hand."},
]

PLAYBOOK = [
    {"name": "Become agent native", "ai": "agents", "kind": "workflow", "when": "every working day",
     "what": "Ondrej's checklist for working at the frontier.",
     "steps": ["Write no code by hand.", "Use AI for marketing, product, customer support, hiring and recruiting too.", "Try every frontier model and experiment yourself.", "Pick the model and the reasoning effort yourself.", "Know where your agents run: cloud, local or work trees.", "Know how each harness works and when to use it.", "Pay for more than one top-tier plan.", "Assume the models of the next two months will be much better."],
     "tool": "Claude Code, Codex, Antigravity", "who": D, "theme": "one-skill"},
    {"name": "Dependency-removal loop", "ai": "coding", "kind": "tip", "when": "continuously",
     "what": "Run an agent loop that goes through your code, rewrites third-party packages from scratch and removes them, then let loops maintain the result.",
     "steps": [], "tool": "Any coding agent", "who": D, "theme": "rewrite"},
    {"name": "Check that agents aren't shipping slop", "ai": "coding", "kind": "workflow", "when": "every release",
     "what": "Measure quality instead of reading every change.",
     "steps": ["Keep a clear changelog of what each update does and why.", "Track revenue, in-app usage and bug reports.", "Compare each release's stability with earlier versions.", "If it got buggier, ship a quick hotfix.", "Measure how many commits get reverted; if very few do, give agents more autonomy."],
     "tool": "GitHub", "who": D, "theme": "software-factory"},
    {"name": "Match the model to the task", "ai": "coding", "kind": "tip", "when": "before each task",
     "what": "Opus 5.6 for visuals and investigation, Gemini 4 Neon for optimization, GPT-6.3 Astra for reviews and editing.",
     "steps": [], "tool": "Opus 5.6, Gemini 4 Neon, GPT-6.3 Astra", "who": D, "theme": "models"},
    {"name": "Benchmark new models on your own work", "ai": "agents", "kind": "tip", "when": "at every model release",
     "what": "Build something real with each new model and compare it on your own tasks, so you know when to switch.",
     "steps": [], "tool": None, "who": D, "theme": "models"},
    {"name": "Port a finished app to other platforms", "ai": "coding", "kind": "workflow", "when": "after one version is polished",
     "what": "Use the finished version as the example for the rest.",
     "steps": ["Polish one platform first.", "Tell the agent to use it as the example and make it work the same on mobile, Linux or Windows.", "Add a bunch of tests to catch regressions."],
     "tool": "Any coding agent", "who": D, "theme": "what-disappears"},
    {"name": "Price software in prompts", "ai": "business", "kind": "tip", "when": "before paying for or renewing a tool",
     "what": "Ask how many prompts it would take to rebuild, then weigh that against price, reliability and lock-in.",
     "steps": [], "tool": None, "who": D, "theme": "what-disappears"},
    {"name": "Scan research papers for suspicious data", "ai": "research", "kind": "tip", "when": "one-off investigations",
     "what": "Ask an agent to collect a large set of papers through an API and find the primary sources for suspicious data or images.",
     "steps": [], "tool": "Opus 5.6 or Gemini 4 Neon", "who": D, "theme": "one-skill"},
]
