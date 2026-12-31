META = {
    "title": "AI Trends 2027: What's Next for AI Agents & Agentic AI?",
    "channel": "IBM Technology",
    "speakers": "Martin Keen (IBM), Aaron Baughman (IBM Fellow)",
    "date": "2026-12-21",
    "video_url": "https://youtu.be/2esNdX4-djY",
    "thread_line": "6 threads · AI-native software · agent-native web · how models think and learn · long-horizon agents · scientific discovery · agent identity",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "Two IBMers pick 2027 trends in three buckets (build, think, apply) plus one wildcard each.",
    "Software moves from chat widgets on legacy apps to **AI-native** designs where agent swarms run the workflow.",
    "Services will need a second interface for agents, as agent traffic grows too large to ignore.",
    "**Long-horizon agents** are Martin's more confident call: at 99% per-step reliability a 100-step task succeeds about 37% of the time.",
    "Continual learning, updating model weights from agent traces, is his self-described long shot.",
    "Agents will need their own identities and verifiable skill credentials.",
]

THEMES = [
    {
        "id": "ai-native", "tags": ["software", "dev-workflow"], "color": "green",
        "badge": "2027 forecast", "status": "BUILD · AARON'S PICK",
        "title": "AI-native architecture replaces chat widgets on legacy software",
        "lead": "Bolting adapters onto a rigid stack was a transition step that Aaron calls obsolete.",
        "bullets": [
            "Systems are engineered from the ground up with **foundation models** as a central intelligence service layer.",
            "Swarms of specialized agents reason, act and retrieve data, replacing one monolithic AI.",
            "An orchestration layer farms out jobs and keeps the agents communicating.",
            "A continuous loop governs the swarm in real time; agents learn and follow dynamic logic instead of hard-coded rules.",
        ],
        "quote": {"text": "when software just doesn't assist the workflow, it actually becomes and it runs it now.", "cite": "— Aaron Baughman"},
        "watch": None, "names": None,
    },
    {
        "id": "agent-web", "tags": ["software", "dev-workflow"], "color": "green",
        "badge": "2027 forecast", "status": "BUILD · MARTIN'S PICK",
        "title": "Every service gets a second interface, built for agents",
        "lead": "Agents can use human pages and forms, but badly.",
        "bullets": [
            "The same service keeps a UI for people and adds an **agent interface**.",
            "It must describe what it can do in agent-readable form and offer a standard way to connect, for example MCP.",
            "It must identify the agent and the person it works for.",
            "That person sets permissions: an agent may book a flight but not cancel one.",
            "The technology isn't new for 2027; the change is traffic large enough to force adoption.",
        ],
        "quote": {"text": "agent traffic will grow large enough that services they really cannot afford to ignore dedicated agent interfaces.", "cite": "— Martin Keen"},
        "watch": None, "names": None,
    },
    {
        "id": "think-learn", "tags": ["ai-infra", "energy"], "color": "gray",
        "badge": "Speculative", "status": "THINK · BRAIN-LIKE DESIGN AND LEARNING ON THE JOB",
        "title": "Brain-inspired models and agents that update their own weights",
        "lead": "One pick targets energy efficiency, the other the frozen weights agents work around today.",
        "bullets": [
            "Aaron: today's models burn megawatts for what the brain does in **20 watts**; neuro-architected AI models cortical columns.",
            "Fast system-1 decision models score choices in one pass; slow system-2 models reason in steps with recurrent loops; a continuum routes between them.",
            "Martin: today agents store notes and repeatable skills while the underlying model stays unchanged.",
            "The loop he expects: record a **trace** of steps and tool calls, grade it, then update weights from good runs with a small training round.",
            "The big risk is catastrophic forgetting, where new training overwrites what the model knew.",
            "Some tools already retrain from user feedback every few days, and big labs call continual learning a missing piece.",
        ],
        "quote": {"text": "in 2027 I think we might start to see the model itself learn from what its agents do on the job.", "cite": "— Martin Keen"},
        "watch": "Martin calls continual learning a bit of a long shot; his earlier infinite-memory prediction was, he says, early.",
        "names": None,
    },
    {
        "id": "long-horizon", "tags": ["dev-workflow", "software"], "color": "green",
        "badge": "Higher confidence", "status": "APPLY · LONGER RUNS AND AI PAIRING",
        "title": "Agents run far longer, and AI pairing spreads beyond code",
        "lead": "Martin expects 2027 to be the year of long-horizon agents.",
        "bullets": [
            "Most agents work for a few minutes; one bad step can wreck a sequence.",
            "Over 100 steps, **99%** per-step reliability succeeds about 37% of the time; 99.9% gets about 90%.",
            "Better models, many trained on long tasks to catch their own mistakes, drive the gain.",
            "The harness helps by saving checkpoints and compacting old context.",
            "Autonomous task length has been **doubling** every few months; the open question is what to give an agent that runs for a week.",
            "Pairing moves to other software roles: in video editing the AI picks up where you left off in the same project, and you step back in any time.",
        ],
        "quote": {"text": "I think 2027 is the year of long horizon agents.", "cite": "— Martin Keen"},
        "watch": None, "names": None,
    },
    {
        "id": "discovery", "tags": ["biotech", "ai-infra"], "color": "gray",
        "badge": "2027 forecast", "status": "APPLY · AARON'S PICK",
        "title": "Agents run the scientific loop and send only the best to the lab",
        "lead": "Specialized agents filter huge candidate spaces before costly physical testing.",
        "bullets": [
            "The loop: frame, observe, define the problem, design experiments, run protocols and simulations, analyze, evolve.",
            "Only the most promising hypotheses go **in vitro**: test tubes, tissue models, cell cultures.",
            "Real measurements come before slow, expensive full-scale experiments.",
            "Each cycle compounds, keeping the physical lab on the highest-upside candidates.",
        ],
        "quote": None, "watch": None, "names": None,
    },
    {
        "id": "identity", "tags": ["software", "policy"], "color": "amber",
        "badge": "Guardrails", "status": "WILDCARD · AARON'S PICK",
        "title": "Agent identity and skill certification become the trust layer",
        "lead": "Enterprises will have tens of thousands of agent identities, each needing an owner and runtime accountability.",
        "bullets": [
            "Dedicated agent identities replace static **API keys** and borrowed user credentials.",
            "Permissions are scoped to the task.",
            "Provenance checks verify who owns an agent, what it can touch and each action at runtime.",
            "Skill certification issues verifiable credentials as agents prove reliability on specific tasks.",
            "A track record unlocks higher trust, including for agents that agents create.",
        ],
        "quote": None, "watch": None, "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F3D7", "tag": "Architecture", "title": "Design new systems around the model and orchestration, not a chat box on the old stack."},
    {"icon": "\U0001F50C", "tag": "Web", "title": "Give your service an agent interface with identity and per-user permissions."},
    {"icon": "\U0001F9EE", "tag": "Reliability", "title": "Multiply per-step reliability across the whole task before trusting a long run."},
    {"icon": "\U0001F4BE", "tag": "Harness", "title": "Checkpoint and compact context so long tasks can recover."},
    {"icon": "\U0001FAAA", "tag": "Security", "title": "Replace shared keys with a scoped identity per agent."},
]

