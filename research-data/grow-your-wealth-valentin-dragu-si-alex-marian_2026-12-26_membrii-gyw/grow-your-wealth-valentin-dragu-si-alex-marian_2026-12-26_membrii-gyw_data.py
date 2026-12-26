"""Per-video data: Membrii GYW, 2026-12-26 (2026 retrospective)."""

VD, AM = "Valentin Dragu", "Alex Marian"


def n(name, blurb, stance, conviction=None, who=None, horizon=None):
    d = {"name": name, "blurb": blurb, "stance": stance, "conviction": conviction, "horizon": horizon}
    if who:
        d["who"] = who
    return d


META = {
    "title": "Membrii GYW",
    "channel": "Grow your WEALTH - Valentin Dragu si Alex Marian",
    "speakers": "Valentin Dragu, Alex Marian",
    "date": "2026-12-26",
    "video_url": "https://www.youtube.com/watch?v=JX8L9lySSS8",
    "thread_line": "6 threads · AMD profits left on the table · SpaceX bought at the IPO · Microsoft, Google and Amazon vs chips · "
                   "the Nasdaq's 20% drop · Warsh's rate hikes · Iran and the 2026 scorecard",
    "category": "market",
    "region": "ro",
}

SNAPSHOT = [
    "Dragu gives up buy and hold after 2026: his rule now is that a profit only counts once it is taken.",
    "Filmed on December 18, with the S&P 500 off 10-11% at its worst, the Nasdaq 20% and AI chip stocks about 40% from their summer peak.",
    "Both hosts expect a mildly positive finish to the year, helped by tax-loss sellers buying back in.",
    "Dragu expects the AI trade to flip at some point: chips and memory fall, Microsoft, Google and Amazon rise once they cut spending.",
    "SpaceX is the only company Dragu says he will ever buy at its IPO, and he has built the position since.",
    "AMD carried both hosts' portfolios well past the S&P 500, and made them overconfident by summer.",
    "The Iran war broke their 2026 forecast: oil above $100, higher inflation, Fed hikes instead of cuts, and a Republican midterm loss.",
]

