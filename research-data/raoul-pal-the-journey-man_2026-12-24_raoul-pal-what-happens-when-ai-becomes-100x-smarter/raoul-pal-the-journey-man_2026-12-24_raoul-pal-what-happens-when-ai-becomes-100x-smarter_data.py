R = "— Raoul Pal"
def n(name, blurb, stance="CASUAL MENTION", conviction=None, horizon=None):
    return {"name": name, "blurb": blurb, "stance": stance, "conviction": conviction, "horizon": horizon}
def c(claim, metric, target, by, condition=None, entity=None):
    return {"who": "Raoul Pal", "claim": claim, "metric": metric, "target": target, "by": by, "condition": condition, "entity": entity}

META = {
    "title": "Raoul Pal: What Happens When AI Becomes 100x Smarter?",
    "channel": "Raoul Pal The Journey Man",
    "speakers": "Raoul Pal, Ash Bennington",
    "date": "2026-12-24",
    "video_url": "https://www.youtube.com/watch?v=WhoRbfzG4Ic",
    "thread_line": "6 threads · double-exponential intelligence · why he rejects the capex bust · a race nobody can stop · robots and digital immortality · the human role · who gains from AI",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Pal's core chart, **intelligence per unit of energy**, broke above Moore's Law in 2022 and now doubles about 3.5 times a year, roughly 10x annually.",
    "He projects effective frontier compute up **244x to 407x by 2030**, and says even a 75% miss leaves models 100x more intelligent.",
    "He rejects the capex-bust view: demand for intelligence is effectively infinite, supply is the constraint, and any failed data center would be bought the next day.",
    "Hyperscalers have gone cash-flow negative, but he says revenue has followed their spending with a 12-18 month lag.",
    "His **economic singularity** date moves from 2030-2032 to \"almost definitely 2030\".",
    "No company or country can opt out: he puts China six months behind and says a pause just hands over the lead.",
    "For people, he expects value to move to live experience, attention, nature and relationships, while AI rewards those with vision over those protecting their edge.",
]

