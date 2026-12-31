META = {
    "title": "How AI Will Change the World | Ray Kurzweil, Peter Diamandis & Steven Kotler",
    "channel": "Genius Network Highlights",
    "speakers": "Ray Kurzweil, Peter Diamandis, Steven Kotler, Mike Koenigs, Joe Polish (host)",
    "date": "2026-12-08",
    "video_url": "https://youtu.be/WY9TXuYhJmQ",
    "thread_line": "7 threads · physical goods as information · AI that makes its own data · biotech · AI in your business · jobs and abundance · thinking first · merging and safety",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "A reel of Genius Network clips from different years. Kurzweil's main interview dates itself to about **2018**, so his early-2020s and 2025 dates are forecasts made then. Several clips also appear in the channel's December 15, 16 and 18 briefs.",
    "Kurzweil's core bet: AI exceeds human intelligence in every area by **2029**, and he says the date has not moved.",
    "His widest claim is about physical goods. Clothing, food, buildings and energy become information technology and inherit its deflation, which he puts at 50% a year for computing.",
    "AI's leap came from **making its own training data**: self-play in Go, simulated miles for Waymo, and next, he hopes, simulated clinical trials.",
    "On jobs, he points to 24 million US jobs in 1900 and 142 million at the time of the talk, paying 11 times as much per hour.",
    "Diamandis accepts that the **wealth gap will grow**. What matters to him is raising the floor.",
    "Kotler gives the warning: let AI start the thinking and you lose the skill. He cites executives whose email writing eroded in **one month**.",
]