THEMES = [
    {
        "id": "take-profits",
        "tags": ["finance", "mindset", "semis"],
        "color": "amber",
        "badge": "Lesson learned",
        "status": "HOLDING AMD — STRATEGY CHANGES FROM HERE",
        "title": "AMD's surge made both hosts overconfident, and Dragu now drops buy and hold",
        "lead": "Both still hold AMD, but Dragu says he should have taken profits at the summer high and before the midterms.",
        "bullets": [
            "Dragu will no longer sit on positions for years: he expects more volatility and more events that move prices both ways.",
            "**First missed exit:** in summer, portfolios were at all-time highs and the praise was pouring in. He now reads that as the moment to leave.",
            "**Second missed exit:** before the midterms, when he should have raised cash for himself and his investors.",
            "His future sell signal is social: investors posting portfolio screenshots, and people with no link to markets wanting in.",
            "AMD was a huge allocation for both, and Marian admits he felt more in control in summer than at year-end, even with cash ready.",
            "AMD and Palantir worked as anchors that kept portfolios up while many other stocks fell.",
            "Marian got the Venezuela and Iran oil thesis right but earned nothing from it directly: he ignored Chevron and Exxon and put the money into tech.",
            "They are building positions in other industries, unnamed here, meant to pay off in 2027 and 2028.",
        ],
        "quote": {"text": "profitul nu este profit daca nu este marcat", "cite": "— Valentin Dragu"},
        "watch": None,
        "names": [
            n("AMD (AMD)", "Key portfolio position; drove returns far above the S&P 500.", "OWNS", "High", VD),
            n("AMD (AMD)", "Huge allocation, tracked step by step through the rally.", "OWNS", "High", AM),
            n("Palantir (PLTR)", "Named as an anchor for the investors who hold it.", "CASUAL MENTION"),
            n("Chevron (CVX), Exxon Mobil (XOM)", "The obvious oil trade he had on the table and skipped.", "CASUAL MENTION", None, AM),
        ],
    },
    {
        "id": "correction",
        "tags": ["finance", "ai-infra"],
        "color": "amber",
        "badge": "Rebound watch",
        "status": "AS OF DECEMBER 18, 2026",
        "title": "The Nasdaq fell 20% after the midterms, and the hosts expect a mild year-end rebound",
        "lead": "Dragu calls it the most violent correction in years, but sees cash waiting and tax-loss sellers free to buy again.",
        "bullets": [
            "The S&P 500 dropped 10-11%, part of it already bought back by filming day. Chip companies fell about 40% from their summer peak.",
            "The order of events: a first dip over Leopold's problem, which was resolved, then the lost election, Nvidia's troubles and selling by trend-following funds (CTAs).",
            "**Buying the dip stopped working** in November and December. Each apparent bottom led to a deeper fall, and investors ran out of cash.",
            "The 30-day wait after tax-loss sales has passed for early sellers, so they can buy back at low prices. Fund managers also find these prices attractive.",
            "Three possible triggers: an end to the Iran war, the US government buying Nvidia shares, or less pressure on Jensen Huang and Nvidia. Some stocks could then jump 10-12% in a day.",
            "Marian leans on the calendar: a December rally after mid-month, and a Santa rally that he says has been missing for about three years.",
            "The fear gauge reached 5, extreme fear and a level rarely seen.",
            "Dragu expects the new 23-hour trading day to add to volatility.",
        ],
        "quote": {"text": "Chiar a fost o zona de razboi acest Nazdachistan.", "cite": "— Valentin Dragu"},
        "watch": "Dragu says he misjudged this one: he stayed positioned for Republicans to keep at least one chamber of Congress.",
        "names": [
            n("Nvidia (NVDA)", "Its troubles fed the fall; relief there could turn the market sharply.", "UNCERTAIN", None, VD),
        ],
    },
    {
        "id": "hyperscaler-rotation",
        "tags": ["ai-infra", "semis", "software"],
        "color": "green",
        "badge": "Rotation call",
        "status": "POSITIVE ON HYPERSCALERS — NO DATE GIVEN",
        "title": "Dragu expects Microsoft, Google and Amazon to rise as chips and memory fall",
        "lead": "He calls 2026 a very good year to buy the three, because their AI spending will have to shrink and start earning.",
        "bullets": [
            "Several hyperscalers, perhaps most, now have **negative free cash flow** and fund AI from the market.",
            "Buybacks have stopped. In their place come new shares, senior notes and convertible bonds, with a Microsoft share issue under discussion.",
            "That money flowed to chips and memory, naming Micron and SanDisk. He expects semiconductors, memory and neoclouds to drop when the spending is cut.",
            "He saw a reset coming: the Magnificent Seven had grown too heavy in the indexes, a danger for fund managers and private pension funds.",
            "He pitches the three to moderate-to-dynamic risk investors, as ballast that later lets them take riskier positions.",
            "**He won't buy them himself:** an investor like him will never own Google or Microsoft.",
        ],
        "quote": {"text": "ma astept ca la un moment dat lucrurile sa se inverseze", "cite": "— Valentin Dragu"},
        "watch": None,
        "names": [
            n("Microsoft (MSFT)", "2026 prices were a very good entry for moderate-to-dynamic investors; not for his own style.", "POSITIVE VIEW", "Medium", VD),
            n("Alphabet (GOOGL)", "Same call: buy the spending dip, but he won't own it himself.", "POSITIVE VIEW", "Medium", VD),
            n("Amazon (AMZN)", "Expected to rise again as AI investment is cut back.", "POSITIVE VIEW", "Medium", VD),
            n("Micron (MU), SanDisk (SNDK)", "Received the hyperscalers' money; he expects memory to fall when spending is reduced.", "NEGATIVE VIEW", "Low", VD),
        ],
    },
    {
        "id": "spacex-ipo",
        "tags": ["space", "ai-infra"],
        "color": "green",
        "badge": "High conviction",
        "status": "OWNS — BOUGHT AT THE IPO, ADDED SINCE",
        "title": "Dragu bought SpaceX at its IPO and expects several stock splits",
        "lead": "It is the only IPO he says he will ever buy; he expects the price to run well ahead of the results.",
        "bullets": [
            "He normally avoids IPOs because shares are heavily overvalued on day one. This purchase was partly to mark the moment.",
            "He has built the position since, and says it now sits in many investors' portfolios.",
            "He expects revenue and earnings per share to grow quarter after quarter, and the market to price in future achievements early.",
            "**A conglomerate, not a space company:** Starlink, rockets, launches, AI and chips together make it very hard for analysts to value.",
            "The listing hype misled many investors into Rocket Lab, AST and Planet Labs at very high prices. He thinks those companies can recover when space excitement returns.",
            "The expected listing was the hosts' anchor for staying positive on 2026 while oil and sentiment looked bad.",
            "Next in line is OpenAI's IPO. He doesn't see Anthropic doing well before it.",
        ],
        "quote": {"text": "a fost si va ramane singura companie pe care eu o cumpar la momentul IPO ului", "cite": "— Valentin Dragu"},
        "watch": None,
        "names": [
            n("SpaceX (SPCX)", "Bought at the IPO and built up since; expects aggressive growth and several splits.", "OWNS", "High", VD),
            n("Rocket Lab (RKLB), AST SpaceMobile (ASTS), Planet Labs (PL)", "Overpriced in the IPO hype, but able to recover on fundamentals and renewed interest.", "UNCERTAIN", "Low", VD),
            n("OpenAI", "Its IPO is the next event the market is preparing for.", "CASUAL MENTION", None, VD),
            n("Anthropic", "Doesn't see it doing well before OpenAI lists.", "NEGATIVE VIEW", "Low", VD, "until OpenAI's IPO"),
        ],
    },
    {
        "id": "warsh-fed",
        "tags": ["macro-rates", "policy"],
        "color": "red",
        "badge": "Wrong call",
        "status": "RATES RAISED, NOT CUT",
        "title": "Kevin Warsh raised rates instead of cutting, and Dragu admits he misread him",
        "lead": "The hosts knew the new Fed chair was independent, but Dragu expected him at least to hold rates as Trump wanted.",
        "bullets": [
            "Dragu wasn't counting on a cut. He thought Warsh could persuade the rate-setting committee to stay put.",
            "The clue was in his past: Warsh resigned from the Fed after the 2008 crisis because he disagreed with Ben Bernanke's money printing.",
            "Dragu reads that resignation as someone unwilling to give up his own view, even when rescuing the economy calls for it.",
            "Marian was surprised that Warsh convinced the committee inflation matters more than unemployment.",
            "**Dragu's priority is the reverse:** he sees future unemployment as the bigger problem.",
            "Trump's case, as Dragu retells it: lower rates help the economy and make the debt easier to pay, even if inflation rises a little.",
        ],
        "quote": {"text": "inflatia ar fi ultima mea problema", "cite": "— Valentin Dragu"},
        "watch": None,
        "names": None,
    },
    {
        "id": "iran-scorecard",
        "tags": ["geopolitics", "energy", "macro-rates"],
        "color": "gray",
        "badge": "Scorecard",
        "status": "2026 FORECASTS REVIEWED",
        "title": "The Iran war upended the hosts' 2026 forecast",
        "lead": "They expected dearer oil and inflation, but not oil above $100, Fed hikes or a Republican loss of both chambers.",
        "bullets": [
            "**Right:** higher oil and inflation, a restrictive Bank of Japan, more geopolitical risk and a hard year for Romanian business.",
            "**Close:** they forecast a hard 10% correction in the first half and got 9.6% when the Iran war began.",
            "**Wrong:** a positive second half, a US recession or job losses, Fed cuts, a Republican midterm win and big falls in Romanian stocks.",
            "Marian's asset of the year, the Treasury bond fund TLT, was down 7.5% for the year.",
            "They expected the conflict around Venezuela. Maduro's capture barely moved markets, while Iran and the Hormuz blockade sent oil past $100 a barrel.",
            "Dragu expected a short war ending in regime change from within. He never believed the $150-160 oil estimates.",
            "His chain of blame: war, pump prices, inflation, Fed hikes, then the lost election. Ending the war a month earlier might have changed the outcome.",
            "The summer rally still came: chips up 82%, the Nasdaq 19% and the Russell 21%, one the hosts call the most hated by investors.",
            "Their own verdict: they do better on events near the start of the year than on a full 12 months.",
        ],
        "quote": {"text": "Trump a gresit foarte tare cu acest razboi in Iran.", "cite": "— Valentin Dragu"},
        "watch": None,
        "names": [
            n("TLT", "His asset of the year for 2026; down 7.5% year to date.", "CASUAL MENTION", None, AM),
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F4B0", "tag": "Markets", "title": "Set your profit-taking rule now, before the next euphoric stretch"},
    {"icon": "\U0001F4F8", "tag": "Sentiment", "title": "Treat a wave of portfolio screenshots as a cue to trim"},
    {"icon": "\U0001F4B5", "tag": "Risk", "title": "Split dip-buying cash into stages, since a falling market can outlast it"},
    {"icon": "\U0001F504", "tag": "AI spending", "title": "Watch hyperscaler spending guidance for the first cut, the trigger for the chip-to-hyperscaler switch"},
    {"icon": "\U0001F5F3\uFE0F", "tag": "Politics", "title": "Plan for the election result you don't expect, and check which holdings it would hit"},
]

HOT_TAKES = [
    {"take": "nu voi mai ajunge niciodata sa fiu long pe actiune, adica buy and hold", "cite": "— Valentin Dragu", "theme": "take-profits",
     "why": "Renounces the most common investing advice."},
    {"take": "Un investitor ca mine n o sa n o sa l cumpere niciodata Google sau Microsoft.", "cite": "— Valentin Dragu", "theme": "hyperscaler-rotation",
     "why": "Rules out for himself what he recommends to others."},
    {"take": "SpaceX va fi o actiune care va avea parte de mai multe splituri", "cite": "— Valentin Dragu", "theme": "spacex-ipo",
     "why": "Checkable call on a newly listed stock."},
    {"take": "antropic nu l vad bine inainte de listarea Open AI", "cite": "— Valentin Dragu", "theme": "spacex-ipo",
     "why": "Negative on a market favourite."},
    {"take": "Nici nu vreau sa cred ca lumea e condusa de un om ca el.", "cite": "— Alex Marian, on Donald Trump", "theme": None,
     "why": "Sees Trump as a mouthpiece for the American establishment."},
    {"take": "Din lucrurile bune si din lucrurile frumoase nu inveti mare lucru", "cite": "— Valentin Dragu", "theme": "take-profits",
     "why": "Says wins feed the ego and work against you."},
]

CLAIMS = [
    {"who": VD, "claim": "The market may end 2026 with a mild rise after the December 18 options expiry", "metric": "US stocks into year-end",
     "target": "slightly positive", "by": "2026-12-31", "condition": None, "entity": None, "theme": "correction"},
    {"who": VD, "claim": "Some stocks will jump 10-12% in a single day when positive news lands", "metric": "single-day stock gains",
     "target": "10-12%", "by": None, "condition": "an end to the Iran war, a US government purchase of Nvidia shares, or relief for Nvidia", "entity": None, "theme": "correction"},
    {"who": VD, "claim": "Chips, memory and neoclouds will fall while Google, Microsoft and Amazon rise", "metric": "hyperscalers vs semiconductors and memory",
     "target": "leadership reverses", "by": None, "condition": "hyperscalers start cutting AI investment", "entity": None, "theme": "hyperscaler-rotation"},
    {"who": VD, "claim": "SpaceX will go through several stock splits because of aggressive growth", "metric": "stock splits",
     "target": "more than one", "by": None, "condition": None, "entity": "SpaceX (SPCX)", "theme": "spacex-ipo"},
    {"who": VD, "claim": "SpaceX revenue and earnings per share will keep rising from quarter to quarter", "metric": "revenue and EPS",
     "target": "higher each quarter", "by": None, "condition": None, "entity": "SpaceX (SPCX)", "theme": "spacex-ipo"},
    {"who": VD, "claim": "Positions now being built in other industries should bring high returns", "metric": "portfolio returns",
     "target": "high returns", "by": "2028", "condition": None, "entity": None, "theme": "take-profits"},
]

RELATIONS = []

LEADS = []

REFERENCES = []

OTHER_NEWS = [
    {"icon": "\U0001F1F7\U0001F1F4", "title": "Romania's BET index rose more than 40%, against the hosts' forecast. They temper it with inflation and a currency down about 20% against the dollar and 10% against the euro.", "tag": "Romania"},
    {"icon": "\U0001F3DA\uFE0F", "title": "Romania logged over 6,000 insolvencies in 10 months, and its property market is stuck: sellers have to cut prices to find a buyer.", "tag": "Romania"},
    {"icon": "\U0001FA99", "title": "Crypto was among the hardest-hit assets of 2026, and some listed companies now have charts that look like it.", "tag": "Crypto"},
    {"icon": "\U0001F3E6", "title": "Marian sees State Street's steadily growing holdings as a danger, and blames that concentration for part of the violent swings.", "tag": "Markets"},
]

GLOSSARY = [
    {"term": "BET", "def": "The main index of the Bucharest Stock Exchange."},
    {"term": "CTA", "def": "Trend-following funds whose algorithms sell automatically when prices cross set levels."},
    {"term": "Quarterly Opex", "def": "The quarterly expiry of options contracts, on December 18 this time, which can shift market direction."},
    {"term": "Santa rally", "def": "The tendency of stocks to rise in the last days of December and the first of January."},
    {"term": "Tax-loss selling", "def": "Selling losers to reduce tax, then waiting 30 days before buying the same stock back."},
    {"term": "Senior notes", "def": "Company debt that is repaid before other debt if the company fails."},
    {"term": "TLT", "def": "A fund holding long-dated US Treasury bonds, which loses value when long-term rates rise."},
]

PLAYBOOK = [
    {"name": "Year-end investor review", "when": "once a year, in the quiet of the holidays",
     "steps": [
         "Take one hour with a sheet of paper in front of you.",
         "Write down the year's decisions, both good and bad, instead of keeping them in your head.",
         "Mark what you could have handled better, including the trades that made money.",
         "Admit the mistakes, then move on: past decisions can't be changed.",
         "Decide what you will do in the next euphoric market and in the next panic.",
     ]},
]