HOT_TAKES = [
    {"take": "I think 2027 is the year of long horizon agents.", "cite": "— Martin Keen", "why": "dated prediction"},
    {"take": "this year a lot of teams are just placing a chat widget around legacy software that might have been built many years ago. And this is really not going to cut it", "cite": "— Aaron Baughman", "why": "dismisses common practice"},
    {"take": "hardly anybody writes code line by line by hand anymore.", "cite": "— Martin Keen", "why": "contestable"},
    {"take": "in 2027 we will see that AI pairing relationship to far more software-based roles.", "cite": "— Martin Keen", "why": "dated prediction"},
]

CLAIMS = [
    {"who": "Martin Keen", "claim": "Agent traffic grows large enough that services cannot ignore dedicated agent interfaces.", "metric": "agent interface adoption", "target": "unavoidable", "by": "2027", "condition": None, "entity": None},
    {"who": "Martin Keen", "claim": "Models start learning from what their agents do on the job.", "metric": "continual learning", "target": "weight updates from agent traces", "by": "2027", "condition": None, "entity": None},
    {"who": "Martin Keen", "claim": "Long-horizon agents define the year.", "metric": "autonomous task length", "target": "long-horizon", "by": "2027", "condition": None, "entity": None},
    {"who": "Martin Keen", "claim": "AI pairing extends to far more software-based roles.", "metric": "roles using AI pairing", "target": "far more", "by": "2027", "condition": None, "entity": None},
]

RELATIONS = []

OTHER_NEWS = [
    {"icon": "\U0001F602", "title": "Aaron's opening \"trend\", a mixture of experts where each expert is a quantum space model, is cut off as needing guardrails.", "tag": "Aside"},
]

GLOSSARY = [
    {"term": "Guardrails", "def": "Controls that keep an AI model inside set boundaries."},
    {"term": "Agent-native web", "def": "Services that expose an interface for agents alongside the human UI."},
    {"term": "MCP", "def": "A standard way for agents to discover and connect to a service."},
    {"term": "Harness", "def": "The software around a model that runs an agent, saving checkpoints and managing context."},
    {"term": "Catastrophic forgetting", "def": "New training overwriting what a model already knew."},
]

REFERENCES = [{'kind': 'tool', 'name': 'MCP', 'by': 'Martin Keen', 'note': 'A standard way for agents to connect to a service.'}]

PLAYBOOK = [{'ai': 'business',
  'kind': 'workflow',
  'name': 'Give your service an interface for agents',
  'what': 'A second front door beside the one for people',
  'steps': ['Describe what it can do in agent-readable form',
            'Offer a standard connection such as MCP',
            'Identify the agent and the person behind it',
            'Let that person set permissions'],
  'tool': 'MCP',
  'theme': 'agent-web'},
 {'ai': 'agents',
  'kind': 'tip',
  'name': 'Save checkpoints and compact old context on long runs',
  'what': 'At 99% per step, 100 steps succeed only about 37% of the time',
  'theme': 'long-horizon'},
 {'name': 'Check a long run before trusting it',
  'when': 'before giving an agent many steps',
  'steps': ['Estimate how reliable one step is',
            'Multiply it over all the steps; 99% over 100 steps is only 37%',
            'Add checkpoints or shorten the run until the odds are good']}]
