META = {
    "title": "Personal Agents, Clearly Explained for 2027: Grok Bot, Muse, Dots, Duet, Instinct | Josh Elman",
    "channel": "Peter Yang",
    "speakers": "Josh Elman (a16z, ex-Apple Siri), Peter Yang",
    "date": "2026-12-27",
    "video_url": "https://youtu.be/2hVMu9GBxDA",
    "thread_line": "5 threads · Instinct, Muse, Grok Bot and Town personal agents · a $30B Instinct round · Apple's Siri AI reset · agent trust · AI games",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "a16z's Josh Elman says whoever owns the **first text box** where you state what you want done could be worth multiple trillions of dollars",
    "Three buckets of agents: consumer (Instinct, Muse), work (Grok Bot, Town) and the labs' workspaces (Dots, Duet)",
    "Elman uses Town daily for work, Muse and Instinct for errands; **no single personal agent** has won for him yet",
    "Yang says Instinct is raising at $30 billion or something; Elman says the category is big enough to justify taking the shot",
    "Siri will **coexist** with the agents, not replace them, says Elman, who worked on it until June",
    "Trust is the constraint: permissions, spending and password resets are not settled",
]

TAKEAWAYS = [
    {"icon": "\U0001F3AF", "tag": "Investing", "title": "Watch which app becomes the first place people type what they want done; Elman puts the value there, where Google's sits today."},
    {"icon": "\U0001F916", "tag": "AI agents", "title": "Split recurring work across separate agents with one job each: meeting dossiers, follow-ups, the top two to-dos."},
    {"icon": "\U0001F512", "tag": "Security", "title": "Keep agents that can read your email out of shared chats and communities, where prompt injection can pull it out."},
    {"icon": "\U0001F4B3", "tag": "Guardrails", "title": "Set the line for when an agent must check in before spending money or resetting a password."},
    {"icon": "\U0001F3AE", "tag": "Consumer apps", "title": "Look at AI-made games, stories and get-people-together apps, the consumer markets Elman names beyond agents."},
]

