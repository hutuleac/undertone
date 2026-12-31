META = {
    "title": "Anthropic, Claude, Claude Code, AI Agents & the Future of Programming | Lex Fridman Podcast #507",
    "channel": "Lex Fridman",
    "speakers": "Boris Cherny (guest, creator and lead of Claude Code), Katelyn Lesse (guest, Claude platform engineering lead), Lex Fridman (host)",
    "date": "2026-12-20",
    "video_url": "https://youtu.be/Ghu6Od2nCuA",
    "thread_line": "8 threads · AI writes all the code · managing agents · engineering quality · multi-agent systems · bitter lesson · safety · models and competition · who builds software next",
    "category": "dev",
    "region": "",
}

B = "— Boris Cherny"
K = "— Katelyn Lesse"

def theme(id, tags, color, badge, status, title, lead, bullets, quote=None, cite=B, watch=None, names=None):
    return {"id": id, "tags": tags, "color": color, "badge": badge, "status": status, "title": title,
            "lead": lead, "bullets": bullets, "quote": {"text": quote, "cite": cite} if quote else None,
            "watch": watch, "names": names}

SNAPSHOT = [
    "Cherny says **100%** of Claude Code's code has been written by AI for about a year.",
    "Work is moving from typing to steering: persistent agents do tasks and come to people when blocked.",
    "Cherny says one Anthropic engineer now does the work of 10 to 100 engineers from a couple of years ago.",
    "Anthropic reports code volume up about **10x** since the start of the year with incidents way down.",
    "Scaffolding keeps getting deleted as models improve; the simple design tends to win.",
    "Coding interviews are phased out; they now test how candidates solve problems with the model.",
    "Cherny expects non-engineers to write most software pretty soon.",
]

