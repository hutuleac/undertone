def T(id, tags, color, badge, status, title, lead, bullets, quote=None, cite=None, watch=None):
    return dict(id=id, tags=tags, color=color, badge=badge, status=status, title=title, lead=lead, bullets=bullets,
                quote={"text": quote, "cite": cite} if quote else None, watch=watch, names=None)


def R(kind, name, by, note):
    return {"kind": kind, "name": name, "by": by, "note": note}


CLAIMS, RELATIONS, LEADS, OTHER_NEWS, GLOSSARY, PLAYBOOK, HOT_TAKES, REFERENCES = [], [], [], [], [], [], [], []
DG, JR, KB, NR, SH, MM = "— David Goggins", "— Joe Rogan", "— Kobe Bryant", "— Naval Ravikant", "— Shi Heng Yi", "— Matthew McConaughey"
META = {"title": "The Only 36 Minutes You Need To Do It Alone | Motivation", "channel": "RiseCode",
        "speakers": "Compilation: David Goggins, Joe Rogan, Kobe Bryant, Naval Ravikant, Shi Heng Yi, Matthew McConaughey, Will Smith and others",
        "date": "2026-11-26", "video_url": "https://www.youtube.com/watch?v=qWtRn-6x9aA",
        "thread_line": "6 threads · David Goggins on the missing 1% · Kobe Bryant's training deal · Joe Rogan on the safe path · fear as fuel · Naval Ravikant on desire and status · Shi Heng Yi on discomfort",
        "category": "life", "region": ""}
