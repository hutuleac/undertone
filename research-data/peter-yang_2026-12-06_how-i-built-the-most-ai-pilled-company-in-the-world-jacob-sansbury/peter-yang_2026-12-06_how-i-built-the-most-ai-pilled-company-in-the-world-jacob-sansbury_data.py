def T(id, tags, color, badge, status, title, lead, bullets, quote=None, cite=None, watch=None):
    return dict(id=id, tags=tags, color=color, badge=badge, status=status, title=title, lead=lead, bullets=bullets,
                quote={"text": quote, "cite": cite} if quote else None, watch=watch, names=None)


def R(kind, name, by, note):
    return {"kind": kind, "name": name, "by": by, "note": note}


CLAIMS, RELATIONS, LEADS, OTHER_NEWS, GLOSSARY, PLAYBOOK, HOT_TAKES, REFERENCES = [], [], [], [], [], [], [], []
JS, C = "Jacob Sansbury", "— Jacob Sansbury"
META = {"title": "How I Built the Most AI-Pilled Company in the World | Jacob Sansbury", "channel": "Peter Yang",
        "speakers": "Jacob Sansbury (guest, founder of Spawn), Peter Yang (host)", "date": "2026-12-06",
        "video_url": "https://www.youtube.com/watch?v=LD0UjRTQSEk",
        "thread_line": "5 threads · Spawn's Claude agents in Slack · shipping to production without approval · $3 million a month in tokens · no wikis · games built from inside",
        "category": "dev", "region": ""}
SNAPSHOT = [
    "Spawn, a game-making platform with about 10 employees, spent around $3 million on Claude in one month, according to host Peter Yang.",
    "Named agents live in Slack, take bug reports and ship to production without human approval.",
    "Safety comes from **fast rollback**: any part of the product can be reversed within 30 seconds.",
    "No wikis. Agents read every meeting, message and email since 2024 and work out the answer each time.",
    "Jacob Sansbury thinks a company of fewer than 20 people can go public.",
    "The best games on Spawn still come from people with taste who stay close to the work.",
]
THEMES = [
    T("agent-fleet", ["dev-workflow", "software"], "green", "In use", "SPAWN'S SETUP",
      "Spawn runs on named Claude agents that work like colleagues in Slack",
      "Each agent has a job, such as product manager, builder, engine, platform or community, and checks Slack between tasks as a person would.",
      ["Bugs arrive three ways: Discord reports, automatic alarms on errors and speed, and agents that **use the product** and note every problem.",
       "Every Discord report gets an agent, enters the task list and is worked on until finished.",
       "Half of the ten or so people are engineers. The rest are former creators, community managers and operations.",
       "The fleet makes the product 1 to 2% better every day. Rethinking basics happens separately, in a modified Claude Code, with agents focused on one goal.",
       "The main agents all run Claude Fable at very high effort, with Opus for many sub-agents. Sansbury says any other model wouldn't work.",
       "Sansbury doesn't push for fast replies; people work badly that way too."],
      "They actually use the product entirely.", C),
    T("no-gate", ["dev-workflow"], "amber", "Bold practice", "SHIPPING EVERY HOUR",
      "Spawn dropped human approval after agents' fixes kept passing",
      "After two weeks of approving nearly every fix, the team removed the gate. A bug that waited all night for a sleeping human settled it.",
      ["Changes go to staging first, then to everyone about once an hour, over roughly five minutes.",
       "A bug that broke the homepage was rolled back in about **45 seconds**.",
       "Autonomy grew one problem at a time: draft fixes, then ship them, then react to live alarms. When one agent had too many inputs, they split it.",
       "Every message carries a trust level, since anyone on Discord can copy the founder's name and photo. The team attacks its own system all the time.",
       "Sansbury does care about outages, but sees a break by an agent as no worse than one by a human."],
      "we might as well just remove the gate and let it work in its own loop", C,
      "This is a game platform with quick rollback, and one bad change did reach a small set of devices while the team slept."),
    T("token-roi", ["software", "career"], "amber", "Contested", "$3 MILLION A MONTH",
      "Spawn asks how many token dollars it can use well, not how few",
      "Spending is tracked token by token, yet Sansbury worries more about what they would miss by spending too little.",
      ["You can see which tokens were wasted, which is impossible with people's minutes.",
       "The return is measured in the product: how complex games get, how fast they run, on how many devices.",
       "Headcount stays at 10 to 15. The agents do about a **thousand people's** work, which Sansbury says is why this wouldn't suit a company of a thousand.",
       "The familiar problem returns: nobody knows what everyone is doing, so leaders stay close to the main bottleneck.",
       "Sansbury says Apple gives engineers $300 a day in tokens, and Spawn spends at least 10 to 100 times that.",
       "Yang's objection: this is easier for a startup than for a company already paying thousands of people."],
      "it's possible to build a company that IPOs with less than 20 people", C,
      "Sansbury is the founder and shows no revenue figures. Creating on Spawn is free, and players can only pay creators."),
    T("no-wikis", ["dev-workflow"], "green", "Counterintuitive take", "PRIMARY SOURCES ONLY",
      "No wikis: agents reread the company's full history for each answer",
      "Summaries always lose the detail your next question needs, so Spawn stores the originals and lets agents work out the answer.",
      ["The codebase holds every meeting, Slack and Discord message and many emails, back to the call in **2024** where they decided to start Spawn.",
       "It records why ideas failed as well as what was decided.",
       "For a big question, the history is split over roughly 700 context windows. Each agent answers from its part, and the answers raise new questions.",
       "This is more than search: the whole history gets read."],
      "almost every question needs a different wiki page", C),
    T("games-inside", ["software", "consumer"], "green", "Product", "WHAT SPAWN MAKES",
      "On Spawn you build a game from inside it, with friends and an agent",
      "Ask the agent Savi for mountains and they rise around you, with no reload. Sansbury's bet is that quick tries lead to good games.",
      ["Most games on the homepage took **a couple of days**; some creators spend weeks.",
       "The hard part is the engine. When the ground rises, every player has to stay on top of it, in multiplayer too.",
       "The team tested 250 people editing one world and rebuilt the way Git stores code to cope.",
       "Savi also builds tools, dashboards and A/B tests, which creators can share as mods.",
       "The worst and best games use the same AI, so the gap is human taste. Sansbury calls it an Iron Man suit, not a replacement.",
       "Leaving a loop running overnight doesn't give a good game: creators have to stay close to it.",
       "Sansbury left Robinhood, which had bought their last startup, and $20 to 25 million in equity, to work on something they love."],
      "It's more of an Iron Man suit than a replacement.", C),
]
THEMES[4]["names"] = [{"name": "Spawn", "blurb": "Platform for making and playing multiplayer games with an AI agent; about 10 employees.",
                       "who": JS, "stance": "OWNS", "conviction": "High", "horizon": None}]