THEMES = [
    {
        "id": "physical-goods", "tags": ["robotics", "consumer", "energy"], "color": "gray",
        "badge": "Forecast", "status": "KURZWEIL ABOUT 2018 · DIAMANDIS OLDER CLIPS",
        "title": "Clothes, food, buildings and energy start to get cheaper the way computing does",
        "lead": "Once a product is mostly information, Kurzweil expects its price to fall like information technology's.",
        "bullets": [
            "The same computation, communication or genetic sequencing costs half as much a year later, a 50% deflation rate. Physical goods won't quite match it, but he expects a high rate.",
            "**3D printing:** still in its hype phase when he spoke, waiting on submicron resolution and speed. He expected it to become powerful in the early 2020s and to print virtually all physical objects, buildings included, by the end of the decade. His early proof was a three-story office building in Asia, assembled in two days from printed modules.",
            "**Food:** AI-controlled vertical farms, hydroponic fruit and vegetables, and meat grown from cloned muscle tissue, all without chemicals.",
            "**Energy:** solar and wind double every two years and were about five doublings from meeting all demand. The Earth gets 10,000 times more sunlight than we need.",
            "**AR and VR:** ubiquitous by 2025, he forecast, once devices stop looking like Darth Vader. He had already appeared on a stage in Ukraine from Boston, with six technicians at each end.",
            "Diamandis on design: describe an object, let AI shape it, print it, and **charge a penny** to anyone who wants a copy. Printers already handled 300 materials, and he expects the whole retail industry to change.",
            "Diamandis on autonomous cars, which Uber was then developing: you buy **car as a service**, even one with a bed for the commute. Auto insurance, parking lots and home garages lose their purpose.",
        ],
        "quote": None,
        "watch": "The clips are undated on screen. Kurzweil's early-2020s and 2025 targets were set about 2018 and have already come due.",
        "names": None,
    },
    {
        "id": "own-data", "tags": ["ai-infra", "robotics"], "color": "green",
        "badge": "Framework", "status": "KURZWEIL · FROM THE PERCEPTRON TO WAYMO",
        "title": "AI took off when it learned to generate its own data",
        "lead": "Deep neural nets start to work at about a billion examples, so the winning move is to simulate the world and create them.",
        "bullets": [
            "**A 25-year detour:** Frank Rosenblatt guessed in the 1960s that stacking Perceptron layers would make them smarter, but died in 1971 without trying it. Minsky and Papert's 1969 book killed neural net funding for 25 years. Minsky, Kurzweil's mentor, told him before he died that he regretted its success.",
            "**Go:** DeepMind's 100-layer net had only a million human moves, enough for an average amateur. Playing itself produced a billion. AlphaZero then dropped the human moves and beat AlphaGo 100 games to zero.",
            "**Driving:** about 5 million real miles gave Waymo enough data to build a simulator, then a billion simulated miles.",
            "**The curve underneath:** computing price-performance has followed a double exponential since the 1890 census. Kurzweil projected it to 2050 back in 1981 and says it is exactly where it should be. Thirty linear steps get you to 30; thirty doublings reach a billion.",
            "**Hardware:** a Google TPU board already ran at 200 times his estimate of what it takes to emulate a human brain. Hans Moravec and others reached similar estimates.",
            "**Language is the last test:** Turing proposed it in 1950. AI went from second-grade to adult level on reading tests during Kurzweil's time at Google, and he expects full depth in 2029.",
            "**Not a hype cycle:** the 1990s internet craze crashed before giants like Google emerged. He thinks AI is past that kind of doubt and still at the beginning.",
        ],
        "quote": {"text": "Once you get to maybe solving 1% of a problem, you're only seven doublings from solving the whole problem.", "cite": "— Ray Kurzweil"},
        "watch": "Kurzweil worked at Google, which owns DeepMind and the TPU and shares a parent with Waymo.",
        "names": None,
    },
    {
        "id": "biotech", "tags": ["biotech", "health"], "color": "amber",
        "badge": "Forecast", "status": "KURZWEIL · ABOUT 2018",
        "title": "Medicine speeds up if biology can be simulated",
        "lead": "Kurzweil saw a trickle of clinical results turning into a flood over the following decade.",
        "bullets": [
            "**The prize:** a clinical trial takes his biotech company a year. An accurate simulator could run one in a minute or two and train neural nets to find drugs.",
            "**The genome precedent:** seven years in, 1% was sequenced and critics called it a failure. He saw seven doublings left, and it finished seven years later. The cost fell from $1 billion to $1,000.",
            "**Immunotherapy:** it reprograms the immune system to attack cancer. He cites small trials where every stage four patient went into remission, and a new FDA move to give it to everyone with lung cancer.",
            "**Organs:** Martine Rothblatt's company was printing organs and installing them in primates, with humans to follow soon.",
            "**Heart repair:** reprogrammed adult stem cells can fix damage from a heart attack.",
        ],
        "quote": {"text": "If you had an accurate simulator, you could do a clinical trial in a minute or two.", "cite": "— Ray Kurzweil"},
        "watch": "Kurzweil has been on Rothblatt's board for 20 years and is involved with the biotech company he mentions.",
        "names": None,
    },
    {
        "id": "business", "tags": ["career", "dev-workflow"], "color": "green",
        "badge": "Recommendation", "status": "KURZWEIL · DIAMANDIS",
        "title": "Track the curve, use your own data, and start with a purpose",
        "lead": "Disruption feels sudden only to people who plan in straight lines.",
        "bullets": [
            "**Time the market with the curve:** in the early 1980s Kurzweil wrote that a network linking hundreds of millions of people would arrive in the mid to late 1990s and need search engines. The same tracking shows when your business model will lose its force.",
            "**Any company of size is a data company:** supply chains, customers and channels all produce data, and AI is how you optimize them. A small garment shop may not need it yet.",
            "**Precise marketing helps both sides:** he doesn't want diaper ads, but welcomes one for phosphatidylcholine, a supplement he searched for.",
            "**The tools are open:** Google released TensorFlow with tutorials, the software behind Smart Reply, and demos such as Talk to Books and Semantris. Software teams should learn them and experiment on their own data.",
            "**Diamandis starts before AI:** know your massive transformative purpose and who you want to be a hero to. Then use AI to do it at a scale you never thought possible.",
            "**Kevin Kelly's formula** for future business models, quoted on stage: take anything and add smartness.",
        ],
        "quote": None,
        "watch": "Kurzweil recommends tools from his own employer. He says sharing them serves Google's interest because the whole field moves faster.",
        "names": None,
    },
    {
        "id": "jobs-abundance", "tags": ["career", "macro-rates", "policy"], "color": "amber",
        "badge": "Contested", "status": "KURZWEIL · DIAMANDIS",
        "title": "Jobs moved up the ladder before, and abundance could make them optional",
        "lead": "Kurzweil expects new work at the top of the skill ladder, then a world where basic needs cost very little.",
        "bullets": [
            "**The Luddites were half right:** the weavers' jobs did disappear. In 1900, 38% of Americans worked on farms and 25% in factories; by 2015 it was 2% and 9%.",
            "**What replaced them:** US jobs grew from 24 million to 142 million, or 30% to 44% of the population. Hourly pay rose 11 times in constant dollars while the work year fell from 3,000 hours to 1,800.",
            "**By about 2030:** automation provides a very high standard of living for everyone. He told TED we'll have universal basic income and won't need much of it. People will compete for meaning instead, and 65% of US jobs were already information work.",
            "**Productivity statistics miss it:** Christine Lagarde of the IMF asked why the gains don't show, and objected that you can't eat information technology. His answer: a $75 smartphone counts as $75, though it holds a trillion dollars of 1965 computing. Wikipedia counts for nothing.",
            "**Diamandis on inequality:** the wealth gap is growing, and he would rather have multi-trillionaires on Mars and 8 billion people with everything they need than people living in squalor.",
        ],
        "quote": {"text": "I'd rather have that than, you know, people below the poverty line living in squalor.", "cite": "— Peter Diamandis"},
        "watch": "Kurzweil admits that \"we haven't invented them yet\" is a poor political answer to which new jobs are coming.",
        "names": None,
    },
    {
        "id": "think-first", "tags": ["dev-workflow", "mindset"], "color": "red",
        "badge": "Skill-atrophy warning", "status": "STEVEN KOTLER · RECENT CLIP",
        "title": "Do your own thinking first, or AI is the only one improving",
        "lead": "The brain saves energy wherever it can, so any skill you hand to AI starts to fade.",
        "bullets": [
            "**The pattern:** cell phones ended remembering numbers, GPS ended remembering maps, and Google stopped kids learning facts. AI is coming for cognition and creativity.",
            "**Rule one:** start with your own ideas. Memory works by association, so if AI opens the conversation your own memory never gets searched.",
            "**Rule two:** write first, then use AI as feedback.",
            "**The email test:** top executives who let AI write their emails for one month lost their spelling, grammar and sentence structure.",
            "**In development:** his team is looking for a brain signal of cognitive offloading, which could lead to a warning device.",
            "**Who wins the next 10 years:** people who can drop into flow and collaborate with AI and with each other.",
        ],
        "quote": {"text": "if you don't start with your thinking, you have locked your brain out of the conversation", "cite": "— Steven Kotler"},
        "watch": "The email experiment was run by a friend and is told secondhand, with no sample size.",
        "names": None,
    },
    {
        "id": "merge-safety", "tags": ["policy", "biotech", "health"], "color": "gray",
        "badge": "Forecast", "status": "KURZWEIL · DIAMANDIS",
        "title": "Humans merge with AI, and biotech shows how to keep it safe",
        "lead": "Both reject the AI-versus-humans story. They expect billions of AIs woven into human life.",
        "bullets": [
            "**Diamandis:** evolution shifts from natural selection to **intelligent direction**, with humans and AI together solving the planet's problems and becoming multiplanetary within 20 to 30 years.",
            "**The brain link:** Diamandis relays Kurzweil's early-2030s forecast of nanobots connecting neurons to the cloud, with 1,000 times the memory and a million times the computing. He puts Kurzweil's accuracy at 86%.",
            "**Why not a movie plot:** Kurzweil counted three billion smartphones, soon six, as AIs already integrated with us.",
            "**The risks he named early:** a bioterrorist could make a virus both deadly and contagious, nanotech could self-replicate into grey goo, and AI could run amok. His book prompted Bill Joy's Wired cover story, *Why the Future Doesn't Need Us*.",
            "**The precedent:** the Asilomar guidelines have been refined for 40 years, and he puts the number of people harmed by biotech abuse or accidents at approximately zero. CRISPR means the work isn't finished.",
        ],
        "quote": {"text": "It's only through AI that we will solve the fundamental challenges of humanity like disease and poverty and environmental degradation.", "cite": "— Ray Kurzweil"},
        "watch": "Kurzweil's remark that AI has not caused any significant harm comes from an older talk. He still calls controlling the peril humanity's primary mission.",
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "🧠", "tag": "AI habits", "title": "Write your own rough answer before you open a chat, then ask AI to critique it."},
    {"icon": "📈", "tag": "Strategy", "title": "Plot the price and performance of the technology you depend on, and plan for where it will be at launch."},
    {"icon": "🗂️", "tag": "Data", "title": "List the data your business already produces and pick one flow to run an AI experiment on."},
    {"icon": "🎯", "tag": "Purpose", "title": "Name who you want to be a hero to before choosing any AI tool."},
    {"icon": "🧪", "tag": "Simulation", "title": "Look for the part of your work that could be simulated, since that is where AI can learn fastest."},
]

