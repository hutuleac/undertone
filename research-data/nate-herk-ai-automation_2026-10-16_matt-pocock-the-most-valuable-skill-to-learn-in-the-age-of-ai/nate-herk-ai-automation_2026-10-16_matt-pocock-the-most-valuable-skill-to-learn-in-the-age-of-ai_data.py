def T(id, tags, color, badge, status, title, lead, bullets, quote=None, cite=None, watch=None):
    return dict(id=id, tags=tags, color=color, badge=badge, status=status, title=title, lead=lead, bullets=bullets,
                quote={"text": quote, "cite": cite} if quote else None, watch=watch, names=None)


def R(kind, name, by, note):
    return {"kind": kind, "name": name, "by": by, "note": note}


CLAIMS, RELATIONS, LEADS, OTHER_NEWS, GLOSSARY, PLAYBOOK, HOT_TAKES, REFERENCES = [], [], [], [], [], [], [], []
MP, C = "Matt Pocock", "— Matt Pocock"
META = {"title": "Matt Pocock: The Most Valuable Skill to Learn in the Age of AI", "channel": "Nate Herk | AI Automation",
        "speakers": "Matt Pocock (guest, developer and teacher), Nate Herk (host)", "date": "2026-10-16",
        "video_url": "https://www.youtube.com/watch?v=Z8lf5oWKfj0",
        "thread_line": "5 threads · Matt Pocock on telling agents what you care about · why spec-driven development failed · Opus 5.5 on medium effort · climbing the trust ladder · AI careers for non-coders",
        "category": "dev", "region": ""}