SNAPSHOT = [
    "A compilation of clips on doing hard things alone. The clips carry no name captions, so lines are credited only where the speaker is clear.",
    "David Goggins went from 300 pounds to trying out for the Navy SEALs in three months, and puts the difference down to the last 1% of effort.",
    "Kobe Bryant treats a training plan as a signed contract: no renegotiating on a hard day.",
    "Joe Rogan warns that the safe path fills up with bills until you can't take a chance any more.",
    "Several speakers want fear kept and used, not removed.",
    "Naval Ravikant gives the calmer view: keep one big desire and let the small ones go.",
]
THEMES = [
    T("one-percent", ["mindset", "health"], "amber", "Personal story", "DAVID GOGGINS",
      "David Goggins lost 106 pounds in three months to try for the SEALs",
      "Goggins thought he was giving 100%. The lesson he drew: most people stop at 99%, and the last 1% decides who they become.",
      ["At 24 he weighed 300 pounds, sprayed for cockroaches for $1,000 a month and had quit Air Force pararescue training.",
       "He asked himself what he would think at 50 about the man he never became, then started calling recruiters.",
       "Running past a graveyard, he wondered how many people there regretted the way they lived.",
       "Self-discipline means the **self** part: stop counting on others to get you through.",
       "It isn't about running 205 miles. The point is to see how far you, personally, can go.",
       "He also admits the limit: without a little flame of your own, no book, his included, will wake you up."],
      "there's a big difference between 99% and 100", DG,
      "It is one person's story told as motivation. Losing that much weight in three months is extreme."),
    T("deal-with-yourself", ["mindset", "health"], "green", "Framework", "KOBE BRYANT AND SHI HENG YI",
      "Kobe Bryant signed a contract with himself and wouldn't renegotiate",
      "Decide the plan once, before it gets hard. Then steady daily practice builds a lead others can't close.",
      ["When his mind started bargaining in the middle of summer training, the answer was no: the deal was already made.",
       "Start at noon and you fit **two sessions** a day. Start at 4 a.m. and you fit four, of two hours each.",
       "By year five or six, he says, rivals can't catch up whatever they do in the summer.",
       "Shi Heng Yi makes the same case for habits: some training every day beats six idle days and one all-out session.",
       "His order of work: see your pattern, drop what no longer helps, then practice the replacement until it sticks.",
       "Will Smith credits work ethic over talent: he works while the other guy sleeps or eats."],
      "I signed that contract with myself.", KB),
    T("safe-path", ["career", "mindset"], "amber", "Cautionary tale", "JOE ROGAN",
      "Joe Rogan: the safe path traps you one bill at a time",
      "Commitments shrink your options, so Rogan says to take the big risk while you are young and have little to lose.",
      ["He could only become who he is by trying at 21, broke, with his cars repossessed. At 51, with three children, a mortgage and a business, it would never work.",
       "People get stuck through **bills and commitments**, and through living on other people's expectations.",
       "Employers set out honey pots, such as retirement and benefits, because replacing people is a nuisance.",
       "Being stuck is a tactical mistake, like a wrong turn on a map. Back up, and avoid positions where you can't.",
       "Study those who took chances and those who didn't. Whoever looks at themselves most closely gets the best result.",
       "Another speaker adds that nobody can tell you what to do with your life. Support tends to come after you start."],
      "most people want to take the safe path", JR),
    T("fear-as-fuel", ["mindset"], "amber", "Counterintuitive take", "SEVERAL SPEAKERS",
      "Use fear as fuel: say it out loud, then act",
      "Matthew McConaughey tries to scare himself once a day. Fear, he argues, creates the need to overcome it.",
      ["Declare the fear instead of denying it. Either you find the courage, or you see it **wasn't worth fighting**.",
       "One speaker calls fear the healthiest thing there is, because without it there would be no motivation.",
       "Another blames laziness on a missing connection to the work, and says to create necessity: set deadlines and remember that illness, job loss or death could come tomorrow.",
       "A third says fear is the main reason people don't live up to their potential, and asks: what are you afraid of?",
       "A famous line about SEAL training: ring the bell and the cold swims end, but if you want to change the world, never ring it."],
      "instead of denying those fears, declare them", MM),
    T("chosen-discomfort", ["health", "mindset"], "green", "Principle", "SHI HENG YI, ROGAN, MCCONAUGHEY",
      "Chosen hardship makes ordinary life easier to handle",
      "Pain you pick, in training or work, teaches you to feel discomfort without changing course, so daily problems shrink.",
      ["Shi Heng Yi translates Shaolin kung fu training as walking through the **valley of pain**: practice until a discomfort fades, then move up a level.",
       "He still feels pain. What changed is that he can observe it and doesn't let it decide for him.",
       "Balance matters: learn to release tension, and to raise it when you get slack.",
       "Rogan says hard physical effort helps the mind even more than the body, because small troubles look bigger to people who never face hardship.",
       "McConaughey says resistance gives form, as gravity does. With only green lights you drive in circles until the fuel runs out.",
       "He warns against inventing trouble. When fame came he tripped himself up on purpose; with any ambition, resistance arrives by itself."],
      "Limitations reveal style.", "— a great artist, quoted by Matthew McConaughey"),
    T("desire-status", ["mindset"], "green", "Framework", "NAVAL RAVIKANT",
      "Naval Ravikant: keep one big desire and let the rest go",
      "Every desire is a deal to be unhappy until you get it, so pick one worth suffering for and drop thousands of small ones.",
      ["When you're unhappy, look for the **unmet desire** underneath. He credits the idea to old Buddhist wisdom.",
       "Status is a ladder: you rise only if someone else falls, so those games are always combative. Creating wealth can leave both sides better off.",
       "Life is a single-player game. Judge everyone on the street and you feel better for an instant, then lonely.",
       "He says he went from miserable to happy before he had money. General advice helps, but each person has to undo their own conditioning.",
       "McConaughey's version of self-regard: he wishes people were more full of themselves, meaning they study themselves, own the failures and also praise the wins."],
      "The world just reflects your own feelings back at you.", NR),
]
TAKEAWAYS = [
    {"icon": "✍️", "tag": "Discipline", "title": "Write one training or work plan for the next month and settle now that you won't reopen it"},
    {"icon": "🗣️", "tag": "Fear", "title": "Say the fear behind one postponed decision out loud, then decide whether it deserves a fight"},
    {"icon": "🧾", "tag": "Careers", "title": "Before adding a fixed monthly cost, check which risk it stops you from taking"},
    {"icon": "🏋️", "tag": "Health", "title": "Do something physically hard a little every day instead of all at once on the weekend"},
    {"icon": "🎯", "tag": "Mindset", "title": "List what you currently want, circle one, and stop being upset about the others"},
]
HOT_TAKES = [
    {"take": "I think fear is the healthiest thing there is right now", "cite": "— speaker not named", "theme": "fear-as-fuel", "why": "contrarian"},
    {"take": "status games are inherently limited", "cite": NR, "theme": "desire-status", "why": "dismissal"},
    {"take": "I wish more people in the world were more full of themselves.", "cite": MM, "theme": "desire-status", "why": "contrarian"},
]
REFERENCES = [
    R("show", "Rocky Balboa", "RiseCode", "The opening speech: what counts is how hard you can get hit and keep moving forward."),
    R("person", "Henry David Thoreau", "Joe Rogan", "Source of one of Rogan's favorite lines, that most men live lives of quiet desperation; Rogan doesn't name him."),
]
PLAYBOOK = [
    {"name": "Replace a pattern", "when": "a habit no longer serves you",
     "steps": ["Look at yourself honestly and see that you have the pattern.", "Decide what kind of character today's circumstances ask for.",
               "Drop what is no longer useful.", "Practice the replacement a little every day until it becomes the new pattern."]},
    {"name": "Give the obstacle credit", "when": "fear is holding up a decision",
     "steps": ["Name the fear out loud.", "Admit it matters; don't act tough.", "Act with it, or see that it isn't worth the effort and move on."]},
]
OTHER_NEWS = [
    {"icon": "🔥", "tag": "Culture", "title": "The video closes near the well-known poem that says if you're going to try, **go all the way**: it may cost jobs, relationships and comfort, and isolation is the gift."},
    {"icon": "🧱", "tag": "Growth", "title": "Anyone can be positive when health and bills are fine, one speaker says. Growth comes from the **down moments**, and another adds that nothing is built overnight."},
]
GLOSSARY = [
    {"term": "Ringing the bell", "def": "How a trainee quits SEAL training."},
    {"term": "Honey pot", "def": "Rogan's word for comforts that keep you in a life you didn't choose."},
]
