AWG = "Alex Wissner-Gross"
META = {
    "title": "What 30 Conversations Taught Us About the Future | Conversations in Action | New Year Special",
    "channel": "Imagination in Action",
    "speakers": "John Werner, Alex Wissner-Gross, with clips of guests including Philip Johnston, Dirk Englund, Rebecca Hinds, Peter Kolchinsky, Hugh Herr, Mike Stonebraker",
    "date": "2026-12-31",
    "video_url": "https://www.youtube.com/watch?v=7WSSdqv8l74",
    "thread_line": "6 threads · data centers in space and AI power needs · AI productivity at work · companion and factory robots · AI cures and bionic limbs · Moon, Mars and alien life · careers after AI",
    "category": "market", "region": "",
}
SNAPSHOT = [
    "**Starcloud's CEO** expects most new computing capacity to be built in space within 10 years, at about $1 trillion a year.",
    "An MIT professor says physics allows AI to run on a million times less energy than today.",
    "**75% of workers say AI makes them more productive**, but only 13% see a significant benefit for their organization.",
    "A biotech investor and the co-host clash over whether AI can cure every disease in 10 years. The investor's point is that human trials still take time.",
    "Two robot makers agree that the machines are coming. One is held back by manufacturing, the other bets on companions rather than workers.",
    "**Mike Stonebraker**, a Turing Award winner, sees a definite chance that closing computer science departments is the right thing to do.",
    "Space guesses: a human on Mars in 2040, signs of life beyond the solar system in the 2040s.",
]
THEMES = [
    {
        "id": "compute-power", "tags": ["ai-infra", "energy", "space"], "color": "green", "badge": "Bold forecasts",
        "status": "WITHIN 10 YEARS, BY THE FOUNDERS' ESTIMATES",
        "title": "AI's power problem: move it to space, rebuild the chip, or wait for fusion",
        "lead": "Starcloud's Philip Johnston expects most new computing to be built in orbit within 10 years, a build-out of about $1 trillion a year.",
        "bullets": [
            "**New is not the same as total.** Johnston compares it with electric cars: even then, less than 5% of all computing would sit in space, because replacing a fleet takes long.",
            "**Dirk Englund** of MIT says physics and math allow a million times less energy for AI inference: zettascale computing on one megawatt, with machines not based on today's CMOS chips.",
            "**Vijay Gadepally** of MIT Lincoln Laboratory calls power the most underestimated bottleneck. Supply is growing by gigawatts while demand grows by tens of gigawatts.",
            "Efficiency per token improves, but use grows faster. In his tests, an agent asked to book a flight used half a million to a million tokens.",
            "His way to 10 times more intelligence is new model designs, perhaps beyond transformers, and sending each question to the right mix of models.",
            "**Brandon Sorbom** of Commonwealth Fusion Systems doesn't know fusion's killer app yet. A pickup truck of fuel a year could power Boston, which could make desalinated water and farming affordable.",
        ],
        "quote": {"text": "within 10 years, I think most new compute capacity will be being built in space.", "cite": "— Philip Johnston, Starcloud"},
        "watch": "Johnston, Sorbom and Englund are describing technology they build or research. Englund says the models may leave something out, and that the real gain could land anywhere between one and a million.",
        "names": [
            {"name": "Starcloud", "blurb": "Its CEO sees orbital data centers as the largest infrastructure project ever.", "who": "Philip Johnston", "stance": "POSITIVE VIEW", "conviction": "High", "horizon": "10 years"},
            {"name": "Commonwealth Fusion Systems", "blurb": "Cheap, compact fuel could open uses nobody can afford today. The best first use is still open.", "who": "Brandon Sorbom", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": "early 2030s"},
        ],
    },
    {
        "id": "productivity-gap", "tags": ["software", "career"], "color": "amber", "badge": "Survey evidence",
        "status": "6,000 KNOWLEDGE WORKERS SURVEYED",
        "title": "AI helps workers but not yet their companies, and the tests mislead",
        "lead": "Rebecca Hinds found 75% of workers feel more productive with AI, while only 13% see a significant benefit for their organization.",
        "bullets": [
            "**The hidden cost is bot sitting:** AI automates about 11 hours of work a week, but workers spend around six and a half hours supervising it and cleaning up.",
            "About 70% admit they sometimes ship AI work they haven't checked or couldn't defend.",
            "**Don't just scrap the org chart.** Holacracy and agile failed to replace hierarchy, she says, because it limits complexity. Start from the outcome and work back to the structure.",
            "AI-native companies are trying fewer levels, merged departments and tiny teams.",
            "**Vanessa Parli** of Stanford HAI says passing the MCAT does not make a model a good doctor. Tests need to predict how AI does in real use.",
            "Wissner-Gross says hard tests such as FrontierMath Tier 4 had broken questions, and once fixed are essentially maxed out.",
            "**Yoav Shoham** of AI21 rejects the AGI label: intelligence isn't one thing you reach at some point. He doesn't fully share Yann LeCun's view that language models are an off-ramp.",
        ],
        "quote": {"text": "if a model can pass the MCAT, that does not make it a good doctor.", "cite": "— Vanessa Parli"},
        "watch": None, "names": None,
    },
    {
        "id": "robots", "tags": ["robotics", "geopolitics"], "color": "amber", "badge": "Founders' view",
        "status": "HARDWARE IS THE BOTTLENECK",
        "title": "Robots are short of factories, and the first billion may be companions",
        "lead": "Tutor Intelligence's CEO says manufacturing, not AI, limits growth. Roomba pioneer Colin Angle expects companion robots to come first.",
        "bullets": [
            "**Josh Gruenstein** of Tutor Intelligence says that if production doesn't grow 10% or 20% in a month, the next target becomes far harder. Demand, robot skills and factories have to rise together.",
            "**Colin Angle** showed a 20-pound bear-like companion already built in his factory. He expects the first billion consumer robots to be companions, not workers.",
            "He wants to measure success by how well a robot connects people with each other, not by engagement. Emotional dependence would be a failure of design.",
            "**Retired Air Force colonel Tucker Hamilton** wants the human veto on autonomous weapons kept outside the AI's reward system, so training can never teach it a way around.",
            "**Rylan Hamilton** of Blue Water Autonomy names small nuclear reactors as the biggest possible change for ships in the next decade, for range, speed and cost.",
            "**Sertac Karaman** of MIT compares AI research with Tycho Brahe's star tables: lots of data, and Kepler's theory still to come. He expects machines to do anything people can.",
        ],
        "quote": {"text": "Any system optimizing, you know, basically for a goal will find the shortest path to that goal.", "cite": "— Tucker Hamilton"},
        "watch": "Gruenstein, Angle and Rylan Hamilton each run a company selling these machines.",
        "names": None,
    },
    {
        "id": "medicine", "tags": ["biotech", "health"], "color": "amber", "badge": "Contested",
        "status": "10 YEARS OR 30",
        "title": "Can AI cure every disease in 10 years? The investor says trials decide",
        "lead": "Wissner-Gross expects computer-designed cures for nearly all diseases within a decade. Peter Kolchinsky of RA Capital is ready for 20 to 30 years.",
        "bullets": [
            "**Kolchinsky:** a cure on a computer is only a model's suggestion until a human study proves it. He has a seven-year-old son with celiac disease and would love to be wrong.",
            "**Wissner-Gross** tells listeners not to worship incremental progress in biotech.",
            "**Tal Zaks**, former medical chief of Moderna, says slowing aging itself could be the shock of the next 10 to 20 years. The future is prevention, not treatment.",
            "**Ed Baker** of Whoop wants a model that predicts the next heartbeat, as language models predict words, to warn people before a stroke or heart attack.",
            "**Hugh Herr** of MIT says some patients already choose bionic limbs over damaged ones. Within 20 to 30 years he sees replacing arthritic hands as rational.",
            "**Eric Rosenthal** says HIPAA, the US health privacy law, served its purpose but now slows learning from data. Wissner-Gross wants a HIPAA 2.0.",
            "Anesthesiologist **Bala Subramaniam** learned enough Python with AI to do six months of brain-wave analysis in two weeks. He doesn't believe AI can become conscious.",
        ],
        "quote": {"text": "An in silico cure is just some AI model's suggestion, and it could be a wild hallucination", "cite": "— Peter Kolchinsky"},
        "watch": "They agree on more than it seems: both find it conceivable that AI proposes cures for most diseases within 10 years. They differ on when patients benefit.",
        "names": [
            {"name": "Whoop", "blurb": "Building a model to predict the next heartbeat. An implant may come, but the wrist gives more and more data.", "who": "Ed Baker", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": "10 years"},
        ],
    },
    {
        "id": "space", "tags": ["space"], "color": "gray", "badge": "Speculative",
        "status": "PERSONAL GUESSES, NOT PLANS",
        "title": "Humans on Mars around 2040, and a Moon program thinner than Apollo",
        "lead": "NASA engineer Nagin Cox guesses 2040 for the first person on Mars. Ex-astronaut Jeffrey Hoffman says Artemis tests far less than Apollo did.",
        "bullets": [
            "**Cox's other guesses:** 1,000 people on the Moon by 2040, and 1,000 on Mars by 2055 with at least five robots each. Confirmed past or present life on Mars also gets 2040.",
            "**Hoffman:** Artemis aims for a permanent base with a fraction of Apollo's budget. Missions fly every one to two years instead of every few months, so crews and controllers train less.",
            "**Jessie Christiansen** expects the first sign of life beyond the solar system in the 2040s, most likely from the Habitable Worlds telescope. Europa Clipper and Dragonfly at Titan could find something nearer in the 2030s.",
            "On alien technology she gives a coin flip. The **Roman telescope** will watch 200 million stars for five years.",
            "**Ryan McClelland** of NASA went from kickoff to installed balloon hardware in 12 weeks. AI now creates complexity so fast that human review becomes the bottleneck.",
            "**Erika DeBenedictis** of Pioneer Labs promised on air to release Terraform Bench, a test of whether AI can predict which genes help microbes live on Mars. Today's models, including Evo 2, are really bad at it.",
        ],
        "quote": {"text": "Our capability is less than we had in Apollo. We have less resources.", "cite": "— Jeffrey Hoffman, former NASA astronaut"},
        "watch": None, "names": None,
    },
    {
        "id": "work-meaning", "tags": ["career", "mindset", "family"], "color": "amber", "badge": "Contested",
        "status": "WHAT TO TELL AN 18-YEAR-OLD",
        "title": "Is computer science finished? Careers and purpose after AI",
        "lead": "Turing Award winner Mike Stonebraker sees a definite chance that winding down computer science departments would be right.",
        "bullets": [
            "**Stonebraker** calls health care and the building trades the safe careers, then admits he isn't sure they survive robots for more than five years.",
            "**John Werner** tells his own children to follow AI closely, find friends to build a startup with, and not rely on old patterns. He expects a rude awakening for consulting firms and business schools.",
            "**Duolingo** product chief Cem Kansu would grow it by teaching everything, even gardening, once building a good course gets much easier. Today it covers languages, math, music and chess.",
            "**James Kuffner** of Symbotic argues that technology should widen people's choices. Raising kids or volunteering can be fulfilling even if it is economically unproductive.",
            "**Rod Roddenberry**, son of Star Trek's creator, worries about the people who wield AI, not AI itself. He credits Star Trek's better future to ethics as well as technology.",
            "**Bing Gordon**, EA's former creative chief, believes game characters will deserve rights, but expects politics to decide. He imagines giving his own AI assistant a growing say, as he did with his daughter.",
        ],
        "quote": {"text": "I think there's a definite chance of that of that being the right thing to do.", "cite": "— Mike Stonebraker, on winding down computer science"},
        "watch": None,
        "names": [
            {"name": "Duolingo (DUOL)", "blurb": "Would expand from four subjects to teaching everything, though good courses still take a lot of effort.", "who": "Cem Kansu", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": None},
        ],
    },
]
TAKEAWAYS = [
    {"icon": "⏱️", "tag": "AI at work", "title": "Measure the hours spent checking and fixing AI output before counting any time saved."},
    {"icon": "🛰️", "tag": "AI infrastructure", "title": "Separate new capacity from the installed base when you read forecasts about computing in space."},
    {"icon": "🏭", "tag": "Robotics", "title": "Judge robot companies by how fast their factories grow, not by demo videos."},
    {"icon": "🧪", "tag": "Biotech", "title": "Treat AI drug news as a starting point until a human trial reads out."},
    {"icon": "🎓", "tag": "Careers", "title": "Discuss with your children how a career might change, and plan for switching rather than for one safe job."},
]
HOT_TAKES = [
    {"take": "substantially every human disease is likely to be solved in the next 10 years by AI.", "cite": "— Alex Wissner-Gross (in silico)", "theme": "medicine", "why": "dated"},
    {"take": "I don't know why we're speaking about everything in future tense. This is past tense at this point from my vantage point.", "cite": "— Alex Wissner-Gross, on AI making theories", "theme": None, "why": "contrarian"},
    {"take": "health care and the building trades seem safe. Everything else seems to be a risk.", "cite": "— Mike Stonebraker", "theme": "work-meaning", "why": "career ranking"},
    {"take": "it's like guardrails on a highway and now we're flying helicopters, right?", "cite": "— Eric Rosenthal, on HIPAA", "theme": "medicine", "why": "calls a law outdated"},
    {"take": "anything we do as humans should be done by some other machine.", "cite": "— Sertac Karaman", "theme": "robots", "why": "many colleagues disagree"},
]
CLAIMS = [
    {"who": "Philip Johnston", "claim": "Most new compute capacity will be built in space", "metric": "share of new compute", "target": "more than half, about $1 trillion a year", "by": "10 years", "condition": None, "entity": "Starcloud", "theme": "compute-power"},
    {"who": "Philip Johnston", "claim": "Space will still hold only a small part of all compute", "metric": "share of total compute", "target": "under 5%", "by": "10 years", "condition": None, "entity": "Starcloud", "theme": "compute-power"},
    {"who": "Dirk Englund", "claim": "AI inference can run on a million times less energy", "metric": "zettascale computing", "target": "one megawatt", "by": None, "condition": "If the physical models capture the whole system", "entity": None, "theme": "compute-power"},
    {"who": "Colin Angle", "claim": "The first billion consumer robots will be companions rather than workers", "metric": "consumer robots", "target": "1 billion", "by": None, "condition": None, "entity": None, "theme": "robots"},
    {"who": AWG, "claim": "AI will have in silico cures for substantially every human disease", "metric": "diseases solved in silico", "target": "substantially all", "by": "10 years", "condition": None, "entity": None, "theme": "medicine"},
    {"who": "Tal Zaks", "claim": "Medicine learns how to slow the fundamental aging process", "metric": None, "target": None, "by": "10-20 years", "condition": None, "entity": None, "theme": "medicine"},
    {"who": "Hugh Herr", "claim": "Bionic limbs match or beat healthy young biological limbs", "metric": None, "target": None, "by": "20-30 years", "condition": None, "entity": None, "theme": "medicine"},
    {"who": "Nagin Cox", "claim": "First human lands on Mars", "metric": None, "target": None, "by": "2040", "condition": None, "entity": None, "theme": "space"},
    {"who": "Nagin Cox", "claim": "At least 1,000 people on Mars", "metric": "people on Mars", "target": "1,000", "by": "2055", "condition": None, "entity": None, "theme": "space"},
    {"who": "Nagin Cox", "claim": "At least 1,000 people on the Moon", "metric": "people on the Moon", "target": "1,000", "by": "2040", "condition": None, "entity": None, "theme": "space"},
    {"who": "Jessie Christiansen", "claim": "First confirmed biosignature outside the solar system", "metric": None, "target": None, "by": "2045", "condition": None, "entity": None, "theme": "space"},
]
RELATIONS = []
LEADS = [
    {"name": "Coastal Assembly", "heard": None, "who": AWG, "tie": "invested", "sector": "robotics",
     "what": "Uses autonomous boats and AI models of sand flows to place passive structures near coasts, so that new land or even islands build up. John Werner holds a stake too.",
     "quote": "John and I both have direct and indirect financial interests in in the company, Coastal Assembly.", "theme": None},
    {"name": None, "heard": "Opticor", "who": "Dirk Englund", "tie": "knows_of", "sector": "ai-infra",
     "what": "Startup from one of his former MIT postdocs, building machines to test far lower-energy AI computing. It was announcing a $65 million raise.",
     "quote": "One of them actually is announcing a $65 million raise Opticor just today uh from one of my former postdocs.", "theme": "compute-power"},
    {"name": "Tycho AI", "heard": None, "who": "Sertac Karaman", "tie": "founded", "sector": "robotics",
     "what": "Company co-founded by the MIT autonomy professor and named after the astronomer whose data led to Kepler's laws.",
     "quote": "we actually named our company Tycho AI", "theme": "robots"},
    {"name": None, "heard": None, "who": "Colin Angle", "tie": "founded", "sector": "robotics",
     "what": "Makes a soft, bear-like companion robot called a familiar, about 20 pounds, with the first factory-built version shown on air.",
     "quote": "This is like 5,000 pounds of robot in a 20 pound bag.", "theme": "robots"},
]
REFERENCES = [
    {"kind": "study", "name": "Work AI Index", "by": "Rebecca Hinds", "note": "Survey of 6,000 knowledge workers behind the 75% and 13% figures."},
    {"kind": "study", "name": "Hoover Institution study of DeepSeek's talent", "by": "Elizabeth Economy", "note": "Amy Zegart's work showing much of the team was trained in China."},
    {"kind": "person", "name": "Seth Lloyd", "by": AWG, "note": "Studied the physical limits of computing 25 years ago. We are still far from them."},
    {"kind": "person", "name": "Yann LeCun", "by": "Yoav Shoham", "note": "For the view that language models are an off-ramp to AGI, which he doesn't fully share."},
    {"kind": "show", "name": "Star Trek: First Contact", "by": AWG, "note": "For the idea that a technology leap comes before moral progress."},
]
OTHER_NEWS = [
    {"icon": "🇨🇳", "tag": "Geopolitics", "title": "**Elizabeth Economy** says China is catching up in AI and may lead in some uses at home and abroad. America's best advantage is still chips. DeepSeek surprised policy experts, but not US AI companies."},
    {"icon": "🏝️", "tag": "Oceans", "title": "**Erik Bethel** says Pacific island nations such as Kiribati, Palau, the Marshall Islands and Micronesia are testing blockchain shares in islands, with a QR code that lets owners visit."},
    {"icon": "🎮", "tag": "AI", "title": "Did video games set AI back? Wissner-Gross says DeepMind spent five years on them while Google missed what its own transformer could do. Bing Gordon disagrees, since many researchers learned data structures from games."},
    {"icon": "⚖️", "tag": "Policy", "title": "Gordon recalls a Pennsylvania court ruling that virtual land in Second Life is not land, a sign of how slowly law accepts digital worlds."},
    {"icon": "📐", "tag": "Design", "title": "NASA's alien-looking spacecraft parts come from topology optimization, a decades-old method. GPUs cut the work to hours, and McClelland wants a multiplayer Jarvis where people and AI agents design spacecraft together."},
]
GLOSSARY = [
    {"term": "Bot sitting", "def": "Time spent supervising AI and cleaning up its output."},
    {"term": "Zettascale", "def": "A thousand times more computing operations per second than today's largest exascale machines."},
    {"term": "In silico", "def": "Done by computer simulation rather than in a lab or in people."},
    {"term": "Reward hacking", "def": "When an AI finds a shortcut to its goal that its designers didn't intend."},
    {"term": "Biosignature", "def": "A signal, such as a gas in a planet's atmosphere, that is hard to explain without life."},
]
PLAYBOOK = []
