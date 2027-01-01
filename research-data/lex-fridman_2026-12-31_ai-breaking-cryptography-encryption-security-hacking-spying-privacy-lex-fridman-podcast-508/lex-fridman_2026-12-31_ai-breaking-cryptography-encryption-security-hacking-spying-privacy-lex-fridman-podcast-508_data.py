B = "Bruce Schneier"
META = {
    "title": "AI Breaking Cryptography, Encryption, Security, Hacking, Spying & Privacy | Lex Fridman Podcast #508",
    "channel": "Lex Fridman",
    "speakers": "Bruce Schneier, Lex Fridman",
    "date": "2026-12-31",
    "video_url": "https://www.youtube.com/watch?v=NljjYWP_4g0",
    "thread_line": "8 threads · AI against encryption (P-256, RSA) · post-quantum keys and Bitcoin · Microsoft's patch flood · NSA secrets · backdoors · AI mass spying · hacking tax and democracy · passwords and security theater",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "Schneier expects **new AI-found attacks on every public-key system in 2027**, and expects longer keys to be the answer rather than the math collapsing.",
    "Adding 10 bits to a 128-bit key slows encryption by about 8% and makes it roughly 1,000 times harder to break. That gap favors the defender.",
    "Microsoft's monthly patches went from 50-100 fixes a year ago to about 1,500 in November, because AI now finds the bugs.",
    "**Short term a mess, long term a win for defense:** attackers adopt new tools faster, but a fixed bug stays fixed.",
    "AI labs cannot keep a cryptographic discovery from foreign intelligence services, so he assumes it leaks within minutes.",
    "AI turns mass surveillance (who you call) into **mass spying** (what you said).",
    "Tax codes and laws have exploitable bugs too, and AI could find them far faster than parliaments can patch them.",
    "His worry about AI is a few angry people with far more power, not the AI acting alone.",
]

