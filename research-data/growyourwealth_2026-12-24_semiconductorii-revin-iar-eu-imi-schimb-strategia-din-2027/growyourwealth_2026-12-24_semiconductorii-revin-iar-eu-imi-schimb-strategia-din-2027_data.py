META = {
    "title": "Semiconductorii revin, iar eu îmi schimb strategia din 2027",
    "channel": "GrowYourWealth",
    "speakers": "GrowYourWealth",
    "date": "2026-12-24",
    "video_url": "",
    "thread_line": "6 threads · the 2027 sell-euphoria, buy-panic rule · Taiwan as the shared weak point · the chip-led rebound · rates and the Santa rally · Starlink and space names · portfolio levels",
    "category": "market",
    "region": "ro",
}

_W = "— GrowYourWealth"


def _n(name, blurb, stance="CASUAL MENTION", conviction="None", horizon=None):
    return {"name": name, "blurb": blurb, "stance": stance, "conviction": conviction, "horizon": horizon}


SNAPSHOT = [
    "Source note: built from GrowYourWealth's pasted written note of 24 December (no video), so figures are as the author states them.",
    "New rule from 2027: sell the whole portfolio above **$3.5M** when greed is extreme and VIX is under 14, restart from $500,000, and add only in extreme fear with VIX above 20-25.",
    "The lesson of 2026 is to take profits and avoid leverage: IREN ran from $15 to $70 and now trades at $12.65.",
    "The risk he thinks too few investors see is Taiwan: six US companies are set to generate 70% of TSMC's 2026 revenue (JPMorgan).",
    "Chips led Wednesday's rebound: Nvidia +4.36%, Broadcom +2.75%, AMD about +2.5%; Nasdaq is back above 25,000 and the Dow above 50,000.",
    "Breadth didn't confirm it: more Nasdaq stocks fell than rose, so the recovery still rests on Big Tech.",
    "US GDP grew **4.3%** annualized in Q3, and sticky underlying inflation has investors betting somewhat more on 2027 rate hikes.",
    "The Santa rally window opens today, 24 December, and runs through 5 January.",
]

