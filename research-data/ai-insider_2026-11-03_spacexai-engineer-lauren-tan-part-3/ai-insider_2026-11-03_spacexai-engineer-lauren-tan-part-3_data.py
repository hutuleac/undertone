def T(id, tags, color, badge, status, title, lead, bullets, quote=None, cite=None, watch=None):
    return dict(id=id, tags=tags, color=color, badge=badge, status=status, title=title, lead=lead, bullets=bullets,
                quote={"text": quote, "cite": cite} if quote else None, watch=watch, names=None)


def R(kind, name, by, note):
    return {"kind": kind, "name": name, "by": by, "note": note}


CLAIMS, RELATIONS, LEADS, OTHER_NEWS, GLOSSARY, PLAYBOOK, HOT_TAKES, REFERENCES = [], [], [], [], [], [], [], []
LT, C = "Lauren Tan", "— Lauren Tan"
META = {"title": "SpaceXAI engineer, Lauren Tan: Part 3", "channel": "Ai insider",
        "speakers": "Lauren Tan (engineer on Cursor and GrokBot), Colin (workshop host)", "date": "2026-11-03",
        "video_url": "https://www.youtube.com/watch?v=04FAVmmLSGc",
        "thread_line": "5 threads · Lauren Tan on trusting coding agents · verification skills in Cursor · Pstack and evals · strict rules in GrokBot · what it costs",
        "category": "dev", "region": ""}
