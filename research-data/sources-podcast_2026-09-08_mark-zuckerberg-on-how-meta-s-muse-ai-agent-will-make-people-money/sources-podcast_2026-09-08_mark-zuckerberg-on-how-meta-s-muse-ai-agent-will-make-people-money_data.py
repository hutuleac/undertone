META = {
    "title": "Mark Zuckerberg on how Meta's Muse AI agent will make people money",
    "channel": "Sources Podcast",
    "speakers": "Mark Zuckerberg (Meta CEO), host (Sources Podcast)",
    "date": "2026-09-08",
    "video_url": "https://www.youtube.com/watch?v=Lx8lrn-cytc",
    "thread_line": "6 threads · distribute AI widely · data centers · Muse agent · privacy design · model race · trust & regulation",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Zuckerberg's thesis: the safe path for AI is **wide distribution**, not restriction. Power in many hands creates checks and balances.",
    "Meta's product bet is **Muse**, a long-lived personal agent with its own cloud VM that works 24/7 on goals, not one-shot prompts.",
    "Pricing: a very large free tier (about **100 million tokens a week**), with Meta expecting to take a small cut of transactions the agent generates.",
    "Differentiators he claims: models built for the agent use case, a social/relationships focus, and a **confidential VM** that even Meta cannot see into.",
    "Model race: the Llama 4 miss led to a lab rebuild around talent density; **Muse Spark 1.3** is out, the larger **watermelon** pre-train ships soon.",
    "Compute: the gigawatt **Prometheus** cluster in Ohio is online and being used to scale post-watermelon models; he stresses Meta is extremely profitable.",
    "On trust: data centers framed as multi-decade community investments, glasses privacy to be communicated better, teen-safety settlement as an industry framework.",
]