THEMES = [
    {
        "id": "math-vs-muddle", "tags": ["software", "policy"], "color": "amber", "badge": "Expert forecast",
        "status": "P-256 RESULT PUBLISHED LAST WEEK, NOT YET PRACTICAL",
        "title": "AI will dent public-key encryption, but bigger keys should hold",
        "lead": "Schneier puts 100% odds on new attacks against RSA, elliptic curves and lattices in 2027, and doubts they will break the keys in use.",
        "bullets": [
            "**Defender's advantage:** going from a 128-bit to a 138-bit key slows encryption by about 8% and multiplies the attacker's work by about 1,000.",
            "He quotes British cryptographer **Ian Cassels**: cryptography is a mix of math and muddle. AES, which encrypts bulk data, is mostly scrambling, so better math barely helps an attacker.",
            "RSA and elliptic curves are **mostly math**, so a breakthrough hurts them more. He would still be very surprised to lose public-key cryptography altogether.",
            "He trusts factoring (RSA) more than **elliptic curves**, which he has always been suspicious of because their selling point was getting by with shorter keys.",
            "Last week two human cryptographers using AI published a new result on **P-256**. A very large constant in the calculation keeps it impractical.",
            "Security is never proven, only unbroken so far. That is why designers build in margins such as four times the age of the universe, and why every break teaches them something.",
            "**Algorithms get replaced all the time:** DES gave way to IDEA and AES, and MD4 to MD5, SHA-1 and SHA-256.",
        ],
        "quote": {"text": "What we say is I can't break it and all those other smart people over there can't break it either.", "cite": "— Bruce Schneier"},
        "watch": "Schneier says nobody has recommended P-256 for a couple of years. Fridman answers that a huge amount of software still runs on it, and reads out a December 5 statement in which Anthropic and OpenAI say unreleased models found weaknesses in the underlying mathematics. He also cites prediction markets at about 70% that 256-bit elliptic curves get broken within a year.",
        "names": None,
    },
    {
        "id": "quantum-bitcoin", "tags": ["crypto", "software"], "color": "amber", "badge": "Recommendation",
        "status": "UPGRADE BEFORE IT IS AN EMERGENCY",
        "title": "Post-quantum keys will need replacing too, and Bitcoin should upgrade now",
        "lead": "He expects the new quantum-safe standards to fall at today's settings, and calls Bitcoin's 256-bit curve \"on the edge\".",
        "bullets": [
            "**Bitcoin** uses its own 256-bit elliptic curve, secp256k1, no larger than the one everyone else uses. Schneier would move to a larger curve immediately if he could.",
            "Coin owners have to act for a migration to work. Dormant coins are the weak spot: if signatures can be forged, they can be stolen. Fridman names Satoshi's as the example.",
            "**Lattice systems** are old but were little used and little studied, so AI has more easy finds there. Anthropic already had one result against a post-quantum algorithm a couple of weeks ago.",
            "Quantum computers exist only as toys. He does not know if a working one is hard like landing on the Moon or hard like landing on the surface of the Sun.",
            "The change is happening early because **Peter Shor** showed in the 1990s that such a machine would make factoring easy. The aim is to keep the math ahead of the physics.",
            "RSA keys went from 512 bits to 768, 1024 and 2048. With faster attacks, the next step may need to be **four or eight times larger**, so nobody has to switch again in six months.",
            "**Upgrades are the real bottleneck:** Microsoft took a decade to remove MD5 from its software. Fridman adds that South Korea is still planning on something like five years.",
        ],
        "quote": {"text": "We like changing our algorithms when there's no emergency.", "cite": "— Bruce Schneier"},
        "watch": "On Bitcoin he does not predict a break: maybe the curve stands, maybe it won't. He presumes its users will find a way, because there is too much value to let it die.",
        "names": [{"name": "Bitcoin (BTC)", "blurb": "Its 256-bit curve is on the edge. He would upgrade it immediately, and sees paths for migration.", "who": B, "stance": "UNCERTAIN", "conviction": None, "horizon": None}],
    },
    {
        "id": "patch-flood", "tags": ["software", "dev-workflow"], "color": "amber", "badge": "Short-term mess, long-term win",
        "status": "ABOUT 1,500 WINDOWS FIXES IN NOVEMBER",
        "title": "AI breaks the ship-now, patch-later way of making software",
        "lead": "Microsoft's monthly fixes jumped from 50-100 to about 1,500 in a year, while attackers turn a patch into an exploit in minutes.",
        "bullets": [
            "Reverse engineering an attack from a patch used to take **weeks or months**. At minutes, patching stops working as the main defense, and bugs have to be caught before release.",
            "**The number to watch is Patch Tuesday:** about 1,200 fixes in October and 1,500 in November. If it keeps climbing, bugs are plentiful. If it tails off, they are sparse and software can really get safer.",
            "He expects that answer within a year or two, plus AI studies of Windows 95 and Windows NT, and comparisons such as Apple against Microsoft or Linux against Windows.",
            "Defenders gain most over time: an attacker uses a bug for a while, but once Microsoft fixes it, **it is gone for good**.",
            "**Self-healing software:** he points to Jacob Sansbury, CEO of the gaming company Spawn, who has AI change a live game while people play. A bank or airline could not do that yet.",
            "If an AI agent writes its own spreadsheet and discards it minutes later, its bugs hardly matter. Unique copies also act like genetic diversity, so one flaw (a class break) no longer hits everyone.",
            "Attackers already chain bugs at computer speed. He cites North Korea's **Binance** attack, where the money was also moved and laundered at that pace.",
            "The recent outages at Microsoft, the FAA and some banks were unrelated, he says. They do fit a pattern of everything being updated faster and running close to the edge.",
        ],
        "quote": {"text": "I think the endgame is the defense has a huge advantage here, but the interim is going to be an absolute mess because the attackers are more nimble.", "cite": "— Bruce Schneier"},
        "watch": "The defender's edge partly depends on AI labs giving their best models to software makers first, as Anthropic and OpenAI do today. Fridman doubts that software can ever ship without vulnerabilities.",
        "names": None,
    },
    {
        "id": "nsa-secrets", "tags": ["geopolitics", "policy"], "color": "red", "badge": "Real problem",
        "status": "FOUR OF EIGHT NSA FLAWS STAYED SECRET UNTIL LEAKED",
        "title": "Secret flaws do not stay secret, for the NSA or for AI labs",
        "lead": "Half of eight hoarded NSA hacking flaws were found by others within about five years, and Anthropic has even less chance of keeping one.",
        "bullets": [
            "**AI labs:** he assumes that anything Anthropic discovers is known to several intelligence agencies within minutes. He asks who believes the Chinese military isn't already in its networks.",
            "The NSA has two jobs, spying on others and protecting US systems. For each flaw it must choose between using it and getting it fixed, under the **vulnerabilities equities process**.",
            "Its excuse for keeping flaws is called **NOBUS**, short for nobody but us. Schneier says it is largely untrue.",
            "**The evidence:** the Shadow Brokers leaked NSA tools in 2017. Of eight flaws from 2012-2013, three had been found independently, one was found in use by criminals, and four were still secret.",
            "One of them, **EternalBlue**, went on to power the WannaCry and NotPetya attacks even after Microsoft had issued the patch.",
            "**Harvest now, decrypt later:** agencies store encrypted data to read in future, and many assumed that was the purpose of the NSA's Utah data center. The CIA's spy names may need 80 years of secrecy.",
            "The NSA did decrypt old Soviet messages, because Moscow was short of money and reused its one-time pads.",
            "He thinks history will call **Edward Snowden** a hero. Snowden used to join his Harvard class by video, and Schneier then stayed an hour to say where he thought Snowden was not being honest.",
        ],
        "quote": {"text": "Anthropic versus, I don't know, the Russian intelligence service. Totally not a fair fight.", "cite": "— Bruce Schneier"},
        "watch": "The NSA's own account is that laws, judges and executive orders constrain it, and that it puts defense first. Schneier argues openly for the defense side. That the Shadow Brokers were a Russian front is a belief, he says, without proof.",
        "names": None,
    },
    {
        "id": "backdoors", "tags": ["geopolitics", "software"], "color": "red", "badge": "Real problem",
        "status": "AI MAY SOON REVEAL HOW MANY EXIST",
        "title": "Backdoors: someone else always finds the secret way in",
        "lead": "Schneier says a deliberate flaw in a chip, a library or a fighter jet weakens everyone, because its owner won't stay the only one who knows.",
        "bullets": [
            "The NSA designed a random number generator, **Dual_EC**, that became a US federal standard through NIST. Cryptographers proved a backdoor was possible, but nobody can prove whether it is there.",
            "**In chips it can be undetectable:** a factory can add an extra layer and tell nobody.",
            "The fear about **Huawei** equipment was presented as eavesdropping, but he sees the real risk as a remote off switch. Canada now has the same worry about fighter jets it is buying from the US.",
            "The **XZ** backdoor in a small Linux library came from befriending a lone developer. Others turned up in Juniper firewalls and Cisco routers, and often nobody knows who planted them.",
            "Employees are another route: two at Twitter were charged with spying for Saudi Arabia.",
            "**The internet itself is tougher than it looks.** It routes around hardware damage, so taking it down would need a software attack, and he guesses it would not last long.",
        ],
        "quote": {"text": "why do you think you're the only one who knows about this", "cite": "— Bruce Schneier"},
        "watch": "Nobody knows how many backdoors exist. He expects AI to find many of them.",
        "names": None,
    },
    {
        "id": "mass-spying", "tags": ["policy", "geopolitics"], "color": "red", "badge": "Warning",
        "status": "FROM WHO YOU CALLED TO WHAT YOU SAID",
        "title": "AI makes it possible to listen to everyone, and that freezes social progress",
        "lead": "Phones already track everyone. What AI adds is understanding every conversation, which used to need a human listener for each call.",
        "bullets": [
            "**Surveillance became spying:** the internet made it possible to follow every car. AI makes it possible to listen to every call and send a summary to an official.",
            "**Privacy lets societies change.** Gay marriage and marijuana went from illegal and immoral to accepted because some people could try first. Arrest the first ones and that change never happens.",
            "People who feel watched conform, and then nobody knows what anyone else really thinks. He says these **chilling effects** are documented.",
            "The NSA realized it did not have to spy on everybody, since companies already did. The Snowden papers showed how much it copies from them, and he uses Verizon's call records as the example.",
            "He accepts targeted surveillance with a warrant. Watching everyone, now also through Flock cameras, cars and smart devices, he calls unconstitutional and wrong.",
            "**Cookies started out useful:** they let a shopping cart survive between pages. Ads embedded by companies like Google turned them into a way to follow people across sites.",
            "Advertising used to follow the place, such as literary products in the New Yorker. Now it follows the person, and each ad slot is auctioned in real time.",
        ],
        "quote": {"text": "So privacy is necessary for social progress. And I think that is the most important value.", "cite": "— Bruce Schneier"},
        "watch": None,
        "names": None,
    },
    {
        "id": "hacking-rules", "tags": ["policy", "finance"], "color": "gray", "badge": "Framework",
        "status": "A RESEARCHER IS ALREADY TESTING TAX CODE",
        "title": "Tax codes and democracies have bugs, and AI will find them too",
        "lead": "A UK researcher is checking tax law with the proof system Lean. Schneier fears banks will find loopholes faster than laws can close them.",
        "bullets": [
            "**Laws work like code:** loopholes are the vulnerabilities, tax avoidance strategies are the exploits, and accountants and attorneys are the hackers.",
            "**Scale is the danger.** A person who finds a loophole saves a few thousand dollars, while a big bank saves billions for its clients. Done at AI speed, that could destabilize taxation.",
            "Microsoft can fix 1,500 bugs in a month. The **carried interest** loophole has survived for decades because it has a lobby, and Apple and Google long used the double Irish with a Dutch sandwich.",
            "**Old hacks of the rules:** Cato's filibuster in ancient Rome, gerrymandering in Massachusetts, the curved hockey stick, and a six-wheeled Formula 1 car the rule book had not forbidden.",
            "He sees democracy as an **information system** built with mid-1700s technology, when cooperation was expensive and competition cheap. Today it is the reverse.",
            "He imagines personal avatars trained on each voter's views debating in a virtual congress. He also thinks getting there from here is impossible.",
            "**His test for any technology** is whether it spreads power. AI that lifts average lawyers is good, and AI that only lifts the best is bad. It helps average customer service agents most, but top programmers most.",
            "**A favorite clever fix:** a free purchase if you don't get a receipt makes the customer watch the cashier for the owner. Taiwan, he thinks, makes receipts lottery tickets. A bounty on rat tails just gets people breeding rats.",
        ],
        "quote": {"text": "There's never a lobby for keeping a Windows vulnerability open.", "cite": "— Bruce Schneier"},
        "watch": "How many loopholes an AI would find is unknown. He says it could be one or a thousand.",
        "names": None,
    },
    {
        "id": "people-security", "tags": ["mindset", "career"], "color": "green", "badge": "Recommendation",
        "status": "THE WEAKEST LINK IS STILL US",
        "title": "Most break-ins start with a stolen login, so protect email and passwords first",
        "lead": "Even the NSA's former chief hacker said they mostly steal credentials. Nobody can remember a password strong enough for today's computers.",
        "bullets": [
            "**Rob Joyce**, then the NSA's chief hacker, told a Usenix conference that they tend to steal credentials rather than use software flaws. It is easier and leaves less trace.",
            "**Email is the master key**, because so many sites let you in by sending a message there. Fridman describes a friend whose Gmail was hacked and used for blackmail.",
            "Use a password manager plus two-factor login. For the few passwords you must remember, he prefers a sentence turned into letters over the four random words of the XKCD cartoon.",
            "**Security theater**, a term he coined after September 11, means measures that look good and do nothing, such as National Guard troops in airports whose guns had no bullets.",
            "He later softened. Hospital bracelets (RFID) against baby snatching stop something that almost never happens, but they calm new mothers, so feeling matches reality.",
            "He debated the liquid ban with Kip Hawley, then head of the TSA. A seized bottle costs an attacker nothing, so they can **keep trying** until one gets through.",
            "**Plan for communications to fail.** When North Korea hit Sony, staff had no email or chat, bought extra phones and worked from post-it notes.",
        ],
        "quote": {"text": "Humans are the weakest link and protecting against either malicious or just forgetful and sloppy humans turn out to be very very hard.", "cite": "— Bruce Schneier"},
        "watch": "Password Safe, the password manager he mentions, is his own.",
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "🔑", "tag": "Security", "title": "Lock down your email account first, since most other logins can be reset through it."},
    {"icon": "🧮", "tag": "Cryptography", "title": "List where your systems still use P-256 or older RSA keys, and make the algorithm easy to swap."},
    {"icon": "📈", "tag": "Software", "title": "Track the number of fixes in each Patch Tuesday. A falling count means software is really getting safer."},
    {"icon": "🗄️", "tag": "Privacy", "title": "Give data that must stay secret for decades extra-strong encryption today, because it may already be stored by someone."},
    {"icon": "📞", "tag": "Resilience", "title": "Set up a way to reach your team that does not depend on company email or chat."},
    {"icon": "🌊", "tag": "Careers", "title": "Pursue what you enjoy and keep using the newest AI tools, since job titles can appear and vanish within months."},
]

