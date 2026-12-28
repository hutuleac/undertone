META = {
    "title": "Why PMs are suddenly valuable again | Tulsee Doshi (Head of Product, Gemini)",
    "channel": "Lenny's Podcast",
    "speakers": "Tulsee Doshi, Lenny Rachitsky",
    "date": "2026-11-08",
    "video_url": "https://www.youtube.com/watch?v=qGf2Yvan4Wg",
    "thread_line": "6 threads · Google Gemini 4 Argon strategy · product manager skills · writing evals · the 60-20-20 rule for AI products",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Tulsee Doshi, product head for Google's frontier models, says Google **intends to compete at the frontier** with Gemini 4 Argon, not only on cost and distribution.",
    "Product managers matter again: when anything can be built, taste and turning chaos into order decide what is worth building.",
    "Doshi hires PMs who play with models daily, have opinions on their feel, can write evals and adapt as roadmaps change.",
    "Start evals small: five prompts, then about 20, judged by yourself, already separate one model from another.",
    "The **60-20-20 rule**: build mostly what works now, some that almost works, and some that waits for better models.",
    "Model behaviour is user experience too, and PMs shape it through specs, rubrics and training data.",
    "Doshi concedes Google has more to do on an assistant that uses Gmail, Calendar and Docs.",
]