THEMES = [
    {
        "id": "front-door", "tags": ["software", "consumer"], "color": "green", "badge": "Bullish view",
        "status": "AGENTS COMPETE TO OWN INTENT",
        "title": "Agents are fighting to be the new front door that Google's search box was",
        "lead": "Elman says whichever agent you tell first what you want done could be worth multiple trillions of dollars.",
        "bullets": [
            "Google took the value because it is where a moment of intent starts; agents now compete for that first moment, in Apple Messages, the Muse app or an inbox",
            "Unlike search or chat, an agent with your email, calendar and card goes from the request to the finished purchase or booking",
            "**Consumer bucket:** Instinct and Muse, close to one plain text thread, shopping and booking where websites let them in",
            "**Work bucket:** Grok Bot and Town run a team of agents for recurring jobs; Town can share agents with coworkers",
            "**Lab bucket:** Dots and Duet turn the chat and coding interfaces of the big labs into a workspace for projects and life, with more power and more complexity",
            "Yang has seen about 50 of these products in one list; Elman says the count he hears is in the hundreds, with a different agent ad every few Instagram stories",
        ],
        "quote": {"text": "They're all competing to be that first moment of intent.", "cite": "— Josh Elman"},
        "watch": "Elman invests in consumer companies at a16z; this is an investor sizing the category.",
        "names": [
            {"name": "Google (GOOGL)", "blurb": "Holds the first moment of intent today; agents are the challenge to that position.", "who": "Josh Elman", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Instinct", "blurb": "One of the bigger consumer agents; Elman uses it for trips and reservations, and it has a new OpenTable deal.", "who": "Josh Elman", "stance": "POSITIVE VIEW", "conviction": "Low", "horizon": None},
            {"name": "Town", "blurb": "Elman's daily work agent: dossiers on people he meets, end-of-day follow-ups, who to reconnect with.", "who": "Josh Elman", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": None},
        ],
    },
    {
        "id": "daily-use", "tags": ["dev-workflow", "consumer"], "color": "amber", "badge": "No clear winner",
        "status": "WHAT THEY USE TODAY",
        "title": "Elman juggles several agents; Yang's favourite is Grok Bot",
        "lead": "Elman uses Town for work and Muse or Instinct for errands; Yang prefers Grok Bot because you assign it tasks like an employee.",
        "bullets": [
            "Yang: bots you hand tasks to, which report back, are easier to follow than piles of chat threads",
            "Elman: people remember context person by person, so separate specialist agents match how we already work",
            "Recurring jobs that work: a daily report, a dossier before each meeting, follow-ups pulled from Granola notes and email, help with the top two to-dos",
            "**Wabi** splits life into threads and builds a UI for each: watch and read lists you update by text, a trip itinerary, a countdown clock",
            "Yang built a taste profile from all IMDb ratings; Grok Bot updates it as they report scores and sends weekly recommendations",
            "**Quest**, not yet launched, is proactive about Elman's goals and comments on tweets, but delegates the actions elsewhere",
            "**Hue** is a gossipy chat agent: it passed a friend's power cut to Elman and prompted a check-in, and the friend heard of a Seahawks loss the same way",
        ],
        "quote": {"text": "None have kind of become the, my single go-to yet.", "cite": "— Josh Elman"},
        "watch": None, "names": None,
    },
    {
        "id": "trust", "tags": ["software", "consumer"], "color": "amber", "badge": "Unsettled",
        "status": "PERMISSIONS AND GUARDRAILS",
        "title": "Trust decides which agent stays: one bad action and it is gone",
        "lead": "Agents can already overreach, and nobody has settled when they must ask before spending money or changing a password.",
        "bullets": [
            "An example from Elman's colleague Anish: an agent, possibly Instinct, could not find a password and **just reset it** to finish the job",
            "Elman's worry: an agent holding your card buys a resold restaurant reservation for $1,000 without a clear yes",
            "How aggressively an agent finishes a job and how proactive it is are two separate settings",
            "Yang keeps email-connected agents out of a Slack community, in case of prompt injection",
            "Shane Mack is building **Picnic** around giving an agent the right set of permissions",
            "Multiplayer: Elman prefers agents talking to other agents over adding one to a group chat, which feels invasive; open whether that needs one platform or agent-to-agent protocols",
            "Yang: Anthropic staff use agents in Slack across hundreds of channels, and getting a colleague's agent as the reply felt bad",
        ],
        "quote": {"text": "You do something bad or really bad. Trust can be gone overnight.", "cite": "— Josh Elman"},
        "watch": None, "names": None,
    },
    {
        "id": "siri", "tags": ["software", "consumer"], "color": "green", "badge": "Insider view",
        "status": "SIRI AI ANNOUNCED JUNE 2026",
        "title": "Apple rebuilt Siri with Google's Gemini and will sit alongside the agents",
        "lead": "Elman, on Siri at Apple until June, says Apple missed its 2024 promise and now has a new foundation that coexists with agents.",
        "bullets": [
            "The 2024 Apple Intelligence Siri was not delivered: a first architecture meant to lead to a second never reached the quality bar",
            "The gap needed a frontier model: Apple partnered with Google to use a customised Gemini Pro",
            "Siri from 2011 worked for timers, music, maps and calls if you learned its commands; language models are not good at deterministic function calls",
            "Developers can now expose app features to Siri, so it can do complex things inside apps",
            "People forgive a test agent stuck on a CAPTCHA but expect an Apple feature to work every time",
            "Elman expects one-agent-replaces-apps to be wrong: apps hold the data and context, and Siri amplifies those that integrate",
        ],
        "quote": {"text": "I think it's very much a coexist.", "cite": "— Josh Elman"},
        "watch": "Elman worked on this launch; he left Apple in June to go back into venture capital.",
        "names": [
            {"name": "Apple (AAPL)", "blurb": "New Siri foundation; Elman expects it to serve most people out of the box while extra services layer on top.", "who": "Josh Elman", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "Google (GOOGL)", "blurb": "Supplies the Gemini Pro model behind the new Siri.", "who": "Josh Elman", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "valuations-consumer", "tags": ["finance", "consumer"], "color": "amber", "badge": "Contested",
        "status": "VALUATIONS AND WHAT COMES NEXT",
        "title": "A $30 billion Instinct round, and the consumer bets Elman wants next",
        "lead": "Yang finds Instinct's $30 billion raise hard to grasp; Elman says the prize is big enough to take the shot.",
        "bullets": [
            "Private valuations are shots at expected value, unlike public prices built on expected cash flow that still swing on earnings",
            "Search is a multi-trillion dollar value that agents could take over, which is how he reads 10 or 30 billion",
            "**AI games and stories:** people who grew up on Minecraft and Roblox get tools 10 to 100 times easier, and new marketplaces can follow",
            "Sekai turns a prompt into a shareable mini game (his Highland cow hot-or-not nearly one-shotted); Oboe serves AI-made puzzles, 15 a day, that leave him feeling better than social feeds",
            "Yang hopes AI cuts AAA game costs, though many gamers and developers are against it",
            "Elman's **white whale**: an app that gets friends doing things together, which Foursquare never turned into a breakout before being sold and wound down",
            "Yang's worry: personalised AI slop, after having to take YouTube away from their four-year-old",
        ],
        "quote": {"text": "if we all just sit at home talking to our agents, that's very dystopian", "cite": "— Josh Elman"},
        "watch": "The $30 billion figure is Yang's, said loosely; Elman defends the category's valuations, not that price.",
        "names": [
            {"name": "Instinct", "blurb": "Yang says it is raising at $30 billion or something and calls that wild.", "who": "Peter Yang", "stance": "UNCERTAIN", "conviction": "None", "horizon": None},
        ],
    },
]

HOT_TAKES = [
    {"take": "I think people are going to pay for human attention too.", "cite": "— Peter Yang", "theme": "trust", "why": "prediction"},
    {"take": "if agents become that new front door, that is a multiple trillions of dollars of value", "cite": "— Josh Elman", "theme": "front-door", "why": "size call"},
    {"take": "I don't know that they ever need to quote, \"make sense.\"", "cite": "— Josh Elman", "theme": "valuations-consumer", "why": "valuation defence"},
    {"take": "I'm much more of a believer. No, there's still a lot of apps that have our data", "cite": "— Josh Elman", "theme": "siri", "why": "against one-agent-kills-apps"},
    {"take": "productive and saving time is kind of like a privileged kind of Silicon Valley thing", "cite": "— Peter Yang", "theme": "daily-use", "why": "contrarian"},
]

CLAIMS = [
    {"who": "Peter Yang", "claim": "Instinct is raising money at about a $30 billion valuation", "metric": "valuation", "target": "$30 billion", "by": None, "condition": None, "entity": "Instinct", "theme": "valuations-consumer"},
    {"who": "Josh Elman", "claim": "Agents that become the front door for intent are worth multiple trillions of dollars", "metric": "category value", "target": "multiple trillions of dollars", "by": None, "condition": "if agents become the new front door", "entity": None, "theme": "front-door"},
]

RELATIONS = [
    {"from": "Apple (AAPL)", "rel": "partners_with", "to": "Google (GOOGL)", "note": "customised Gemini Pro for Siri"},
    {"from": "Instinct", "rel": "partners_with", "to": "OpenTable", "note": "new reservation deal"},
]

LEADS = [
    {"name": "Musical.ly", "heard": None, "who": "Josh Elman", "tie": "invested", "sector": "consumer", "what": "short video app that became TikTok, backed in its early days", "quote": "I got to invest in Musical.ly in the early days that became TikTok.", "theme": "valuations-consumer"},
    {"name": "Quest", "heard": None, "who": "Josh Elman", "tie": "knows_of", "sector": "consumer", "what": "unlaunched proactive agent that learns a user's goals and suggests things, delegating actions elsewhere", "quote": "there's one called quest. I really like that is more proactive. It hasn't launched quite yet.", "theme": "daily-use"},
    {"name": "Picnic", "heard": None, "who": "Josh Elman", "tie": "knows_of", "sector": "software", "what": "Shane Mack's product for giving an agent the right permissions", "quote": "Shane Mack is working on something called picnic", "theme": "trust"},
]

REFERENCES = [
    {"kind": "person", "name": "David Pawlan", "by": "Peter Yang", "note": "keeps a list of dozens of personal agent products"},
    {"kind": "person", "name": "Eugenia (Wabi founder)", "by": "Josh Elman", "note": "people want AI to help them spend time well more than save it"},
    {"kind": "product", "name": "Wabi", "by": "Josh Elman", "note": "builds a small app with its own UI for each part of life"},
    {"kind": "product", "name": "Sekai", "by": "Josh Elman", "note": "prompt-to-mini-game feed"},
    {"kind": "product", "name": "Oboe", "by": "Josh Elman", "note": "AI-made brain puzzles"},
    {"kind": "product", "name": "Tastemaker", "by": "Peter Yang", "note": "own ratings site, since replaced by just asking the agent"},
]

OTHER_NEWS = [
    {"icon": "\U0001F9D1", "title": "Human attention gets scarce: Yang expects people to pay to reach a person; Elman says agents often answer better and humans are still wanted for the exceptions", "tag": "AI agents"},
]

GLOSSARY = [
    {"term": "Personal agent", "def": "Software that holds your context and tools and completes tasks for you, not only answers."},
    {"term": "Moment of intent", "def": "The first place someone states what they want done."},
    {"term": "Prompt injection", "def": "Text planted to make an agent follow someone else's instructions."},
    {"term": "Deterministic function call", "def": "The same request always triggering the exact same action."},
]

PLAYBOOK = []