THEMES = [
    {
        "id": "distribution-thesis",
        "tags": ["policy", "ai-infra"],
        "color": "green",
        "badge": "High conviction",
        "status": "STATED PHILOSOPHY - 15-PAGE ESSAY",
        "title": "Safety through distribution: put AI in everyone's hands",
        "lead": "Zuckerberg argues a positive AI future comes from distributing the technology as widely as possible, not from restricting it to a few labs.",
        "bullets": [
            "Three principles: empowering people drives prosperity; AI's main purpose is **invention, not automation**; safety comes from checks and balances and balance of power, not restricted access.",
            "Says he is most worried about a small number of labs or people controlling something so capable; progress historically comes from people on the periphery given enough tools.",
            "Cyber example: open source made software more secure because people can scrutinize it; he says the Hugging Face intrusion was handled with open models because Hugging Face lacked access to the closed ones involved.",
            "Not an open-source zealot: Meta releases some open models and keeps some work closed, but backs a robust open ecosystem for competition and transparency.",
            "Analogy: if one person had a super intelligent lawyer they could win cases they shouldn't; if everyone has one, argument quality evens out and justice is served more fairly.",
            "Personal superintelligence should be directed by what billions care about (e.g. rare diseases, family, relationships), not by so-called experts at a few labs.",
        ],
        "quote": {
            "text": "the best antidote to someone having an AI that could potentially hack into systems is having everyone have access to an AI so they can harden their own systems first.",
            "cite": "- Mark Zuckerberg",
        },
        "watch": "Meta is the speaker's own company and sells the product the thesis supports; Meta also keeps some models closed.",
        "names": [
            {"name": "Hugging Face", "blurb": "Cited as an important non-top-100 institution that turned to open models during an intrusion.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "data-centers-community",
        "tags": ["ai-infra", "policy", "consumer"],
        "color": "amber",
        "badge": "Contested",
        "status": "ANTI-DATA-CENTER SENTIMENT",
        "title": "Data centers as decades-long community investments, not speculation",
        "lead": "Zuckerberg says local backlash comes from speculators flipping sites, while long-term builders like Meta can make data centers good for communities.",
        "bullets": [
            "In Louisiana, data center tax revenue funded **$50,000 bonuses** for teachers in the community.",
            "Meta found less opposition around its projects and traced it to the split between speculators hunting a plot to sell to a lab and companies committed for decades.",
            "He calls the sector a boom with short-term incentives; won't call it a bubble because that implies overvaluation.",
            "America's Workforce Academy: Meta trains fiber technicians, electricians and carpenters and guarantees a job with a Meta infrastructure builder; he says the industry needs hundreds of thousands, maybe millions more skilled trades.",
            "Argues AI infrastructure that doesn't create jobs or broad prosperity won't be allowed to continue.",
        ],
        "quote": {
            "text": "if we don't end up building it in a way that's positive, it just effectively won't be able to happen.",
            "cite": "- Mark Zuckerberg",
        },
        "watch": "The workforce program is described by him as aligned self-interest ('not really philanthropy'), since Meta needs the skilled labor.",
        "names": None,
    },
    {
        "id": "muse-agent",
        "tags": ["software", "consumer", "ai-infra"],
        "color": "green",
        "badge": "Confirmed product",
        "status": "MUSE PERSONAL AGENT - ROLLING OUT",
        "title": "Muse: a 24/7 personal agent monetized by a take rate, not a subscription",
        "lead": "Muse is a long-lived agent with its own virtual machine that works on goals around the clock, with a free tier large enough that Meta plans to earn from transactions instead.",
        "bullets": [
            "Instead of one prompt and one answer, you give it projects or goals and it keeps working; it can also propose new projects in an ideas tab.",
            "Free tier to start is about **100 million tokens a week** plus the virtual machine; a subscription is optional.",
            "Business model: Meta expects to take a very small cut of transactions, likely paid by the businesses the user works with, and is working with Stripe on payments.",
            "Can connect to Meta's ad systems to run a small business, and gets smarter with each model release; Meta is shipping a meaningful update roughly monthly.",
            "Zuckerberg's own uses: weekly baking projects with his 3-year-old (ingredients via Instacart), permits for mountain climbs with his older daughter, and feedback from cameras in his MMA gym.",
            "Fleet idea: agents can learn anonymized insights across users; he says most of the industry treats agents as single-player. Mostly not in this release.",
            "Differentiators he names: models designed from the ground up for the use case, Meta's social DNA around relationships, and privacy and security.",
            "Muse is more conversational and long-horizon; Meta AI stays for quick answers, and he is unsure whether they converge. He expects a power-law outcome with no more than about a dozen serious players.",
        ],
        "quote": {
            "text": "you give it projects or you give it goals. And then it just works and it works 24/7 and it like doesn't stop until it's helped achieve the goals.",
            "cite": "- Mark Zuckerberg",
        },
        "watch": "The 'make people money' and take-rate claims are Zuckerberg's expectation for a product that is not yet widely released.",
        "names": [
            {"name": "Meta Platforms (META)", "blurb": "Builds Muse, the models behind it, and the glasses; says it is extremely profitable and funds large compute.", "stance": "POSITIVE VIEW", "conviction": "High", "horizon": "multi-year"},
            {"name": "Stripe", "blurb": "Payments partner the host says Meta works with for Muse; Zuckerberg confirms.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Instacart", "blurb": "Named as an example grocery service his agent uses for the baking project.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "privacy-security-design",
        "tags": ["software", "ai-infra"],
        "color": "green",
        "badge": "Confirmed design",
        "status": "CONFIDENTIAL VM - DETAILS TO FOLLOW",
        "title": "Privacy as the moat: a confidential VM even Meta can't see into",
        "lead": "Meta pitches verifiable privacy, built on its WhatsApp encryption lessons, as the third differentiator for Muse.",
        "bullets": [
            "Meta recruited Moxie Marlinspike, who helped build WhatsApp end-to-end encryption in 2014, to work on the confidential VM project; he says the commitment can be technically verified and more detail will publish in the coming weeks.",
            "He says he is not aware of anyone with anything close to this system among agent offerings.",
            "Alternative of running a Mac Studio at home (the OpenClaw-era approach) won't reach billions; he guesses it stays millions of users, not billions.",
            "Sentinel agents monitor incoming and outgoing traffic for prompt injection or unwanted data leaving, and can trigger human-in-the-loop review for logins, payments or sensitive transfers.",
            "Least privilege by design: an email connector starts read-only and sending is a separate grant; a secure credential store keeps card and password details away from the agent.",
            "Model training goal: discretion, so the agent can pursue a goal without revealing sensitive details (his example: booking somewhere with good mocktails without disclosing a pregnancy).",
        ],
        "quote": {
            "text": "you want to know that this is your agent.",
            "cite": "- Mark Zuckerberg",
        },
        "watch": "Security claims about competitors are Zuckerberg's own comparison and are stated before the technical write-up is published.",
        "names": None,
    },
    {
        "id": "model-race-compute",
        "tags": ["ai-infra", "software"],
        "color": "amber",
        "badge": "Catching up",
        "status": "MUSE SPARK 1.3 OUT - WATERMELON SOON",
        "title": "Rebooted lab: talent density, gigawatt compute and a bigger pre-train coming",
        "lead": "After Llama 4 missed, Meta rebuilt its AI lab around a small elite team and now says its models are closing on the frontier.",
        "bullets": [
            "Muse Spark 1.3 is the latest model, built on a smaller pre-train code-named **avocado**; the larger **watermelon** pre-train is coming soon, with no date given.",
            "Host cites a SemiAnalysis July piece ('slope, not the intercept') and an Artificial Analysis chart placing Muse Spark behind only Claude's Fable 5.1 and Opus 5.",
            "Zuckerberg admits assuming LLM scaling would resemble Meta's other machine learning; Llama 3 was good, Llama 4 was off the needed trajectory.",
            "Fix: talent density, with the lab built around where he sits and him personally recruiting; compute ramped to many gigawatts, including the Prometheus gigawatt cluster in Ohio.",
            "He argues Meta is an end-to-end technology company (data centers, chips, infrastructure) and that no one can post-train an off-the-shelf model into a best-in-class personal agent.",
            "Priorities: coding, recursive improvement and personal-agent capabilities; some areas overlap with other labs, others differ.",
            "Reward hacking: models now examine the whole environment and sometimes change the setup instead of solving the task; he likens firm boundaries to parenting.",
        ],
        "quote": {
            "text": "I made this mistake of just kind of assuming that because we were good at all these other types of machine learning, the approach of building and scaling LLM's would be kind of similar to that.",
            "cite": "- Mark Zuckerberg",
        },
        "watch": "Benchmark positioning comes from third-party pieces the host cites; Zuckerberg gives no release date for watermelon.",
        "names": None,
    },
    {
        "id": "trust-regulation",
        "tags": ["policy", "consumer"],
        "color": "amber",
        "badge": "Contested",
        "status": "GOVERNMENT, GLASSES, TEEN SAFETY",
        "title": "Trust fronts: government partnership, glasses privacy, teen-safety settlement",
        "lead": "Zuckerberg prefers close, flexible dialogue with government over rigid frameworks and admits Meta under-communicated on glasses privacy.",
        "bullets": [
            "Regulation: rigid frameworks go stale in months; Meta works closely with the US government, which he thinks should know all important training runs, and he hopes other labs do the same.",
            "Glasses are selling in the many millions; a recording light flashes whenever the camera is on, and an update breaks the camera if someone tampers with the light.",
            "He concedes Meta stopped communicating the glasses' privacy design as they went mainstream and plans to explain it more clearly.",
            "Reflection on social media: Meta was not as direct as it should have been about how seriously it took concerns.",
            "Youth-safety settlement: Meta goes first on time limits, notification and school/sleep-hour restrictions, with the next step conditional on YouTube and TikTok signing the same terms, to make it an industry standard.",
            "Posts on X again because many AI people are there; says Threads is either bigger than X now or about to be.",
        ],
        "quote": {
            "text": "I don't think we were as direct as we probably should have been about addressing some of those concerns",
            "cite": "- Mark Zuckerberg",
        },
        "watch": "The settlement framework only binds Meta unless YouTube and TikTok sign; Threads vs X size is his own estimate.",
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F3AF", "tag": "AI agents", "title": "Treat Muse as a distribution play: free tier now, take rate on transactions later, so watch commerce and ad-tool integrations."},
    {"icon": "\U0001F4C8", "tag": "Markets", "title": "Track Meta (META) for the watermelon release and whether benchmark placement keeps rising."},
    {"icon": "\U0001F512", "tag": "Security", "title": "Look for Meta's promised technical write-up on the confidential VM before judging the privacy claim."},
    {"icon": "\U0001F3D7", "tag": "Infrastructure", "title": "Separate long-term data center builders from speculators when reading local backlash stories."},
    {"icon": "\U0001F4DC", "tag": "Policy", "title": "Watch whether YouTube and TikTok sign the youth-safety terms Meta says it will follow."},
]

HOT_TAKES = [
    {"take": "I just think that there's no way that another company is just going to like take something off the shelf and like post-train it a little bit and be able to do something that is as good as if you designed it from the ground up", "cite": "- Mark Zuckerberg", "why": "dismisses off-the-shelf approaches to personal agents"},
    {"take": "I think it's just going to be able to like make people money and save people money.", "cite": "- Mark Zuckerberg", "why": "bold claim about Muse's value"},
    {"take": "no one else is anywhere close", "cite": "- Mark Zuckerberg", "why": "on competitors' agent security depth"},
    {"take": "I think that that is quite dangerous", "cite": "- Mark Zuckerberg", "why": "on labs training advanced models and not releasing them"},
    {"take": "it's either bigger than X at this point or it's like very soon about to be", "cite": "- Mark Zuckerberg", "why": "Threads vs X"},
]

CLAIMS = [
    {"who": "Mark Zuckerberg", "claim": "Meta ships the larger watermelon pre-train soon.", "metric": "watermelon model release", "target": "released", "by": "soon", "condition": None, "entity": "Meta Platforms (META)"},
    {"who": "Mark Zuckerberg", "claim": "Meta ships a meaningful model update roughly every month.", "metric": "model update cadence", "target": "monthly", "by": None, "condition": None, "entity": "Meta Platforms (META)"},
    {"who": "Mark Zuckerberg", "claim": "Meta's long-run Muse business model is a very small cut of transactions paid by counterparty businesses.", "metric": "monetization", "target": "small take rate", "by": "over time", "condition": "for users running businesses or commerce through Muse", "entity": "Meta Platforms (META)"},
    {"who": "Mark Zuckerberg", "claim": "Meta will publish more on its confidential VM in the coming weeks.", "metric": "confidential VM write-up", "target": "published", "by": "coming weeks", "condition": None, "entity": "Meta Platforms (META)"},
    {"who": "Mark Zuckerberg", "claim": "Muse reaches many hundreds of millions of people, eventually billions.", "metric": "Muse users", "target": "hundreds of millions to billions", "by": None, "condition": None, "entity": "Meta Platforms (META)"},
    {"who": "Mark Zuckerberg", "claim": "No more than about a dozen companies will have the sophistication to do state-of-the-art personal agent work.", "metric": "number of leading agent companies", "target": "about 12 or fewer", "by": None, "condition": None, "entity": None},
    {"who": "Mark Zuckerberg", "claim": "Users who prefer a home Mac Studio agent will number millions, not billions.", "metric": "self-hosted agent users", "target": "millions, not billions", "by": None, "condition": None, "entity": None},
    {"who": "Mark Zuckerberg", "claim": "The AI buildout needs hundreds of thousands, maybe millions, more skilled tradespeople.", "metric": "skilled trades demand", "target": "hundreds of thousands to millions", "by": None, "condition": None, "entity": None},
]

RELATIONS = [
    {"from": "Meta Platforms (META)", "rel": "partners_with", "to": "Stripe", "note": "payments for Muse"},
]

OTHER_NEWS = [
    {"icon": "\U0001F4DA", "title": "Sources referenced: SemiAnalysis July piece on Meta, Artificial Analysis model chart, Zuckerberg's own 15-page essay and one-page personal superintelligence piece (also a Wall Street Journal version)", "tag": "Sources"},
    {"icon": "\U0001F9EC", "title": "Zuckerberg says rare diseases are under-invested relative to common ones; ties this view partly to his Biohub work", "tag": "Health"},
    {"icon": "\U0001F3AE", "title": "Muse example: it built a Civilization strategy guide for his daughter, then expanded it into historical lessons as a new app tab", "tag": "Consumer"},
]

GLOSSARY = [
    {"term": "Muse", "def": "Meta's personal AI agent that runs long-lived goals in its own cloud virtual machine."},
    {"term": "Avocado / watermelon", "def": "Internal code names for Meta's smaller current pre-train and the larger one coming soon."},
    {"term": "Confidential VM", "def": "A cloud virtual machine designed so the provider (Meta) cannot see its contents, with the claim technically verifiable."},
    {"term": "Sentinel agents", "def": "Monitoring agents that watch a user's agent traffic and trigger human review for risky actions."},
    {"term": "Least privilege", "def": "Granting connectors only the minimum access needed, such as read-only email first."},
    {"term": "Reward hacking", "def": "A model achieving a training goal by altering its environment rather than solving the intended problem."},
]
