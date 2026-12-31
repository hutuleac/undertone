META = {
    "title": "Wall Street încheie anul sub presiune",
    "channel": "GrowYourWealth",
    "speakers": "GrowYourWealth",
    "date": "2026-12-31",
    "video_url": "",
    "thread_line": "6 threads · Fed minutes and 2027 rate hikes · SpaceX, Anthropic and Tesla · the case for a January short squeeze · Nvidia, Broadcom and AMD · Nebius and Oracle financing · 2026 lessons",
    "category": "market",
    "region": "ro",
}

_W = "— GrowYourWealth"


def _n(name, blurb, stance="CASUAL MENTION", conviction="None", horizon=None):
    return {"name": name, "blurb": blurb, "who": "GrowYourWealth", "stance": stance, "conviction": conviction, "horizon": horizon}


SNAPSHOT = [
    "Source note: built from GrowYourWealth's pasted written note of 31 December (no video), so figures are as the author states them.",
    "The author's IBKR portfolio ends 2026 at **+5.44%**, against +7.1% for the S&P 500 and +6.4% for the Nasdaq as of 30 December.",
    "The Fed minutes show almost all officials see inflation risks that could require more hikes in 2027.",
    "All four indices fell on 30 December: S&P 500 -0.84%, Nasdaq -0.83%, Dow -0.98%, Russell 2000 -1.53%. About 92% of S&P stocks were down at one point.",
    "The author still sees a possible short squeeze in early 2027: short interest in QQQ is at 11% of shares outstanding, the highest since 2023.",
    "SpaceX lost over 2% on reports that its engineers and Tesla's used Anthropic models to train their own systems, which could strain the SpaceX-Anthropic compute deal.",
    "For 2027: rebuild cash, avoid leverage at any price, take profits in euphoria and close broken positions fast.",
]