HOT_TAKES = [
    {"take": "my consistent date is 2029 to exceed your intelligence in every area", "cite": "— Ray Kurzweil", "why": "dated prediction"},
    {"take": "I think AI is the most important discovery and tool ever created by humanity.", "cite": "— Peter Diamandis", "why": "absolute ranking"},
    {"take": "is the wealth gap between the 8 billion people with everything they need and, you know, multi- trillionaires on Mars bigger? Sure. Do I care? No.", "cite": "— Peter Diamandis", "why": "dismisses inequality concern"},
    {"take": "the AI is the only thing that's getting better and you're actually getting worse", "cite": "— Steven Kotler", "why": "against default AI use"},
    {"take": "Optimism is not an idle prediction about the future. It's actually a self-fulfilling prophecy.", "cite": "— Ray Kurzweil", "why": "contestable conviction"},
    {"take": "I think that is moronic because nothing in the universe ever moves in a straight line.", "cite": "— Mike Koenigs", "why": "dismisses confident AI predictions"},
]

CLAIMS = [
    {"who": "Ray Kurzweil", "claim": "AI exceeds human intelligence in every area", "metric": "AI capability", "target": "above human in every area", "by": "2029", "condition": None, "entity": None},
    {"who": "Ray Kurzweil", "claim": "AR and VR are totally ubiquitous (said about 2018)", "metric": "AR/VR adoption", "target": "ubiquitous", "by": "2025", "condition": None, "entity": None},
    {"who": "Ray Kurzweil", "claim": "Virtually all physical objects, including buildings, are 3D printed (said about 2018)", "metric": "3D printed goods", "target": "virtually all physical objects", "by": "end of the 2020s", "condition": None, "entity": None},
    {"who": "Ray Kurzweil", "claim": "Automation provides a very high standard of living for all humans at very low cost", "metric": "global living standard", "target": "very high for everyone", "by": "2030", "condition": None, "entity": None},
    {"who": "Ray Kurzweil", "claim": "Solar and wind meet all of the world's energy needs after about five more doublings, one every two years (said about 2018)", "metric": "share of world energy", "target": "100%", "by": "about 10 years from the talk", "condition": "the two-year doubling continues", "entity": None},
    {"who": "Ray Kurzweil (cited by Peter Diamandis)", "claim": "Nanobots connect human neurons to the cloud", "metric": "memory and computing capacity", "target": "1,000x memory, 1,000,000x computing", "by": "early 2030s", "condition": None, "entity": None},
    {"who": "Peter Diamandis", "claim": "AI-driven home robots do all the housework (older clip)", "metric": "home robots", "target": "all housework", "by": "5 years from the talk", "condition": None, "entity": None},
    {"who": "Peter Diamandis", "claim": "Everyone has a personal AI like Jarvis (older clip)", "metric": "personal AI assistants", "target": "everyone", "by": "10 years from the talk", "condition": None, "entity": None},
    {"who": "Steven Kotler", "claim": "The next 10 years belong to humans who can drop into flow and collaborate with AI and each other", "metric": None, "target": None, "by": "next 10 years", "condition": None, "entity": None},
]

