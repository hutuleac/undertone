"""Per-video data: Nate B Jones, 3 AI skills for 2027."""

META = {
    "title": "3 AI Skills For 2027 That Can Give You An Edge Over Someone Using The Same Model",
    "channel": "AI News & Strategy Daily | Nate B Jones",
    "speakers": "Nate B Jones",
    "date": "2026-12-23",
    "video_url": "https://www.youtube.com/watch?v=we5kyHc751I",
    "thread_line": "5 threads · the frozen-model test · ambitious prompting · writing for readers who lack the context · hill climbing on your own judgment · testing it without fooling yourself",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "The framing question: if the model you have on January 1 were still the one you had in December 2027, how much better could it get **at your job**?",
    "Skill 1, **principal engineer**: push the model well past its default ambition, then make it measure, rebuild and compare against a baseline.",
    "The proof story: Shopify CEO Tobi Lütke asked for a 10x speedup, and the model apologized for managing only **six times faster**.",
    "Skill 2, **read for context**: make the agent reason about what the reader has and hasn't seen before it writes anything for them.",
    "Skill 3, **hill climbing on your judgment**: collect dozens of your past decisions and let an agent revise its instructions until its calls match the ones you stand behind.",
    "He rates the third as a much bigger deal than the first two, and sees an opening for people who know their profession well but nothing about software engineering.",
    "He expects to need the principal engineer prompt least over time, and tries **removing it** with every new model.",
]