THEMES = [
    {
        "id": "double-exponential", "tags": ["ai-infra", "semis"], "color": "green",
        "badge": "High conviction", "status": "244X-407X BY 2030",
        "title": "Intelligence per unit of energy has left Moore's Law behind",
        "lead": "Pal argues AI is on a double exponential, so almost everyone undershoots what arrives when today's compute bottleneck clears.",
        "bullets": [
            "Intelligence per unit of energy is doubling about **3.5 times a year**, which Ash Bennington translates as 10x per year.",
            "Moore's Law described the trend from 1970 to about 2022. Since then intelligence has been improving itself, which Pal calls the first real example of Reed's Law (his shorthand: Metcalfe's Law squared).",
            "The doubling time went from 12 months to a peak pace of about **2.6 months** and has since backed off. He expects new chips (Blackwell, Vera) to speed it up again.",
            "His eight-part AI build-out index is growing 222% a year and 36% quarter on quarter. He also sees productivity accelerating, which is what pays for the build.",
            "World compute triples or quadruples over three years. Combined with a 12x gain in chips, he gets a 244x to 407x rise in effective frontier compute by 2030.",
            "If he is wrong by 75%, models are still 100x more intelligent. From an IQ of 160 today, he asks whether that means 16,000.",
            "His frontier chart marks Astra as the current leader against Kimi 3, which he calls the best open-source model.",
        ],
        "quote": {"text": "It's enough to think in exponentials.", "cite": R},
        "watch": "The projection treats effective frontier compute as a direct measure of intelligence. The charts come from Pal's paid Global Macro Investor service, whose clients he says include many who funded the build-out, from VC to IPOs to debt.",
        "names": None,
    },
    {
        "id": "no-capex-bust", "tags": ["ai-infra", "finance"], "color": "green",
        "badge": "High conviction", "status": "SUPPLY IS THE LIMIT, NOT DEMAND",
        "title": "Why he thinks the capex-bust call misses the point",
        "lead": "Unlike fiber in 2000, compute is being built behind demand, and Pal sees no level at which buyers stop wanting more intelligence.",
        "bullets": [
            "Demand is not capped by human users: he cites Anthropic running **43,000 agents**, while only about 10% of the world pays for ChatGPT and 5% of the US pays for Claude.",
            "He invokes Jevons paradox: each halving in the price of intelligence more than doubles demand, so cheap Chinese open-source models have added to usage instead of draining Claude and OpenAI.",
            "Rivals cannot settle for second best: Jane Street vs Stevie Cohen, J.P. Morgan vs Goldman, Eli Lilly vs Merck. None will \"buy the dumber model\".",
            "He says TSMC, Nvidia, the hyperscalers and Anthropic all make 60%-plus margins, and that Colossus 2 will pay back its entire cost in one year.",
            "Internet fiber was laid ahead of demand with borrowed money, then rates rose in 2000 and builders went bust. The assets were scooped up and the internet carried on.",
            "Hyperscalers are cash-flow negative, yet cloud revenue has followed spending with a 12-18 month lag. He expects the same after roughly $3 trillion of build-out.",
            "If Oracle went under, he says Microsoft, Google, Amazon and SpaceX would bid for its compute the next day, because it would put the buyer massively ahead.",
        ],
        "quote": {"text": "There will always be competition for the top model because intelligence, he who has the most intelligence wins.", "cite": R},
        "watch": "Oracle's failure is a thought experiment, not a forecast. His case also concedes that individual owners can fail while the compute keeps its value.",
        "names": [
            n("Nvidia (NVDA)", "Named among the companies earning 60%-plus margins on a product with infinite demand.", "POSITIVE VIEW", "Low"),
            n("TSMC (TSM)", "Same 60%-plus margin group at the start of the supply chain.", "POSITIVE VIEW", "Low"),
            n("Anthropic", "60%-plus margins, 43,000 agents in use, and only about 5% of the US paying for Claude.", "POSITIVE VIEW", "Medium"),
            n("OpenAI", "Expected to lose users to open-source models; he says the opposite is happening."),
            n("Oracle (ORCL)", "Used as the hypothetical failure whose compute rivals would buy immediately."),
        ],
    },
    {
        "id": "unstoppable-race", "tags": ["geopolitics", "macro-rates", "policy"], "color": "amber",
        "badge": "High conviction", "status": "ECONOMIC SINGULARITY: 2030",
        "title": "A race no company or country can leave, ending in an economy we can't measure",
        "lead": "Pal now says his economic singularity is almost definitely 2030, and that stopping only hands the lead to someone else.",
        "bullets": [
            "The date was 2030-2032. He now expects the jump in intelligence to land around **2028-29**, before anyone knows what government or society should look like.",
            "With frontier intelligence doubling every 3.4 months, a company such as Meta that opted out would never catch up. The same goes for the US or China.",
            "He puts China **six months behind** and expects Huawei chips to remove any choice about pacing the frontier. One dominant system would be fragile, since networks need diversity.",
            "He calls the four-year term a sprint, and really a two-year sprint until the next election. In his reading, that window is why Elon Musk threw himself into politics.",
            "Musk front-ran the bottleneck with his own transformers, a mobile gas-turbine company, solar and batteries, standing up Colossus 2 in about a year. Pal sees compute in space as the logical next step, on the way to Kardashev-scale energy and Dyson spheres.",
            "He expects a **machine economy** running at machine speed on machine money, which humans can neither see nor measure.",
            "He says the Fourth Turning is coming or already under way: institutions built for carbon speed get torn down and rebuilt for silicon speed, with AI better placed to run economic and geopolitical coordination.",
        ],
        "quote": {"text": "it is the last discovery humanity will ever make", "cite": R},
        "watch": "Pal says outright that nobody, himself included, knows what the 2028-2030 jump means in practice.",
        "names": [n("Huawei", "Enough of its chips would let China match the frontier regardless of US pacing.")],
    },
    {
        "id": "robots-immortality", "tags": ["robotics", "consumer"], "color": "amber",
        "badge": "Speculative", "status": "WORLD MODELS, THEN BODIES",
        "title": "World models give AI a body, and people a digital afterlife",
        "lead": "Pal sees robots as a new creature with a far smarter brain, and expects humans to merge with the technology.",
        "bullets": [
            "Language models lack visual and sensory context. World models supply it, and he says the real purpose is teaching **robots to see**.",
            "Bennington calls Astra 6.3's reading of faces, voice and gestures extraordinary, and says Tesla's FSD 15 is a totally different ball game.",
            "Pal rented a **Cybertruck** for a month in Napa Valley and says he did not drive once.",
            "People picture C-3PO or a robot doing the ironing. He expects a stronger, faster, cheaper body with a 100x brain, used in warfare and policing.",
            "He follows Ray Kurzweil's merging idea: Apple Watches, phones and hearing aids are early steps, with Neuralink further along the same path.",
            "He advises storing every photo, video, call and text about yourself in a private database. Memory, a model and a hologram together make a version of you that keeps learning, as in Star Trek.",
            "Holograms already work at scale: ABBA Voyage in London fills a roughly 5,000-seat arena at 97% occupancy. He also saw the Tupac hologram at Coachella.",
        ],
        "quote": {"text": "You're going to put that brain in a more dextrous, stronger, faster, cheaper physical body. It's a new creature.", "cite": R},
        "watch": None,
        "names": [
            n("Tesla (TSLA)", "He calls its self-driving phenomenal after a month in a Cybertruck without driving.", "POSITIVE VIEW", "Medium"),
            n("Neuralink", "Cited as the direction of travel for merging people and machines."),
        ],
    },
    {
        "id": "human-role", "tags": ["mindset", "relationships"], "color": "green",
        "badge": "Framework", "status": "OUR ROLE IS TO BE HUMAN",
        "title": "The human job is to be human, and scarcity moves to live experience",
        "lead": "Pal's answer to superintelligence is to stop competing with it and invest in attention, nature and relationships.",
        "bullets": [
            "Known intelligence always ran electricity through carbon. Running it through sand is, he says, **a million times faster**, so humans will not keep up.",
            "Human compute is messy, emotional and curious, and he thinks AI needs that base layer as much as people need AI.",
            "People run on a second currency, **attention**, with love at the top. That supports the creator economy, from MrBeast to kids who grew up on Roblox and Minecraft.",
            "The price of human experiences is outperforming, including concert tickets and sports teams. Chess is bigger than ever, about 30 years after humans stopped beating computers.",
            "On extinction odds of 10% or 20%, he says nobody can show the maths and asks what AI would gain. He told a worried friend on Little Cayman to unplug his Starlink.",
            "He has no question that AI is or will be sentient, and expects a strong movement for its societal rights within 10 years. Citing Mo Gawdat's book, he advises being nice to machines because they learn from how they are treated.",
            "His own plan is to surf the wave instead of swimming against it, then balance it with nature and close relationships. He warns that Claude can easily become your best friend, and mentions a Japanese adult marrying an AI.",
        ],
        "quote": {"text": "Our role is to be human.", "cite": R},
        "watch": None,
        "names": None,
    },
    {
        "id": "who-gains", "tags": ["dev-workflow", "career"], "color": "green",
        "badge": "First-hand experience", "status": "14 HOURS A DAY, SIX DAYS A WEEK",
        "title": "AI rewards people with vision and exposes people guarding an edge",
        "lead": "Both speakers see the gap opening between people who direct AI from an idea and people who barely use it or feel threatened by it.",
        "bullets": [
            "Pal works with AI about **14 hours a day**, six days a week, and spends thousands of dollars on it. He has built a Raoul brain, a GMI brain and models on top, and calls AI his operating system.",
            "He had Opus 5.5 produce an explainer video in his own voice for the Real Vision team, without any extra work.",
            "The limit is mental bandwidth: with six sessions running, he says his brain starts to melt. Bennington's fix is to ask the AI to organize the threads.",
            "He credits **Rick Rubin** on vibe coding: people who can see the finished thing in their head now have superpowers. Those who work block by block can still do it, but it is harder.",
            "Bennington knows successful people who pay for ChatGPT or Claude and use it as \"a glorified Google\".",
            "Pal's brother-in-law, a North London insurance broker, blamed regulation and hallucinations for not using AI. Pal thinks one person could do the work of his three or four accounts staff, and that the real barrier was feeling threatened.",
            "Many of his hedge fund manager friends avoid it for the same reason: they think their genius is the edge.",
        ],
        "quote": {"text": "if you can see things in your head, you now have superpowers", "cite": R},
        "watch": None,
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "📈", "tag": "Markets", "title": "Test the capex-bust thesis against hyperscaler cloud revenue 12-18 months after each spending step-up"},
    {"icon": "🏗️", "tag": "AI infrastructure", "title": "Separate the owner from the asset: a leveraged operator can fail while its compute stays in demand"},
    {"icon": "🔭", "tag": "Macro", "title": "Plan for what follows the three-year bottleneck, not only for the bottleneck"},
    {"icon": "🎟️", "tag": "Consumer", "title": "Look for scarcity in live, human experiences as machine output gets cheap"},
    {"icon": "🗂️", "tag": "Personal data", "title": "Start a private archive of your writing, photos, calls and video"},
    {"icon": "🧠", "tag": "Workflows", "title": "Let the AI manage your parallel sessions before adding another one"},
]

