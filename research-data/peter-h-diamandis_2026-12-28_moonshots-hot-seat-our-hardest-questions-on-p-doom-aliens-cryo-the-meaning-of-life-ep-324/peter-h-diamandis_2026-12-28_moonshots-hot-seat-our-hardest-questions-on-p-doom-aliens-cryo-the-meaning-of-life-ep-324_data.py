D, A, E, S, P = "Dave Blundin", "Alex Wissner-Gross", "Emad Mostaque", "Salim Ismail", "Peter Diamandis"

META = {
    "title": "Moonshots Hot Seat: Our Hardest Questions on P(Doom), Aliens, Cryo & the Meaning of Life | EP #324",
    "channel": "Peter H. Diamandis",
    "speakers": "Peter H. Diamandis, Alex Wissner-Gross, Dave Blundin, Salim Ismail, Emad Mostaque",
    "date": "2026-12-28",
    "video_url": "https://youtu.be/WInK7sMtwck",
    "thread_line": "6 threads · Emad Mostaque's 20% P(doom) · seed venture vs options · photonics and post-silicon computing · why the UK and Europe lag · carmakers and robotaxis · the $10M UAP XPRIZE",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Emad Mostaque puts **P(doom) at 20%**, down from 50%, and is publishing a book and proof on aligning AI from first principles.",
    "Dave Blundin ranks the bets: seed-stage venture first, then highly volatile options, then late-stage venture.",
    "Dave's non-consensus pick is computing that comes out of fundamental physics labs, where he sees neither founders nor VCs.",
    "Alex Wissner-Gross thinks AI's first ceiling could be **demand**: the hardest problems may need little more compute than we have.",
    "Salim Ismail calls carmakers the most backward industry on AI and expects the 100 million cars sold a year to shrink several-fold in four to five years.",
    "Emad says open models match closed ones on tasks up to 10 minutes and drop off massively on work lasting hours or days.",
    "Emad blames Europe's slide on tall poppy syndrome, costly energy and rules nobody has swept away.",
    "Peter Diamandis is designing a $10M XPRIZE for physical or repeatable evidence of UAPs.",
]

