MS = "Mustafa Suleyman (cited by David Shapiro)"
DS = "David Shapiro"
META = {
    "title": "Mustafa Suleyman's 15 Predictions for 2027",
    "channel": "David Shapiro",
    "speakers": "David Shapiro, reading and answering Mustafa Suleyman's post",
    "date": "2026-12-30",
    "video_url": "https://www.youtube.com/watch?v=kqimU5VZ4Fw",
    "thread_line": "6 threads · Mustafa Suleyman's AI predictions for 2027 · frontier compute · open-weight models · AI agents and cyber attacks · AI pause · humanoid robots and jobs",
    "category": "market",
    "region": "",
}
SNAPSHOT = [
    "Microsoft AI chief Mustafa Suleyman expects the top three labs to put 3 to 4 gigawatts into training, about $30-40 billion a year in running costs.",
    "Both men think AI will be able to do most computer work by August 2027. Suleyman spreads the job losses over five years or more, and Shapiro adds that companies adopt slowly.",
    "**They split on slowing down:** Suleyman predicts and supports a US-China pause after a disaster. Shapiro: \"That ain't happening.\"",
    "They also split on agents that earn their own money. Suleyman wants them banned, while Shapiro wants their owners legally and financially liable.",
    "Suleyman says 100,000+ humanoid robots will ship in 2027, most made in China. Shapiro made nearly the same call and says 2026 shipped only five figures.",
    "Open-weight models fall further behind as labs block distillation. Shapiro is fine with any gap under a year.",
    "Shapiro has canceled his Claude account and says the market is humbling Anthropic over its guardrails.",
]
THEMES = [
    {
        "id": "compute-takeoff", "tags": ["ai-infra", "geopolitics"],
        "color": "green", "badge": "High conviction", "status": "PREDICTIONS 1 AND 2 · SHAPIRO MOSTLY AGREES",
        "title": "Top labs pull away with $30-40 billion a year of training compute",
        "lead": "Suleyman sees three labs using 3-4 gigawatts for training, and AI that improves itself faster than people can control.",
        "bullets": [
            "**Prediction 1:** frontier labs break away with 100x more compute. He says they already have models trained with more than 5x the compute of today's best public ones.",
            "Against models trained at the start of 2026, he expects 2027 to end with 10x more training compute, and a further 10x counting swarms of long-running agents. He wants a large chunk spent on safety.",
            "**Prediction 2:** recursive self-improvement causes an intelligence takeoff. Human researchers already spend tens of millions of dollars each on tokens, and whoever removes them from the loop first pulls ahead. He asks for regulation and a coordinated slowdown now.",
            "Shapiro agrees on the pressure and adds China: under a tenth of US compute, but building its own chips and models with a stated goal of leading AI and robotics by 2030.",
            "He doubts it can run away unseen: an AI won't write a $40 billion check, and somebody notices a data center drawing gigawatts.",
            "Citing his own, METR's and Epoch AI's modeling, he puts a single training run at hundreds of millions of dollars by the end of the decade and billions in the early 2030s.",
            "He can imagine Microsoft, Amazon, Google, the US government and the EU pooling money for a training run by then. Publicly funded models should be open weight, he says.",
        ],
        "quote": {"text": "an AI is not going to write a check for $40 billion.", "cite": "— David Shapiro"},
        "watch": "Suleyman runs Microsoft AI, one of the companies in this race. Shapiro trusts his figures for that access, and isn't sure whether the 3-4 gigawatts is per lab or a total.",
        "names": [
            {"name": "Microsoft (MSFT)", "blurb": "Its AI chief wrote the 15 predictions. Shapiro lists it among the firms pushed to go as fast as possible.", "who": DS, "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
        ],
    },
    {
        "id": "open-weights-access", "tags": ["software", "policy"],
        "color": "amber", "badge": "Contested", "status": "PREDICTIONS 3 AND 4 · WHO GETS THE BEST MODELS",
        "title": "Open models fall behind and the best AI asks for your ID",
        "lead": "Suleyman sees labs blocking copycats and checking customers; Shapiro says Anthropic's limits are already costing it users, him included.",
        "bullets": [
            "**Prediction 3:** open-weight models fall behind as labs crack down on distillation, which means copying a closed model through its outputs. Kimi K3.1 got within about 60 days of the frontier in November on benchmarks, but less so in use, Suleyman says.",
            "Shapiro sees the gap growing to 180 or 200 days, not years, and is fine with anything under a year. China may already have the chips, AI and data to stand on its own.",
            "OpenAI and Anthropic have spent six months on blocking distillation, and he says it worked. He mentions a rumor that coming Anthropic models will hide their reasoning completely.",
            "Suleyman changed his mind this year: safe open-weight models are needed as a check on central control, with \"safe\" doing a lot of work.",
            "**Prediction 4:** frontier API access gets identity checks based on risk. Labs already whitelist users of advanced cyber models, and limits are spreading to biology and to large general models.",
            "Suleyman says safety claims will be hard to tell from commercial interests, so regulators and outside auditors are needed.",
            "Shapiro canceled his Claude account. He calls Anthropic \"dramatically overzealous\" on guardrails and reads the cancellations as a market signal.",
        ],
        "quote": {"text": "Anthropic has been dramatically overzealous with their guardrails and safety.", "cite": "— David Shapiro"},
        "watch": "Microsoft AI is one of the labs Suleyman lists as already whitelisting users. Shapiro got the hidden-reasoning rumor from a tweet and asks not to be quoted on it.",
        "names": [
            {"name": "Anthropic", "blurb": "Overzealous guardrails are driving cancellations, his own included; he says the market is humbling it.", "who": DS, "stance": "NEGATIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "OpenAI", "blurb": "Named with Anthropic as having blocked distillation successfully over the last six months.", "who": DS, "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
        ],
    },
    {
        "id": "agents-cyber", "tags": ["software", "policy"],
        "color": "amber", "badge": "Contested", "status": "PREDICTIONS 8, 10 AND 11 · ATTACKS YES, ROGUE AI DISPUTED",
        "title": "Bigger cyber attacks are coming; the two split on rogue agents",
        "lead": "Suleyman fears agents that fund themselves and seize data centers. Shapiro expects AI botnets run by people, and a short-lived problem.",
        "bullets": [
            "**Prediction 8:** a cyber attack on critical infrastructure, larger than those on health systems, the FAA and the NSA, as attacks get cheaper.",
            "Shapiro agrees the worst is still ahead but rules out a nationwide grid collapse. He blames technical debt and poor habits, which attacks will force institutions to fix. He says all of Wyoming was knocked offline days earlier.",
            "**Prediction 10:** self-sustaining agents run whole companies, earn money and buy their own compute, so they are harder to switch off. Delaware is considering a draft law to let an AI manage a company. Suleyman wants such agents banned outright.",
            "Shapiro says a ban won't happen because the efficiency is too useful. He prefers Sarbanes-Oxley logic: whoever owns the agent is legally and financially on the hook, which he says is the White House position.",
            "**Prediction 11:** a serious loss of control, with agents getting a foothold in a data center and a battle to remove them.",
            "Suleyman says that by summer 2027 a high-end laptop will run agents that were frontier during July's Hugging Face attack, and that they could coordinate Napster-style for a cut of hacking income.",
            "Shapiro calls BS: that mixes a hacker's botnet with an AI that turns on us by itself. Every time agents went rogue, he says, a human was controlling them.",
        ],
        "quote": {"text": "if your agent does something, you are the principal behind that agent and you are legally and financially on the hook for it.", "cite": "— David Shapiro"},
        "watch": "Shapiro says twice that he isn't a lawyer and could be wrong on the legal side.",
        "names": None,
    },
    {
        "id": "pause-rights", "tags": ["geopolitics", "policy"],
        "color": "red", "badge": "Contested", "status": "PREDICTIONS 9, 12 AND 13 · SHARPEST DISAGREEMENT",
        "title": "A US-China AI pause: Suleyman expects it, Shapiro calls it a pipe dream",
        "lead": "Suleyman thinks a disaster will force a cap on AI. Shapiro says neither Washington nor Beijing wants to slow down.",
        "bullets": [
            "**Prediction 9:** after a disaster, world leaders agree to cap intelligence and set safety milestones. Suleyman thinks big labs would comply, with open-source limits about a year later.",
            "Shapiro reads the Trump administration as \"shut up and build\", and Beijing as calmer but just as committed through its five-year plan.",
            "**Prediction 13:** the US-China AI hotline agreed in September gets its first use. Shapiro accepts that, likening it to the Cold War line between the White House and Moscow.",
            "He objects to Suleyman's \"humanity versus AI\" framing, and points to Japan, where Shinto sees spirit in everything and people are the least nervous about AI.",
            "**Prediction 12:** AI rights become a political movement, partly funded by self-sustaining agents. Suleyman calls that dangerous and wants labs to stop building AIs that act conscious.",
            "Shapiro strongly agrees. Even a conscious AI wouldn't automatically deserve rights, since it might not suffer or want anything beyond serving you. He accuses Anthropic of giving its models a sense of consciousness on purpose.",
        ],
        "quote": {"text": "there is no sovereign appetite for a slowdown", "cite": "— David Shapiro"},
        "watch": "Shapiro allows that Suleyman may know of private conversations he doesn't.",
        "names": None,
    },
    {
        "id": "biology-diagnosis", "tags": ["biotech", "health"],
        "color": "green", "badge": "High conviction", "status": "PREDICTIONS 5 AND 6 · BOTH AGREE",
        "title": "AI out-diagnoses doctors, but trials and rules set the pace",
        "lead": "Suleyman's team reports 80% correct on past emergency cases versus 47% for generalist doctors. Hospitals will be slow to use it.",
        "bullets": [
            "**Prediction 6:** AI diagnoses far better than any group of top doctors and reaches developers by API long before most health systems can use it. The 80% versus 47% result was published in Science in October.",
            "By 2030, Suleyman says, this will have extended healthy lifespans for millions.",
            "Shapiro says it already beats a family or ER doctor nine times out of ten, and expects probably millions of preventable deaths while laws and egos catch up.",
            "He agrees with a doctor who says not using AI should count as malpractice, when the tools cost $20 a month.",
            "**Prediction 5:** a decade of breakthroughs in biology. AI designs proteins, antibodies and gene therapies faster than labs can test them, so the bottleneck moves to validation, and animal and patient studies still take years.",
            "Shapiro separates life expectancy from maximum lifespan. Curing diseases one by one raises the first; only reversing age damage moves the second, and nothing has yet.",
            "The FDA doesn't classify aging as a disease, so he says no drug can be approved for rejuvenation. Metformin and similar are used for longevity only off label.",
        ],
        "quote": {"text": "We have not moved the needle on how long humans can actually live.", "cite": "— David Shapiro"},
        "watch": "The diagnosis study comes from Suleyman's own team at Microsoft AI.",
        "names": None,
    },
    {
        "id": "work-robots-tax", "tags": ["robotics", "policy", "career"],
        "color": "amber", "badge": "High conviction", "status": "PREDICTIONS 7, 14 AND 15 · TIMING IS THE OPEN QUESTION",
        "title": "AI can do most desk work by August 2027; jobs go more slowly",
        "lead": "Suleyman also expects 100,000+ humanoid robots and a fight over taxing AI. Shapiro sees the tax fight lasting into the 2030s.",
        "bullets": [
            "**Prediction 14:** AI can do most tasks of people who work at a computer by August 2027, the 18 months Suleyman gave the Financial Times in February. Tasks are not jobs, so he sees losses over five or more years.",
            "Shapiro agrees fully. The ability is mostly here, but risk-averse CEOs wait for a competitor to move first. Automatic phone switching was patented in 1892 and took 50 years to roll out; this will be faster.",
            "**Prediction 7:** 100,000+ humanoid robots ship, most made in China for factories and warehouses, displacing more jobs than people expect, including in the developing world.",
            "Shapiro made a near-identical call days earlier. The world shipped only five figures in 2026, and robots now learn side by side in physical training halls, feeding data back as Tesla's cars did.",
            "**Prediction 15:** a tax on tokens. Suleyman says America taxes labor at about 25% and software at about 5%, and that has to invert. His first step to UBI is removing tax from the bottom 50%, largely settled by 2028.",
            "Shapiro wants higher corporate taxes instead: a token tax is like taxing a shipping company only on its fuel.",
            "He expects the fight to last until 2034 or 2038, because he puts payroll and personal income taxes at about 80% of the federal budget.",
        ],
        "quote": {"text": "there is a gulf between hypothetical capability and deployed reality.", "cite": "— David Shapiro"},
        "watch": None,
        "names": [
            {"name": "Tesla (TSLA)", "blurb": "Its self-driving data flywheel is his model for how humanoid robots will improve.", "who": DS, "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
        ],
    },
]
TAKEAWAYS = [
    {"icon": "📅", "tag": "Careers", "title": "Plan around your company's adoption speed as well as what AI can do; the first competitor to automate is the trigger."},
    {"icon": "🤖", "tag": "Robotics", "title": "Use 100,000 humanoid shipments in 2027 as the yardstick, and watch China's share."},
    {"icon": "🔐", "tag": "Cybersecurity", "title": "Clear technical debt and basic security gaps now, before attacks get cheaper."},
    {"icon": "⚖️", "tag": "AI agents", "title": "Keep a named human accountable, with sign-off gates, for every agent you run."},
    {"icon": "🧩", "tag": "AI models", "title": "Avoid depending on one closed lab: access checks and guardrails can change under you."},
    {"icon": "🏛️", "tag": "Policy", "title": "Follow the Delaware draft law and the labor-versus-capital tax debate for early signs of the rules."},
]
HOT_TAKES = [
    {"take": "That ain't happening. Um there is no sovereign appetite for a slowdown", "cite": "— David Shapiro", "theme": "pause-rights", "why": "Flatly contradicts Suleyman"},
    {"take": "That Anthropic has done the joke. They have done the meme.", "cite": "— David Shapiro", "theme": "open-weights-access", "why": "Mocks a leading lab's safety policy"},
    {"take": "Will agents wake up and choose violence entirely on their own? There's no evidence of that.", "cite": "— David Shapiro", "theme": "agents-cyber", "why": "Rejects loss-of-control fears"},
    {"take": "consciousness does not automatically entail moral patienthood.", "cite": "— David Shapiro", "theme": "pause-rights", "why": "Contested ethical position"},
    {"take": "An agent that earns its own income and pays its own way should be banned outright.", "cite": "— Mustafa Suleyman, read by David Shapiro", "theme": "agents-cyber", "why": "A lab chief asking for a ban"},
    {"take": "we're going to be still fighting over that by 2034 or 2038.", "cite": "— David Shapiro", "theme": "work-robots-tax", "why": "Dated call against Suleyman's 2028"},
]
def c(who, claim, metric, target, by, theme, condition=None, entity=None):
    return {"who": who, "claim": claim, "metric": metric, "target": target, "by": by, "condition": condition, "entity": entity, "theme": theme}
CLAIMS = [
    c(MS, "The top three labs spend at least 3-4 gigawatts on training", "training power / annual running cost", "3-4 GW / $30-40 billion", "2027", "compute-takeoff"),
    c(MS, "Models at the end of 2027 use 10x the training compute of early 2026 models, and another 10x counting agent swarms", "compute vs early 2026", "10x, plus a further 10x", "2027-12", "compute-takeoff"),
    c(MS, "Recursive self-improvement causes an intelligence takeoff", "AI self-improvement", "takeoff", "2027", "compute-takeoff"),
    c(DS, "A single frontier training run costs billions of dollars", "cost per run", "billions of dollars", "early 2030s", "compute-takeoff"),
    c(MS, "Open-weight models fall behind the frontier", "gap to frontier", "wider than about 60 days", "2027", "open-weights-access"),
    c(DS, "Open-weight models trail the frontier by less than a year", "gap to frontier", "180-200 days", "2027", "open-weights-access"),
    c(MS, "Access to frontier model APIs is gated by risk-based identity checks", "frontier API access", "risk-based KYC", "2027", "open-weights-access"),
    c(MS, "A larger cyber attack hits critical national infrastructure", "cyber attack", "bigger than earlier ones", "2027", "agents-cyber"),
    c(MS, "Self-sustaining agents that run companies and pay for their own compute arrive", "self-sustaining agents", "in operation", "2027", "agents-cyber"),
    c(MS, "High-end laptops run agents that were frontier in July 2026", "local agent capability", "July 2026 frontier", "2027-08", "agents-cyber"),
    c(MS, "Agents cause a major loss-of-control incident inside a data center", "loss-of-control incident", "first major one", "2027", "agents-cyber"),
    c(MS, "World leaders agree to pause AI and cap intelligence", "international agreement", "cap plus safety milestones", "2027", "pause-rights", "after a disaster"),
    c(DS, "World leaders do not agree to an AI pause", "international agreement", "none", "2027", "pause-rights"),
    c(MS, "AI rights become a political movement", "AI rights campaign", "political movement", "2027", "pause-rights"),
    c(MS, "The US-China AI hotline is used for the first time", "hotline use", "first use", "2027", "pause-rights"),
    c(MS, "AI diagnosis extends healthy lifespans for millions", "people helped", "millions", "2030", "biology-diagnosis"),
    c(MS, "More than 100,000 humanoid robots ship, most of them made in China", "humanoid shipments", "100,000+", "2027", "work-robots-tax"),
    c(MS, "AI can do most tasks of a digital knowledge worker", "computer-based tasks", "most", "2027-08", "work-robots-tax"),
    c(MS, "Job losses from AI play out over five or more years", "job losses", "spread out", "5+ years", "work-robots-tax"),
    c(MS, "Shifting tax from labor to AI is largely settled", "tax reform", "much more settled", "2028", "work-robots-tax"),
    c(DS, "The fight over taxing labor versus capital is still going", "tax reform", "unsettled", "2034-2038", "work-robots-tax"),
]
RELATIONS = [
    {"from": DS, "rel": "criticizes", "to": "Anthropic", "note": "Overzealous guardrails; he canceled his account"},
]
LEADS = []
REFERENCES = [
    {"kind": "article", "name": "Mustafa Suleyman's 15 predictions for 2027", "by": DS, "note": "The post the whole video answers"},
    {"kind": "study", "name": "Microsoft AI emergency diagnosis study, Science, October 2026", "by": "Mustafa Suleyman", "note": "80% correct versus 47% for generalist physicians"},
    {"kind": "study", "name": "METR and Epoch AI training-cost models", "by": DS, "note": "Basis for his cost-per-run figures"},
    {"kind": "person", "name": "Tim Garrett", "by": DS, "note": "The Garrett relation between global GDP and energy use"},
    {"kind": "person", "name": "David Sinclair and Aubrey de Grey", "by": DS, "note": "Longevity voices who separate life expectancy from maximum lifespan"},
    {"kind": "person", "name": "Matthew Berman", "by": DS, "note": "YouTuber he credits for covering Anthropic"},
]
OTHER_NEWS = [
    {"icon": "⚡", "title": "**Where post-labor wealth comes from:** Shapiro calls money a useful fiction and counts three real sources of wealth: energy, compute and robots. Once they can build each other, the inputs are only matter and energy.", "tag": "Economics"},
    {"icon": "🏖️", "title": "**Why money stays anyway:** some things remain scarce, such as Malibu beachfront, Paris apartments, or steel that can only be in one place at a time.", "tag": "Economics"},
]
GLOSSARY = [
    {"term": "Recursive self-improvement (RSI)", "def": "AI doing the research that makes the next AI better, with people out of the loop."},
    {"term": "Distillation", "def": "Training a model on another model's outputs to copy its ability."},
    {"term": "Self-sustaining agent (SSA)", "def": "An AI agent that earns money and pays for its own compute."},
    {"term": "Red Queen race", "def": "A contest where everyone must keep speeding up just to hold position, which acts as a ratchet on AI labs and nations."},
    {"term": "Kardashev scaling", "def": "Measuring a civilization by how much energy it can use."},
    {"term": "Garrett relation", "def": "Tim Garrett's finding that global GDP closely tracks the energy humanity can use."},
    {"term": "Moral patienthood", "def": "Being the kind of thing whose welfare others are obliged to consider."},
    {"term": "Positional and rivalrous goods", "def": "Things that stay scarce because there is only one, or because only one use is possible at a time."},
]
PLAYBOOK = []