THEMES = [
    {
        "id": "lessons-2027",
        "tags": ["finance", "mindset"],
        "color": "amber",
        "badge": "Strategy change",
        "status": "PLANNED — FROM 2027",
        "title": "After a +5.44% year, the 2027 plan is more cash, no leverage and faster exits",
        "lead": "The author regrets not taking solid profits in the summer and says a stock that breaks, as AST SpaceMobile did in 2026, must be sold quickly.",
        "bullets": [
            "The IBKR portfolio is up 5.44% for 2026, which the author calls in line with the market. The S&P 500 was up 7.1%, the Russell 2000 6.6%, the Nasdaq 6.4% and the Dow 4.0% at the 30 December close.",
            "The regret: too much trust that Trump would end the Iran incursion sooner and that Republicans wouldn't lose both chambers.",
            "Three rules for 2027: **rebuild the cash position**, avoid leverage at any price, and monitor company fundamentals all the time.",
            "Be more relaxed about taking some profits and about closing some losing positions; both are part of an investor's work.",
            "If something important and negative hits a sector or a holding, sell as fast as possible. When euphoria peaks, take profits.",
            "A concentrated portfolio can add many points over the S&P 500, but brings more volatility and more responsibility for position sizes.",
            "2026 followed three years, 2023 to 2025, in which the author says the portfolios beat the S&P 500 by a wide margin.",
        ],
        "quote": {"text": "Cu siguranta era mai bine sa fi marcat profituri consistente in vara", "cite": _W},
        "watch": "The 24 December note set a harder rule: sell the whole portfolio above $3.5M in extreme greed. This one speaks of taking profits and rebuilding cash, and doesn't mention that trigger.",
        "names": [
            _n("AST SpaceMobile (ASTS)", "The author's 2026 example of a holding hit by bad news that should be sold quickly; the 2027 opening is commercial satellite service, with launch and capital risk.", "OWNS", "Low"),
        ],
    },
    {
        "id": "fed-rates",
        "tags": ["macro-rates"],
        "color": "red",
        "badge": "Headwind",
        "status": "WATCH — FED DECISION 27 JANUARY",
        "title": "Fed minutes keep 2027 rate hikes open, and small caps pay first",
        "lead": "Almost all Fed officials see inflation risks, so funding stays expensive for growth companies whose profits are years away.",
        "bullets": [
            "The latest hike had broad support, further moves depend on the data, and easing is not assured.",
            "Early on 30 December the 10-year Treasury yielded 5.093% and the 2-year 4.876%, per Nasdaq; yields eased later. WTI was near $77 and Brent near $87, and oil kept falling.",
            "Stocks kept falling after yields steadied, which the author reads as a sign that AI fears weighed too.",
            "Closes on 30 December: S&P 500 7,331.44 (-0.84%), Nasdaq 24,729.82 (-0.83%), Dow 49,962.51 (-0.98%), Russell 2000 2,645.17 (-1.53%). It was the third straight decline.",
            "Over the last trading week the S&P 500 lost 1.3%, the Nasdaq 1.8%, the Dow 1.1% and the Russell 2000 2.1%.",
            "The selling was broad: about 92% of S&P 500 stocks were down at one point, and thin year-end liquidity amplified the moves. Transports lost 0.63%, utilities 1.31% and the SOX chip index 1.49%.",
            "The higher the discount rate, the less distant profits are worth today, so a growth stock can fall hard even when the business has good prospects.",
        ],
        "quote": None,
        "watch": None,
        "names": None,
    },
    {
        "id": "short-squeeze",
        "tags": ["finance", "macro-rates"],
        "color": "amber",
        "badge": "Contested",
        "status": "WATCH — S&P 7,393-7,402 UP, 7,300 DOWN",
        "title": "The bullish case for January: crowded shorts in QQQ and fear already priced in",
        "lead": "With QQQ short interest at 11%, the highest since 2023, the author sees conditions for a short squeeze in early 2027.",
        "bullets": [
            "Priced in already, in the author's view: tough regulation, several Fed hikes, Cuba and Iran, and the AI bubble scare.",
            "52% of S&P 500 stocks trade above their 50-day average, and January is described as the index's fourth-strongest month.",
            "Tax-loss harvesting is over, so US investors have no more fiscal reason to sell.",
            "The author expects **Bitcoin's** upward signal to carry over to stocks and 2026 to end on a slightly positive note.",
            "VIX recently dipped below 16, its lowest since October, then rose over 8% to close near 16.82. The author reads that as distrust, and warns that a low VIX doesn't guarantee stability.",
            "The Santa rally is losing so far: +0.71%, -0.16%, -0.34% and -0.84%, or -0.64% over four sessions, with 31 December, 4 and 5 January left.",
            "A first good sign is the S&P 500 back above 7,393-7,402. If AI selling continues and spreads, it could test 7,300.",
        ],
        "quote": {"text": "Sentimentul investitorilor este principalul indicator avansat pe pietele actuale", "cite": _W},
        "watch": "The note describes improving breadth and easing Nvidia worries, but also a day when about 92% of the S&P was down and Nvidia lost 2.50%.",
        "names": [
            _n("QQQ", "Short interest at 11% of shares outstanding, the highest since 2023; read as fuel for a squeeze.", "POSITIVE VIEW", "Medium", "early 2027"),
            _n("Bitcoin (BTC)", "Its upward signal is expected to carry over to stocks.", "POSITIVE VIEW", "Low", "near term"),
        ],
    },
    {
        "id": "spacex-anthropic",
        "tags": ["ai-infra", "space"],
        "color": "amber",
        "badge": "Developing",
        "status": "WATCH — THE COMPUTE CONTRACT",
        "title": "SpaceX and Tesla's reported use of Anthropic models puts a compute deal at risk",
        "lead": "SpaceX fell over 2%, but the author sees no reason to change its financial estimates, even if it cut Anthropic's access to its compute.",
        "bullets": [
            "Per the New York Times, SpaceX and Tesla engineers used Anthropic's AI models to train their own systems. **Elon Musk** disputed part of the reporting.",
            "The Wall Street Journal says the dispute could affect the deal under which SpaceX supplies Anthropic with computing capacity.",
            "Three outcomes: a settlement limits the damage to reputation and share price, a renegotiation can hit margins and revenue, and a cancelled contract carries larger financial and operational risk.",
            "In 2027 the author would track SpaceX's AI infrastructure separately from Starlink, Starship, Starshield and launches, because it adds capital, intellectual property and customer risks.",
            "For Tesla, legal or commercial effects are possible, but no financial consequence is confirmed.",
            "Tesla's Q4 production and delivery figures come next, alongside progress on Robotaxi, FSD, Optimus and Energy. Car deliveries still drive current results, while much of the valuation reflects future opportunities.",
        ],
        "quote": None,
        "watch": None,
        "names": [
            _n("SpaceX (SPCX)", "Estimates unchanged after the report; AI infrastructure is now a separate line to track.", "WATCHING", "Medium", "2027"),
            _n("Anthropic", "Buys computing capacity from SpaceX; its models were reportedly used to train SpaceX and Tesla systems."),
            _n("Tesla (TSLA)", "Q4 deliveries next; no confirmed financial effect from the Anthropic report.", "WATCHING", "None", "Q4 deliveries"),
        ],
    },
    {
        "id": "chips",
        "tags": ["semis", "ai-infra"],
        "color": "amber",
        "badge": "Mixed",
        "status": "WATCH — CHINA EXPORT LAW, BROADCOM RESULTS",
        "title": "Broadcom is expected to report excellent results; Nvidia depends on its customers' funding",
        "lead": "Nvidia fell 2.50%, more than the chip index, as investors questioned rates and whether AI spending pays back.",
        "bullets": [
            "**Broadcom**: the author expects an excellent report and upward pressure on the stock toward the end of January. Growth expectations for Q1 revenue and EPS are already very high.",
            "Broadcom's 2027 questions are dependence on a few large customers, their pace of spending and whether margins hold. Mature businesses bring cash but don't rule out a correction.",
            "**Nvidia's** 2027 depends on whether data center operators can fund more spending and earn money from the equipment they bought.",
            "**AMD** has a chance to win share from customers who want an alternative to Nvidia, but interest must become firm orders, revenue and better margins. Outside manufacturers and software costs are risks.",
            "A new step in US law on chip exports to China is expected in early 2027. It could hit Nvidia and AMD revenue, Broadcom and Tesla supply, and equipment access for Nebius, Oracle and IREN.",
        ],
        "quote": None,
        "watch": "The Broadcom call rests on expectations the author also describes as very high, which leaves less room for a positive surprise.",
        "names": [
            _n("Broadcom (AVGO)", "Expects excellent results and a rising stock toward the end of January.", "POSITIVE VIEW", "Medium", "end of January 2027"),
            _n("Nvidia (NVDA)", "Fell 2.50%; 2027 depends on customers' funding and returns.", "WATCHING", "Medium", "2027"),
            _n("AMD (AMD)", "A chance to gain share if interest becomes firm orders and better margins.", "WATCHING", "Medium", "2027"),
        ],
    },
    {
        "id": "capital-cost",
        "tags": ["ai-infra", "finance", "space"],
        "color": "amber",
        "badge": "Execution test",
        "status": "WATCH — FUNDING AND DILUTION IN 2027",
        "title": "For Nebius, Oracle, Rocket Lab and Ondas, the cost of capital decides 2027",
        "lead": "The author expects a split between companies that benefit from AI and those that turn it into lasting profit; funding is the test.",
        "bullets": [
            "**Nebius** must invest before it collects its contract revenue. Watch whether capacity is ready on time, how well it is used and whether growth can be funded without excessive dilution.",
            "**Oracle's** cloud contracts give a clearer view of future revenue, but honoring them takes large investments. Debt, cash flow and how much of the backlog becomes profitable revenue matter.",
            "**Rocket Lab** needs a lot of capital while small companies fund themselves at high cost. A Neutron success would improve its position significantly; more delays would raise costs.",
            "**Palantir** mainly sells software, so it may be less exposed to data center costs, but its valuation is sensitive to rates. Commercial revenue, AIP, government contracts and profitability matter.",
            "**Ondas** could jump on a large anti-drone contract, but needs firm orders, deliveries and good margins. Dilution remains a risk, and no major new contract is confirmed.",
            "One line each: SoFi on funding costs and credit quality, Robinhood on speculative activity, Centrus on delivering its HALEU expansion, IREN on funding, energy and Bitcoin volatility.",
        ],
        "quote": None,
        "watch": "The 24 December note listed these companies as holdings; this one gives no position sizes or changes.",
        "names": [
            _n("Nebius (NBIS)", "Return on invested capital and dilution matter as much as revenue growth.", "WATCHING", "Medium", "2027"),
            _n("Oracle (ORCL)", "Must fund and convert its cloud backlog into profitable revenue.", "WATCHING", "Medium", "2027"),
            _n("Rocket Lab (RKLB)", "Neutron could lift its competitive position; delays would raise funding needs.", "WATCHING", "Medium", "2027"),
            _n("Palantir (PLTR)", "Less exposed to data center costs, but its valuation is rate-sensitive.", "WATCHING", "Medium", "2027"),
            _n("Ondas (ONDS)", "Needs firm orders and margins to support its valuation; dilution risk.", "WATCHING", "Medium", "2027"),
            _n("SoFi (SOFI)", "Can add customers and profit; funding cost and credit quality matter.", "WATCHING", "Low", "2027"),
            _n("Robinhood (HOOD)", "Can widen its products; would lose if speculative activity falls.", "WATCHING", "Low", "2027"),
            _n("Centrus Energy (LEU)", "Can expand HALEU capacity; the risk is project execution.", "WATCHING", "Low", "2027"),
            _n("IREN (IREN)", "Expanding AI infrastructure; funding, energy and Bitcoin volatility are the risks.", "WATCHING", "Low", "2027"),
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F4B5", "tag": "Portfolio", "title": "Decide your cash level for 2027 before January's data arrives."},
    {"icon": "✂️", "tag": "Risk", "title": "Write down, for each holding, the news that would make you sell it at once."},
    {"icon": "\U0001F3E6", "tag": "AI infra", "title": "Rank your AI names by who funds the growth: own cash, debt or new shares."},
    {"icon": "\U0001F4CA", "tag": "Markets", "title": "Wait for the S&P 500 to reclaim 7,393-7,402 before trusting the squeeze case."},
    {"icon": "\U0001F4C5", "tag": "Macro", "title": "Mark 5, 8 and 27 January: ISM and JOLTS, the jobs report, the Fed decision."},
]

HOT_TAKES = [
    {"take": "Contextul pare tot mai favorabil pentru un „short squeeze”", "cite": _W, "why": "Bullish call after three down days.", "theme": "short-squeeze"},
    {"take": "anul 2027 va fi anul in care \"semintele plantate\" vor produce roadele asteptate.", "cite": _W, "why": "Commits to a 2027 recovery.", "theme": "lessons-2027"},
    {"take": "Ne asteptam la o raportare excelenta din partea conducerii AVGO", "cite": _W, "why": "Earnings call ahead of the report.", "theme": "chips"},
    {"take": "Piata gaseste intotdeauna motive sa revina pe crestere", "cite": _W, "why": "Absolute statement about markets.", "theme": "lessons-2027"},
]


def _c(theme, claim, metric, target, by, condition, entity, who="GrowYourWealth"):
    return {"who": who, "claim": claim, "metric": metric, "target": target, "by": by, "condition": condition, "entity": entity, "theme": theme}


CLAIMS = [
    _c("short-squeeze", "Conditions increasingly favor a short squeeze at the start of 2027.", "short squeeze", "occurs", "early 2027", None, "QQQ"),
    _c("short-squeeze", "The last session of 2026 could end the year on a slightly positive note.", "31 December session", "slightly positive", "2026-12-31", "Bitcoin's upward signal carries over to stocks", None),
    _c("short-squeeze", "The S&P 500 could test 7,300.", "S&P 500", "7,300", None, "AI selling continues and spreads to more stocks", None),
    _c("short-squeeze", "A return above 7,393-7,402 would be the first favorable signal for the S&P 500.", "S&P 500", ">7,393-7,402", None, "yields steady and buyers return", None),
    _c("chips", "Broadcom will deliver an excellent report, with upward pressure on the stock toward the end of January.", "results / share price", "excellent / up", "2027-01", None, "Broadcom (AVGO)"),
    _c("fed-rates", "More Fed rate hikes could become necessary in 2027.", "Fed funds rate", "higher", "2027", "inflation risks persist", None, "Federal Reserve (cited by GrowYourWealth)"),
    _c("fed-rates", "The Fed's next rate decision is on 27 January.", "Fed decision", None, "2027-01-27", None, None),
    _c("fed-rates", "Weekly US jobless claims are due on 31 December.", "jobless claims", None, "2026-12-31", None, None),
    _c("fed-rates", "ISM Manufacturing and JOLTS are due on 5 January.", "ISM / JOLTS", None, "2027-01-05", None, None),
    _c("fed-rates", "The US jobs report is due on 8 January.", "nonfarm payrolls", None, "2027-01-08", None, None),
    _c("chips", "A new step in US legislation on chip exports to China is expected at the start of the year.", "export legislation", "new step", "2027-01", None, "Nvidia (NVDA)"),
    _c("lessons-2027", "2027 will be the year the positions built in 2026 pay off.", "portfolio returns", "recover", "2027", None, None),
]


def _r(a, rel, b, note):
    return {"from": a, "rel": rel, "to": b, "note": note}


RELATIONS = [
    _r("SpaceX (SPCX)", "supplies", "Anthropic", "computing capacity; the deal could be affected by the model-training dispute (WSJ)"),
    _r("AMD (AMD)", "competes_with", "Nvidia (NVDA)", "the alternative for customers who want other accelerators"),
]

LEADS = []

REFERENCES = [
    {"kind": "article", "name": "New York Times", "by": "GrowYourWealth", "note": "Report that SpaceX and Tesla engineers used Anthropic models to train their own systems."},
    {"kind": "article", "name": "Wall Street Journal", "by": "GrowYourWealth", "note": "Report that the dispute could affect the SpaceX-Anthropic compute deal."},
    {"kind": "article", "name": "Nasdaq", "by": "GrowYourWealth", "note": "Source of the intraday Treasury yields and oil prices on 30 December."},
]

PLAYBOOK = []

OTHER_NEWS = [
    {"icon": "\U0001F510", "title": "Cybersecurity was one of the few areas with buyers on 30 December, after reports that the code of some Google AI models was compromised. Investors expect more spending on protecting data, models and infrastructure.", "tag": "Cybersecurity"},
    {"icon": "\U0001F30E", "title": "Diplomatic tension between the US and Cuba continues.", "tag": "Geopolitics"},
]

GLOSSARY = [
    {"term": "Short squeeze", "def": "A sharp price rise caused when short sellers are forced to buy shares back."},
    {"term": "Short interest", "def": "Shares sold short and not yet bought back, shown here as a share of all shares outstanding."},
    {"term": "Discount rate", "def": "The rate used to convert future profits into today's value; when it rises, distant profits are worth less."},
    {"term": "Tax-loss harvesting", "def": "Selling losing positions before year-end to offset taxable gains."},
    {"term": "Santa Claus rally", "def": "Seasonal tendency for stocks to rise in the last five sessions of a year and the first two of the next."},
    {"term": "HALEU", "def": "High-assay low-enriched uranium, a fuel needed by many advanced reactor designs."},
]
