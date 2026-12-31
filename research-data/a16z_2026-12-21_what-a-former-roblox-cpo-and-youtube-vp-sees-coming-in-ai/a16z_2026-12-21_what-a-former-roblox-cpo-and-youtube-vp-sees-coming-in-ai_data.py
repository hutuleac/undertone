C = "— Manuel Bronstein"

META = {
    "title": "What a Former Roblox CPO and YouTube VP Sees Coming in AI",
    "channel": "a16z",
    "speakers": "Manuel Bronstein, with host Josh Elman",
    "date": "2026-12-21",
    "video_url": "https://www.youtube.com/watch?v=8KrSnQMZtqY",
    "thread_line": "6 threads · play as a community feature; what happens when everyone can create; why Google Assistant fell short; earning user data; product judgment; concierge services and live events",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "Manuel Bronstein built products at Xbox, Zynga, YouTube, Google Assistant and Roblox, and sits on the boards of Match Group and the New York Times.",
    "His AI-era test for a product idea: what is its **creation track**, and what is its **intelligence track**?",
    "Anyone can now make a game, but original ones still need design skill. Creating may become as entertaining as playing.",
    "Google Assistant had the right goal, giving time back, but **leaned too hard on voice, skipped content generation and wasn't reliable enough**.",
    "Users share data when it unlocks the task in front of them, so ask **at that moment** and not during onboarding.",
    "Being able to build everything is no reason to build it: 300 features in a week overwhelms users and makes testing impossible.",
    "He expects **concierge-level service for everybody** and a return to live, shared experiences as feeds become fully personal.",
]