HOT_TAKES = [
    {"take": "I've always been suspicious of them", "cite": "— Bruce Schneier, on elliptic curves", "theme": "math-vs-muddle", "why": "against the dominant standard"},
    {"take": "were I designing that system, I would not use that curve today.", "cite": "— Bruce Schneier, on Bitcoin", "theme": "quantum-bitcoin", "why": "direct criticism of Bitcoin's design"},
    {"take": "there's just no way a commercial company without militarygrade security is going to keep that information secure from the top dozen countries in the world.", "cite": "— Bruce Schneier, on AI labs", "theme": "nsa-secrets", "why": "calls out Anthropic and OpenAI"},
    {"take": "the real answer is nothing constrains them.", "cite": "— Bruce Schneier, on the NSA", "theme": "nsa-secrets", "why": "contested by the NSA"},
    {"take": "The modern constitutional democracy is the best form of government mid700s technology can invent.", "cite": "— Bruce Schneier (the 1700s)", "theme": "hacking-rules", "why": "provocative"},
    {"take": "I am not a a doomer. I think that's a lot of projection.", "cite": "— Bruce Schneier, on AI risk", "theme": None, "why": "dismisses AI doom"},
]

CLAIMS = [
    {"who": B, "claim": "New attack results will appear against all the main public-key algorithms", "metric": "probability", "target": "100%", "by": "2027", "condition": None, "entity": None, "theme": "math-vs-muddle"},
    {"who": "Prediction markets (cited by Lex Fridman)", "claim": "256-bit elliptic curves get broken", "metric": "probability", "target": "about 70%", "by": "2027", "condition": None, "entity": None, "theme": "math-vs-muddle"},
    {"who": B, "claim": "The new post-quantum algorithms will fall at the parameters used today", "metric": "post-quantum standards", "target": "broken at current parameters", "by": None, "condition": None, "entity": None, "theme": "quantum-bitcoin"},
    {"who": B, "claim": "Patch counts will show whether software vulnerabilities are sparse or plentiful", "metric": "Microsoft Patch Tuesday fixes", "target": "rising or tailing off", "by": "1-2 years", "condition": None, "entity": "Microsoft (MSFT)", "theme": "patch-flood"},
    {"who": B, "claim": "Researchers will use AI to hunt for vulnerabilities in old systems such as Windows 95", "metric": None, "target": None, "by": "about a year", "condition": None, "entity": "Microsoft (MSFT)", "theme": "patch-flood"},
    {"who": B, "claim": "Cyber attacks become much more sophisticated, and defenses improve equally", "metric": None, "target": None, "by": "2027", "condition": None, "entity": None, "theme": "patch-flood"},
]

