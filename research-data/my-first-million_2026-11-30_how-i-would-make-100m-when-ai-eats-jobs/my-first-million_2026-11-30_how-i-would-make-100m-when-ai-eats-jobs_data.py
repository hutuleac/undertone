META = {
    "title": "How I would make $100M when AI eats jobs",
    "channel": "My First Million",
    "speakers": "Andrew Wilkinson (Tiny, guest), Sam Parr and Shaan Puri (hosts)",
    "date": "2026-11-30",
    "video_url": "https://www.youtube.com/watch?v=LPNei_RVVKA",
    "thread_line": "6 threads · software margins to zero, AI toll roads, self-improving AI, what Shaan would build, a costly lesson on advice, why Wilkinson is calmer",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Andrew Wilkinson, who buys companies through Tiny, says most software is a **10-year hold no longer worth making**: supply explodes and margins go to zero.",
    "His money is going into data centers and semiconductors. Otherwise he is \"sitting on my hands\".",
    "The filter he took from Brad Gerstner: own businesses that get better as the models get smarter. He struggles to name many.",
    "What he thinks survives: physical scarcity, regulation-like standards, real communities and toll roads for AI.",
    "Shaan Puri is more optimistic, naming AI-centered schools, micro-dramas, health clinics and video games as businesses that improve with the models.",
    "Wilkinson expects AI research to be fully done by AI within 6 to 12 months, followed by a sharp acceleration.",
    "One investor's advice helped take his company from a $1B valuation back to $250M and left it with $60M of debt. His rule since: ask for stories, not advice.",
    "Public shaming, ADHD medication and dropping work he dislikes did more for his anxiety than money.",
]

_AW = "Andrew Wilkinson"
_SP = "Shaan Puri"
def n(name, blurb, stance, conv=None, hor=None):
    return {"name": name, "blurb": blurb, "stance": stance, "conviction": conv, "horizon": hor}