THEMES = [
    {
        "id": "play-community", "tags": ["consumer", "relationships"],
        "color": "green", "badge": "Principle", "status": "PLAY AND COMMUNITY",
        "title": "If you have a community, give people something to do together",
        "lead": "Play works far beyond gaming when it fits the community, the product's intent and the brand.",
        "bullets": [
            "**1 vs. 100** on Xbox (around 2007-2009) turned a TV game show into a live game every Friday and Saturday night, with a host, avatars and real prizes. Colleagues doubted a scheduled game; Jimmy Fallon told the team they were ahead of their time.",
            "The insight was that *Who Wants to Be a Millionaire* viewers shouted answers at the TV but **would never call themselves gamers**. Candy Crush and Wordle players still don't.",
            "Running it as a service meant checking metrics daily, unlike a $60 boxed game. That drew him to Zynga, starting on Zynga Poker, where releases were weekly.",
            "Phones added free downloads, touch games like Cut the Rope and sessions that must satisfy in **one, two or five minutes**.",
            "He credits Zynga's Mark Pincus with the idea of owning a verb, in this case **play**. Games at the New York Times and LinkedIn work because they suit those audiences.",
            "On Roblox the game is often in the background: it is **a continuation of recess**. During the pandemic his kids said they were hanging out with friends, not playing games.",
        ],
        "quote": {"text": "you may come for the content, but you'll stay for the community", "cite": C},
        "watch": None, "names": None,
    },
    {
        "id": "everyone-creates", "tags": ["consumer", "software"],
        "color": "amber", "badge": "Forward view", "status": "AI AND CREATORS",
        "title": "Everyone can create now, which makes craft and discovery matter more",
        "lead": "AI widens who gets to make things, but skill, recommendations and local creators still decide what works.",
        "bullets": [
            "When **Sora** arrived he assumed someone who can develop a character and describe a scene would still beat him. Mortal Kombat with teddy bears is easy to prompt; an original game needs mechanics, progression and objectives.",
            "The market opens to designers who once needed **a studio job or funding**.",
            "Creation becomes part of the fun, from designing your own car or track to co-building as in **Minecraft**. Elman made a game live on the podcast with Spawn's Jacob Sansbury and enjoyed the making more than the result.",
            "Blockbusters survive. Elman cites **Grand Theft Auto 6** and its billions in cost; Bronstein says the entertainment pie grows, as with YouTube, Netflix, cinema and shorts.",
            "When creation gets easier, supply explodes, as it did once phones became cameras. The platform then needs strong **search and recommendations**, plus local creators in markets where local content matters.",
            "Lessons don't copy across: a YouTube video is usually watched once, while a Roblox game may be **played for a year** and is more fun with friends, so its recommendations must weigh replay and community momentum.",
        ],
        "quote": {"text": "the fact that we all can create doesn't mean that we all can create amazing stuff", "cite": C},
        "watch": None, "names": None,
    },
    {
        "id": "assistant-lessons", "tags": ["software", "dev-workflow"],
        "color": "amber", "badge": "Self-critique", "status": "GOOGLE ASSISTANT IN HINDSIGHT",
        "title": "Google Assistant had the right mission and the wrong bets",
        "lead": "Its principles match today's agents; reliability and the underlying technology were what fell short.",
        "bullets": [
            "**What it got right:** understand the intent, fulfill it and give people time back. The principles were agentic, proactive, trustworthy and equipped with memory.",
            "**What it missed:** statistical models hit their limits and the team should have adopted Transformers sooner. It overindexed on voice because of home speakers, treated information as solved, and skipped generating images, documents, video and code.",
            "Usage followed the success rate. People stuck to **alarms, lights and music** and dropped whatever failed, because a product that claims to do anything gets its limits tested fast.",
            "The team moved from counting queries to counting **satisfying responses or actions**. Ten turns of chat may mean the user never got an answer.",
            "The golden path is easy. The real test is a request for dinner at 7:00 when the restaurant only has **7:45**.",
            "Agents still have rough edges: one phoned dry cleaners to find 48-hour service, announced it was automated and recording, and **the person hung up**. He runs tasks through several, including Instinct and Muse, to compare speed.",
        ],
        "quote": {"text": "the higher the success rate of the assistant, the more you would use the feature.", "cite": C},
        "watch": None, "names": None,
    },
    {
        "id": "trust-data", "tags": ["software", "consumer"],
        "color": "amber", "badge": "Recommendation", "status": "TRUST AND PERSONAL DATA",
        "title": "Ask for data when it completes the task, not at sign-up",
        "lead": "Usefulness beats privacy worries for many people, but trust still has to be built.",
        "bullets": [
            "Even as an early adopter he worries about **weak safeguards and agents going rogue**, more than about a company's intentions.",
            "Fear of falling behind will push people to share more. He gave an assistant his medical records plus **Whoop and Apple data** to plan nutrition, exercise and prevention.",
            "Asking for **20 data points** up front makes people ask why. Ask for what the task needs, then offer to store it for next time.",
            "Products that already hold your context have an edge, since you are **already trusting the company** with it. He would also like a single vault with permissions the user controls.",
            "Startups can move fast before product-market fit, but **once they scale** they will have to fix how early data was collected.",
        ],
        "quote": {"text": "that's the golden moment to ask for it.", "cite": C},
        "watch": None, "names": None,
    },
    {
        "id": "product-judgment", "tags": ["dev-workflow", "career"],
        "color": "green", "badge": "Recommendation", "status": "PRODUCT MANAGEMENT",
        "title": "When building is cheap, judgment and editing are the job",
        "lead": "Small teams now go from idea to prototype quickly, so the scarce skill is deciding what deserves to exist.",
        "bullets": [
            "Roles are blurring, and a working prototype settles decisions faster than **a six- or seven-page document**. Strategy and go-to-market can follow.",
            "Compact teams win on communication as much as cost: an idea travels more easily among **5 people than 20 or 100**.",
            "Ship **300 features in a week** and few users will find them, while each A/B test gets too small an audience. Elman calls the result product slop.",
            "Trust your intuition without being stubborn about the solution. From Pincus: **get married to your insights**, since one insight can have ten product versions.",
            "Anticipate **second- and third-order effects**: regulation, privacy, returns, and what happens to creators and consumers in a two-sided marketplace.",
            "Be **data informed, not data driven**. Don't A/B test the color palette, and double-check numbers an AI gives you.",
        ],
        "quote": {"text": "The fact that we can build a lot and faster doesn't mean that a lot needs to be built", "cite": C},
        "watch": None, "names": None,
    },
    {
        "id": "concierge-live", "tags": ["consumer", "relationships"],
        "color": "gray", "badge": "Forward view", "status": "THE NEXT COUPLE OF YEARS",
        "title": "Where he sees openings: concierge for everybody and live events",
        "lead": "AI makes premium personal service cheap, while fully personal feeds make shared moments more valuable.",
        "bullets": [
            "Services sold on a retainer, such as **travel agents, financial advisors and decorators**, can reach everyone. He photographed a room, got renderings and a plan, and can now brief a builder.",
            "He built a personal website in about **five minutes**; unprompted, it found his conference talks and marked the minute he began speaking.",
            "Interfaces are going multimodal: **touching a picture** to remove something beats describing the edit, as in Google's latest image tool.",
            "If everyone's feed is different, people lose common things to talk about, so he expects demand for **live, interactive, in-person** experiences.",
        ],
        "quote": {"text": "now you can actually get everything concierge to everybody", "cite": C},
        "watch": None, "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "🧩", "tag": "Product", "title": "For each product idea, write down what users could create in it and what intelligence it adds."},
    {"icon": "🎯", "tag": "Metrics", "title": "Measure completed, satisfying outcomes instead of queries or turns."},
    {"icon": "✂️", "tag": "Product", "title": "Cut the release list to what users can actually discover and adopt."},
    {"icon": "🔐", "tag": "Privacy", "title": "Move permission requests out of onboarding and into the task that needs them."},
    {"icon": "🔭", "tag": "Careers", "title": "Before proposing a feature, spell out its second- and third-order effects."},
    {"icon": "🎟️", "tag": "Community", "title": "Try one scheduled, live event for a community you already have."},
]

HOT_TAKES = [
    {"take": "We cannot discuss ad nauseam the color palette and say, now we're going to A/B test it. Like have a point of view and go with that.", "cite": C, "why": "Against testing everything"},
    {"take": "utility trumps privacy safety for a lot of people.", "cite": C, "why": "Users trade privacy for usefulness"},
    {"take": "I felt that information was a solved problem.", "cite": C, "why": "Admits a strategic error at Google"},
    {"take": "with you can code everything, we're getting kind of product slop in our products.", "cite": "— Josh Elman", "why": "Criticizes AI-built products"},
]

CLAIMS = []
RELATIONS = []

OTHER_NEWS = [
    {"icon": "🎮", "title": "Live trivia keeps returning: Elman names HQ Trivia as a similar moment and Savvy as one he is trying now.", "tag": "Gaming"},
    {"icon": "📱", "title": "Bronstein once flew from Seattle to pitch Facebook on games, arguing that a network of friends needs something to do together.", "tag": "Gaming"},
]

GLOSSARY = [
    {"term": "Live ops", "def": "Updating a game daily or weekly after launch so players keep coming back."},
    {"term": "Golden path", "def": "The ideal flow in which everything a user asks for works the first time."},
    {"term": "Multimodal", "def": "Combining speech, text, images and touch in one interface."},
    {"term": "PRD", "def": "Product requirements document, the written spec that traditionally came before a prototype."},
]

REFERENCES = [{'kind': 'person',
  'name': 'Mark Pincus',
  'by': 'Manuel Bronstein',
  'note': 'Own a verb, and get married to your insights rather than to one version of the product.'},
 {'kind': 'tool',
  'name': 'Muse',
  'by': 'Manuel Bronstein',
  'note': 'One of several assistants he runs the same task through to compare speed.'},
 {'kind': 'tool', 'name': 'Instinct', 'by': 'Manuel Bronstein', 'note': 'The other assistant he runs side by side.'},
 {'kind': 'product',
  'name': 'Whoop',
  'by': 'Manuel Bronstein',
  'note': 'Shares its data with an assistant to plan nutrition and exercise.'},
 {'kind': 'tool',
  'name': 'Spawn (Jacob Sansbury)',
  'by': 'Josh Elman',
  'note': 'Made a game live on the podcast with it; the making was the fun part.'}]

PLAYBOOK = [{'name': 'Ask for data at the right moment',
  'when': 'designing onboarding',
  'steps': ['Do not ask for a long list of data points at sign-up',
            'Ask only for what the current task needs',
            'Offer to store it for next time']},
 {'name': 'Turn one insight into a product',
  'when': 'early product work',
  'steps': ['Commit to the insight, not to one solution',
            'List several product versions of the same insight',
            'Build a prototype instead of a six-page document',
            'Write down second- and third-order effects before shipping']}]