SNAPSHOT = [
    "Matt Pocock's most valuable skill is **clear communication**: tell the agent what you care about, because it can't read your mind.",
    "Specs as the new code didn't work. After months of trying, the code kept getting worse, so Pocock went back to caring for the code itself.",
    "Better surroundings beat a better model. Letting the agent click through the running app gave a massive jump in quality.",
    "Pocock runs Opus 5.5 on medium effort and thinks most people set effort far too high.",
    "Start with boring, checkable work and add autonomy as trust grows.",
    "The career opening: turn a company's knowledge work into processes agents can follow.",
]
THEMES = [
    T("say-what-you-care", ["dev-workflow", "career"], "green", "Recommendation", "THE SKILL THAT MATTERS",
      "The best communicators get the best work out of agents",
      "Matt Pocock says a gap always remains between you and the agent, however smart the model. Clear thinking and precise words close it.",
      ["The real skill is knowing you have **unknown unknowns**, such as security or deployment. What you leave out, the agent makes up.",
       "The grill me skill reverses the roles: the agent interviews you relentlessly before building.",
       "Use one word for one thing everywhere. An order should mean the same in the code, the database, the screen and the client's mouth, an idea from domain-driven design.",
       "The best developers Pocock has seen always wrote clear reports on what changed. The same habit now shapes what agents produce.",
       "Models will never align with you perfectly, so a layer of process, product sense and taste stays on top."],
      "the best way to get the best work out of agents is to tell them what you care about", C),
    T("specs-failed", ["dev-workflow", "software"], "red", "Cautionary tale", "MONTHS OF TRYING",
      "Spec-driven development made Pocock's code worse for months",
      "The idea was to keep a detailed spec and let agents turn it into code. Pocock dropped it and went back to improving the code.",
      ["The inspiration was a talk by Sean Grove, then at OpenAI, that called specs the new code.",
       "The test case was Pocock's own video editor. Every round of generation gave worse code and then worse results.",
       "The lesson: code is the **environment** the agent works in. Garbage in, garbage out.",
       "Good code is easy to change without breaking something nobody thought of.",
       "Books from 20 years ago on tests and checks now read as if written last week, because they are about raising the floor for the weakest coder."],
      "I just saw the code getting worse and worse and worse", C,
      "One person's experience on one project; Pocock notes the approach is still very popular."),
    T("environment-over-model", ["dev-workflow", "software"], "green", "Best practice", "WHERE THE GAINS ARE",
      "Fix the agent's surroundings before you pay for a smarter model",
      "Pocock uses Claude Code with Opus 5.5 on medium effort. Good tests and a clean codebase mean the model doesn't have to work so hard.",
      ["Lower effort answers faster and uses fewer tokens; the tests catch mistakes. Pocock is thinking of going lower still.",
       "The biggest recent gain was letting the agent open the app, click through it and take screenshots. With that setup, an older Opus 4.5 might do as well.",
       "Pocock now pushes 200 to 300 commits a day, against 20 on a good day before, with four agents on long tasks.",
       "The turning point was Opus 4.5 in late 2025: Pocock decided never to write a line of code by hand again.",
       "What is missing: agents think badly about the long term. Pocock wants one that acts like the annoying colleague who insists on doing it the right way.",
       "An open model as good as Opus 5.5 would be enough for Pocock."],
      "most people are using way too high an effort level", C),
    T("trust-ladder", ["dev-workflow"], "green", "Framework", "HOW TO START",
      "Climb the trust ladder: learn the brake before the accelerator",
      "Start with one agent in an empty folder and watch it closely. Add agents, skills and data only when you know how it behaves.",
      ["The phrase comes from Lauren Tan, whom Pocock interviewed.",
       "Any of the main tools will do: Claude Code, Codex or GitHub Copilot. Don't spend long choosing.",
       "Have a real idea you want to build, since seeing it come alive keeps you learning.",
       "Give agents your most **boring** work first, where a mistake is easy to spot. AI leaders say to bring the most ambitious task; Pocock thinks the opposite.",
       "Use AI to find a way into a topic, then read the primary source. Don't simply trust what it teaches you."],
      "I think give it your most menial boring work", C),
    T("career-opening", ["career"], "amber", "Opinion", "FOR PEOPLE WHO DON'T CODE",
      "The opening is turning a company's work into steps agents can follow",
      "Code and math are easy to check, so agents do them well. Everyday knowledge work isn't, and every organization does it differently.",
      ["Agents have a **hidden learning curve**: what to trust, what information to give, how to organize several of them.",
       "Even after about a year and a half, Pocock finds this difficult, which is why it is valuable.",
       "To win a client, ship a quick prototype that shows you understand their business and care about what they care about.",
       "Pocock joked that if one-day delivery scares people, charge for five.",
       "Teaching is another opening, because every organization Pocock talks to meets resistance to adoption.",
       "Pocock also names the costs: novels used for training and paid for later, and strain on energy supply."],
      "real-world work is much harder than coding for agents because it's much harder to verify", C,
      "Pocock sells courses and publishes the skills discussed here, and says they have never had to bid for freelance work against others."),
]
TAKEAWAYS = [
    {"icon": "🎤", "tag": "AI workflow", "title": "Have the agent interview you before it builds, and answer until it runs out of questions"},
    {"icon": "🖥️", "tag": "Coding", "title": "Give your agent a way to run the app and see the result for itself"},
    {"icon": "🎚️", "tag": "Costs", "title": "Try medium effort on a well-tested project and compare the results"},
    {"icon": "📋", "tag": "Work", "title": "Pick one dull weekly task, hand it to an agent and check every result for a while"},
    {"icon": "🗂️", "tag": "Careers", "title": "Write down one process your company does its own way, step by step, so an agent could follow it"},
]
HOT_TAKES = [
    {"take": "most people are using way too high an effort level", "cite": C, "theme": "environment-over-model", "why": "against habit"},
    {"take": "give it your most menial boring work", "cite": C, "theme": "trust-ladder", "why": "against AI lab leaders"},
    {"take": "never going to be good enough to read your mind", "cite": C, "theme": "say-what-you-care", "why": "limits of models"},
]
CLAIMS = [
    {"who": MP, "claim": "An open model as good as Opus 5.5 will arrive eventually", "metric": "open model quality", "target": "on par with Opus 5.5", "by": None, "condition": None, "entity": None, "theme": "environment-over-model"},
]
REFERENCES = [
    R("tool", "Grill Me and Grill with Docs", MP, "Pocock's skills: the agent interviews you, and the second also builds a shared vocabulary."),
    R("tool", "Teach skill", MP, "Finds primary sources and explains them with quotes and links."),
    R("tool", "Claude Code with Opus 5.5", MP, "Pocock's daily setup, on medium effort."),
    R("book", "The Pragmatic Programmer", MP, "Source of the line that no one knows exactly what they want."),
    R("person", "Sean Grove", MP, "Gave the talk on specs as the new code."),
    R("person", "Lauren Tan", MP, "Source of the trust ladder."),
]
PLAYBOOK = [
    {"name": "Climb the trust ladder", "when": "starting with coding agents",
     "steps": ["Pick one main tool and one idea you want to see working.", "Start in an empty folder with a single agent.",
               "Watch everything it does until you can predict it.", "Add a second agent or write your first skill.", "Connect outside data such as Slack or email last."]},
]
GLOSSARY = [
    {"term": "Harness", "def": "The program around a model that lets it act, such as Claude Code or Codex."},
    {"term": "Domain-driven design", "def": "Building software around one precise vocabulary shared by developers, clients and users."},
    {"term": "Spec-driven development", "def": "Keeping a detailed written specification and having agents generate the code from it."},
    {"term": "Software factory", "def": "A setup in which agents start and improve work on a codebase by themselves."},
]
