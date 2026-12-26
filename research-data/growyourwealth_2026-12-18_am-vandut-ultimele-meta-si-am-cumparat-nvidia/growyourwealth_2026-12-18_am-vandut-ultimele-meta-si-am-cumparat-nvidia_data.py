META = {
    "title": "Am vândut ultimele META și am cumpărat Nvidia",
    "channel": "GrowYourWealth",
    "speakers": "GrowYourWealth",
    "date": "2026-12-18",
    "video_url": "",
    "thread_line": "6 threads · META sold for Nvidia · Lutnick clears Jensen Huang · shorts against low multiples · Micron's cycle question · six stages to euphoria · why the best days come early",
    "category": "market",
    "region": "ro",
}

_W = "— GrowYourWealth"


def _n(name, blurb, stance="CASUAL MENTION", conviction="None", horizon=None):
    return {"name": name, "blurb": blurb, "stance": stance, "conviction": conviction, "horizon": horizon}


SNAPSHOT = [
    "Source note: built from GrowYourWealth's pasted written note of 18 December (no video), so figures are as the author states them.",
    "On Thursday he put **$18,000** of new cash plus the proceeds of his last 100 META shares, sold above $700, into Nvidia.",
    "Nvidia rose more than 11% that day after Commerce Secretary Howard Lutnick defended Jensen Huang before a Senate committee.",
    "He calls long-term bets against AI leaders dangerous: he puts Nvidia at about **7x** forward earnings and Micron at about 4x.",
    "Micron's report was huge (revenue +360%, EPS +700%), but he doesn't know whether the growth lasts, and thinks the market doubts it.",
    "His exit is set by mood, not date: he will sell the whole portfolio in the euphoria stage, AMD, Nvidia and Broadcom included.",
    "76% of the S&P 500's 50 best days in 1996-2025 came during bear markets or in the first two months of a bull market.",
    "He thinks the market is near its low but can't say it is in; Monday 21 December is his first real test.",
]