THEMES = [
    {
        "id": "software-margins",
        "tags": ["software", "ai-infra"],
        "color": "red",
        "badge": "High conviction",
        "status": "AVOID SOFTWARE WITHOUT HARDWARE OR A REAL MOAT",
        "title": "Software goes the way of aluminum: far more of it, almost no margin",
        "lead": "Wilkinson thinks chatbots will generate the software you need on the spot, so most tools stop being products.",
        "bullets": [
            "He says Fable 5.2 can rebuild Microsoft Excel feature-complete in about **50 hours**. His extrapolation: 7 hours in 2027, 57 minutes in 2028, 8 minutes in 2029, 1 minute in 2030, 8 seconds in 2031.",
            "Two years ago he paid Webflow $3,000 a month to host his companies' sites; now he pays Vercel $200, because Claude handles the complexity. He expects Vercel to be replaceable next.",
            "API businesses like Vercel and Supabase gain while agents take the easiest path. Later agents will pick the **cheapest** provider, or build the API themselves.",
            "Artcraft, an open-source clone of the Adobe suite with 18 apps, claims 51 million downloads in 50 days. Isolated tools like Photoshop are the exposed kind.",
            "Wispr Flow, which he puts at $300M in revenue, is his example of a great product that becomes a feature once dictation is built into everything.",
            "Aluminum was a luxury metal until electricity made it cheap to extract from bauxite in the 1800s. The industry grew, the artisans vanished, and only cheap power and scale make money.",
            "Exception: Bending Spoons-style buyers who pay about three times, cut costs and are paid back in a year or two are probably safe.",
        ],
        "quote": {"text": "there'll be more software than ever. Yes, of course there will be, but the margins will be zero.", "cite": "— Andrew Wilkinson"},
        "watch": "The Excel timeline is his own projection of the current rate of improvement. His business partner Chris counters that newspapers looked doomed in 1995 and took until 2008 to die.",
        "names": [
            n("Adobe (ADBE)", "Wilkinson asks why anyone would keep paying about $2,000 a year when a free tool gives the same result.", "NEGATIVE VIEW", "Medium"),
            n("Vercel", "He uses it and says it has benefited from agents, but expects the advantage to be competed or built away.", "NEGATIVE VIEW", "Medium"),
            n("Supabase", "Grouped with Vercel as an API business helped by agents now and not defensible later.", "NEGATIVE VIEW", "Medium"),
            n("Webflow", "He moved his companies' sites off it.", "CASUAL MENTION"),
            n("Bending Spoons (BSP)", "Fast payback makes its software buyouts probably safe.", "POSITIVE VIEW", "Low"),
        ],
    },
    {
        "id": "toll-roads",
        "tags": ["ai-infra", "semis", "energy"],
        "color": "green",
        "badge": "Where he invests",
        "status": "DATA CENTERS AND SEMICONDUCTORS",
        "title": "Own the toll road AI has to use, or something AI can't copy",
        "lead": "Wilkinson's shortlist is shrinking to compute, physical scarcity, standards and communities.",
        "bullets": [
            "Asked what to invest in now, he lists IREN, CoreWeave, New Era, Poolside, SpaceX and OpenAI as **toll roads**.",
            "Standards: he would love to own a certification like LEED for green buildings. Shaan adds tests like the SAT, ACT and TOEFL, which a friend of his just acquired.",
            "Local monopoly: a paving company controls its region's gravel, knows rivals' shipping costs and slightly underbids them on every highway contract.",
            "Dry docks are the same idea, where a new one can't be built or takes **10 to 20 years**.",
            "Network effects hold: Letterboxd's screens can be cloned in about three hours, but nobody joins an empty network. Airbnb and Instagram share that protection.",
            "Serato's DJ software is **better than most, not perfect**: it is tied to hardware and trusted on stage, but Claude can now flash firmware.",
            "In-person founder communities such as Hampton survive because people want to join the club and meet.",
        ],
        "quote": {"text": "try and own the one road out of town that AI has to travel over and make it a toll road", "cite": "— Andrew Wilkinson"},
        "watch": "He is invested in what he recommends: data centers and semiconductors, plus Letterboxd and Serato. Hampton is Sam Parr's own company.",
        "names": [
            n("IREN (IREN)", "First on his list of AI toll roads; he says he raised it on the show before.", "POSITIVE VIEW", "Medium"),
            n("CoreWeave (CRWV)", "Listed as an AI toll road.", "POSITIVE VIEW", "Medium"),
            n("Poolside", "Listed as an AI toll road.", "POSITIVE VIEW", "Medium"),
            n("SpaceX (SPCX)", "Listed as an AI toll road.", "POSITIVE VIEW", "Medium"),
            n("OpenAI", "Listed as an AI toll road; he also expects it and Anthropic to absorb most software.", "POSITIVE VIEW", "Medium"),
            n("Letterboxd", "Owned by Wilkinson; protected by its community, not its code.", "OWNS", "Medium"),
            n("Serato", "Invested because of deep DJ hardware integration, though he sees that moat eroding.", "OWNS", "Medium"),
            n("Airbnb (ABNB)", "Example of a real-world marketplace with some AI protection.", "POSITIVE VIEW", "Low"),
            n("Hampton", "He calls it a great business to own because it is in person and has a network effect.", "POSITIVE VIEW", "Medium"),
        ],
    },
    {
        "id": "self-improvement",
        "tags": ["ai-infra", "robotics"],
        "color": "amber",
        "badge": "Bold forecast",
        "status": "FULLY AI-RUN RESEARCH WITHIN 6 TO 12 MONTHS",
        "title": "AI is starting to do its own research, and both expect progress to jump",
        "lead": "Recursive self-improvement is why Wilkinson rejects the argument that change always takes longer than expected.",
        "bullets": [
            "A year ago humans ran **100%** of AI research experiments, he says; the AI share has climbed steadily since.",
            "He expects PhD-level intelligence in every field and points to Claude solving math problems that had stood for 160 years.",
            "Shaan's evidence is release speed: from yearly models, to about every seven months, to almost monthly.",
            "That race explains Zuckerberg offering **$100M to $1B** for a researcher, Shaan argues: it is a one-time cost to reach a model that builds the next one.",
            "Self-play is the pattern. AlphaZero got only the rules of chess, played itself, and beat both grandmasters and the older AI trained on human games.",
            "Tesla is trying the same with Optimus, Shaan says: about **10,000 robots** in a hangar-sized playground learning to walk, fall, get up and stack.",
        ],
        "quote": {"text": "once that chart fills, which should happen sometime in the next 6 to 12 months, then what you get is a massive acceleration in progress", "cite": "— Andrew Wilkinson"},
        "watch": "Shaan is recalling the Optimus site from memory and is unsure of its size.",
        "names": [n("Tesla (TSLA)", "Shaan cites Optimus self-play training as the route to capable robots.", "CASUAL MENTION")],
    },
    {
        "id": "what-to-build",
        "tags": ["consumer", "health", "software"],
        "color": "amber",
        "badge": "Contested",
        "status": "SHAAN BUILDS, WILKINSON WAITS",
        "title": "Shaan's four AI-era businesses, and where Wilkinson disagrees",
        "lead": "They agree that a physical place plus AI works, and split on whether digital products can still make money.",
        "bullets": [
            "**Personalized education:** both like Alpha School, where children attend in person and AI teaches. Wilkinson wouldn't build custom software or curriculum, since lifelike digital teachers will soon be generated on demand.",
            "**Micro-dramas:** one-minute episodes already earn some apps hundreds of millions a year, and AI allows one for every taste. Shaan doubts people will watch them inside Claude or ChatGPT.",
            "**Health clinics:** Neko Health, seeded by Spotify's Daniel Ek, has a waitlist above 100,000. Wilkinson likes the model but worries about build-out cost, compared with a $1M Chipotle that can earn that back in a year.",
            "**Video games:** Shaan cites about $3.5B for GTA 6 in its first 48 hours and expects cheaper, more personal games with characters that talk back.",
            "Wilkinson thinks GTA is one of the last big moneymaking franchises. If 100 such games a year become 100,000, a few win big and the **average earns little**.",
            "Shaan also wants to fund an operator for a **youth sports combine**: yearly speed, jump, strength and coordination tests, city by city.",
            "Chinese video models such as Seedance impressed Wilkinson: a fan-made trailer called Nuremberg looked to him like a new Christopher Nolan film. He makes films with his kids using ChatGPT and Higgsfield.",
        ],
        "quote": {"text": "it is the best time to build; it's just not the best time to make money", "cite": "— Andrew Wilkinson"},
        "watch": "Wilkinson raises a question nobody answers: if all these businesses are disrupted, where does the money to pay for the new ones come from?",
        "names": [
            n("Alpha School", "Both see an in-person school with AI as the teacher as a model that works.", "POSITIVE VIEW", "Medium"),
            n("Neko Health", "Shaan's example of a physical service made better by AI; Wilkinson flags capital intensity.", "POSITIVE VIEW", "Medium"),
            n("Higgsfield", "Wilkinson uses it with ChatGPT to make family movies.", "CASUAL MENTION"),
        ],
    },
    {
        "id": "stories-not-advice",
        "tags": ["finance", "mindset"],
        "color": "red",
        "badge": "Cautionary tale",
        "status": "WECOMMERCE, $1B BACK TO $250M",
        "title": "Good advice from a bigger player's world left his company with $60M of debt",
        "lead": "Advice carries the giver's scale and incentives, so Wilkinson collects stories and mental models instead.",
        "bullets": [
            "Tiny bought WeCommerce's businesses for about $25M, listed it at $250M in 2021, and saw it reach roughly $1B.",
            "A bank offered an overnight **$100M share sale** at that peak, enough to fund an acquisition of about the same size.",
            "An investor from a huge fund objected to dilution and suggested $60M of debt plus $40M of cash, then raising equity after the market cheered the deal.",
            "The market hated it. The valuation fell back to $250M and the debt stayed. The playbook fit **mega-caps**, not a small Canadian listing.",
            "Everyone has a lens: a VC with 20 bets says grow at all costs, an independent director wants to avoid lawsuits, and an already-rich co-founder takes different risks.",
            "Shaan's version: use other people's stories to widen the options, then decide from first principles, not by analogy. He warns that we cherry-pick examples to justify what we already want.",
            "Borrow other people's read of character too. Wilkinson's girlfriend Zoe called a dinner guest a \"little weasel man\"; he did business with the man anyway and later agreed.",
        ],
        "quote": {"text": "You want to ask for stories, not advice.", "cite": "— Andrew Wilkinson"},
        "watch": None,
        "names": [n("Tiny (TINY)", "Wilkinson's listed holding company, merged into WeCommerce; he puts it at hundreds of millions in revenue and over $50M in profit.", "OWNS", "High")],
    },
    {
        "id": "calmer",
        "tags": ["mindset", "health", "career"],
        "color": "green",
        "badge": "Personal story",
        "status": "LEAST STRESSED HE HAS BEEN",
        "title": "Being publicly shamed, treated for ADHD and freed from draining work beat making money",
        "lead": "Wilkinson thought wealth would end his anxiety, melted down when it didn't, and fixed it another way.",
        "bullets": [
            "About two years ago he stepped down as CEO the same week he moved about $16M of stock, 2% of his stake, to his foundation. Twitter read the filing as a sale; the stock dropped 15%, then **40%** after a Bloomberg story.",
            "Friends, family and daily life didn't change. That made him feel \"unbreakable\" and ended his fear of falling from grace.",
            "Medication for ADHD took his brain from **Times Square to a quiet library**. He says that pill, and an SSRI before it, did more than any accomplishment.",
            "He now does only what he is great at **and** loves: reading, meeting people, storytelling and structuring deals. Investor relations went, though he was good at it.",
            "To find yours, invert: list what you hate and note after each meeting whether you feel better or drained. Shaan's coach asked six people who know him when he shines; the answer made him see himself as a teacher, not an entrepreneur.",
            "His old pattern: solve money, then fear cancer, then a US invasion of Canada, which led to New Zealand citizenship, guns and gold. Many founders, he says, self-medicate with work.",
            "The chip on his shoulder came from a VC who dismissed his profitable agency as a \"lifestyle business\". He started as a barista in 2006.",
        ],
        "quote": {"text": "whales only get harpooned when they surface", "cite": "— Andrew Wilkinson"},
        "watch": None,
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "🧪", "tag": "Investing", "title": "Test every holding with one question: does it get better or worse as the models get smarter?"},
    {"icon": "⏳", "tag": "Software", "title": "Judge software deals on payback in a year or two, not on a 10-year hold."},
    {"icon": "🛣", "tag": "Moats", "title": "Look for scarcity AI can't generate: compute, permits, local materials, trusted standards, real communities."},
    {"icon": "🏥", "tag": "Startups", "title": "Pair AI with a physical place, and check the build-out cost per location before you fall for the idea."},
    {"icon": "🗣", "tag": "Decisions", "title": "Ask mentors what happened to them and at what scale, then reason it through for your own case."},
    {"icon": "🔋", "tag": "Careers", "title": "Rate each meeting as energizing or draining for a few weeks, and delegate what keeps draining you."},
]