RELATIONS = []

OTHER_NEWS = [
    {"icon": "🚀", "title": "Koenigs on the one-person company: OpenClaw, started by one guy, was bought by OpenAI 60 days after launch for over $1 billion, as he tells it. He also mentions a $2 trillion SpaceX IPO, fears AI every day, and advises jumping in and experimenting anyway.", "tag": "Startups"},
    {"icon": "🤖", "title": "Diamandis on assistants and robots: everyone gets a version of Jarvis within 10 years, and home robots handle the housework in five. Both come from older clips.", "tag": "Robotics"},
    {"icon": "📚", "title": "Talk to Books, Kurzweil's Google project, reads over 100,000 books in half a second and answers questions from them.", "tag": "AI"},
    {"icon": "💬", "title": "Elon Musk joked on Diamandis's podcast that he is **monetizing hope**. Diamandis agrees and says it beats monetizing fear.", "tag": "Culture"},
]

GLOSSARY = [
    {"term": "Law of accelerating returns", "def": "Kurzweil's finding that the price-performance of information technology improves along a predictable exponential curve."},
    {"term": "Perceptron", "def": "Rosenblatt's early neural net, which recognized printed letters in only one typeface."},
    {"term": "Massive transformative purpose (MTP)", "def": "Diamandis's term for the clear, emotionally driven goal that should come before any AI tool."},
    {"term": "Cognitive offloading", "def": "Handing a mental task to a tool, after which the brain stops maintaining the skill."},
    {"term": "GNR", "def": "Genetics, nanotechnology and robotics (including AI), the three technologies Kurzweil ties to existential risk."},
    {"term": "Asilomar guidelines", "def": "Biotech safety rules that came out of a California conference and have been refined for 40 years."},
]