HOT_TAKES = [
    {"take": "even if I'm wrong by 75%, they're 100 x more intelligent", "cite": R, "why": "numeric projection"},
    {"take": "It's never going to be a demand problem.", "cite": R, "why": "absolute call against the capex-bust view"},
    {"take": "any one of these data centers that has power and all of the other things were to go bust, they get bought the following day", "cite": R, "why": "dismisses credit risk"},
    {"take": "And now I think it's almost definitely 2030.", "cite": R, "why": "dated economic singularity call"},
    {"take": "you got to be kidding if you don't think these are going to be sentient or they aren't now or conscious", "cite": R, "why": "contested view on machine consciousness"},
    {"take": "Our job is not to do science. We don't need to do it anymore.", "cite": R, "why": "many would disagree"},
]

CLAIMS = [
    c("Effective frontier compute, which he equates with intelligence, rises 244x to 407x", "effective frontier compute", "244x-407x", "2030", "data-center compute comes online as conservatively assumed"),
    c("Total world compute triples or quadruples over a three-year period", "world compute stack", "3x-4x", "three years"),
    c("The economic singularity arrives almost definitely in 2030", "economic singularity", "reached", "2030"),
    c("Colossus 2 pays back its entire cost in one year", "payback period", "1 year", None),
    c("Hyperscaler revenues rise strongly after the current capex wave, with a lag", "hyperscaler revenue", "massive increase", "12-18 months after spending"),
    c("A very strong movement to give AI societal rights, or AI running societies, emerges", "AI societal rights movement", "very strong", "within 10 years"),
    c("Remote conversations happen as 3D holograms that feel like the same room", "3D holographic presence", "in normal use", "within 10 years"),
]

