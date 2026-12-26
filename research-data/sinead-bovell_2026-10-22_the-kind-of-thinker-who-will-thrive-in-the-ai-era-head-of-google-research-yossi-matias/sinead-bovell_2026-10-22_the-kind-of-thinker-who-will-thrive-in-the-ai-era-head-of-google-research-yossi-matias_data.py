def T(id, tags, color, badge, status, title, lead, bullets, quote=None, cite=None, watch=None):
    return dict(id=id, tags=tags, color=color, badge=badge, status=status, title=title, lead=lead, bullets=bullets,
                quote={"text": quote, "cite": cite} if quote else None, watch=watch, names=None)


def R(kind, name, by, note):
    return {"kind": kind, "name": name, "by": by, "note": note}


CLAIMS, RELATIONS, LEADS, OTHER_NEWS, GLOSSARY, PLAYBOOK, HOT_TAKES, REFERENCES = [], [], [], [], [], [], [], []
YM = "Yossi Matias"
C = "— Yossi Matias"
META = {"title": "The Kind of Thinker Who Will Thrive in the AI Era | Head of Google Research (Yossi Matias)",
        "channel": "Sinead Bovell", "speakers": "Yossi Matias (guest, VP and head of Google Research), Sinead Bovell (host, futurist)",
        "date": "2026-10-22", "video_url": "https://www.youtube.com/watch?v=FlOufV3hZFo",
        "thread_line": "4 threads · Yossi Matias on scientists with AI labs by 2030 · skills Google Research hires for · flood forecasts and Earth AI · choosing the right problem",
        "category": "dev", "region": ""}