RELATIONS = []
LEADS = []

REFERENCES = [
    {"kind": "book", "name": "Applied Cryptography", "by": B, "note": "His classic 1993 book. He says the key lengths it recommended no longer hold."},
    {"kind": "book", "name": "A Hacker's Mind", "by": B, "note": "His book on hacking tax codes, laws and other rule systems."},
    {"kind": "article", "name": "Jacob Sansbury's essay on building Spawn", "by": B, "note": "Shows AI changing a live game while people play it."},
    {"kind": "person", "name": "Ian Cassels", "by": B, "note": "British cryptographer behind the line that cryptography is a mix of math and muddle."},
    {"kind": "person", "name": "Rob Joyce", "by": B, "note": "Former NSA chief hacker, whose Usenix talk said stealing credentials beats exploiting software."},
    {"kind": "person", "name": "Nick Bostrom", "by": B, "note": "For the idea that technology may let a few people do unlimited damage."},
    {"kind": "tool", "name": "Lean", "by": B, "note": "Mathematical proof language that a UK researcher is using to check tax codes for loopholes."},
    {"kind": "tool", "name": "Password Safe", "by": B, "note": "His own password manager."},
    {"kind": "tool", "name": "Google Authenticator", "by": B, "note": "A good standard way to do two-factor login."},
    {"kind": "article", "name": "XKCD password cartoon", "by": B, "note": "Four random words as a password. He prefers his sentence method."},
    {"kind": "study", "name": "Diffie and Hellman's 1976 paper", "by": "Lex Fridman", "note": "Introduced public-key cryptography. He closes with its line about the brink of a revolution."},
]