REFERENCES = [{'kind': 'book',
  'name': 'Perceptrons (Minsky, Papert, 1969)',
  'by': 'Ray Kurzweil',
  'note': 'Killed neural net funding for 25 years; Minsky later regretted it.'},
 {'kind': 'article',
  'name': "Why the Future Doesn't Need Us (Bill Joy, Wired)",
  'by': 'Ray Kurzweil',
  'note': 'Cover story prompted by his book on AI risk.'},
 {'kind': 'person', 'name': 'Kevin Kelly', 'by': '', 'note': 'Future business models: take anything and add smartness.'},
 {'kind': 'person', 'name': 'Marvin Minsky', 'by': 'Ray Kurzweil', 'note': 'His mentor for 55 years.'},
 {'kind': 'tool', 'name': 'TensorFlow', 'by': 'Ray Kurzweil', 'note': 'Open tools for teams to try on their own data.'},
 {'kind': 'tool', 'name': 'Talk to Books / Semantris', 'by': 'Ray Kurzweil', 'note': 'Google language demos to play with.'},
 {'kind': 'article', 'name': 'Asilomar guidelines', 'by': 'Ray Kurzweil', 'note': 'Forty years of safe biotech as a model for AI.'}]

PLAYBOOK = [{'name': 'Think first, AI second',
  'when': 'every time you write or plan',
  'steps': ['Start with your own ideas', 'Write a rough version yourself', 'Then ask AI for feedback']},
 {'name': 'Time the market with the curve',
  'when': 'planning a product',
  'steps': ['Plot price and performance of the technology you depend on',
            'Project it to your launch date',
            'Design for that point, not for today']}]