THEMES = [
    {
        "id": "meta-to-nvidia",
        "tags": ["semis", "finance"],
        "color": "green",
        "badge": "High conviction",
        "status": "BOUGHT — 17 DECEMBER 2026",
        "title": "The last 100 META shares and $18,000 in new cash go into Nvidia",
        "lead": "He made his most intense trading day in 2-3 months an aggressive Nvidia purchase, on the view that the market is near its low.",
        "bullets": [
            "He sold his last 100 META shares at **over $700** and put the full amount, plus $18,000 of new cash, into Nvidia.",
            "Recent market moves were already pushing him towards Nvidia; Lutnick's testimony **reinforced a decision** he says he would have made anyway.",
            "He expects the purchases of the last 3-4 weeks to matter a lot in the coming months of rising markets, although prices often fell further right after he bought.",
            "Everyone wants to buy the dip while prices rise, he says, but most people run in a real decline, and some had sized positions **beyond their conviction**.",
            "He describes himself as a virtual fund manager: no panic selling and nothing bought outside his own analysis. A real fund's investors would have forced him to sell at the lows to return their money.",
            "He has ended monthly one-to-one meetings: with **over 200 investors**, 20-30 minutes each no longer works, after seven years of 7-8 meetings a day.",
            "For anyone who can't stand volatility, he calls a 6-12 month bank deposit an honest choice.",
        ],
        "quote": {"text": "A investi inseamna a anticipa viitorul.", "cite": _W},
        "watch": "He manages portfolios for others, owns several of the stocks he discusses, and says his duty is to stay optimistic and give GYW members confidence.",
        "names": [
            _n("Nvidia (NVDA)", "Bought aggressively with $18,000 of new cash plus the META proceeds; to be sold in euphoria.", "BUYING-ADDING", "High", "coming months, until euphoria"),
            _n("Meta (META)", "Last 100 shares sold above $700 to fund the Nvidia purchase."),
        ],
    },
    {
        "id": "lutnick-megaspeed",
        "tags": ["policy", "semis", "geopolitics"],
        "color": "green",
        "badge": "Risk eased",
        "status": "INVESTIGATIONS STILL OPEN",
        "title": "Lutnick defends Jensen Huang over Megaspeed, and the AI sector rallies",
        "lead": "The feared outcome was Lutnick blaming Huang for alleged GPU smuggling to China; he did the opposite.",
        "bullets": [
            "Nvidia gained **more than 11%** on the day, and he names the Senate hearing as the main reason AI stocks jumped.",
            "Lutnick defended Nvidia's decision to stop selling to Megaspeed, said he doesn't believe Huang knew of the alleged smuggling, and said that in his opinion Huang shouldn't be criminally charged.",
            "Lutnick expects **Alice Huang**, a former Megaspeed director, and her associate Kang Wei to be charged soon, which moves attention from Jensen Huang to those allegedly responsible.",
            "The export-control gap Lutnick described: Nvidia sells GPUs to an authorized customer, which resells them to another company, which can ship them to China without Nvidia knowing.",
            "That is why he finds Nvidia's recent decision to **keep ownership** of its GPUs in deals with regional cloud providers very logical.",
            "The stock had fallen more than 40% in three months, so he thinks a much more pessimistic scenario was already priced in.",
        ],
        "quote": {"text": "Cand insusi Secretarul Comertului il apara pe Jensen Huang in fata Congresului, revenirea intregului sector AI se explica usor.", "cite": _W},
        "watch": "He says legitimate questions remain about when Nvidia stopped selling to Megaspeed, and that the investigations are far from over.",
        "names": [
            _n("Megaspeed", "Company at the center of the alleged smuggling of Nvidia GPUs to China; Nvidia stopped selling to it."),
        ],
    },
    {
        "id": "shorts-vs-multiples",
        "tags": ["semis", "ai-infra", "macro-rates"],
        "color": "green",
        "badge": "Contrarian",
        "status": "EXPECTS VOLATILE WEEKS",
        "title": "Betting against AI leaders at 4-7x earnings is a very risky game",
        "lead": "He argues expectations are now so low that short sellers could become the fuel for a return to record highs.",
        "bullets": [
            "He asks how long bears can hold out if they bet on Nvidia falling to **$120**, AMD to $390, SpaceX to $115 or Micron to $600.",
            "He says these companies trade at a third or less of the S&P 500's forward P/E.",
            "Micron is at about **4x** forward earnings. Cut the profit estimates by 75% and it is at about 16x, still cheaper than the index.",
            "Nvidia is at about **7x** forward earnings, and still cheaper than the S&P 500 if profits come in 50% below current expectations.",
            "Possible upside surprises: beating modest estimates, companies hitting their own guidance (in some cases several times what the market expects), or Nvidia not proving to be \"urmatorul Enron\".",
            "Another is the **Federal Reserve** changing policy as oil prices fall and housing weakens.",
            "The more investors prepare for imminent disaster, the more violent the turn can be.",
        ],
        "quote": {"text": "bursa este, in fond, un joc al asteptarilor raportate la realitate.", "cite": _W},
        "watch": None,
        "names": [
            _n("SpaceX (SPCX)", "Bears' target of $115 questioned; listed among the portfolio's growth names that could rebound.", "POSITIVE VIEW", "Medium"),
        ],
    },
    {
        "id": "micron-cycle",
        "tags": ["semis", "robotics"],
        "color": "amber",
        "badge": "Contested",
        "status": "OPEN QUESTION — WHERE IN THE CYCLE",
        "title": "Micron is either the cheapest stock in the market or a classic cycle peak",
        "lead": "Astonishing numbers, yet the low multiple tells him the market doubts the growth; he holds AMD and Broadcom, to be sold in euphoria.",
        "bullets": [
            "The report: revenue **+360%**, margins of 87%, EPS +700%, solid guidance and $19B of share buybacks in just 8 days.",
            "If the growth lasts, he sees probably the best risk-reward in the market. If not, the low P/E is justified, because cyclical stocks look cheapest when profits peak.",
            "Buybacks explain the buying pressure, but the cash behind them comes essentially from **hyperscaler** spending. He asks if that is enough once average selling prices and margins fall.",
            "Long-term agreements grew steadily over the last four quarters, yet the multiple **compressed** as more were signed.",
            "His idea: use the cash to invest in young, memory-hungry AI companies, for example in robotics, and sign long-term agreements with them. Micron's management already calls humanoid robots a major growth driver.",
            "The gap between a doubling and a **50% collapse** comes down to that perception; everyone knows this isn't the start of the cycle.",
            "The same logic drives his plan to sell AMD, Nvidia and Broadcom into euphoria: today's debate is about Micron, later it will be about semiconductors in general.",
        ],
        "quote": {"text": "Nimeni nu vrea sa cumpere in varful ciclului, desi stim cu totii ca nu suntem la inceputul lui.", "cite": _W},
        "watch": "He says openly that he doesn't know whether Micron's growth is sustainable.",
        "names": [
            _n("Micron (MU)", "Potentially the cheapest stock in the market if growth lasts; he doesn't know if it will.", "UNCERTAIN", "Low"),
            _n("AMD (AMD)", "Held; to be sold in the euphoria stage.", "OWNS", "Medium", "until euphoria"),
            _n("Broadcom (AVGO)", "Held; to be sold in the euphoria stage.", "OWNS", "Medium", "until euphoria"),
        ],
    },
    {
        "id": "six-stages",
        "tags": ["finance", "mindset"],
        "color": "amber",
        "badge": "Framework",
        "status": "PLAN — SELL EVERYTHING AT STAGE SIX",
        "title": "Six stages from fear to euphoria, and he sells everything at the last one",
        "lead": "Bull markets start in distrust, because the market anticipates solutions instead of waiting for them.",
        "bullets": [
            "**1. Fear:** bad news dominates, analysts cut targets and even companies with solid results fall. **2. Capitulation:** heavy volume, leveraged liquidations and selling at any valuation, which can create a low but doesn't guarantee it.",
            "**3. Accumulation:** prices stabilize and institutions buy while small investors stay sceptical. **4. Recovery:** volatile names have days of +5%, +10% or more, and panic sellers wait for another drop.",
            "**5. Confirmation:** higher highs and lows, larger fund exposure, better estimates and more sectors taking part. **6. Euphoria:** those who refused low valuations now pay much higher prices.",
            "Five sources of money can feed a recovery at once: **institutions** accumulating, short sellers covering, defensive cash returning, trend-following funds adding exposure, and small investors last.",
            "These flows reinforce each other. He cites Reuters on April 2026, when systematic strategies, leveraged funds and under-invested investors sped up the rise.",
            "After one-day gains of 10-13% in some stocks, he considers pullbacks of **3-6%** normal, given how hedge funds and CTAs operate.",
        ],
        "quote": {"text": "Aici voi vinde TOT portofoliul!!!", "cite": _W},
        "watch": "He gives no price or date for the exit here, and says the euphoria stage is still a long way off.",
        "names": None,
    },
    {
        "id": "best-days-early",
        "tags": ["finance", "mindset"],
        "color": "green",
        "badge": "Historical case",
        "status": "LOW NOT CONFIRMED — MONDAY IS THE TEST",
        "title": "The best days come before the recovery feels safe",
        "lead": "Waiting a few months for certainty can cost much of the rebound, so timing the market means getting two decisions right.",
        "bullets": [
            "Across 13 S&P 500 bear markets, the average decline was **33%** over 14 months, against more than 5 years for the average bull market.",
            "Declines he lists: 1973-74 -48%, 1980-82 -27%, 1987 -34%, 2000-02 -49%, 2007-09 -57%, 2020 -34%, 2022 -25%. The index recovered each time, but not every company did.",
            "Average share of the way back to the prior high, per Bernstein: **26%** in the first month after the low and 39% in the first three months.",
            "The 50 best S&P 500 days of 1996-2025, per Hartford Funds and Ned Davis Research: **48%** in bear markets, 28% in a bull market's first two months, 24% in the rest.",
            "Growth stocks fall harder in fear and can rebound as hard, if fundamentals hold. A stock down from $100 to $50 needs +100% to get back, which explains big rebounds but doesn't guarantee one.",
            "**False rally:** new lows after the jump, few stocks rising, VIX quickly high again, estimates still falling. **Durable recovery:** higher highs and lows, wide participation, calmer volatility and less credit stress.",
            "The signal he watches most closely is the reaction to **bad news**: when prices stop falling hard on it, much of the risk is already priced in.",
        ],
        "quote": {"text": "Minimul este un proces, nu un moment pe care il putem prinde exact in timp real.", "cite": _W},
        "watch": "He says he can't be certain the low is in, and that he isn't a financial adviser.",
        "names": [
            _n("Rocket Lab (RKLB), Ondas (ONDS), AST SpaceMobile (ASTS), Nebius (NBIS)", "Listed among growth names that could rebound if fundamentals stay solid.", "POSITIVE VIEW", "Low"),
            _n("Oracle (ORCL), Palantir (PLTR), Tesla (TSLA), SoFi (SOFI), Robinhood (HOOD)", "Listed among growth names that could rebound if fundamentals stay solid.", "POSITIVE VIEW", "Low"),
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F4CF", "tag": "Risk", "title": "Size each position to the conviction you can hold through a bad stretch, not to how you feel in a rally."},
    {"icon": "\U0001F3AF", "tag": "Discipline", "title": "Don't sell just because a stock is back at your purchase price; decide on the company."},
    {"icon": "\U0001F50D", "tag": "Discipline", "title": "Separate patience from stubbornness: recheck the thesis when a company's fundamentals deteriorate."},
    {"icon": "\U0001F4B5", "tag": "Risk", "title": "Keep a cash reserve so you never have to sell at a bad moment, and don't add leverage after a few good sessions."},
    {"icon": "\U0001F4F0", "tag": "Markets", "title": "Watch how prices react to bad news, plus breadth and VIX, before calling a rebound a bull market."},
    {"icon": "\U0001F9E0", "tag": "Semis", "title": "Judge Micron by its place in the cycle, since a low P/E alone can mark peak profits."},
]

HOT_TAKES = [
    {"take": "Aici voi vinde TOT portofoliul!!!", "cite": _W, "why": "Commits to a full exit in the euphoria stage."},
    {"take": "Cred ca tocmai cei care au mizat pe scadere pot deveni combustibilul care impinge piata inapoi spre maxime istorice.", "cite": _W, "why": "Predicts a short-covering run to record highs."},
    {"take": "Cred ca peste 12 luni, privind in urma, vom constata ca asteptarile au fost incredibil de scazute.", "cite": _W, "why": "Dated call that today's estimates are far too low."},
    {"take": "Daca este sustenabila, Micron este cea mai ieftina actiune de pe piata si probabil ofera cel mai bun raport risc-recompensa.", "cite": _W, "why": "Conditional superlative on a stock the market distrusts."},
    {"take": "Este o piata extrem de periculoasa pentru cine pariaza pe termen lung pe scadere.", "cite": _W, "why": "Direct challenge to AI bears."},
    {"take": "Piata de capital nu este pentru toata lumea, iar un depozit bancar pe 6-12 luni este o alegere onesta pentru cine nu suporta volatilitatea.", "cite": _W, "why": "A portfolio manager telling some people not to invest."},
]


def _c(claim, metric, target, by, condition, entity, who="GrowYourWealth"):
    return {"who": who, "claim": claim, "metric": metric, "target": target, "by": by, "condition": condition, "entity": entity}


CLAIMS = [
    _c("The market will give back part of Thursday's gains on the quarterly options expiration day.", "18 December session", "part of the gains given back", "2026-12-18", None, None),
    _c("From Monday the market will show whether the correction continues or stocks resume rising.", "market direction", "correction or renewed rise", "2026-12-21", None, None),
    _c("In 12 months, today's expectations will look incredibly low.", "market expectations", "seen as far too low", "2027-12", None, None),
    _c("He will sell his whole portfolio, including AMD, Nvidia and Broadcom, in the euphoria stage.", "portfolio", "fully sold", None, "market reaches enthusiasm and euphoria", "Nvidia (NVDA)"),
    _c("Nvidia would still be cheaper than the S&P 500 with profits 50% below current expectations.", "forward P/E", "about 7x now", None, "profits 50% below expectations", "Nvidia (NVDA)"),
    _c("Micron would trade at about 16x earnings, still below the S&P 500, if profit estimates were cut by 75%.", "forward P/E", "about 16x", None, "profit estimates cut by 75%", "Micron (MU)"),
    _c("Alice Huang and Kang Wei will soon be charged over the alleged Megaspeed smuggling.", "criminal charges", "filed", "soon", None, "Megaspeed", "Howard Lutnick (cited by GrowYourWealth)"),
]


RELATIONS = []

OTHER_NEWS = [
    {"icon": "\U0001F4AC", "title": "**John Templeton's** line frames the exit plan: bull markets are born in pessimism, grow in scepticism, mature in optimism and die in euphoria. He sees the last two months as the pessimism.", "tag": "Markets"},
    {"icon": "\U0001F9E9", "title": "A psychological paradox he points to: many investors are more comfortable buying after a **40%** rise than when the same company was much cheaper, because a rising price feels safe.", "tag": "Mindset"},
    {"icon": "\U0001F4DA", "title": "Sources cited: Reuters, Bernstein Private Wealth Management, Hartford Funds / Ned Davis Research, and a Fidelity analysis of 1980-2024 that he says confirms the same best-days pattern.", "tag": "Sources"},
]

GLOSSARY = [
    {"term": "Forward P/E", "def": "Share price divided by expected earnings per share, usually over the next 12 months."},
    {"term": "Quarterly options expiration", "def": "The day each quarter when large volumes of stock and index options expire, often bringing volatile trading."},
    {"term": "CTA", "def": "Commodity trading advisor; here, a systematic fund that follows price trends and adjusts exposure on technical signals."},
    {"term": "Long-term agreement (LTA)", "def": "A multi-period supply contract, used by memory makers to secure future sales."},
    {"term": "Short covering", "def": "Buying back shares to close a bet on a falling price, which can push the price higher."},
    {"term": "Capitulation", "def": "Mass selling regardless of valuation, driven by the wish to escape further losses."},
]