THEMES = [
    {
        "id": "venture", "tags": ["finance", "career"], "color": "green", "badge": "High conviction",
        "status": "DAVE BLUNDIN — SEED FIRST, LATE STAGE LAST",
        "title": "Seed venture beats options, and options beat late-stage venture",
        "lead": "Dave Blundin says nothing beats seed investing right now; late-stage prices rise too fast to know what is real.",
        "bullets": [
            "Asked whether volatility makes options better than venture, Dave says no: seed-stage investing cannot be beaten while new possibilities keep appearing.",
            "He would still take **highly volatile options over late-stage venture**, because late-stage valuations climb so quickly that it is hard to tell what is stable.",
            "Rising volatility as a trade in itself may already be priced in, he adds.",
            "Salim asks if fast obsolescence breaks the 10-year fund. Dave says the opposite: times to capital gains are the shortest he has seen in his lifetime.",
            "Companies will reinvent themselves **every year, then every six months, then every three**. Apple did it about twice in 20 to 30 years.",
            "Chips are now obsolete almost before they leave the line, a point from his talk with former AMD COO Atiq Raza. He gives that as the reason Elon Musk is building the TerraFab.",
            "His scariest founding moment was starting Vestmark in 2000, when Microsoft looked unstoppable and had just crushed Stacker. Antitrust action ended that; he sees the same risk in today's AI giants.",
        ],
        "quote": {"text": "you cannot beat seed stage venture investing in an era of infinite new possibility popping up", "cite": "— Dave Blundin"},
        "watch": "Dave invests in seed-stage companies himself and has been the controlling founding shareholder 23 times. He also says volatile options have treated him very well for two years.",
        "names": [
            {"name": "Microsoft (MSFT)", "blurb": "Dave's historical parallel: its dominance around 2000 frightened founders until antitrust stopped it.", "who": D, "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
        ],
    },
    {
        "id": "compute", "tags": ["semis", "ai-infra"], "color": "amber", "badge": "Contested",
        "status": "PHOTONICS LIKELY, SUBSTRATE OPEN",
        "title": "The overlooked bet is new physics for computing, but better algorithms come first",
        "lead": "Dave Blundin wants investors inside physics labs; Alex Wissner-Gross says AI-found algorithms are still the easier win.",
        "bullets": [
            "Dave's biggest non-consensus opportunity: walk MIT Nano or Infinite Potential Labs in Waterloo asking what could be used to compute. **Entrepreneurs and VCs are not there.**",
            "Alex: the next bottleneck is **memory bandwidth**. HBM stacked on logic is a first step; ideally memory gets baked into the logic itself.",
            "Alex expects photonics to creep from links between chips into the cores, giving at best about a 1,000x clock speed increase.",
            "Alex's twist: the first ceiling may be demand. If the hardest problems turn out easy, today's compute, mildly scaled out, could be enough, with no Dyson swarm.",
            "The clearest limit is already behind us, Alex says: Dennard scaling ended in the early 2000s, clocks stalled at 3 to 4 GHz, and Moore's law had already slowed from 18 to 24 months.",
            "Salim cites Ralph Merkle on computing with molecular bonds within about a decade. Alex calls that a terrible idea: a proton is 1,836 times heavier than an electron, and photons have no rest mass.",
            "Dave sees a middle path: photons interacting with single molecular bonds, and materials such as a crystal that computes natively.",
            "Alex's warning from semiconductor nanowires: without a scalable economic case, exotic hardware becomes a sideshow. The field left at best an early look at hafnium oxide.",
        ],
        "quote": {"text": "new physics is going to lead to new ways to compute", "cite": "— Dave Blundin"},
        "watch": "Dave labels his photon and molecule idea a total wild guess and not investment advice. Alex describes photonics as Dave's hobby horse.",
        "names": None,
    },
    {
        "id": "alignment", "tags": ["ai-infra", "policy", "software"], "color": "amber", "badge": "Contested",
        "status": "P(DOOM) 20%, WAS 50%",
        "title": "Emad Mostaque cuts his P(doom) from 50% to 20% and says AI breakthroughs cannot be kept secret",
        "lead": "He bets on one principle humans and AIs must both accept, and expects China to match any US superintelligence within weeks.",
        "bullets": [
            "His starting point is the phrase **consistent inference is possible**: you cannot deny it without relying on it, so humans and AIs can both accept it.",
            "He says it resolves Münchhausen's trilemma (every argument ends in dogma, circularity or infinite regress), comes before Gödel's incompleteness theorem and yields KL divergence, a core equation of generative AI.",
            "If the US reaches ASI tomorrow, **China gets there a week or two later**, he says. The algorithms are a few hundred to a few thousand lines, and researchers talk.",
            "Open models keep up on tasks from one second to 10 minutes, then drop off massively on work from one hour to 10 days, where the most interesting work happens.",
            "For most economic activity that gap matters little: building a website or a game needs better data, not self-improving AI.",
            "Anthropic is unlikely to have a better algorithm for running Claude, in his view; the work is in the data and the training.",
            "Dave's test of the speed: Figure's head of AI grasped his company Lightwave's work at once. Being away for **two months** now puts you behind the curve.",
        ],
        "quote": {"text": "you can't stop information from leaving the US labs and getting to the Chinese labs", "cite": "— Emad Mostaque"},
        "watch": "The alignment argument comes from Emad's own forthcoming book, paper and proof, and the panel had not read them.",
        "names": [
            {"name": "Anthropic", "blurb": "Unlikely to have a better algorithm for running Claude; its effort goes into data and reinforcement learning.", "who": E, "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
        ],
    },
    {
        "id": "europe", "tags": ["policy", "energy", "geopolitics"], "color": "red", "badge": "Structural critique",
        "status": "UK AND EU — NEED A REFACTOR",
        "title": "Why the UK and Europe fell behind: envy of success, costly power and rules nobody removed",
        "lead": "Emad Mostaque would fix UK electricity first, then give everyone a free everyday AI instead of chasing the frontier.",
        "bullets": [
            "UK electricity costs **four times more**, Emad says, and he had a power cut just before recording. Without cheap energy the country cannot keep up in AI or robotics.",
            "His plan splits AI in two: a free basic helper on your side for daily life, and competitive mega-compute for breakthroughs that not every country needs.",
            "The UK's opening is trusted national datasets, helped by the NHS's data portability, plus solid models other countries would want to use.",
            "Alex: UK GDP per head is below every US state, including Mississippi, and on purchasing power it is heading below Poland.",
            "Emad's root cause is **tall poppy syndrome**: old wealth is accepted, new wealth is not. He believes tax from millionaires fell 30% in a year or two after changes such as ending non-dom status.",
            "Red tape examples from Emad: German Series A documents must be read aloud before a notary, an EU plan to set up companies in a day has slipped to six months, and farm subsidies take 240 billion.",
            "Failure is punished: in Spain and Italy, until recently, a failed founder faced criminal charges first, the panel says. One Silicon Valley VC backs only Europeans who succeeded at home and then moved.",
            "Alex suspects a missing frontier, seen in Italy's love of cowboys. Emad agrees: the colonies were the frontier, then came the big isms, and now people believe in nothing.",
        ],
        "quote": {"text": "literally we could take energy policy from any country in the world and it would be better", "cite": "— Emad Mostaque"},
        "watch": "Emad says the UK government has refused to talk to him for years and that he was not invited to the Balmoral AI summit.",
        "names": None,
    },
    {
        "id": "organizations", "tags": ["robotics", "consumer", "policy"], "color": "red", "badge": "Negative view",
        "status": "SALIM ISMAIL — CARS WORST, BANKS STUCK",
        "title": "Carmakers are the most backward on AI, and big companies reject change like an immune system",
        "lead": "Salim Ismail expects the 100 million cars sold a year to shrink several-fold in four to five years as robotaxis spread.",
        "bullets": [
            "Car CEOs ask him how to cut the cost of aluminum by 2% next year while **cybercabs** are about to replace ownership with access.",
            "Teenagers in many big cities no longer get driver's licenses, he adds, and it is hard to sell a car to someone who can't drive.",
            "The biggest banks are excited about AI but completely unable to absorb it. Service industries are further along but unsure what to do about jobs.",
            "Governments are the worst actors, yet the best target: many processes, like renewing a license, are already scripted. He hopes they are like Hollywood, critical in public and heavy users in private.",
            "Coordination and overhead make up 74% of a typical big company's cost, against 26% for the actual product or service, according to a study he cites. AI is good at coordination.",
            "His 10-week program turns a big company's default no into a yes. He counts about **a hundred** runs, including Black & Decker, Procter & Gamble, HP and Siemens Energy.",
            "The public-sector version, run by a nonprofit, takes 16 weeks and has been done six times, including Medellín and Miami. Whole institutions such as education and healthcare are next.",
        ],
        "quote": {"text": "Your market's going to get decimated.", "cite": "— Salim Ismail, on what he tells car CEOs"},
        "watch": "Salim sells the culture-change program he describes here.",
        "names": [
            {"name": "Siemens Energy (ENR)", "blurb": "Latest big company to finish Salim's 10-week culture program.", "who": S, "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
            {"name": "Procter & Gamble (PG), HP (HPQ)", "blurb": "Named by Salim as companies that ran his 10-week culture program.", "who": S, "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
        ],
    },
    {
        "id": "uap", "tags": ["space", "policy"], "color": "gray", "badge": "Speculative",
        "status": "XPRIZE IN DESIGN",
        "title": "A $10M XPRIZE would pay for hard evidence of non-human intelligence",
        "lead": "Peter Diamandis wants a physical sample or a device that reliably calls orbs; Alex Wissner-Gross bets on visitors from other stars.",
        "bullets": [
            "Route one to the $10M: hand scientists a piece of material clearly made by non-human intelligence. Peter wants it to work as a bounty for insiders at **Lockheed** or anywhere else.",
            "Route two: build a device that reliably calls the energy orbs, each measured by three independent instruments.",
            "Peter has never seen a UFO, but says there is without question a real phenomenon and expects an answer within 10 years at most.",
            "Alex, assuming something is here: most likely a species, perhaps post-biological, from **another star system**; second, an undiscovered branch of the human lineage. Interdimensional beings or time travel would need new physics.",
            "Alex thinks silence can't last: humanity is about to be able to send self-copying probes across the galaxy, which makes us a threat to anyone out there.",
            "That is why he helped launch the Fermi Explorer mission with Philip Johnston, to test ideas such as the galactic zoo, where others watch us through the bars.",
            "Peter hosted a UAP salon with Avi Loeb, Garry Nolan, Ryan Graves and others and is repeating it in Miami. He likes Loeb's sensor work but doubts it speeds up disclosure.",
        ],
        "quote": {"text": "The silence is deafening.", "cite": "— Alex Wissner-Gross, on the Fermi paradox"},
        "watch": "Peter stresses that he is repeating what he has heard about orbs being summoned. The prize rules are still a draft.",
        "names": [
            {"name": "Lockheed Martin (LMT)", "blurb": "Peter wants the prize to act as a bounty for any employee who can bring out material.", "who": P, "stance": "CASUAL MENTION", "conviction": None, "horizon": None},
        ],
    },
]

TAKEAWAYS = [
    {"icon": "🌱", "tag": "Markets", "title": "Separate seed from late stage when you judge venture exposure; Dave sees the risk in late-stage prices."},
    {"icon": "🔬", "tag": "Semis", "title": "Follow memory bandwidth and photonics first, and ask of any exotic chip idea whether it scales economically."},
    {"icon": "🚗", "tag": "Autos", "title": "Stress-test any carmaker holding against a world where people buy rides, not cars."},
    {"icon": "🧩", "tag": "AI at work", "title": "Pick open models for short tasks and test them hard before trusting them with work that runs for hours."},
    {"icon": "🏢", "tag": "Management", "title": "Aim AI at coordination and overhead before the core product; that is where most of the cost sits."},
    {"icon": "💪", "tag": "Health", "title": "Judge a supplement or therapy by strength, sleep and memory, not only by a better lab number."},
]

HOT_TAKES = [
    {"take": "you cannot beat seed stage venture investing in an era of infinite new possibility popping up", "cite": "— Dave Blundin", "theme": "venture", "why": "ranks asset classes"},
    {"take": "late stage is not as exciting as highly volatile options", "cite": "— Dave Blundin", "theme": "venture", "why": "contrarian ranking from a VC"},
    {"take": "we actually only need the sort of compute either that we already have or that we will have in the next few years", "cite": "— Alex Wissner-Gross, posed as a what-if on solving the hardest problems", "theme": "compute", "why": "against the capex consensus"},
    {"take": "if US reaches ASI tomorrow, then China reaches ASI a week or two later", "cite": "— Emad Mostaque", "theme": "alignment", "why": "dated, contrarian"},
    {"take": "governments are the worst actors", "cite": "— Salim Ismail, on reacting to AI", "theme": "organizations", "why": "ranking"},
    {"take": "there is a real phenomenon going on", "cite": "— Peter Diamandis, on UAPs", "theme": "uap", "why": "reputational risk"},
]

CLAIMS = [
    {"who": E, "claim": "The probability of AI doom is 20%, down from 50%", "metric": "P(doom)", "target": "20%", "by": None, "condition": None, "entity": None, "theme": "alignment"},
    {"who": E, "claim": "China reaches ASI a week or two after the US does", "metric": "US-China ASI gap", "target": "1-2 weeks", "by": None, "condition": "if the US reaches ASI first", "entity": "China", "theme": "alignment"},
    {"who": S, "claim": "New car sales shrink several-fold from 100 million a year as robotaxis replace ownership", "metric": "new cars sold per year", "target": "down multiple X from 100 million", "by": "4-5 years", "condition": "as full self-driving and cybercab models arrive", "entity": None, "theme": "organizations"},
    {"who": D, "claim": "Companies reinvent themselves annually, then every six months, then every three months", "metric": "company reinvention cycle", "target": "3 months", "by": None, "condition": None, "entity": None, "theme": "venture"},
    {"who": D, "claim": "A billion dollars buys about 10,000 times more AI by 2029-2030 than before this year's price fall, equal to $10 trillion of effort", "metric": "AI per dollar", "target": "10,000x", "by": "2030", "condition": "if costs fall 10x in each of the next two years", "entity": None, "theme": None},
    {"who": A, "claim": "Photonics gives at best about a thousandfold clock speed increase", "metric": "clock speed", "target": "1,000x at best", "by": None, "condition": None, "entity": None, "theme": "compute"},
    {"who": A, "claim": "Reversible cryopreservation is solved within a few years", "metric": "reversible cryopreservation", "target": "solved", "by": "a few years", "condition": None, "entity": None, "theme": None},
    {"who": A, "claim": "The UK becomes poorer than Poland on purchasing power", "metric": "GDP per capita, PPP", "target": "below Poland", "by": "soon", "condition": "on its current trajectory", "entity": None, "theme": "europe"},
    {"who": P, "claim": "Interactions between supplements and medicines can be modelled for each person", "metric": "personal drug and supplement modelling", "target": "available", "by": "2-3 years", "condition": None, "entity": None, "theme": None},
    {"who": P, "claim": "The nature of the UAP phenomenon becomes known within 10 years", "metric": "UAP disclosure", "target": "known", "by": "10 years", "condition": None, "entity": None, "theme": "uap"},
]

RELATIONS = []

LEADS = [
    {"name": None, "heard": "Lightwave", "who": D, "tie": "founded", "sector": "ai-infra",
     "what": "Dave's AI company, which just published an attention mechanism for larger context windows; no link to the listed Lightwave Logic was mentioned.",
     "quote": "like Dave's company, Lightwave, just put out an attention mechanism for increased context windows", "theme": "alignment"},
    {"name": None, "heard": None, "who": P, "tie": "invested", "sector": "biotech",
     "what": "A couple of portfolio companies mapping the connectome of mice now, moving to parts of the human brain and eventually the whole brain, as a route to mind uploads.",
     "quote": "basically mapping the connectome of mice now and moving to parts of the human brain", "theme": None},
    {"name": None, "heard": None, "who": None, "tie": "knows_of", "sector": "finance",
     "what": "A Silicon Valley VC firm set up only to back successful European entrepreneurs who have moved there.",
     "quote": "a VC in Silicon Valley that invests in successful entrepreneurs in Europe that have moved to Silicon Valley", "theme": "europe"},
    {"name": "Vestmark", "heard": None, "who": D, "tie": "founded", "sector": "software",
     "what": "Company Dave started in 2000, at the height of Microsoft's dominance.",
     "quote": "2000 when I started", "theme": "venture"},
]

REFERENCES = [
    {"kind": "book", "name": "Lila, by Robert Pirsig", "by": S, "note": "Ranks value by complexity and agency; Salim thinks people will say in a thousand years that he figured it out"},
    {"kind": "book", "name": "Zen and the Art of Motorcycle Maintenance, by Robert Pirsig", "by": S, "note": "Quality as something you recognize but must leave undefined"},
    {"kind": "book", "name": "Creative Visualization, by Shakti Gawain", "by": S, "note": "Hold a picture of the outcome without being attached to it"},
    {"kind": "book", "name": "The Diamond Age, by Neal Stephenson", "by": A, "note": "Mentioned with Eric Drexler for rod logic, mechanical computers at atomic scale"},
    {"kind": "person", "name": "Ralph Merkle", "by": S, "note": "Told Salim that thermodynamically reversible computing with molecular bonds was about a decade away"},
    {"kind": "person", "name": "Donald Hoffman", "by": P, "note": "Evolution favors perceptions that help survival, not truth"},
    {"kind": "person", "name": "Ian Stevenson, University of Virginia", "by": S, "note": "Case research on reincarnation"},
    {"kind": "person", "name": "John Hagel", "by": S, "note": "Working with Salim on a structure to measure luck"},
    {"kind": "person", "name": "Steven Kotler", "by": P, "note": "Peter's co-author, whose field is flow"},
    {"kind": "show", "name": "The Telepathy Tapes", "by": S, "note": "Podcast on non-verbal autistic children said to communicate telepathically"},
]

OTHER_NEWS = [
    {"icon": "🧊", "title": "Cryonics: Alex urges anyone given a year to live to get an **Alcor** membership. He puts reversible cryopreservation a few years out, citing progress in vitrification at groups like 21st Century Medicine. About 170,000 people die a day; members number in the low thousands.", "tag": "Health"},
    {"icon": "🩸", "title": "Longevity: Peter takes about 80 supplements and medicines, tests his blood roughly monthly, sees numbers move and often feels no different. The Healthspan XPRIZE therefore scores **function**: strength, immunity and memory. He expects modelling of how these products interact in two to three years.", "tag": "Health"},
    {"icon": "🌙", "title": "Overwhelm: Dave says that since Astra his agents return **10 to 100 brilliant insights a night**, and each takes about a day to understand. Translating AI ideas for humans is a job worth specializing in. The Navier-Stokes solution is about 300 pages, checked in Lean, and nobody has their head around it yet.", "tag": "AI"},
    {"icon": "⛰️", "title": "Alex: after the flop drop, generalized Riemann and Anthropic's hints of one definition behind major number theory problems, people just ask what's next, an epistemic hedonic treadmill. The singularity is an **optical illusion**: a cliff from afar, foothills up close.", "tag": "AI"},
    {"icon": "💸", "title": "Emad: breakthroughs may need little compute. He puts the slop drop at about $2,000 a problem and Navier-Stokes at a thousand human years of work.", "tag": "AI"},
    {"icon": "⏳", "title": "Waitflation: with intelligence per dollar getting 40X cheaper a year, Alex notes the temptation to sit on a beach until problems solve themselves. Peter calls that a terrible play.", "tag": "AI"},
    {"icon": "🏆", "title": "XPRIZEs in the works: two-way communication with wild animals, and a $5M-funded search for **habitable worlds** in telescope data. About 6,000 exoplanets are known, none thought habitable; the Roman telescope expects 100,000 more. Peter also wants prizes for nanotechnology (he has talked with Neil Gershenfeld) and mind uploads.", "tag": "Science"},
    {"icon": "🚀", "title": "Scale: Dave reckons a billion dollars of effort in 2029-30 buys 10,000 times more AI, equal to $10 trillion of work today. Peter pitched Elon Musk ten $1 billion prizes; Musk said he would rather give his wealth to America.", "tag": "Science"},
    {"icon": "🌍", "title": "Prize wish list: Salim wants a digital twin of the world for climate and ecosystems, Peter an hour's warning of earthquakes, Alex a real-time ocean floor map, and Emad a prize for human **flow**. Alex says markets already pay for earthquake and society prediction.", "tag": "Science"},
    {"icon": "🎣", "title": "In an earlier ocean-mapping XPRIZE funded by Wendy and Eric Schmidt, a Greek fisherman seized a team's robot and sent a ransom note. They paid a small sum and swapped it at sea.", "tag": "Culture"},
    {"icon": "🌀", "title": "Meaning of life, per Salim after about 54 late-night sessions (the last online one ran 6.5 hours): **growth**. Your soul tries to express itself through the subconscious and conscious layers. Messi and Tiger Woods show it breaking through in one area of life; the subconscious is there to shield the soul from trauma.", "tag": "Mindset"},
    {"icon": "🔭", "title": "Souls and evidence: Alex teases Salim for a game without pre-registered hypotheses. Salim wants the mechanism found and made testable, with AI's help. If the spectrum were 3,000 miles wide, he says, human eyes would see 1 mile of it.", "tag": "Science"},
    {"icon": "⚖️", "title": "Alex wants a political philosophy for AIs, uploads, uplifted animals, aliens and nations, working title **fractal libertarianism**. He links it to wild animal suffering: helping weaker minds may be how we can expect help from stronger ones.", "tag": "AI ethics"},
    {"icon": "🇬🇧", "title": "UK politics runs on small money, Emad says: the biggest donation ever was 36 million over five years, from his college roommate **Ben Delo**. He adds that British schools give the Empire one or two lessons, far less than Henry VIII and his wives.", "tag": "Politics"},
    {"icon": "🎓", "title": "Peter's one focus for the next five to 10 years would be reinventing education **next to the school system**, without asking permission, as Google did to libraries.", "tag": "Education"},
    {"icon": "🎙️", "title": "Dave says Fable and Astra still explain the meaning of a week's news far worse than the people on this podcast.", "tag": "AI"},
]

GLOSSARY = [
    {"term": "P(doom)", "def": "A person's estimate of the chance that AI ends in catastrophe for humanity."},
    {"term": "RSI", "def": "Recursive self-improvement: AI helping to build better AI."},
    {"term": "Münchhausen's trilemma", "def": "Every justification ends in dogma, a circle or an infinite chain of reasons; named after the baron who pulled himself from a swamp by his own hair."},
    {"term": "Dennard scaling", "def": "The old rule that smaller transistors could run faster at the same power density; it ended in the early 2000s."},
    {"term": "HBM", "def": "High-bandwidth memory, stacked next to or on top of logic so data moves faster."},
    {"term": "Rod logic", "def": "Mechanical computing at atomic scale, like a tiny Babbage engine."},
    {"term": "MZI", "def": "Mach-Zehnder interferometer, a device that uses light interference to put signals on fiber optic cables."},
    {"term": "Tall poppy syndrome", "def": "A culture that cuts down people who stand out or get rich."},
    {"term": "Goodhart's law", "def": "When a measure becomes the target, it stops being a good measure; Salim's worry about longevity biomarkers."},
    {"term": "Galactic zoo hypothesis", "def": "The idea that other intelligences know about humanity and watch without making contact."},
]

PLAYBOOK = [
    {"name": "Hack a big company's immune system", "when": "10 weeks (16 in the public sector)", "steps": ["Expect the default answer to a disruptive idea to be no", "Work on the culture first, over a fixed 10-week engagement", "Switch the default to yes before scaling new ideas"]},
    {"name": "Find out which supplement works", "when": "when you take many at once", "steps": ["Stop everything", "Begin one supplement, medicine or therapy at a time", "Judge it by function: strength, sleep, clarity, memory", "Layer on the next one"]},
    {"name": "Ask an AI how an MZI laser works", "ai": "everyday", "kind": "tip", "what": "Dave's half-hour exercise: have your AI engine explain how signals get onto fiber optic cables, to see where computing is heading.", "tool": "Any AI assistant", "who": D, "theme": "compute"},
    {"name": "Send all your health devices to one agent", "ai": "everyday", "kind": "workflow", "what": "Peter's agent Skippy pulls in his health data so he can look for links between therapies and how he functions; he says it is not there yet.", "steps": ["Connect scale, blood pressure cuff and watch to one agent", "Let it collect data over time", "Ask which therapies line up with better function"], "tool": "Skippy (Peter's own agent)", "who": P, "theme": None},
]