THEMES = [
    {
        "id": "google-frontier",
        "tags": ["ai-infra", "software", "policy"],
        "color": "amber",
        "badge": "Company view",
        "status": "GEMINI 4 ARGON · RECORDED BEFORE ITS RELEASE",
        "title": "Google says it wants the frontier, not just distribution",
        "lead": "Many see Google trailing Anthropic and OpenAI; Doshi says Gemini 4 Argon is at the frontier and Google means to compete there.",
        "bullets": [
            "Google's strategy is **full stack**, from hardware to end products; about 14 products above a billion users, quoted from memory.",
            "Models are built along the cost-to-quality Pareto curve for search users, engineers and cyber defenders, with their feedback.",
            "Safety rests partly on monitors of a model's **chain of thought**; Doshi, six years on responsible AI, ties optimism to people staying worried and careful.",
            "Google partners with cyber defenders, including Wiz, now a Google company, whose good-will scanning found and patched a hospital flaw.",
            "Doshi's portfolio also covers Nano Banana, Lyria, Gemma and audio models; products run from AI Mode to Antigravity, with Flow and NotebookLM as new shapes.",
            "Lenny says Google has yet to land a standout Gmail, Calendar and Docs assistant, though Spark tries; Doshi says good experiences exist but **more work** is needed.",
        ],
        "quote": {"text": "I actually think we do want to win the frontier conversation", "cite": "— Tulsee Doshi"},
        "watch": "Doshi runs product for these models at Google, so this is the company's own account.",
        "names": [
            {"name": "Alphabet (GOOGL)", "who": "Tulsee Doshi", "blurb": "Full-stack frontier push with Gemini 4 Argon", "stance": "POSITIVE VIEW", "conviction": "High", "horizon": None},
            {"name": "Alphabet (GOOGL)", "who": "Lenny Rachitsky", "blurb": "Distribution is strong once a personal assistant ships; Lenny sees no standout one yet", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": None},
        ],
    },
    {
        "id": "research-pm",
        "tags": ["ai-infra", "dev-workflow", "career"],
        "color": "green",
        "badge": "Insider practice",
        "status": "PRODUCT MANAGEMENT FOR A MODEL",
        "title": "A model PM sets goals, then hunts for what surprises",
        "lead": "Doshi says models stay unpredictable: set goals, then find where the trained model actually shines and build on that.",
        "bullets": [
            "Like Snape's potions class: put the ingredients in carefully and still expect **magic** that surprises you.",
            "Training runs are monitored metric by metric, but the feel of a model shows only on the other side.",
            "Model behaviour is UX: how transparent it is, how it communicates and which questions it asks back.",
            "Gemini PMs write a behaviour **spec**, turn it into rubrics, then into training data and reward modelling with researchers.",
            "Finding and exposing capabilities is part of the job, with Search, the Gemini app, YouTube, Labs and outside customers.",
        ],
        "quote": {"text": "The model isn't predictable. It's kind of like Snape's potions class.", "cite": "— Tulsee Doshi"},
        "watch": None,
        "names": None,
    },
    {
        "id": "evals",
        "tags": ["dev-workflow", "ai-infra"],
        "color": "green",
        "badge": "Recommendation",
        "status": "EVALS AND VIBES TOGETHER",
        "title": "Write your first eval with five prompts, not a benchmark",
        "lead": "Doshi says five to 20 hard prompts you judge yourself already show real signal between two models.",
        "bullets": [
            "Start with **five prompts**, grow to about 20 that stress the capability; be the rater yourself before scaling.",
            "Collecting good examples is how you find out what good means, hardest on long multi-step tasks.",
            "For vibes, pick tasks you care about where today's models show signs of life but fall short, then compare.",
            "A judge model has its own quality; filters and serving setup also change results, so test end to end, above all for voice.",
            "Google's skin-tone evals moved from the 6-tone Fitzpatrick scale, made for healthcare and skewed light, to Professor Monk's **10 tones**.",
            "That change fed into the Pixel camera and image generation.",
        ],
        "quote": {"text": "start with even just five prompts", "cite": "— Tulsee Doshi"},
        "watch": "Doshi says Google's own PMs are still learning this.",
        "names": None,
    },
    {
        "id": "build-ahead",
        "tags": ["dev-workflow", "software"],
        "color": "green",
        "badge": "Framework",
        "status": "THE 60-20-20 RULE",
        "title": "Build 60% that works now and 40% that bets on the model",
        "lead": "Doshi's rule: 60% working today, 20% nearly there, 20% waiting for better models; the exact split can flex.",
        "bullets": [
            "The first 60% keeps the prototype functional; the next 20% is imperfect but the path is visible.",
            "The last **20%** shows only glimmers: crack it and the product becomes magical as models improve.",
            "Use your own product's signals rather than guessing where models will be in three months, which even a model PM finds hard.",
            "A rigid system built around an older model can hold back the new one, so **retest** it constantly.",
            "Lenny cites Boris Cherny's advice to delete your skills now and then and see what the model does without them.",
            "A harness, Doshi says, is the wrapper around a model: system instructions, tools, skills and context.",
        ],
        "quote": {"text": "you want to actually build features that aren't necessarily always working today", "cite": "— Tulsee Doshi"},
        "watch": "Doshi says the percentages are probably fungible.",
        "names": None,
    },
    {
        "id": "pm-return",
        "tags": ["career", "software"],
        "color": "green",
        "badge": "Career outlook",
        "status": "WHY PMs MATTER AGAIN",
        "title": "When anything can be built, deciding what to build pays",
        "lead": "Doshi says easy building raises the value of PMs with taste who bring order to speed.",
        "bullets": [
            "A good PM finds the signal and the insight, then drives consensus; without that, speed turns into **chaos**.",
            "Doshi wants PMs with opinions on models' vibes, own test cases, and the will to dig into data and build an eval.",
            "Adaptability counts: the field moves every two weeks and a two-month-old roadmap gets rewritten.",
            "Writing requirements is no longer enough: a prototype, evals or data must give the idea **heft**.",
            "Data analysis is the biggest change after prototyping.",
            "Let AI assemble data, such as a post-launch report on usage and on Reddit and Twitter feedback; the **insight** should come from you.",
        ],
        "quote": {"text": "your job is no longer just writing down a set of requirements.", "cite": "— Tulsee Doshi"},
        "watch": "Doshi is a PM and admits the bias.",
        "names": None,
    },
    {
        "id": "team-habits",
        "tags": ["career", "health", "dev-workflow"],
        "color": "amber",
        "badge": "Work in progress",
        "status": "UPSKILLING AND BURNOUT",
        "title": "AI upskilling needs protected time, and burnout needs less churn",
        "lead": "Doshi is pulling PMs out for a two-day build workshop and says chaos and grunt work burn people out, not just long hours.",
        "bullets": [
            "The missing ingredient is **time and space**: constant sprinting leaves none to learn the tools.",
            "Strong PMs share skills into a team repository and run workshops on reading traces and data.",
            "The November workshop takes all PMs off their day jobs for two days.",
            "Rule of thumb: if you have to do something twice, ask whether a model can do it; strategy stays yours.",
            "Burnout comes from churn and chaos and from work you don't enjoy; AI can remove the grunt part.",
            "Doshi says the team is putting in **all the hours** and a sustainable setup is still an open question.",
            "Lenny's tech-worker survey found more hours does not equal burnout.",
        ],
        "quote": {"text": "I think burnout comes not just from working a lot.", "cite": "— Tulsee Doshi"},
        "watch": None,
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F9EA", "tag": "Evals", "title": "Write five hard prompts from your own work and rerun them on every new model."},
    {"icon": "\U0001F9ED", "tag": "Product", "title": "Reserve part of the roadmap for features that only the next model will make work."},
    {"icon": "\U0001F501", "tag": "Workflow", "title": "Retest your prompts, skills and harness without the old scaffolding after each model release."},
    {"icon": "\U0001F4DD", "tag": "Writing", "title": "Let AI gather the data in a document and write the insight yourself."},
    {"icon": "\U0001F4C5", "tag": "Teams", "title": "Block real days for the team to build with the tools, not spare minutes."},
]

HOT_TAKES = [
    {"take": "I don't think we should say that Google is not participating in the frontier", "cite": "— Tulsee Doshi", "theme": "google-frontier", "why": "against the lag narrative"},
    {"take": "what you should be providing is the insight. What the model should be providing is the data.", "cite": "— Tulsee Doshi", "theme": "pm-return", "why": "career call"},
    {"take": "there is more work we need to do here on this front.", "cite": "— Tulsee Doshi, on assistants using Google data", "theme": "google-frontier", "why": "admission"},
    {"take": "A road map you wrote two months ago, you're going to be looking at it again and rewriting it", "cite": "— Tulsee Doshi", "theme": "pm-return", "why": "pace"},
]

CLAIMS = [
    {"who": "Tulsee Doshi", "claim": "Google pulls all Gemini PMs out of daily work for a two-day build workshop", "metric": "workshop", "target": "2 days", "by": "2026-11", "condition": None, "entity": "Alphabet (GOOGL)", "theme": "team-habits"},
]

RELATIONS = [
    {"from": "Alphabet (GOOGL)", "rel": "acquires", "to": "Wiz", "note": "Doshi: now a Google company"},
]

LEADS = []

REFERENCES = [
    {"kind": "show", "name": "All-In", "by": "Lenny Rachitsky", "note": "recent discussion of spending on AI cyber defence"},
    {"kind": "person", "name": "Michael Bernstein (Stanford)", "by": "Tulsee Doshi", "note": "flash teams research, 12 years ago"},
    {"kind": "study", "name": "Monk skin tone scale", "by": "Tulsee Doshi", "note": "10-tone scale used in Google evals"},
    {"kind": "person", "name": "Josh Woodward", "by": "Lenny Rachitsky", "note": "earlier guest asked the same Google-data question"},
    {"kind": "book", "name": "Exhalation", "by": "Tulsee Doshi", "note": "digital beings and what it means to be human"},
    {"kind": "book", "name": "Creativity, Inc.", "by": "Tulsee Doshi", "note": "Pixar on building a creative culture"},
    {"kind": "book", "name": "A Court of Thorns and Roses / Throne of Glass", "by": "Tulsee Doshi", "note": "romantic fantasy for fun"},
    {"kind": "show", "name": "Severance", "by": "Tulsee Doshi", "note": "favourite recent series"},
    {"kind": "tool", "name": "Wispr Flow", "by": "Tulsee Doshi", "note": "voice typing that helps with wrist problems"},
]

OTHER_NEWS = [
    {"icon": "\U0001F465", "title": "Twelve years ago Doshi studied **flash teams** of Mechanical Turk workers at Stanford; agent swarms now replicate the idea, as seen in the Hugging Face incident; Lenny thinks Mechanical Turk is shutting down.", "tag": "Agents"},
    {"icon": "\U0001F3B2", "title": "Doshi's mottoes: everything happens for a reason, and seek **serendipity** by stepping outside your comfort zone (Lenny once gave a TEDx talk on losing it).", "tag": "Mindset"},
    {"icon": "\U0001F483", "title": "A trained classical Indian dancer, Doshi has for years planned Portland's **India Festival**, held each August, and skipped it this year with a seven-month-old son.", "tag": "Personal"},
    {"icon": "\U0001F4F1", "title": "Doshi asks listeners to try Argon, the audio models, Omni and the **Rambler** voice feature on Pixel's Gboard, and send feedback.", "tag": "Products"},
    {"icon": "\U0001F9E9", "title": "Lenny says AI products are getting hard to navigate, with AI Studio and Genie little known and rivals shipping fast to learn uses later.", "tag": "UX"},
]

GLOSSARY = [
    {"term": "Eval", "def": "A set of test prompts and a way of judging the answers."},
    {"term": "Vibes", "def": "The hands-on feel for how a model behaves that scores miss."},
    {"term": "Harness", "def": "The system instructions, tools, skills and context wrapped around a model."},
    {"term": "Capability overhang", "def": "What current models can already do that products do not yet use."},
]

PLAYBOOK = [
    {"name": "Write your first eval", "ai": "research", "kind": "workflow", "what": "Tell whether one model is better than another for your work", "when": "a new model arrives",
     "steps": ["Write five prompts that stress what you care about", "Grow to about 20", "Judge the answers yourself and save the good ones", "Scale up once you can say what good looks like"], "who": "Tulsee Doshi", "theme": "evals"},
    {"name": "60-20-20 product bets", "ai": "business", "kind": "workflow", "what": "Plan an AI product around a moving model", "when": "roadmapping",
     "steps": ["Make 60% work with today's models", "Spend 20% on what nearly works", "Spend 20% on where you want models to be", "Retest as each model lands"], "who": "Tulsee Doshi", "theme": "build-ahead"},
    {"name": "Share skills as a team", "ai": "everyday", "kind": "tip", "what": "Put skills that save you time in a shared repository and teach them in workshops", "who": "Tulsee Doshi", "theme": "team-habits"},
    {"name": "Ask if AI can do it first", "ai": "everyday", "kind": "tip", "what": "Pause between a task and doing it to try a model on it; Doshi says one example that works well changes your mindset", "who": "Lenny Rachitsky", "theme": "team-habits"},
]