THEMES = [
    {
        "id": "rule-2027",
        "tags": ["finance", "mindset"],
        "color": "amber",
        "badge": "Strategy change",
        "status": "PLANNED — FROM 2027",
        "title": "The 2027 rule: sell everything in euphoria, rebuild from $500,000 in panic",
        "lead": "After a year of round trips like his IREN, from $15 to $70 and back to $12.65, he is replacing holding through cycles with a sentiment-triggered exit.",
        "bullets": [
            "Exit: portfolio above **$3.5M**, market in full euphoria, sentiment at extreme greed and VIX below 14. He sells even if some positions are at a loss.",
            "Re-entry: restart from $500,000 and increase positions only in panic, with sentiment at extreme fear and VIX above 20-25.",
            "The 2026 winners weren't necessarily the best stock pickers, but those who sold part of their holdings when things ran hot and didn't borrow to size up.",
            "**IREN** went from $15 to $70 and is now negative for the year. Anyone who bought the dip below $45 expecting $70 again is probably sitting on a significant loss.",
            "Size no longer protects: Nvidia fell from a $239 record in October to $127 in under two months (-47%), and Alphabet is down about 10% for the year. He says the largest companies now have small-cap volatility.",
            "Leverage cancels the benefit of trimming, because one bad stretch can ruin the portfolio or push you out of the market for good.",
        ],
        "quote": {"text": "marcheaza-ti profiturile si evita efectul de levier.", "cite": _W},
        "watch": "His own plan is a full exit, while his advice to readers is partial: trim into strength, keep positions reasonable and stay in for the next wave.",
        "names": [
            _n("IREN (IREN)", "Held; $12.65 after touching $70 this year, his best argument for the new rule.", "OWNS"),
            _n("Alphabet (GOOGL)", "Down about 10% for the year; an example of mega-cap volatility."),
        ],
    },
    {
        "id": "taiwan-risk",
        "tags": ["geopolitics", "semis"],
        "color": "red",
        "badge": "Structural risk",
        "status": "WATCH — CHINA'S RESPONSE TO CHIP CURBS",
        "title": "Taiwan is the single point of failure under every AI holding",
        "lead": "Whoever wins between Google's TPUs, Amazon's Trainium, AMD and Nvidia, all of them share the same production weak point.",
        "bullets": [
            "Share of TSMC's 2026 revenue, per JPMorgan: Nvidia 22%, Apple 16%, AMD 11%, Broadcom 7%, Qualcomm 7%, Intel 7%. Together that is **70%**.",
            "Dependence the other way: Nvidia uses TSMC for nearly 100% of its AI GPUs, Apple for over 90% of its advanced chips, AMD for 100% of its CPUs and GPUs at 7 nm or below, and Broadcom for about 95% of its externally produced wafers.",
            "He doesn't expect an imminent invasion. A **temporary blockade** would be enough to disrupt advanced chips, delay hundreds of billions of dollars of AI projects and push back cloud deployments.",
            "He expects China to answer US chip and equipment curbs much more harshly at some point; blocking rare-earth exports is the other scenario he raises.",
            "TSMC's planned $265B Arizona investment is strategically vital, but actually reducing dependence on Taiwan will take years.",
            "The irony he points to: the US is trying to stop China winning the AI race while much of its own edge depends on an island about 100 miles off China's coast.",
        ],
        "quote": {"text": "Toate au acelasi punct vulnerabil in productie.", "cite": _W},
        "watch": None,
        "names": [
            _n("TSMC (TSM)", "The shared manufacturing dependency behind US AI hardware; exposed to a Taiwan blockade.", "UNCERTAIN"),
            _n("Apple (AAPL)", "16% of TSMC's 2026 revenue; over 90% of its advanced chips made there."),
            _n("Qualcomm (QCOM)", "7% of TSMC's 2026 revenue."),
            _n("Intel (INTC)", "7% of TSMC's 2026 revenue."),
            _n("JPMorgan (JPM)", "Source of the TSMC customer revenue split."),
        ],
    },
    {
        "id": "chip-rebound",
        "tags": ["semis", "ai-infra"],
        "color": "green",
        "badge": "Owns",
        "status": "REBOUND — NARROW, LED BY BIG TECH",
        "title": "Nvidia, Broadcom and AMD led the rebound, helped by Trump's doubts on the chip-export law",
        "lead": "Buyers returned after Tuesday's sharp chip correction, but all three stocks depend on the same AI spending and move together in both directions.",
        "bullets": [
            "Per the WSJ, **Trump** worried that Congress's law on chip exports to China could start a new trade war and a market drop. Markets now see its harshest form as less likely, though the law isn't dead.",
            "Nvidia closed at $140.81 (+4.36%), up about 18.11% from its 15 December close. Resistance 141.33 / 141.72 / 145.93; support 137.77 / 133.61 / 130.35.",
            "His Nvidia case is Blackwell and Rubin, networking, CUDA and inference demand from daily AI use. Risks are trade curbs, AMD and custom chips, customer concentration and margins.",
            "AMD rose about 2.5% but stayed under $500, after highs of $515.64 on 18 December and $514.30 on 21 December. The test is turning share gains in Instinct, EPYC and ROCm into durable revenue and profit.",
            "Broadcom closed at $399.65 (+2.75%) and traded at $400.75 after hours. Resistance 400 / 400.58 / 403; support 388.94 / 384 / 368. Custom cloud chips can challenge Nvidia while helping Broadcom.",
        ],
        "quote": {"text": "Iar cand se misca la unison, o fac in ambele sensuri.", "cite": _W},
        "watch": "He holds these names, so the constructive long-term case comes from a disclosed position.",
        "names": [
            _n("Nvidia (NVDA)", "Held; inference demand and the CUDA ecosystem matter more to him than Washington headlines.", "OWNS", "Medium", "long term"),
            _n("AMD (AMD)", "Held; an important Nvidia alternative that must turn share gains into profit.", "OWNS", "Medium"),
            _n("Broadcom (AVGO)", "Held; benefits from hyperscalers' custom chips.", "OWNS", "Medium"),
        ],
    },
    {
        "id": "macro-santa",
        "tags": ["macro-rates"],
        "color": "amber",
        "badge": "Contested",
        "status": "WATCH — S&P 7,400 AND NASDAQ 25,000",
        "title": "A strong economy, sticky inflation and a seasonal window with thin breadth",
        "lead": "He expects a positive session before Christmas, but rate risk and a rebound carried by Big Tech keep the signal unconfirmed.",
        "bullets": [
            "Wednesday's close: S&P 500 7,378.44 (+0.82%), Nasdaq 25,028.96 (+1.14%), Dow 50,106.46 (+0.65%), Russell 2000 2,688.78 (+0.45%). The S&P and Nasdaq recovered all of Tuesday's loss, the Russell only part.",
            "Year to date the Russell 2000 leads at **+8.3%**, ahead of the S&P 500 (+7.8%), Nasdaq (+7.7%) and Dow (+4.3%). He reads that as a good sign for gains spreading to smaller companies.",
            "Q3 GDP grew 4.3% annualized. Cheaper energy helped headline PCE, but persistent underlying pressure has investors betting slightly more on 2027 hikes, which weighs on growth valuations.",
            "Financials, industrials and healthcare also contributed, and cheaper oil helped airlines, yet decliners outnumbered advancers on the Nasdaq.",
            "Santa rally sessions: 24, 28, 29, 30 and 31 December, then 4 and 5 January. Today trades 16:30-20:00 Romanian time; markets are closed on 25 December.",
            "Bullish if the S&P clears 7,400, the Nasdaq holds 25,000 and gains broaden, with 25,500 as the Nasdaq target. Supports: S&P 7,318 / 7,300 / 7,200; Nasdaq 24,746 / 24,500. Weekly jobless claims are also due.",
        ],
        "quote": {"text": "Asadar, revenirea depinde tot de marile companii tehnologice.", "cite": _W},
        "watch": "He calls the positive pre-Christmas session an opinion, not a guarantee, and the Santa rally only a historical seasonal tendency.",
        "names": None,
    },
    {
        "id": "space",
        "tags": ["space", "geopolitics"],
        "color": "amber",
        "badge": "Execution test",
        "status": "WATCH — NEUTRON, STARLINK, ASTS LAUNCHES",
        "title": "SpaceX's Starlink limits show its strategic weight; Rocket Lab's 2027 is about execution",
        "lead": "Communications infrastructure brings geopolitical responsibility for SpaceX, while Rocket Lab and AST SpaceMobile still have to deliver on launches and funding.",
        "bullets": [
            "Per Reuters, SpaceX confirmed it restricted some Starlink connections in October after finding unauthorized use in drone operations. About **3,500 connections** supplied under a US Air Force contract had specific usage terms, and SpaceX says it complied with the contract.",
            "He no longer sees SpaceX as only a launch company: Starship, Falcon, recurring Starlink revenue, Starshield and lunar missions. He tracks repeated rocket reuse, constellation growth, government contracts and capital efficiency.",
            "Rocket Lab closed at $57.40 (+2.05%), still about 6.1% below Monday. Volume of ~14M shares versus ~17M on the prior down day doesn't confirm a reversal.",
            "Rocket Lab levels: resistance 58.46 / 61.12 / 65.17; support 55.77 / 55.19 / 50.52. In 2027 it is judged on Electron cadence, Neutron, Space Systems, turning contracts into revenue and financial discipline.",
            "AST SpaceMobile fell 4.45% to $28.78 intraday, relative weakness on a rebound day. Resistance 30.12 / 31.13 / 32.97; support 28.41 / 28.12 / 25.21. Launch schedule, commercial service and constellation funding matter most.",
        ],
        "quote": {"text": "SpaceX nu mai poate fi privita doar ca o companie de lansari.", "cite": _W},
        "watch": None,
        "names": [
            _n("SpaceX (SPCX)", "Tracks reuse, Starlink growth, government contracts and capital efficiency.", "WATCHING", "Medium", "coming quarters"),
            _n("Rocket Lab (RKLB)", "Held; 2027 judged on Electron cadence and Neutron; first level $58.46.", "OWNS", "Medium", "2027"),
            _n("AST SpaceMobile (ASTS)", "Held; weak on a rebound day, with launches and funding in focus.", "OWNS", "Low"),
        ],
    },
    {
        "id": "portfolio-levels",
        "tags": ["ai-infra", "finance", "energy"],
        "color": "blue",
        "badge": "Developing",
        "status": "HOLDING — LEVELS INTO YEAR-END",
        "title": "The rest of the portfolio: calmer moves, and contracts that must become cash",
        "lead": "He holds Tesla, Palantir, Oracle, Nebius and four more; moves were small, and the question for most is whether contracts turn into revenue.",
        "bullets": [
            "Tesla $394.02 (+0.47%), with no new catalyst found: resistance 394.99 / 400 / 406.20, support 385.16 / 382.68 / 374.59. Robotaxi, FSD, Optimus and energy remain the drivers.",
            "Nebius $95.31 (+2.45%), still about 10.2% below Friday on lighter volume (~10.6M shares): resistance 95.58 / 96.74 / 100 / 106.78, support 93.03 / 90.72 / 84.87. IREN $12.65 (+2.51%): resistance 12.70 / 13.06 / 13.50, support 11.84 / 11.26 / 11.07.",
            "Palantir $207.57 intraday (+0.88%), rate-sensitive valuation: resistance 208.53 / 210.97, support 203.33 / 202 / 194.15. Oracle $118.04 intraday (-0.02%), with AI funding worries weighing on it (Reuters): resistance 118.88 / 120.98 / 126, support 115.61 / 112.42 / 106.61.",
            "Ondas $4.76 intraday (+1.06%) after -8.54% on Tuesday: resistance 4.94 / 5.12 / 5.40, support 4.70 / 4.21 / 3.91. Short covering may amplify the bounce, but price alone doesn't prove a squeeze; he watches drone contracts, order conversion and dilution.",
            "Robinhood $75.76 (+0.60%): resistance 76.36, support 74.16 / 73.35 / 72.75. SoFi's last available close is $12.98 from 22 December; credit quality, deposits and the effect of rate hikes on consumers matter.",
            "Centrus Energy $78.12 intraday (+0.98%): resistance 80.11 / 82.48 / 85.40, support 76.64 / 72.30 / 71.93.",
        ],
        "quote": {"text": "Pentru mine, intrebarea e daca contractele de cloud se transforma in bani reali.", "cite": _W},
        "watch": "He presents these as his own positions, so each stance here is a disclosed holding.",
        "names": [
            _n("Tesla (TSLA)", "Held; Robotaxi, FSD, Optimus and energy remain the drivers.", "OWNS"),
            _n("Nebius (NBIS)", "Held; rebounding after two hard sessions, on lighter volume.", "OWNS"),
            _n("Palantir (PLTR)", "Held; above $200, with a valuation sensitive to rates.", "OWNS"),
            _n("Oracle (ORCL)", "Held; must turn cloud contracts into real cash.", "OWNS", "Low"),
            _n("Ondas (ONDS)", "Held; order conversion and dilution risk in focus.", "OWNS", "Low"),
            _n("Robinhood (HOOD)", "Held; price levels only.", "OWNS"),
            _n("SoFi (SOFI)", "Held; credit quality, deposits and rate hikes in focus.", "OWNS"),
            _n("Centrus Energy (LEU)", "Held; price levels only.", "OWNS"),
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F4CB", "tag": "Strategy", "title": "Write exit and re-entry triggers before euphoria arrives, using portfolio size, sentiment and VIX together."},
    {"icon": "✂️", "tag": "Markets", "title": "Trim part of a position into strength instead of waiting for the old high to return."},
    {"icon": "\U0001F30F", "tag": "Geopolitics", "title": "Add up how much of your portfolio depends on TSMC; owning several chip names doesn't diversify that risk."},
    {"icon": "\U0001F4CA", "tag": "Markets", "title": "Wait for breadth to improve before treating the chip rebound as a market-wide recovery."},
    {"icon": "\U0001F680", "tag": "Space", "title": "Judge Rocket Lab in 2027 on launches, Neutron and contract revenue, not on one-day bounces."},
]

HOT_TAKES = [
    {"take": "il voi vinde, chiar daca unele pozitii vor fi pe minus.", "cite": _W, "why": "Commits to a full portfolio sale above $3.5M in extreme greed."},
    {"take": "Daca maine China impune o blocada asupra Taiwanului, intregul nostru portofoliu de investitii in inteligenta artificiala va fi compromis.", "cite": _W, "why": "Says his own AI book has one shared failure point."},
    {"take": "la un moment dat, China va raspunde mult mai dur masurilor prin care SUA ii franeaza progresul tehnologic.", "cite": _W, "why": "Predicts escalation."},
    {"take": "Cele mai mari companii din lume au acum volatilitatea unor companii cu capitalizare mica.", "cite": _W, "why": "Rejects mega-cap size as protection."},
    {"take": "sunt increzator ca vom avea o sedinta pozitiva inainte de Craciun.", "cite": _W, "why": "Dated call on the 24 December session."},
]


def _c(claim, metric, target, by, condition, entity, who="GrowYourWealth"):
    return {"who": who, "claim": claim, "metric": metric, "target": target, "by": by, "condition": condition, "entity": entity}


CLAIMS = [
    _c("From 2027 he will sell his whole portfolio once it passes $3.5M in extreme greed with VIX below 14.", "portfolio value / VIX", ">$3.5M / <14", None, "all triggers together, from 2027", None),
    _c("After selling he will restart from $500,000 and add only in extreme fear with VIX above 20-25.", "VIX", ">20-25", None, "after the full exit", None),
    _c("Six US companies will generate 70% of TSMC's 2026 revenue.", "share of TSMC revenue", "70%", "2026", None, "TSMC (TSM)", "JPMorgan (cited by GrowYourWealth)"),
    _c("The US market will have a positive session before Christmas.", "24 December session", "positive", "2026-12-24", None, None),
    _c("The positive scenario strengthens if the S&P 500 clears 7,400 and the Nasdaq holds 25,000, with 25,500 as the Nasdaq target.", "S&P 500 / Nasdaq", "7,400 / 25,500", None, "gains broaden to more companies", None),
    _c("A Nasdaq drop below 25,000 would be the first signal that Wednesday's rebound was only a pause.", "Nasdaq level", "<25,000", None, "on new trade-restriction or rate news", None),
    _c("Rocket Lab will be judged on execution in 2027: Electron cadence, Neutron and turning contracts into revenue.", "execution", "Electron cadence, Neutron, contract revenue", "2027", None, "Rocket Lab (RKLB)"),
]


def _r(a, rel, b, note):
    return {"from": a, "rel": rel, "to": b, "note": note}


RELATIONS = [
    _r("TSMC (TSM)", "supplies", "Nvidia (NVDA)", "nearly 100% of its AI GPUs; 22% of TSMC 2026 revenue"),
    _r("TSMC (TSM)", "supplies", "Apple (AAPL)", "over 90% of its advanced chips; 16% of TSMC 2026 revenue"),
    _r("TSMC (TSM)", "supplies", "AMD (AMD)", "100% of its CPUs and GPUs at 7 nm or below; 11% of TSMC 2026 revenue"),
    _r("TSMC (TSM)", "supplies", "Broadcom (AVGO)", "about 95% of externally produced wafers; 7% of TSMC 2026 revenue"),
    _r("TSMC (TSM)", "supplies", "Qualcomm (QCOM)", "7% of TSMC 2026 revenue"),
    _r("TSMC (TSM)", "supplies", "Intel (INTC)", "7% of TSMC 2026 revenue"),
    _r("AMD (AMD)", "competes_with", "Nvidia (NVDA)", "named as an important alternative and a risk to Nvidia"),
]

OTHER_NEWS = [
    {"icon": "\U0001F4DA", "title": "Over 100+ years, the average bear market lasted 9.6 months and fell 35%, while the average bull market lasted 32.5 months and gained 112% (Hartford Funds / Ned Davis Research). He adds that this doesn't guarantee any single company recovers.", "tag": "Markets"},
    {"icon": "\U0001F4F0", "title": "Sources cited: JPMorgan, Wall Street Journal, Reuters, and Hartford Funds / Ned Davis Research.", "tag": "Sources"},
]

GLOSSARY = [
    {"term": "VIX", "def": "Index of expected S&P 500 volatility; low readings signal calm, high readings signal fear."},
    {"term": "Santa Claus rally", "def": "Seasonal tendency for stocks to rise in the last five sessions of a year and the first two of the next."},
    {"term": "Market breadth", "def": "How many stocks take part in a move; weak breadth means a few large names carry the index."},
    {"term": "PCE", "def": "Personal Consumption Expenditures price index, a US inflation measure published by the BEA."},
    {"term": "Inference", "def": "Running a trained AI model for users, as opposed to training it."},
]

PLAYBOOK = [{'name': 'Sell in euphoria, buy in panic',
  'when': 'his own rule for 2027',
  'steps': ['Set the exit in advance: portfolio target, extreme greed, VIX below 14',
            'Sell when all are true, even positions at a loss',
            'Start again smaller',
            'Add only in panic, with VIX above 20 to 25']}]
