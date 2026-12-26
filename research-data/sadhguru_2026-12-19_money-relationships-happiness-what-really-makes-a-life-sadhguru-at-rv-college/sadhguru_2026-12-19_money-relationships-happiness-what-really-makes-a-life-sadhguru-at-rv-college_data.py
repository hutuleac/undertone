def T(id, tags, color, badge, status, title, lead, bullets, quote=None, cite=None, watch=None):
    return dict(id=id, tags=tags, color=color, badge=badge, status=status, title=title, lead=lead, bullets=bullets,
                quote={"text": quote, "cite": cite} if quote else None, watch=watch, names=None)


def R(kind, name, by, note):
    return {"kind": kind, "name": name, "by": by, "note": note}


CLAIMS, RELATIONS, LEADS, OTHER_NEWS, GLOSSARY, PLAYBOOK, HOT_TAKES, REFERENCES = [], [], [], [], [], [], [], []
SG, C = "Sadhguru", "— Sadhguru"
META = {"title": "Money, Relationships & Happiness: What Really Makes a Life? | Sadhguru at RV College", "channel": "Sadhguru",
        "speakers": "Sadhguru (founder of the Isha Foundation), student hosts and audience at RV College, Bengaluru", "date": "2026-12-19",
        "video_url": "https://www.youtube.com/watch?v=9UYcS0Cdiak",
        "thread_line": "7 threads · Sadhguru on screens, gaming and porn · depression and responsibility · a living or a life · financial freedom · leaving India · belief and gurus · right, wrong and war",
        "category": "life", "region": ""}
SNAPSHOT = [
    "Students in Bengaluru question Sadhguru on gaming, porn, depression, money, moving abroad and right and wrong.",
    "One answer runs through all of it: the problem is **compulsiveness**. Being human means choosing consciously.",
    "Every creature makes a living. Making a worthwhile life is the harder job.",
    "Money should free you from daily worries. When it becomes the goal it is a trap.",
    "Going abroad isn't a betrayal of India, but some payback is due.",
    "On depression Sadhguru says to seek solutions and not sympathy, and expects to be attacked for it.",
]
THEMES = [
    T("compulsiveness", ["mindset", "health"], "amber", "Framework", "SCREENS, PORN, GAMES",
      "Sadhguru: the screen isn't the problem, compulsion is",
      "Quit one habit by force and another takes its place. The way out is to feel at ease without needing anything, then to choose.",
      ["The test: sit **three days** with no phone, TV, book or conversation. You will find out how restless your mind is.",
       "The joke behind it: a man apologizes for groping a colleague by saying he quit smoking.",
       "Games are like a lollipop: fine now and then. Life is short, so plan your time or regret it.",
       "In one Western family, sons who had gamed since about 12 needed a physiotherapist for their joints at 23 or 24.",
       "Pleasantness in body, mind, emotions and energy depends on you. Only pleasant surroundings need other people."],
      "The problem is compulsiveness.", C),
    T("depression", ["health", "mindset"], "red", "Contested", "SYMPATHY OR SOLUTION",
      "On depression, Sadhguru says take responsibility first",
      "A student says his videos are used against a friend with clinical depression. Sadhguru answers that owning the problem is the first step out.",
      ["The mind is like a **sharp knife**: hold it by the blade and it cuts you. Mental suffering is your own intelligence turned against you.",
       "Sympathy helps for a moment. After that, what counts is getting the person back on their feet.",
       "Outside help can be needed, as with an injured leg, but the aim is still to stand.",
       "He puts stress, anger and anxiety on the same scale and objects to calling them normal.",
       "The student's point stands beside this: relatives forward such clips to someone who is ill. Sadhguru suggests filters and says they shouldn't be sent to depressed people."],
      "Do you want sympathy or do you want a solution?", C,
      "This is a spiritual teacher's view, not medical advice. Clinical depression is an illness with established treatment, and nobody should stop medication on the strength of a talk. The claims that thousands left medication, and that BDNF rose 70% in six weeks, are Sadhguru's, about Isha's own programs."),
    T("living-or-life", ["career", "mindset"], "green", "Personal story", "IF HE WERE 20 TODAY",
      "Drop the wish to live like others and earning a living gets easy",
      "Asked how to start out in an expensive city, Sadhguru separates earning a living, which every insect does, from making a life.",
      ["After school he refused medicine and engineering and spent a **year in the Mysore university library**, from opening to closing, reading everything from Homer to Popular Mechanics.",
       "He could live on two or three rupees a day, and cycled and rode across India.",
       "The pressure on students comes from family prestige and what relatives will think.",
       "Pay attention to everything without wanting something from it. Attention is like light: it shows what is there, not what you like.",
       "His closing advice: do whatever you want, but do it well.",
       "His long joke makes the same point: a couple put off their dream trip for 50 years, until it was too late."],
      "Do you want to earn a living or do you want to make a life out of this?", C),
    T("financial-freedom", ["finance", "mindset"], "green", "Principle", "MONEY AS AN ARRANGEMENT",
      "Money buys freedom from worry; as a goal it is a trap",
      "Arrange food, shelter and clothes so you can stop thinking about them. Then use the freedom to create something.",
      ["Freedom is the highest goal in Indian tradition, under the names **Mukti** or Moksha. Don't tie it only to finance.",
       "In rich America, he says, if Jesus came back and said follow me, people couldn't: the bank holds the loans for 40 or 50 years.",
       "He says about 30% of Indians once chose to own nothing, as the Buddha did for almost eight years.",
       "Women do need financial freedom, because lacking it has led to exploitation. The deeper aim is a society where nobody wants to exploit the weaker."],
      "Freedom is the highest goal", C),
    T("leaving-india", ["policy", "career"], "amber", "Opinion", "LOYALTY DOESN'T PAY EMIS",
      "Leaving India is no betrayal, but you owe something back",
      "A student whose father works in Oman asks if going abroad is disloyal. Sadhguru calls people the country's biggest product.",
      ["At independence in 1947 life expectancy was 28 years; it is now 73, by his figures.",
       "He says India went from 33% of world exports some 225 years ago to **2.7%** in 1947. It then educated people faster than it could employ them.",
       "Indians abroad send back nearly $250 billion a year, he says, more than any other nation receives.",
       "India has 4% of the world's land and 17.4% of its people.",
       "Tuition doesn't cover what the nation spends on you, so pay back with money, work or something you build."],
      "The one thing we must export is people.", C),
    T("belief-guru", ["mindset"], "amber", "Principle", "WILL ISHA MAKE HIM A GOD?",
      "Don't look up to anyone, Sadhguru says, including him",
      "A student fears Isha will worship him after his death. He answers that truth should be the authority, never the reverse.",
      ["You **know** you have two hands; you believe in God. Atheists and theists both believe something they don't know.",
       "He calls Isha's work a move from **Religion to responsibility**: from someone up there to you, here.",
       "Saying I do not know keeps you humble and keeps you looking.",
       "A teaching is a tool, like a screwdriver. Judge it by whether it works, not by who gave it.",
       "Followers of other teachers had only memory to go on. His words are on video, so they can't be twisted, he says.",
       "He told his daughter never to look up to anybody and never to look down on anyone. Seeing things as they are makes life easier.",
       "He admits the crowd came for a famous name: people need a stage and a microphone before they listen.",
       "On who we are, he gives no answer, because believing one changes nothing."],
      "Never look up to anybody.", C),
    T("right-wrong", ["geopolitics", "mindset"], "amber", "Opinion", "PIRATES, EMPERORS, WAR",
      "Ask whether it makes sense, not whether you are right",
      "Both sides in a fight believe they are right. Sadhguru wants a different test: does this bring well-being to me and those around me?",
      ["Pirates looted and emperors looted. **All loot is wrong**.",
       "Asked to choose between Iran and America, or Russia and Ukraine, he refuses: war itself is what's wrong.",
       "People who feel divinely approved have done the worst things.",
       "He says the nuclear powers could destroy the planet 350 times over.",
       "Armies are still needed in the world we have made, and citizens may have to fight. They needn't believe it is glorious."],
      "Not who is wrong. War is wrong.", C),
]
for t in THEMES:
    t["part"] = {"compulsiveness": "Part I · The mind", "living-or-life": "Part II · Work and money", "belief-guru": "Part III · Belief and conflict"}.get(t["id"])
    if not t["part"]:
        del t["part"]