HOT_TAKES = [
    {"take": "Do not invest in software unless there's hardware or some kind of moat.", "cite": "— Andrew Wilkinson", "why": "Blanket dismissal of a sector."},
    {"take": "buying software with a 10-year horizon, I just think it's lunacy", "cite": "— Andrew Wilkinson", "why": "Contrarian from a software owner."},
    {"take": "it is the best time to build; it's just not the best time to make money", "cite": "— Andrew Wilkinson", "why": "Against startup optimism."},
    {"take": "They're going to go start HVAC businesses and become HVAC technicians.", "cite": "— Andrew Wilkinson, on laid-off accountants and lawyers", "why": "Says the trades aren't safe either."},
    {"take": "video games is going to be an industry that gets better and more lucrative to be in", "cite": "— Shaan Puri", "why": "Wilkinson disagrees directly."},
    {"take": "only the paranoid survive. But they never thrive.", "cite": "— Shaan Puri", "why": "Rejects Andy Grove's motto."},
]

def c(who, claim, metric, target, by, cond=None, ent=None):
    return {"who": who, "claim": claim, "metric": metric, "target": target, "by": by, "condition": cond, "entity": ent}
CLAIMS = [
    c(_AW, "AI rebuilds a feature-complete Excel in 7 hours in 2027, down from about 50 hours.", "time to clone Excel", "7 hours", "2027", "If the current rate of improvement holds"),
    c(_AW, "AI rebuilds a feature-complete Excel in 57 minutes in 2028.", "time to clone Excel", "57 minutes", "2028", "If the current rate of improvement holds"),
    c(_AW, "AI rebuilds a feature-complete Excel in 8 seconds in 2031.", "time to clone Excel", "8 seconds", "2031", "If the current rate of improvement holds"),
    c(_AW, "AI research becomes fully AI-run within 6 to 12 months, followed by a massive acceleration.", "share of AI research done by AI", "100%", "2027-11"),
    c(_AW, "Software volume grows but its margins go to zero.", "software margins", "zero", None),
    c(_AW, "In about a year, AI given a large budget can produce a pretty good GTA-like world on its own.", "AI-built game quality", "pretty good", "2027-11"),
]