SNAPSHOT = [
    "Lauren Tan shipped 1,000 pull requests in a month, and some mornings finds about 20 already merged by agents.",
    "Trust came first from **verification**: agents that run the app and check their own work.",
    "Skills grew one at a time, each from a failure Tan watched happen.",
    "Rules only hold if the build enforces them. Written guidelines alone will rot a codebase.",
    "New, vibe-coded projects are the biggest risk and the biggest opportunity.",
    "It costs a lot of tokens up front, and Tan works at a lab where tokens are unlimited.",
]
THEMES = [
    T("trust-curve", ["dev-workflow", "career"], "green", "Personal story", "FIVE MONTHS AT CURSOR",
      "Lauren Tan's agents now merge code overnight; review comes after",
      "In five months Tan went from watching one agent's every move to 1,000 pull requests a month, by raising trust step by step.",
      ["By the 12th of the following month the count was already near 800.",
       "Without trust you **micromanage**, like a manager who can't rely on the team. If you don't trust one agent, you can't run 100.",
       "There is no shortcut. Jumping straight to hundreds of cloud agents mostly wastes tokens.",
       "Tan compares the engineer to a head chef, who sets up the kitchen instead of cooking every dish.",
       "Pull requests run from about 50 lines to 1,000. Tan asks for small ones, so history stays readable and a bad change is easy to undo."],
      None, C,
      "Tan works for the company behind Cursor and GrokBot, and the merged work is judged by Tan's own team."),
    T("verification", ["dev-workflow", "software"], "green", "Best practice", "START HERE",
      "Let the agent run the app, or you stay the bottleneck",
      "Tan's first skill let agents open Cursor, click around and take performance traces. That doesn't guarantee good code, but it gets correct code.",
      ["Before that, Tan pasted screenshots and errors by hand while the agent confidently blamed the wrong cause.",
       "The missing piece was a **feature map**: a file that tells the agent where each feature is, how to reach it and which shortcuts and elements to use.",
       "With it, even a bug report that is one screenshot and three question marks becomes usable.",
       "An agent called Benny takes each bug report, opens Cursor on a cloud computer and tries to reproduce it. In one case it found the bug was already fixed and only needed a release.",
       "Start on your own machine where you can watch, then move to the cloud so the whole team benefits."],
      "you are the verifier", C),
    T("skills-evals", ["dev-workflow"], "green", "Framework", "PSTACK",
      "Watch an agent fail, write a skill, then test the skill",
      "Tan's Pstack plugin, a wink at Garry Tan's Gstack, was never planned. It grew from notes on how agents fail.",
      ["A skill is plain text that gives a capable newcomer the context it lacks, such as read the code before you guess.",
       "Tan treats evals as **unit tests for agents**: a coordinator writes a scoring guide, then many sub-agents try the task.",
       "The test folders get neutral names, because agents behave differently when they notice they are being tested.",
       "A judge from a different model checks the scores for bias.",
       "You can loop until everything scores 10 out of 10. The verification skill was improved the same way.",
       "Keeping skills current is hard. It takes taste and the habit of a backseat driver who reads every step."],
      "it's like a unit test for an agent", C),
    T("hard-rules", ["dev-workflow", "software"], "green", "Best practice", "GROKBOT'S ARCHITECTURE",
      "Make the easiest path the right one, and let the build say no",
      "Agents take shortcuts and copy what they see. So Tan rebuilt GrokBot, in over 600 pull requests, around strict rules that fail the build.",
      ["Order the defenses by strength: code structure first, then automatic checks and compiler errors, and only then written rules, skills and review bots.",
       "The build bans React's useEffect, and even **code comments**, because agents turn one-off remarks into permanent rules.",
       "Each feature lives in one folder, so about 80% of the work stays in one place.",
       "The build also blocks slow code from the screen-drawing process, where each frame has 16 milliseconds.",
       "Every review comment is a warning sign. Ask how it can become an automatic rule.",
       "Strict languages help too: Rust's compiler catches much of what a reviewer would.",
       "Tan says they no longer read the code, and designers and product managers ship features themselves."],
      "it's only a matter of time before your code base looks like complete trash", C),
    T("rewrite-roi", ["software", "career"], "amber", "Contested", "IS IT WORTH THE TOKENS?",
      "Rewriting an app for agents can pay off, if you can afford the tokens",
      "Tan argues the old advice against rewrites deserves another look, since agents make possible what one person never could.",
      ["Every company now has big tech's problem: lots of code from uneven contributors. Meta had that before AI, and Tan calls it **human slop**.",
       "Older codebases with good guardrails are in decent shape. New vibe-coded ones, as GrokBot was at first, grow around shortcuts nobody understands.",
       "Doing this alone by hand would have taken years. The choice for a leader is between hiring and spending tokens.",
       "Once the structure is there, smaller and cheaper models write good code too.",
       "Tan says GrokBot brings agents to people outside engineering, with a chat window that looks like iMessage.",
       "Grok 4.6, announced that day, costs the same per token as 4.5, as far as Tan knows."],
      "the dumbest agents can do a good job", C,
      "Tan has unlimited tokens at work and says not everyone should copy the approach as is."),
]
THEMES[0]["quote"] = {"text": "it just keeps coming back to trust", "cite": C}
TAKEAWAYS = [
    {"icon": "✅", "tag": "Verification", "title": "Teach your agent to start and use your app before you add a second agent"},
    {"icon": "🗺️", "tag": "Coding", "title": "Write a feature map: what exists, where it is and how to reach it"},
    {"icon": "🚫", "tag": "Quality", "title": "Turn your next repeated review comment into a check that fails the build"},
    {"icon": "🧪", "tag": "Skills", "title": "Test each skill on several runs, scored by a different model, before you rely on it"},
    {"icon": "💸", "tag": "Costs", "title": "Weigh a refactor for agents against the price of a hire, not against zero"},
]
HOT_TAKES = [
    {"take": "a lot of big tech company problems are now everybody's problems", "cite": C, "theme": "rewrite-roi", "why": "generalizes"},
    {"take": "I really don't look at the code anymore", "cite": C, "theme": "hard-rules", "why": "most engineers would object"},
]
REFERENCES = [
    R("tool", "Pstack", LT, "Tan's Cursor plugin with skills for verification, upkeep and evals; free to fork."),
    R("tool", "Gstack (Garry Tan)", LT, "The plugin that inspired the name; no family relation."),
    R("tool", "Cursor cloud agents", LT, "Run bug reproduction on their own computers."),
    R("tool", "Chrome DevTools Protocol", LT, "Lets an agent control and measure a web or Electron app."),
    R("tool", "Pretext", LT, "New library behind list rendering in Cursor and GrokBot."),
]
PLAYBOOK = [
    {"name": "Build trust in agents", "when": "you still check everything by hand",
     "steps": ["Build a verification skill so the agent can run the app.", "Add a feature map.", "Watch it work on your own machine.",
               "Turn each failure into a skill or a build check.", "Move to cloud agents that pick up bug reports.", "Allow automatic merges last."]},
    {"name": "Test a skill", "when": "every time a skill changes",
     "steps": ["Have a coordinator agent write a scoring guide.", "Run many sub-agents in separate folders with neutral names.",
               "Score them with a different model.", "Revise and repeat until the scores hold."]},
]
GLOSSARY = [
    {"term": "Pull request", "def": "A proposed code change that is checked before it joins the main version."},
    {"term": "CI", "def": "Automatic checks that run on every code change and can block it."},
    {"term": "Eval", "def": "A repeatable test that scores how well an agent does a task."},
    {"term": "Feature map", "def": "A file that tells an agent what features exist and how to reach them."},
    {"term": "Greenfield and brownfield", "def": "A brand-new codebase, and one that already exists."},
]