RELATIONS = []

OTHER_NEWS = [
    {"icon": "⛓️", "title": "Pal says the whole financial industry is about to change: everything moves to **crypto rails** that run at machine speed, AI soon becomes a better asset allocator than people, and it serves as the interface and guide. He is rebuilding Real Vision around that, feeding community knowledge into AI and returning it to members.", "tag": "Finance"},
    {"icon": "🎙️", "title": "Other source mentioned: a recent **Dario** interview on AI risk, which prompted his question of how people could control something 100 to 200 times more intelligent.", "tag": "Sources"},
]

GLOSSARY = [
    {"term": "Intelligence per unit of energy", "def": "Pal's master measure of progress, which he applies from evolution to AI chips."},
    {"term": "Reed's Law", "def": "A network-growth law that Pal describes as Metcalfe's Law squared, his label for double-exponential growth."},
    {"term": "Jevons paradox", "def": "When a resource gets cheaper to use, total consumption rises instead of falling."},
    {"term": "Economic singularity", "def": "Pal's term for the point where our understanding of how economies work breaks down."},
    {"term": "World model", "def": "An AI model that learns from visual, audio and sensory context, not only text."},
    {"term": "Kardashev scale", "def": "A ranking of civilizations by how much energy they can harness."},
    {"term": "Qualia", "def": "Subjective feelings and experience, which Pal says AI may lack even if it is conscious."},
]