TAKEAWAYS = [
    {"icon": "⏪", "tag": "Reliability", "title": "Get rollback under a minute before you let any agent ship alone"},
    {"icon": "🚪", "tag": "Autonomy", "title": "Count how often you reject an agent's work; remove the approval step only where it is almost never"},
    {"icon": "🗄️", "tag": "Knowledge", "title": "Save raw meetings and messages where agents can read them, instead of polishing summaries"},
    {"icon": "🛡️", "tag": "Security", "title": "Label each input to an agent by how far it can be trusted"},
    {"icon": "🎨", "tag": "Creative work", "title": "Stay in the loop on anything where taste decides, and make many quick tries"},
]
HOT_TAKES = [
    {"take": "I think it's possible to build a company that IPOs with less than 20 people.", "cite": C, "theme": "token-roi", "why": "falsifiable"},
    {"take": "I think if anything, I think it's fewer people.", "cite": C, "theme": "token-roi", "why": "doubles down"},
    {"take": "the agents are better at dealing with phishing attacks than most human teams that I've seen", "cite": C, "theme": "no-gate", "why": "contestable"},
]
CLAIMS = [
    {"who": JS, "claim": "A company can go public with fewer than 20 people", "metric": "employees at IPO", "target": "under 20", "by": None, "condition": None, "entity": None, "theme": "token-roi"},
    {"who": JS, "claim": "Spawn stays at 10 to 15 people", "metric": "headcount", "target": "10-15", "by": None, "condition": None, "entity": "Spawn", "theme": "token-roi"},
    {"who": JS, "claim": "Spawn grows beyond games into many kinds of content, as YouTube did after music videos", "metric": "content types on Spawn", "target": "beyond games", "by": "a few years", "condition": None, "entity": "Spawn", "theme": "games-inside"},
]
RELATIONS = [{"from": "Spawn", "rel": "customer_of", "to": "Anthropic", "note": "runs its agent fleet on Claude, around $3M in one month per the host"}]
LEADS = [{"name": "Spawn", "heard": None, "who": JS, "tie": "founded", "sector": "software",
          "what": "Platform where people build and play multiplayer games from inside the game with an AI agent; started in 2024, about 10 employees, free to create.",
          "quote": "Spawn is both a way to play games. It's also a way to make games with your friends.", "theme": "games-inside"}]
REFERENCES = [
    R("article", "How I built the most AI-pilled company in the world", JS, "Sansbury's own post, which led to this interview."),
    R("person", "David Holz (Midjourney)", JS, "Urged Sansbury to write the lessons down."),
    R("tool", "Claude Fable and Opus", JS, "Fable for the main agents, Opus for sub-agents."),
    R("tool", "Claude Code", JS, "A modified version joins the agent network for deeper projects."),
]
PLAYBOOK = [
    {"name": "Give an agent autonomy step by step", "when": "agents already draft good fixes",
     "steps": ["Let one agent read bug reports and draft fixes.", "Approve each one and give feedback.", "When you approve nearly all of them, remove the gate.",
               "Connect live alarms so it can react while you sleep.", "Split the agent in two when it gets too many inputs."]},
]
OTHER_NEWS = [
    {"icon": "🎮", "tag": "Games", "title": "Yang regrets that many game developers **dislike AI**. Sansbury blames one-shot games, which give it a bad name."},
]
GLOSSARY = [
    {"term": "Token", "def": "The unit of text a model reads or writes, and what you pay for."},
    {"term": "Context window", "def": "How much a model can read at once."},
    {"term": "Staging", "def": "A copy of the product where changes are tried before users see them."},
]