THEMES = [
    {
        "id": "frozen-model",
        "tags": ["dev-workflow", "career"],
        "color": "gray",
        "badge": "Framework",
        "status": "THE TEST FOR 2027",
        "title": "Freeze the model for a year and see how much better your setup gets",
        "lead": "Holding the model constant isolates the part you control: your ability to use it.",
        "bullets": [
            "Three things can improve with no new release: how much you ask of the model, how clearly it communicates, and how many **examples of your judgment** it can learn from.",
            "By December you would hold a year of work you accepted, work you sent back, and the reasons for each call.",
            "The effort isn't lost when a new model lands; ambition, communication and recorded judgment **carry over** to it.",
            "He asks two questions for 2027: how much of your old effort can you drop with each better model, and how much better would today's model be after a year of working with you?",
            "He cares far more about the **second question**, calling it a clean measure of skill and edge.",
        ],
        "quote": {"text": "if I took exactly the model I have today and I froze it and I came back next December, how much better would that model be at my job because it had spent a year working with me?", "cite": "— Nate B Jones"},
        "watch": "He sells the three skills he recommends here.",
        "names": None,
    },
    {
        "id": "ambition-gap",
        "tags": ["dev-workflow", "software"],
        "color": "amber",
        "badge": "Recommendation",
        "status": "SKILL 1 · PRINCIPAL ENGINEER",
        "title": "Models under-deliver because nobody asks for 10x",
        "lead": "The capability is often already there; a more ambitious prompt plus a measuring loop gets it out.",
        "bullets": [
            "Tobi Lütke, CEO of Shopify, told David Senra he tells the model a gifted engineer friend sees a way to make the code **10 times faster**. It came back sorry that it had only reached six.",
            "Jones's theory: training data carries **human assumptions about effort**, so models rule out approaches a person would skip on a Friday afternoon, and quote six to eight weeks for an hour of work.",
            "Start with an app you use daily and pick the slow or irritating **paper cuts**. Have the agent run it, time the operation and show where the time goes.",
            "Photo-app example: rather than resizing thumbnails faster, a good answer asks why the app opens **every photo in the library** when only the first screen is visible.",
            "Build the alternative, run **both versions against the same baseline**, then check quality: every photo still there, none lost.",
            "It works outside code too: find out 10 times faster whether a product idea is wrong, process 10,000 customer anecdotes, or find the interviewees with exactly the problem you want to solve.",
            "His habit with each new model is to **try taking the skill out**, his version of the bitter lesson. The need may persist, since each release can do things nobody has practice asking for.",
        ],
        "quote": {"text": "Where was the six times before Toby asked? What happened? The capability was clearly there in the model.", "cite": "— Nate B Jones"},
        "watch": "The training-data explanation is his own theory, and this is the skill he is least sure he'll still need in a year.",
        "names": None,
    },
    {
        "id": "read-for-context",
        "tags": ["dev-workflow"],
        "color": "red",
        "badge": "Structural critique",
        "status": "SKILL 2 · READ FOR CONTEXT",
        "title": "AI writes as if you had read everything it read",
        "lead": "Models are weak at theory of mind: working out what someone else knows, separately from what they know themselves.",
        "bullets": [
            "The familiar failure: you hand over a pile of docs you had no time to read, and the answer assumes you spent weeks **reading them together**.",
            "Chatbot example: a dashboard shows longer conversations and people get excited, but some of those users are **confused and repeating themselves**.",
            "A write-up saying engagement is up, so hold the rollout, gives executives **whiplash** because the step in between never reached them.",
            "The fix: tell the agent **who the reader is and the last thing they actually saw**, including when the reader is you.",
            "Make it show what it assumed about the audience, and ask when it would otherwise guess.",
            "Keep this in your **standing instructions**, and tune it across model families and audiences until models get much better at theory of mind.",
        ],
        "quote": {"text": "Can the model reason about what someone else knows independently of what it knows?", "cite": "— Nate B Jones"},
        "watch": None,
        "names": None,
    },
    {
        "id": "hill-climbing",
        "tags": ["dev-workflow", "career"],
        "color": "amber",
        "badge": "Recommendation",
        "status": "SKILL 3 · HILL CLIMBING, THE SETUP",
        "title": "Turn your hardest-to-explain decisions into a system that improves itself",
        "lead": "Change one thing, keep it if results improve, repeat; coding agents can now build that loop for people who don't code.",
        "bullets": [
            "The scarce input is professional knowledge: what does **better** mean in your field, and where is the evidence of it?",
            "Look for the call people keep bringing to you because it is hard to explain to a newcomer. His example is one in-demand **sales engineer** whom every rep wants on their next call.",
            "Gather **dozens** of past decisions: the request, the prior customer notes and your reply. Keep your decision and reasons out of the evidence, and set some deals aside for later.",
            "Talk the odd ones through with the agent, such as yes to a tiny deal and no to a huge one. The big deal wasn't warm; the small one was **one technical question** from closing.",
            "That surfaces reasoning you never wrote down and becomes the **first draft** of the skill.",
            "Then have the agent run the old requests, giving a recommendation, a reason and what it still needs to know. It studies where it disagreed with you, revises the instructions and runs the whole set again.",
        ],
        "quote": {"text": "Anything with data and decisions, you can hill climb.", "cite": "— Nate B Jones"},
        "watch": None,
        "names": None,
    },
    {
        "id": "test-the-judgment",
        "tags": ["dev-workflow"],
        "color": "amber",
        "badge": "Cautionary tale",
        "status": "SKILL 3 · CHECKING THE RESULT",
        "title": "The loop will learn your bad habits unless you price errors and clean the data",
        "lead": "Matching your past decisions only helps if those decisions are ones you'd want repeated.",
        "bullets": [
            "A first draft might learn that engineers belong at the **end of a deal cycle**, then meet customers who couldn't start evaluating until a data-handling question was answered.",
            "The better rule it reaches: what matters is a **technical obstacle** to the customer's progress, not the deal stage.",
            "Tell it what each mistake costs. Wasting an hour of someone's time is not the same as missing the one conversation that would have **won the customer**.",
            "Once a version looks good, stop editing. Run the **holdout deals** with and without the skill, hide the labels, and pick the recommendations you'd have wanted on your desk.",
            "The trap: your calendar may teach the AI which salesperson is **most persistent**, not which deal deserved the time. Pull that data out.",
            "The same machinery fits a creative director's picks for another round, a teacher spotting where a student got confused, or the bugs an engineer would **hold a release** for.",
        ],
        "quote": {"text": "you may discover that what you've actually taught the AI is which salesperson is the most persistent about getting time on your calendar.", "cite": "— Nate B Jones"},
        "watch": None,
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F680", "tag": "Prompting", "title": "Take one slow app you use every day and ask for a 10x improvement, with before-and-after timings"},
    {"icon": "\U0001F9ED", "tag": "Communication", "title": "Add a standing instruction: name the reader, state what they last saw, list assumptions"},
    {"icon": "\U0001F5C2", "tag": "Judgment", "title": "Start saving your accept and reject decisions now, with the reason for each"},
    {"icon": "\U0001F3AF", "tag": "Careers", "title": "Identify the one call colleagues always bring to you, and make it your first hill-climbing project"},
    {"icon": "\U0001F9F9", "tag": "Workflow", "title": "Retest your prompts without their scaffolding at every model release and delete what no longer helps"},
]

HOT_TAKES = [
    {"take": "They're a little bit lazy. They'll save you some tokens you would have been absolutely delighted to spend for a more performant system.", "cite": "— Nate B Jones", "why": "Blames current models for low ambition"},
    {"take": "That is the AI's job. It's not good at it right now.", "cite": "— Nate B Jones, on laddering information up for a reader", "why": "Flat criticism of current models"},
    {"take": "The underlying model doesn't matter here. All we're doing is improving the system we've built around it, in this case, the skill.", "cite": "— Nate B Jones", "why": "Contrarian against model-chasing"},
    {"take": "I think the people who figure out how to use it well are going to have an extraordinary advantage next year.", "cite": "— Nate B Jones, on hill climbing", "why": "Dated prediction"},
]

CLAIMS = [
    {"who": "Nate B Jones", "claim": "The gap between what models know and what any individual person knows becomes enormous", "metric": "model-to-person knowledge gap", "target": "absolutely enormous", "by": "2027", "condition": None, "entity": None},
    {"who": "Nate B Jones", "claim": "More people recognizing hill-climbing problems in their own jobs becomes one of the big changes in knowledge work", "metric": "knowledge workers using hill climbing", "target": None, "by": "2027", "condition": None, "entity": None},
    {"who": "Nate B Jones", "claim": "People who learn to use hill climbing well have an extraordinary advantage", "metric": "professional advantage", "target": None, "by": "2027", "condition": "if they figure out how to use it well", "entity": None},
]

RELATIONS = []

OTHER_NEWS = []

GLOSSARY = [
    {"term": "Hill climbing", "def": "Changing one thing in a system, keeping the change if results improve, and starting the next round from there."},
    {"term": "Holdout set", "def": "Past cases kept out of the improvement loop so the finished version can be tested on decisions it hasn't seen."},
    {"term": "Theory of mind", "def": "Reasoning about what someone else knows independently of what you know."},
    {"term": "Bitter lesson", "def": "As he applies it: give each new model the chance to show how much of your added help it no longer needs."},
    {"term": "Meta skill", "def": "A skill that helps you build another skill, here one based on your own professional judgment."},
]

REFERENCES = [{'kind': 'show',
  'name': "Tobi Lütke's interview with David Senra",
  'by': 'Nate B Jones',
  'note': "Source of the 'make it 10 times faster' story."}]

PLAYBOOK = [{'ai': 'business',
  'kind': 'workflow',
  'name': 'Turn your hard-to-explain judgement calls into a skill',
  'what': 'Back-test the agent on your past decisions until it reasons like you',
  'steps': ['Gather dozens of past decisions with the request, notes and your reply',
            'Keep your decision and reasons out of the evidence and set some cases aside',
            'Talk the odd cases through with the agent for a first draft of the skill',
            'Have it run the old cases with a recommendation, a reason and what it still needs',
            'Revise where it disagreed with you and rerun the set'],
  'who': 'Nate B Jones',
  'theme': 'hill-climbing'},
 {'name': 'Ask for 10x',
  'when': 'when an app you use daily is slow',
  'steps': ['Pick one irritating operation and have the agent time it',
            'Ask where the time goes, then ask for 10 times faster',
            'Build the alternative and run both versions against the same baseline',
            'Check that quality held and nothing was lost']}]