SNAPSHOT = [
    "By 2030 Yossi Matias expects a scientist to work like today's senior adviser, with a virtual lab of AI collaborators.",
    "He hires for people who ask the right question, spot the opportunity, build, listen and judge. Adapting matters most, because the how keeps changing.",
    "Good technology disappears. He calls AI that works so well you stop noticing it **ambient intelligence**.",
    "Flood forecasting went from out of reach to money sent before the water: Nigeria paid villagers ahead of a flood using Google's data.",
    "He expects people to stay as busy as today, because goals rise along with the tools.",
    "What worries him is choice: with so many problems now solvable, which ones deserve the talent?",
]
THEMES = [
    T("scientist-2030", ["career", "dev-workflow"], "amber", "Forecast", "THE SCIENTIST IN 2030",
      "By 2030 every scientist may run a virtual lab of AI collaborators",
      "Yossi Matias expects researchers to work like today's senior advisers: ask the right questions, then iterate with AI that does the heavy lifting.",
      ["He describes the AI collaborator as a **polymath**, because it reads across disciplines.",
       "Science pushes people into ever narrower fields. AI can reconnect them, as when Hilbert turned to physics late in his career or Einstein worked with a mathematician.",
       "Going deep still matters. He calls specialization incredibly important.",
       "Universities aren't set up for this change, so its pace needs attention.",
       "Bovell wonders whether a scientist's team of AI agents will move with them from job to job."],
      "suddenly, we need to think differently", C,
      "The episode is presented by Google Research, the organization Matias runs, and was recorded on stage at Google."),
    T("skills-hiring", ["career"], "green", "Recommendation", "WHAT HE LOOKS FOR",
      "Google Research's head hires people who ask the right question",
      "Tools change all the time, so Matias looks for judgment: asking what matters, spotting the opportunity, building it and weighing the ethics.",
      ["What we call **soft skills** are skills: communicating, and listening well enough to know what matters.",
       "He sees a huge opportunity for builders, though what a builder does keeps changing.",
       "Learn to adapt and to learn. Most of today's friction in using AI will go away, he expects, and the open problems won't run out.",
       "People with no coding experience can now build basic software or sketch a product, so everyone can play more roles.",
       "Bovell calls this an **organization of one**: one person who builds, questions, weighs ethics and keeps evolving, like a small company.",
       "New jobs will appear as data scientist did: Bovell says the role didn't exist until 2008. Bovell's own bet is an AI-trician, who repairs the AI built into your home."],
      "if you want to ask the right questions, you need to understand what matters", C),
    T("ambient-floods", ["consumer", "policy"], "green", "In use", "FROM FLOOD HUB TO EARTH AI",
      "The best AI goes unnoticed: Nigeria paid villagers before a flood",
      "Matias calls it ambient intelligence, technology so reliable you stop seeing it. Flood forecasts already let governments act in advance.",
      ["Nigeria's government sent millions of dollars to villagers ahead of a flood a few months earlier, using Google's **Flood Hub** data.",
       "Ten years ago in India he saw a village flooded overnight. Knowing where the water would hit tomorrow was out of reach then.",
       "Earth AI is the next step: ask in plain words which communities and infrastructure an upcoming storm will hit, and how to organize help.",
       "Bovell adds everyday uses, such as asking where to open a shop, which a nonprofit could never hire consultants for.",
       "In health, the aim is to turn signals from your devices into a nudge to call a doctor.",
       "People take each step for granted fast. His son complained about one bad line in a page translated by Google, a few years after that was science fiction.",
       "Waymo's self-driving cars are his exception: he still finds every ride magical."],
      "they could actually see the future, take action, and actually keep people safe", C),
    T("right-problem", ["mindset", "career"], "amber", "Open question", "WHAT KEEPS HIM UP AT NIGHT",
      "When AI can improve almost anything, choosing is the hard part",
      "Matias's main worry isn't a risk of AI. It is whether people pick the problems where the effort makes the biggest difference.",
      ["His list of candidates: healthcare, crisis resilience, education and energy.",
       "Google Research splits its effort between impact now and what is **around the corner**. Much of today's work wasn't on the radar a few years ago, sometimes a few months ago.",
       "His team had just spent several days only on which big questions to ask.",
       "Easier tools won't mean less work. People feared Google and Wikipedia would make children lazy; he thinks they became smarter and moved to harder questions."],
      "I expect us to be as busy as we are today", C),
]
TAKEAWAYS = [
    {"icon": "❓", "tag": "Careers", "title": "Before opening a tool, write down the question and why the answer matters"},
    {"icon": "🌉", "tag": "Learning", "title": "Go deep in one field, then use AI to take a first step into a neighboring one"},
    {"icon": "🛠️", "tag": "Work", "title": "Build one small thing outside your role, such as a prototype or a sketch, to test an idea yourself"},
    {"icon": "🎯", "tag": "Strategy", "title": "Set aside time to choose problems, separately from the time you spend solving them"},
]
HOT_TAKES = [
    {"take": "I expect us to be as busy as we are today", "cite": C, "theme": "right-problem", "why": "against the less-work story"},
    {"take": "Sometimes we call them soft skills, but they're skills", "cite": C, "theme": "skills-hiring", "why": "reframes hiring"},
]
CLAIMS = [
    {"who": YM, "claim": "The role of a scientist becomes more like that of today's adviser running a lab, with AI collaborators", "metric": "role of a scientist", "target": "adviser with a virtual AI lab", "by": "2030", "condition": None, "entity": None, "theme": "scientist-2030"},
]
REFERENCES = [
    R("tool", "Flood Hub", YM, "Google's flood forecasts, used by Nigeria to pay villagers in advance."),
    R("tool", "Earth AI", YM, "Google Research project for asking questions about places, storms and communities."),
    R("person", "David Hilbert and Albert Einstein", YM, "Examples of work across mathematics and physics."),
]
GLOSSARY = [
    {"term": "Ambient intelligence", "def": "Technology that works so well you use it without noticing it."},
    {"term": "Virtual lab", "def": "A set of AI collaborators that does the heavy lifting for one researcher."},
]