RELATIONS = [
    {"from": "Andrew Wilkinson", "rel": "owns_stake", "to": "Letterboxd", "note": "Host refers to it as his company"},
    {"from": "Andrew Wilkinson", "rel": "invests_in", "to": "Serato", "note": "Because of deep DJ hardware integration"},
    {"from": "Andrew Wilkinson", "rel": "owns_stake", "to": "Tiny (TINY)", "note": "Co-founder and major shareholder"},
]

OTHER_NEWS = [
    {"icon": "📞", "tag": "People", "title": "In 2021 **Bill Ackman** emailed Bill Gates and Warren Buffett that Wilkinson should sign the Giving Pledge, and Buffett took his call that day. Unlike most billionaires he has met, Buffett asked all the questions."},
    {"icon": "🎷", "tag": "People", "title": "Wilkinson compares Buffett to 12-bar blues and **Charlie Munger** to crazy jazz. Munger once sat drafting an upstairs restaurant that wouldn't fail, because upstairs restaurants always do."},
    {"icon": "🧠", "tag": "Tools", "title": "Wilkinson's **Deep Personality** combines 30 clinical tests into a two-hour assessment; Sam found the roughly 10,000-word report helpful."},
    {"icon": "🧹", "tag": "Trust", "title": "Sam hides $5 bills to test new cleaners for three months. Paul Graham relied on his wife **Jessica Livingston** to read founders at Y Combinator."},
    {"icon": "🙈", "tag": "Careers", "title": "Everyone thinks AI will disrupt every business but their own. Wilkinson cites Upton Sinclair, plus an **oncologist** sure that only GPs are at risk."},
    {"icon": "📚", "tag": "Sources", "title": "Referenced: Brad Gerstner at the **Tomorrow X** conference in Austin, Jay Abraham's *Getting Everything You Can Out of All You've Got*, *Descartes' Error*, therapist Paul Conti, a DeepMind documentary and Demis Hassabis's new book, Ray Kurzweil, John Updike on fame as a mask, Andrew Carnegie and Cormac McCarthy."},
]

GLOSSARY = [
    {"term": "Recursive self-improvement (RSI)", "def": "AI that does the research to build its own successor, so each generation speeds up the next."},
    {"term": "Self-play", "def": "Training by having a system compete or experiment against itself instead of learning from human examples."},
    {"term": "Bought deal", "def": "A bank commits to buy a company's new shares at a set price, so the company is sure of the money."},
    {"term": "Dilution", "def": "Existing shareholders own a smaller slice when a company issues new shares."},
    {"term": "Disposition", "def": "A filing category for shares leaving an account, which covers gifts and transfers as well as sales."},
    {"term": "Giving Pledge", "def": "A public commitment by wealthy people to give most of their fortune to charity."},
    {"term": "World model", "def": "AI that generates an environment you can move through, such as Google's explorable worlds."},
]