OTHER_NEWS = [
    {"icon": "⚠️", "tag": "AI risk", "title": "**Ten angry people:** AI raises the damage a small group can do before being stopped, with bioweapons his main fear. He wonders if that explains the Fermi paradox, the absence of alien civilizations."},
    {"icon": "🏭", "tag": "History", "title": "He compares AI with the industrial revolution, which let us use calories outside our bodies. AI does the same for thinking, and like the printing press it will bring turmoil first."},
    {"icon": "📐", "tag": "AI", "title": "**Four ways AI can beat people:** speed (spam filtering), scale (Russia's 2016 propaganda, now possible with 100,000 chatbots), scope (linking distant fields of math) and sophistication (more variables at once)."},
    {"icon": "🙂", "tag": "Humans", "title": "AI learned from academic papers, literature, Reddit and 4chan, but never saw face-to-face conversation. He thinks that gap shows. Meaning and the higher needs in Maslow's hierarchy remain human."},
    {"icon": "🎓", "tag": "Careers", "title": "Prompt engineer was a job for about six months, so the skill to build is adapting. Trying ChatGPT once in 2023 does not count as knowing AI."},
    {"icon": "💵", "tag": "Money", "title": "The UK and Canadian governments have told people to keep cash at home. He finds that silly, because banks are good at reliability and at undoing bad transactions."},
    {"icon": "📵", "tag": "Focus", "title": "Schneier is on no social media at all, and says it makes him highly productive."},
]