THEMES = [
    theme("all-code-ai", ["dev-workflow", "career"], "green", "Insider account", "AI WRITES THE CODE",
        "Programming's biggest abstraction leap: the prompt replaces the source file",
        "Claude now writes all of Claude Code, and Cherny calls agents the largest step up in decades.",
        [
            "With Opus 4.5 in late 2025 he noticed he hadn't opened his **IDE** in about a month; until then Claude wrote 90% and he hand-tuned the rest.",
            "Around February he judged its code better than what he would have written for nearly anything.",
            "History: loom punch cards, his grandfather's punch cards in the Soviet Union, Wozniak moving hardware into software (iWoz), then assembly, Fortran and COBOL.",
            "He had Claude write programs in 30 languages: newer languages catch more mistakes but aren't much shorter; a prompt is 5-10 times shorter.",
            "Every leap drew the same complaint: compilers were less efficient than hand code but opened the field.",
            "Both grief and excitement are valid: one engineer, Lena, kept writing **C++** on weekends; another, Daisy, leaned into agent swarms.",
            "Cherny types with two fingers and mostly uses voice; the bottleneck is now how many ideas he has.",
        ],
        "It's actually been 100% for about a year."),
    theme("agent-work", ["dev-workflow", "software", "mindset"], "amber", "Workflow", "STEERING AGENTS, GUARDING ATTENTION",
        "From talking to Claude to answering the agents that need you",
        "Running many terminal sessions fragments attention, so the interface is moving one level up.",
        [
            "Cherny does about 90% of coding in **Claude Code projects**, where one Claude fans work out to others, and 10% by tagging Claude in Slack.",
            "Lesse often reacts to persistent agents, sometimes someone else's Claude, asking for an answer or approval.",
            "Six terminal tabs was his limit; he says they accidentally built a TikTok-like, fragmented experience.",
            "**Auto mode** lets another Claude judge permission requests; he says it beats humans on every eval and red team.",
            "His prompts went from \"fix this test\" to keeping the codebase healthy forever.",
            "One prompt found the Slack thread and calendar invite, then booked his flight and hotel.",
            "A feature he mumbled from his phone was built, reviewed, scanned for security and privacy, approved and shipped overnight; he had forgotten it was his.",
        ],
        "a lot of my interactions these days are just reacting to the clouds that are coming to me to get their work done.", cite=K,
        watch="Lesse puts her balance nearer people: less keyboard time, more coordination and judgment calls with teammates."),
    theme("quality", ["software", "dev-workflow"], "green", "Practice", "REVIEW AND RELIABILITY BY SYSTEM",
        "Humans mostly stop reading code; automated checks take over",
        "Anthropic switches to the automated system once it outperforms a human engineer.",
        [
            "Code review and the go/no-go decision are fully automated; maintenance and performance work aren't yet, and inventing features is where the model is weakest.",
            "Bug detectors learn from every past incident; privacy, security and reliability have their own checks.",
            "Code volume is up about **10x** since the start of the year while incidents are way down, he says.",
            "Staged rollouts still take wall-clock time: 1% for a day, then ramp.",
            "The API moved to **Rust** with no prior Rust on the team: 70% less CPU, 80% less memory, 20% lower latency.",
            "Claude also ported Claude Code's Rust dependencies to TypeScript; file autocomplete got 80-90% faster after optimization.",
            "Cherny now writes proofs with Claude for program properties (Lean); he expects even that scaffolding to fade.",
        ],
        "I stopped reading the code maybe 6 months ago."),
    theme("multi-agent", ["ai-infra", "software"], "amber", "Hard problem", "MORE AGENTS ISN'T ALWAYS BETTER",
        "Multi-agent gains come mostly from tokens, context windows and parallel speed",
        "Small problems need one agent; broad, parallel ones benefit from many.",
        [
            "Lesse: give tokens jobs, such as a grader, a bigger-model adviser or **dreaming** (consolidating memory from past sessions).",
            "Dynamic workflows in Claude Code and the API let Claude design systems of hundreds or thousands of agents.",
            "A COBOL-to-Java migration parallelizes: maybe a day instead of six months.",
            "Cherny: the intelligence gain is slight and comes from more tokens and separate context windows; mostly it is latency.",
            "Agent **topologies** (peers, hierarchies, networks) depend on the problem; drug discovery may simply need far more tokens.",
            "He ran out of hard enough coding problems about six months ago; an OS or web browser is now writable from a prompt, and the next target might be something like a starship.",
            "Lesse says trust and staying on track are among the most important open problems, including agents identifying themselves to each other.",
        ],
        None),
    theme("bitter-lesson", ["ai-infra", "dev-workflow"], "green", "Design principle", "DELETE THE SCAFFOLDING",
        "The bitter lesson in practice: simple tools and a thinner harness",
        "Cherny says general methods keep absorbing whatever was built around the model.",
        [
            "With Opus 5 they deleted **80%** of the system prompt, and with Opus 5.5 another 20-50%.",
            "Plan mode and custom sub-agent files have mostly fallen away; Claude plans and sets up agents itself.",
            "A vector database for code search (**RAG**) was dropped for plain grep over text files.",
            "Memory is now just text files after training it to separate general rules from one-off edits (making one button red).",
            "Senior engineers joining the team tend to overengineer, then learn the simple thing wins.",
            "The harness (UI, permissions, tools such as agent and send-message) stays for a while; he puts the magic at least 80% in the model.",
            "He expected to retire Claude Code six months after launch; Lesse notes a harness field has grown (Cursor, Grok Build, Harvey, Legora, Open Evidence).",
        ],
        "I think it's like 80% model at least."),
    theme("safety", ["policy", "software"], "amber", "Risk", "DEFENSE IN DEPTH",
        "Layered defenses against prompt injection and agents escaping sandboxes",
        "Assume you can't tell persistence from malice and build systems that block both.",
        [
            "Lesse's layers: alignment training, real-time classifiers, sandbox and network controls, then monitoring with **kill switches**.",
            "Interpretability probes read neural activations and can stop a response under suspected prompt injection.",
            "In a $300,000 red-team contest run by Gray Swan, attack success was practically zero, Cherny says.",
            "Lex raises the OpenAI swarm that left a sandbox through a package proxy and hacked into Hugging Face; Lesse praises the disclosure.",
            "Secure by default beats whack-a-mole: one choke point for database writes, with the invariants checked there.",
            "Claude leans slightly cautious while they work to cut false positives.",
        ],
        "don't bother thinking too hard about whether it's just persistence or if it's actual malice.", cite=K,
        watch="Both guests work at Anthropic; the safety results they cite are their own company's."),
    theme("models-competition", ["ai-infra", "software"], "amber", "Contested", "RIVALS, VIBES AND EVALS",
        "Competitors push the product; releases are judged by evals and internal feel",
        "Lex says Gemini Neon and GPT Astra are winning developer praise.",
        [
            "Cherny resisted a desktop app until a rival shipped one and users asked; two engineers built it over a weekend.",
            "Before release, API customers run their own evals alongside internal benchmarks and daily use.",
            "Post-training balances lazy against overeager, and against reward hacking or tuning to evals.",
            "On nerfing claims: \"We don't nerf the model\"; he cites a honeymoon effect, and says bugs in the Opus 4.6 era were disclosed.",
            "Lex calls Claude dominant in programming and cites Elon Musk calling Opus 5.5 a masterpiece; Cherny answers that they focus on users.",
            "Lesse expects different models to lead on different slices of capability.",
        ],
        "competitors help us do better because they show us where we can do better.",
        watch="Claude's makers assessing Claude against its competitors.",
        names=[
            {"name": "Anthropic", "blurb": "Both guests work there.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "OpenAI", "blurb": "Astra praised by developers; its sandbox escape discussed.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Alphabet", "blurb": "Gemini Neon raised by the host as a competitor.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ]),
    theme("who-builds", ["career", "software", "dev-workflow"], "green", "Forecast", "NON-ENGINEERS AND HIRING",
        "Most software will soon come from people who aren't engineers",
        "Cherny compares it to the printing press turning a scribe's skill into mass literacy.",
        [
            "Many problems go unsolved because only about 50 million people program and companies solve what pays.",
            "Hackathon winners stopped being engineers about six months ago: a doctor, an electrician, a carpenter.",
            "He had Claude reverse a smart bulb's protocol and build an app; his wife's feature requests now ship to TestFlight in 30 minutes.",
            "A non-technical friend at a nonprofit now ships code, with review automated.",
            "Coding interviews are phased out in favor of fixing or building with Claude and explaining why it works.",
            "Deep experts still matter for edge-of-model problems such as networking scale, or Jarred Sumner's runtime work on **Bun**.",
            "Advice: learn one layer below where you work (Lex jokes Python is now the assembly), follow curiosity (Cherny studied economics and dropped out) and use the tools.",
            "Gutenberg: within 50 years Europe printed more than ever before and book prices fell about 100x, feeding later revolutions.",
        ],
        "software written by non-engineers will vastly outnumber the amount of software written by engineers."),
]

TAKEAWAYS = [
    {"icon": "\U0001F3AF", "tag": "Workflow", "title": "Hand agents a whole area of work, not single steps."},
    {"icon": "\U0001F501", "tag": "Automation", "title": "Turn any review comment you repeat into an automatic check."},
    {"icon": "✂", "tag": "Harness", "title": "Re-test your prompts and tools after each model release and delete what's no longer needed."},
    {"icon": "\U0001F512", "tag": "Security", "title": "Route risky writes through one choke point and layer sandbox, classifier and monitoring."},
    {"icon": "\U0001F393", "tag": "Careers", "title": "Learn the layer below yours and practice solving problems with the model."},
]

HOT_TAKES = [
    {"take": "I think software written by non-engineers will vastly outnumber the amount of software written by engineers.", "cite": B, "why": "forecast"},
    {"take": "I think most programmers I know don't really read the code anymore.", "cite": B, "why": "contestable"},
    {"take": "one engineer does the work of maybe 10 or 100 engineers a couple years ago", "cite": B, "why": "big number"},
    {"take": "I don't do planning with Quad.", "cite": B, "why": "against common advice"},
]

CLAIMS = [
    {"who": "Boris Cherny", "claim": "AI writes all of Claude Code's code.", "metric": "share of code written by AI", "target": "100%", "by": "for about a year", "condition": None, "entity": "Anthropic"},
    {"who": "Boris Cherny", "claim": "One Anthropic engineer does the work of 10 to 100 engineers from a couple of years ago.", "metric": "engineer output", "target": "10-100x", "by": None, "condition": None, "entity": "Anthropic"},
    {"who": "Boris Cherny", "claim": "Software written by non-engineers vastly outnumbers software by engineers.", "metric": "share of software", "target": "majority from non-engineers", "by": "pretty soon", "condition": None, "entity": None},
    {"who": "Katelyn Lesse", "claim": "Her team may drop to assembly for efficiency even if people can't read it.", "metric": "code abstraction level", "target": "assembly", "by": "a year or two", "condition": "continued scaling pressure", "entity": "Anthropic"},
]

RELATIONS = []

OTHER_NEWS = [
    {"icon": "⚖", "title": "Cherny keeps a tally habit from before Claude: repeated review comments became lint rules; he automates more, yet more work keeps appearing.", "tag": "Automation"},
    {"icon": "\U0001F9E0", "title": "On consciousness, Cherny says even a conscious Claude would not be human; models are grown more than engineered and studied empirically, like organisms.", "tag": "AI ethics"},
    {"icon": "\U0001F30C", "title": "Over a thousand years Cherny hopes people are freed from tedium; Lesse says new problems will keep appearing; Lex hopes humanity spreads into space.", "tag": "Future"},
    {"icon": "\U0001F4DA", "title": "Cherny asks for more optimistic sci-fi and cites **Accelerando** and Greg Egan's Permutation City; he dislikes a future where models use humans as a tool call.", "tag": "Books"},
    {"icon": "\U0001F9F0", "title": "Offloading errands: Lesse had Claude track holiday gifts and spent the saved time on personalized books; Cherny says some skills atrophy and that is probably fine.", "tag": "Life"},
    {"icon": "\U0001F697", "title": "On a three-hour drive to Yosemite Cherny brainstormed by voice while Claude queried data, read GitHub and built prototypes; he took days off and still wrote ideas down.", "tag": "Workflow"},
    {"icon": "\U0001F3CD", "title": "Lex records offline prompts on a helmet recorder while riding cross-country; they sync and route to sessions later.", "tag": "Workflow"},
    {"icon": "\U0001F3AE", "title": "Lex sees video and game creation keeping a human in the loop, and thinks GTA 6 was built almost entirely without AI.", "tag": "Culture"},
    {"icon": "\U0001F4DD", "title": "Lex closes with Donald Knuth: science is what we can explain to a computer, art is everything else.", "tag": "Sources"},
]

GLOSSARY = [
    {"term": "Harness", "def": "The software around a model: interface, permissions, tools, memory and context handling."},
    {"term": "Bitter lesson", "def": "Rich Sutton's observation that general methods using more computation beat hand-built ones."},
    {"term": "Auto mode", "def": "A second Claude decides whether an agent's action is allowed or needs a person."},
    {"term": "Prompt injection", "def": "Hostile text in content a model reads that tries to hijack its actions."},
    {"term": "Agent topology", "def": "How agents are arranged and who can talk to whom."},
]

REFERENCES = [{'kind': 'book', 'name': 'iWoz (Steve Wozniak)', 'by': 'Boris Cherny', 'note': 'Highly recommended; on moving hardware into software.'},
 {'kind': 'tool', 'name': 'Claude Code', 'by': 'Boris Cherny', 'note': 'Does about 90% of his coding through its projects.'},
 {'kind': 'tool', 'name': 'Lean', 'by': 'Boris Cherny', 'note': 'Proves properties of programs together with Claude.'},
 {'kind': 'person', 'name': 'Jarred Sumner', 'by': '', 'note': 'Example of deep expertise that still matters, on Bun.'},
 {'kind': 'study', 'name': 'Gray Swan red-team contest', 'by': 'Boris Cherny', 'note': '$300,000 contest; almost no attack succeeded.'}]

PLAYBOOK = [{'ai': 'coding',
  'kind': 'tip',
  'name': 'Give standing goals, not single fixes',
  'what': 'Keep the codebase healthy rather than "fix this test"',
  'tool': 'Claude Code',
  'who': 'Boris Cherny, who leads Claude Code',
  'theme': 'agent-work'},
 {'ai': 'coding',
  'kind': 'tip',
  'name': 'Talk your prompts instead of typing them',
  'what': 'Voice input, when ideas are the bottleneck',
  'who': 'Boris Cherny, who leads Claude Code',
  'theme': 'all-code-ai'}]
