def T(id, tags, color, badge, status, title, lead, bullets, quote=None, cite=None, watch=None):
    return dict(id=id, tags=tags, color=color, badge=badge, status=status, title=title, lead=lead, bullets=bullets,
                quote={"text": quote, "cite": cite} if quote else None, watch=watch, names=None)


def R(kind, name, by, note):
    return {"kind": kind, "name": name, "by": by, "note": note}


CLAIMS, RELATIONS, LEADS, OTHER_NEWS, GLOSSARY, PLAYBOOK, HOT_TAKES, REFERENCES = [], [], [], [], [], [], [], []
KH, C = "Ken Honda", "— Ken Honda"
META = {"title": "Zen Millionaire: Cursed Money, Money Angels, 400-Yr Arigato Secret, Money Language Test", "channel": "Relearn",
        "speakers": "Ken Honda (guest, author on money and happiness), Kash (host)", "date": "2026-06-25",
        "video_url": "https://www.youtube.com/watch?v=yd2HlEErc84",
        "thread_line": "6 threads · Ken Honda on happy and unhappy money · money EQ next to money IQ · beliefs inherited from parents · money types in couples · when enough is enough · income from past work",
        "category": "life", "region": ""}
SNAPSHOT = [
    "Ken Honda, author of over 120 books, says how you feel about money matters as much as how well you handle it.",
    "**Happy money** makes you smile when it comes and when it goes. Unhappy money comes with guilt, resentment or work you dislike.",
    "Most money fears are inherited, so the first step is to see what your parents believed and choose what to keep.",
    "Couples often marry their opposite money type, and what attracted them later divides them.",
    "Decide what is enough. Wanting more without end is what Honda calls more hell.",
    "Friends and community are the real safety net.",
]
THEMES = [
    T("happy-money", ["mindset"], "amber", "Framework", "HONDA'S CENTRAL IDEA",
      "Happy money makes you smile; unhappy money carries guilt",
      "The amount can be the same. Ken Honda says what changes is how you earned it and whether you thank it when it comes and goes.",
      ["Practice it with one phrase: say thank you when money arrives and again when you pay a bill.",
       "Honda once thanked half of the clients with small gifts such as matcha and books. In six months that half sent many referrals; the other half sent one or two.",
       "A man in his 70s still cried over selling a $3,000 IBM typewriter, decades earlier, to an old woman he knew wouldn't use it.",
       "When money is your friend, a wish to see friends in Bali gets a yes. When it isn't, every wish is met with we can't afford it.",
       "In Kobe, Honda saw classmates from yakuza families with five expensive cars and miserable homes.",
       "If your work feels wrong, shift step by step: learn to love it, or find something you can love. Once the bills are paid, **peace of mind** comes before money."],
      "Happy money is money that makes you smile when you receive it.", C,
      "Honda also tells of a psychic who read the mood of the banknotes in a wallet, and links family illness to money energy. These are beliefs, not findings."),
    T("money-eq", ["mindset", "finance"], "green", "Framework", "TWO KINDS OF INTELLIGENCE",
      "Smart people lose fortunes when their money EQ is low",
      "Money IQ covers saving, investing and tax. Money EQ covers fear, shame and greed, and Honda says you need both, like two hands.",
      ["That is how athletes and actors who earn $30 million end up with nothing.",
       "Honda first taught only money IQ, then spent three decades learning the emotional side.",
       "School results tell you little about money sense. Street-smart people often invest better.",
       "Billionaires, Honda says, only see possibilities and not risks, so many go through **two or three** near-bankruptcies. Don't copy them.",
       "Honda's father, a tax accountant, called money a coin with an angel on one side and a devil on the other. It brings out what is already in you."],
      "Money has two faces like a coin.", C),
    T("inherited-beliefs", ["family", "mindset"], "amber", "Personal story", "THE MONEY BLUEPRINT",
      "Your money fears may belong to your grandparents",
      "Families pass on beliefs such as you must work hard for money. Honda asks you to spot each one and decide whether to keep it.",
      ["Honda's drive came from a tragedy at about age 10: a family friend, facing bankruptcy, killed his family and himself. Honda's father had money set aside to help and hadn't told him.",
       "That led to a vow to build a **fortress of money**, and to retirement at 29.",
       "As a child Honda rang neighbors' doorbells to ask what they earned, and learned that adults avoid the subject.",
       "One example: a grandfather's failed business can teach two generations to fear starting one.",
       "Forgive your parents, whoever cost you money, and yourself for old mistakes. Then money becomes neutral again."],
      "unless we change what we believe, we cannot change what we're going to do", C),
    T("couples-types", ["relationships", "finance"], "green", "Framework", "MONEY PERSONALITIES",
      "Opposite money types marry, then fight about the same trait",
      "Spenders, savers, money makers, gamblers, worriers and the indifferent all have good reasons. Honda wants couples to talk, not convert each other.",
      ["The pattern: the big earner loves how the spender enjoys life. Seven years later the anniversary **roses** look like a waste.",
       "When couples fight, two family blueprints collide. If one grew up poor, spending feels like a crime; if the other grew up giving, donating is normal.",
       "Don't use the types to manipulate a partner. Nothing works without an open conversation.",
       "There is no right split between saving and spending. Every household has to agree on its own.",
       "Honda first noticed the types at an inheritance meeting: three children of the same parents, with completely different attitudes."],
      "the other person is not wrong", C),
    T("enough", ["mindset", "career"], "amber", "Counterintuitive take", "MONEY CONTAINER",
      "Decide what is enough, or you live in more hell",
      "Honda says Western readers ask how to make their money container bigger. Japanese readers ask how to be happy with the size they have.",
      ["Lower the bar on purpose. Scoring 70 out of 70 leaves you content, and Honda says growth follows from there.",
       "Working from **motivation** wears people out. Kash, the host, admits years of driving a company on anger after a bad relationship.",
       "Ask why you need more. In 90% of cases, Honda says, you don't.",
       "One heir lost $20 million of a $30 million fortune and took his own life, with $10 million still left.",
       "Honda's own books sell far fewer copies than they used to. Being thankful for 5,000 readers is what keeps that from hurting.",
       "Great wealth brings bodyguards and stress, and what counts as enough depends on where you live: $300,000 a year may not do in New York."],
      "I call it more hell.", C),
    T("past-income", ["finance", "career"], "green", "Recommendation", "GET PAID FROM THE PAST",
      "Build work that keeps paying, then lean on friends, not gold",
      "Employees are paid once for each month. Honda says wealthy people are paid for things made years ago, such as books, property or courses.",
      ["A book Honda wrote about 20 years ago still sells **30,000 to 50,000** copies a year.",
       "You don't need fame. A student who filmed dog training now sells online courses.",
       "Do what you love, but make sure the money follows. Many people forget the second half.",
       "Ikigai, your sense of purpose, comes in two kinds. Caring for grandchildren is one, and it won't pay, so earn elsewhere if you need to.",
       "Asked about gold, Bitcoin or currencies, Honda says any mix will do. Real wealth is being able to create it, and having people who would help.",
       "Money is only one of 14 kinds of wealth on Honda's list, next to health, trust, love, friendship and peace of mind."],
      "What you need is good friends.", C,
      "Honda sells books, retreats and a membership, and by their own account has 20 wealthy friends to call on."),
]
TAKEAWAYS = [
    {"icon": "🙏", "tag": "Money", "title": "Say thank you for the next bill you pay, and notice whether the stress changes"},
    {"icon": "🧬", "tag": "Family", "title": "Write down three things your parents said about money and cross out the one that no longer fits"},
    {"icon": "💬", "tag": "Relationships", "title": "Name your own money type and your partner's, then agree on one spending rule together"},
    {"icon": "🏁", "tag": "Goals", "title": "Put a number on enough before you set the next income goal"},
    {"icon": "🧱", "tag": "Income", "title": "Make one thing this year that can still pay you next year"},
]
HOT_TAKES = [
    {"take": "Working hard is not the answer.", "cite": C, "theme": "past-income", "why": "against common belief"},
    {"take": "billionaires don't listen", "cite": C, "theme": "money-eq", "why": "sweeping"},
    {"take": "90% of the case you don't need more money", "cite": C, "theme": "enough", "why": "number attached"},
    {"take": "In 21st century probably the less is better.", "cite": C, "theme": "enough", "why": "contrarian"},
]
CLAIMS = [
    {"who": KH, "claim": "Life turns around and the world becomes a beautiful place within a few years", "metric": "state of the world", "target": "better", "by": "a few years", "condition": None, "entity": None, "theme": "past-income"},
]
REFERENCES = [
    R("person", "Ken Honda's mentor", KH, "Taught that to learn about money you should forget it and think about what you can give."),
    R("person", "Ken Honda's father", KH, "Tax accountant; source of the angel and devil image."),
]
PLAYBOOK = [
    {"name": "Rewrite your money blueprint", "when": "money makes you anxious",
     "steps": ["Remember what your parents said about money.", "Write down what you concluded from it.", "Ask of each belief whether you want to keep it.",
               "Let go of one at a time.", "Forgive the people behind it, and yourself."]},
    {"name": "Thank the money", "when": "every payment, in or out",
     "steps": ["When money arrives, say thank you, however small it is.", "When you pay, thank it for the visit and say it may come back."]},
]
OTHER_NEWS = [
    {"icon": "🌱", "tag": "Resilience", "title": "Honda calls a collapse in several areas at once a **healing crisis**: a reset that makes room for something better. The examples are readers' stories, including one of recovery from breast cancer after treatment."},
    {"icon": "🕊️", "tag": "Purpose", "title": "Kash compares ikigai to **dharma**, the Indian idea of a path that is yours. Honda agrees, but warns that neither is sure to pay."},
]
GLOSSARY = [
    {"term": "Money EQ", "def": "Emotional intelligence about money: noticing and handling fear, guilt and greed."},
    {"term": "Money blueprint", "def": "The set of beliefs about money you picked up in your family."},
    {"term": "Money container", "def": "Honda's image for how much money a person can hold and be at ease with."},
    {"term": "Ikigai", "def": "Japanese for your sense of purpose, paid or not."},
]