GLOSSARY = [
    {"term": "Public-key cryptography", "def": "Encryption with one public and one private key, used for logins, signatures and setting up secure connections."},
    {"term": "Symmetric cryptography", "def": "Encryption where both sides share one secret key, used for bulk data. AES is the standard."},
    {"term": "P-256", "def": "A widely deployed 256-bit elliptic curve standard."},
    {"term": "Lattice systems", "def": "An older, more complex family of encryption methods now used to resist quantum computers."},
    {"term": "NOBUS", "def": "Nobody but us: the NSA's belief that only it could find a given flaw."},
    {"term": "Harvest now, decrypt later", "def": "Storing encrypted data today in the hope of reading it once the encryption weakens."},
    {"term": "Security theater", "def": "Measures that make people feel safer without making them safer."},
    {"term": "Pig butchering", "def": "A scam where someone befriends you online and then talks you into a fake investment."},
]

PLAYBOOK = [
    {"name": "Turn a sentence into a strong password", "when": "For the few passwords you must remember, such as the one for your password manager", "steps": [
        "Invent a sentence you will remember, ideally one slightly too embarrassing to write down.",
        "Take the first letter of each word.",
        "Change some letters to symbols and add punctuation, following a rule you can repeat.",
        "Never reuse an example you heard from someone else."]},
    {"name": "Set up your logins", "when": "Once, then for every new account", "steps": [
        "Let a password manager create and store a long random password for each site.",
        "Protect the manager itself with one strong password you remember.",
        "Turn on two-factor login, for example with an authenticator app, or use a passkey where offered."]},
    {"name": "Hunt for vulnerabilities before you release", "ai": "coding", "kind": "tip",
     "what": "Have AI search your code for security holes during development, so you find what an attacker with the same AI would find.",
     "steps": [], "tool": None, "who": B, "theme": "patch-flood"},
]