TAKEAWAYS = [
    {"icon": "📵", "tag": "Attention", "title": "Spend one evening without phone, screen or book, and note what your mind reaches for"},
    {"icon": "🧭", "tag": "Careers", "title": "List what you want only because others have it, and drop one item"},
    {"icon": "🏠", "tag": "Money", "title": "Work out what covers your basics, and what you'd create once they are covered"},
    {"icon": "🤝", "tag": "Support", "title": "When someone is struggling, offer comfort first, then help them reach proper care"},
    {"icon": "⚖️", "tag": "Conflict", "title": "In your next argument, ask what would help both sides instead of who is right"},
]
HOT_TAKES = [
    {"take": "Not who is wrong. War is wrong.", "cite": C, "theme": "right-wrong", "why": "refuses sides"},
    {"take": "Making a living, every insect, worm, animal, bird are making a living without too much fuss, isn't it?", "cite": C, "theme": "living-or-life", "why": "dismisses a common worry"},
    {"take": "You must look at me for what I am.", "cite": C, "theme": "belief-guru", "why": "from a guru"},
    {"take": "I want people to seek solutions, not sympathy", "cite": C, "theme": "depression", "why": "expects backlash"},
]
REFERENCES = [
    R("tool", "Miracle of Mind", SG, "Isha's seven-minute daily meditation, which students tried before the talk."),
    R("person", "Mitt Romney", SG, "Opens the story about where Jesus would return."),
]
PLAYBOOK = [
    {"name": "Three days with yourself", "when": "you suspect a compulsion",
     "steps": ["Keep three days free.", "Eat well and sleep at night.", "No phone, TV, reading or talking; just sit, awake.", "Watch what your mind does. With time, he says, it also untangles itself."]},
    {"name": "Step back from body and mind", "when": "a few minutes a day",
     "steps": ["Sit still for about seven minutes.", "Notice the body here and the thoughts there.", "Treat yourself as slightly apart from both.", "Practice until you can keep that distance with your eyes open."]},
]
OTHER_NEWS = [
    {"icon": "🧩", "tag": "Relationships", "title": "On losing a friend: your personality is a **collage** of people and experiences, mostly put together without noticing. See that, and you can choose how to be."},
    {"icon": "👧", "tag": "Parenting", "title": "Sadhguru's daughter traveled with him from three and a half months old and could name **600 friends** by four and a half, nearly all adults. That is why he then chose a school."},
]
GLOSSARY = [
    {"term": "Mukti or Moksha", "def": "Liberation, the highest aim in Indian spiritual tradition."},
    {"term": "EMI", "def": "Equated monthly installment: the regular payment on a loan in India."},
    {"term": "ISKCON", "def": "The Hare Krishna movement, which a student cites as a founder being revered."},
    {"term": "Adiyogi", "def": "The first yogi, Shiva; Isha built a giant statue of him in 2017."},
    {"term": "BDNF", "def": "A protein that supports brain cells."},
]
