META = {
    "title": "Taurii câștigă teren, dar nu toate acțiunile urcă în aceeași zi",
    "channel": "GrowYourWealth",
    "speakers": "GrowYourWealth",
    "date": "2026-12-22",
    "video_url": "",
    "thread_line": "6 threads · the best three-day rally since April 2025 · Nebius after two downgrades · Super Heavy caught and the 10X SpaceX call · AST, Ondas and Rocket Lab · Nvidia, AMD and Broadcom targets · discipline and the rest of the book",
    "category": "market",
    "region": "ro",
}

_W = "— GrowYourWealth"


def _n(name, blurb, stance="CASUAL MENTION", conviction="None", horizon=None):
    return {"name": name, "blurb": blurb, "stance": stance, "conviction": conviction, "horizon": horizon}


SNAPSHOT = [
    "Source note: built from GrowYourWealth's pasted written note of 22 December (no video), so figures are as the author states them.",
    "The S&P 500 gained **5.9%** in three sessions, its best run since April 2025, then rose again on Monday and has recovered half of its correction.",
    "The author holds 900 Nvidia shares worth $127,296, bought last Thursday, with a personal target of $200.",
    "SpaceX is now the largest position by money invested. The call: a double within two years and at least 10X in 5-10 years.",
    "Nebius took a second downgrade in days (Cantor, target $182 to $125). The author holds almost 2,000 shares and says management has no room left for mistakes.",
    "AST SpaceMobile jumped 16.75% on Monday and Ondas gained 38.07% in three sessions.",
    "The rule now: don't chase stocks already up 30-50%, avoid excessive leverage and rebuild cash.",
    "November PCE and the third Q3 GDP estimate land on 23 December, with a January rate hike still being priced.",
]

THEMES = [
    {
        "id": "rally",
        "tags": ["macro-rates"],
        "color": "green",
        "badge": "Improving",
        "status": "FOUR UP SESSIONS — PCE TEST ON 23 DECEMBER",
        "title": "The best three-day rally since April 2025 recovered half of the correction",
        "lead": "The market turned sharply after two terrible months, and history leans in favor of the bulls, but low volume and rate risk call for reserve.",
        "bullets": [
            "The S&P 500 rose 5.9% from Wednesday to Friday. Excluding April 2025, it is the strongest three-day run since November 2020, and all 11 sectors rose in both of last week's final two sessions.",
            "Since 1950, after a gain of at least 5% in three sessions, the index was higher three months later 75.9% of the time (+5.4% on average) and six months later 72.4% of the time (+10.2%).",
            "Monday's close: S&P 500 7,349.16 (+0.66%), Nasdaq 25,017.28 (+0.52%), Dow 49,799.83 (+0.45%), Russell 2000 2,695.66 (+0.32%). The S&P is about 6% below its record, versus almost 12% last week.",
            "Reservations: volume was below the 20-session average, the 10-year yield edged up, and the SOX fell 0.70% while mega-cap tech and communication services carried the indexes.",
            "PCE and the third Q3 GDP estimate arrive on 23 December at 15:30 Romanian time. Investors still price a **January 2027 hike** (Reuters), the main vulnerability for growth stocks.",
            "Levels: S&P resistance 7,400, support 7,300 / 7,200 / 7,100; Nasdaq resistance 25,500, support 25,000 / 24,888 / 24,500.",
        ],
        "quote": {"text": "Nu este o garantie, dar prefer sa am istoria de partea mea decat impotriva mea.", "cite": _W},
        "watch": None,
        "names": None,
    },
    {
        "id": "nebius",
        "tags": ["ai-infra", "energy"],
        "color": "amber",
        "badge": "Contested",
        "status": "HOLDING — 2027 CAPACITY DELIVERY IN QUESTION",
        "title": "Nebius: Cantor's concerns are fair, the downgrade went too far",
        "lead": "Demand is close to settled with $38.7B of unexecuted contracts; the open question is whether management can build on time and finance it on good terms.",
        "bullets": [
            "Cantor Fitzgerald cut Nebius from overweight to neutral and its target from $182 to $125, days after Baird went from $200 to $110. The stock was at $99.40 (-6.38%) early on Monday, after gaining almost 26% last week.",
            "About $325M of the $980.8M Q3 revenue was a one-off fee. Without it, revenue was ~$656M, almost 30% below Cantor's original estimate. Cantor cut Q4 revenue by 15% and 2027 by 7%, and sees the **$12-13B** 2027 goal at risk.",
            "Cantor flags delays at Vineland (New Jersey), the Pennsylvania campus and third-party data centers. Spending comes long before revenue, so each delay pushes back cash flow, profitability and access to funding.",
            "Vineland: DataOne reportedly reached a deal to phase out temporary gas generators by 16 April 2027, buying time for Bloom Energy fuel cells. If confirmed, it helps deliver Microsoft's remaining capacity.",
            "Pennsylvania: Butler Township gave preliminary approval. Phase one is **680 MW** in two buildings, with up to 1.2 GW of power secured; final approval is pending.",
            "Quarterly revenue: $35.2M in Q4 2024, $227.7M in Q4 2025, then estimates of $1.21B for Q4 2026 and $4.52B for Q4 2027, or 128X in three years and an $18B annualized pace.",
            "The drop could continue toward $90 support. Levels: 106.78 / 106.17 / 102.34 / 100 / 99.31.",
        ],
        "quote": {"text": "Raman optimist pe Nebius pe termen lung, dar consider ca echipa de conducere nu mai are loc de greseli.", "cite": _W},
        "watch": "The author holds almost 2,000 shares. The suggestion that downgrades sometimes help a bigger buyer get in cheaper is personal experience, not something tied to Cantor.",
        "names": [
            _n("Nebius (NBIS)", "Almost 2,000 shares held; long-term optimist, but another major delay would be hard to forgive.", "OWNS", "High", "long term"),
            _n("Microsoft (MSFT)", "Customer waiting for the remaining Vineland capacity."),
            _n("Bloom Energy (BE)", "Supplies the fuel cells replacing Vineland's temporary generators."),
            _n("DataOne", "Reportedly agreed with New Jersey to phase out temporary generators by 16 April 2027."),
        ],
    },
    {
        "id": "spacex",
        "tags": ["space", "ai-infra", "energy"],
        "color": "green",
        "badge": "High conviction",
        "status": "OWNS — LARGEST POSITION BY MONEY INVESTED",
        "title": "Super Heavy is caught, and SpaceX becomes the 10X call",
        "lead": "The booster catch raises the odds of cheap, repeatable orbital transport, the base for a very long-horizon bet on the whole Musk system.",
        "bullets": [
            "SpaceX recovered the version 3 **Super Heavy** booster on Starship Flight 16, launched Monday, 21 December. The upper stage was due to spend about 22.5 hours in orbit before its own catch attempt on Tuesday evening.",
            "Recovering a stage isn't full commercial reuse. The aim is an industrial, repeatable service that enables Starlink growth, larger payloads, lunar missions and orbital infrastructure.",
            "The systems view: Tesla captures energy, Terafab turns it into compute, Grok into intelligence, Optimus into labor, Starlink and X connect people, and Starship takes it off the planet. Each layer makes the next cheaper.",
            "The frame is **Kardashev's** 1964 scale: humanity is around 0.7. If intelligence and labor cost almost nothing, prices fall toward energy and raw materials, which the author calls ultra-abundance.",
            "The stock hasn't reacted: $151.86 (-1.39%) intraday Monday, after a $154.00 Friday close. Highs 156.97 and 156.76, lows 150.83 and 148.48, with 150 as the psychological level.",
        ],
        "quote": {"text": "Ei au vazut o racheta prinsa de un turn. Eu am vazut o civilizatie care invata sa-si paraseasca locul de bastina si sa foloseasca resursele Universului apropiat.", "cite": _W},
        "watch": "This is the author's largest position by money invested, and the note asks to wait for the full mission result before drawing final conclusions.",
        "names": [
            _n("SpaceX (SPCX)", "Largest position by money invested; expects a double within two years and at least 10X in 5-10 years.", "OWNS", "High", "5-10 years"),
        ],
    },
    {
        "id": "space-drones",
        "tags": ["space", "robotics"],
        "color": "green",
        "badge": "Momentum",
        "status": "REBOUND — CONTRACT TERMS STILL TO COME",
        "title": "AST SpaceMobile and Ondas lead the rebound, but revenue has to follow",
        "lead": "The moves are spectacular; the test for all three names is turning partnerships and contracts into sales, cash flow and profit.",
        "bullets": [
            "AST SpaceMobile closed at $32.83 (+16.75%), with a $35.46 high and 53.9M shares traded, about 3.12 times its three-month average. It is up 51.01% from last Wednesday's $21.74 low.",
            "The trigger: a joint venture of telecom operators chose it as first direct-to-phone partner, with commercial service planned for **2027**. The schedule, user numbers, terms and actual revenue are still missing.",
            "Ondas closed at $5.15 (+10.04%), its third straight gain above 10%, for +38.07% in total and +47.99% from the $3.48 low. The author can't call it a short squeeze without current short-interest and borrow-cost data.",
            "Ondas still has to turn autonomous-drone and counter-drone opportunities into **firm orders**, revenue and cash flow without excessive dilution.",
            "Rocket Lab closed at $61.12 (+1.99%), up 20.98% from its $50.52 low, but near the day's low after touching $65.17. Holding 60-61 could set up another try at 65; Neutron, Electron cadence, Space Systems and profit matter in 2027.",
        ],
        "quote": {"text": "Dar un parteneriat se transforma in valoare abia cand ii cunoastem calendarul operational, numarul de utilizatori, conditiile comerciale si veniturile efective.", "cite": _W},
        "watch": None,
        "names": [
            _n("AST SpaceMobile (ASTS)", "Important commercial validation; waiting for schedule, users and revenue.", "POSITIVE VIEW", "Medium", "2027"),
            _n("Ondas (ONDS)", "Three sessions above +10%; needs firm orders without heavy dilution.", "WATCHING", "Medium"),
            _n("Rocket Lab (RKLB)", "Back above $60; 2027 rests on Neutron, Electron cadence and profit.", "WATCHING", "Medium", "2027"),
        ],
    },
    {
        "id": "chip-targets",
        "tags": ["semis", "ai-infra"],
        "color": "green",
        "badge": "Owns",
        "status": "HOLDING — TARGETS FOR A 2027 REBALANCE",
        "title": "Nvidia at $200, AMD at $600, Broadcom at $440: the levels for a 2027 rebalance",
        "lead": "The chip names are diverging after last week's jump, and the author sets personal targets as rebalancing markers, not forecasts.",
        "bullets": [
            "Nvidia closed at $141.44 (+0.16%), its fourth straight gain, after a $145.93 high. The $200 target is +41.40% and would make the 900 shares worth $180,000. CUDA, Blackwell, Rubin and inference demand are the reasons to hold.",
            "Congress is looking at proposals to monitor and trace advanced chips (Reuters). They aren't in force, but could affect foreign markets and compliance costs, for **AMD** as well as Nvidia.",
            "AMD was at $500.56 (-2.39%) intraday after gaining over 22% last week; the $600 target is +19.87%. Consolidation isn't a worry while fundamentals hold.",
            "Broadcom closed at $399.79 (+2.23%) on a day the chip index fell, up about 14.84% since 14 December; the $440 target is +10.06%. Its edge is custom chips and networking, its main risk a few large customers.",
        ],
        "quote": {"text": "Joia trecuta am decis sa cumpar NVIDIA in zona de BOTTOM a ultimilor ani.", "cite": _W},
        "watch": "The purchase is dated last Thursday, but the +18.64% gain is measured from the previous Tuesday's close; the actual entry price isn't given.",
        "names": [
            _n("Nvidia (NVDA)", "900 shares bought last week; personal target $200.", "OWNS", "High", "2027"),
            _n("AMD (AMD)", "Personal target $600; reads the dip as consolidation.", "OWNS", "Medium", "2027"),
            _n("Broadcom (AVGO)", "Personal target $440; custom chips and networking.", "OWNS", "Medium", "2027"),
        ],
    },
    {
        "id": "discipline",
        "tags": ["finance", "mindset", "energy"],
        "color": "blue",
        "badge": "Risk rules",
        "status": "PRIORITY — REBUILD CASH",
        "title": "Don't chase a 50% bounce: rebuild cash while sentiment runs ahead of fundamentals",
        "lead": "Days ago the talk was of new lows, now it is of 2027 opportunities; that swing in mood is where most mistakes come from.",
        "bullets": [
            "The rules: no impulsive buying of stocks up **30-50%** from their lows, no more excessive leverage, and close monitoring of concentration in AI and highly volatile names.",
            "The priority is rebuilding liquidity for future opportunities, with a personal goal of getting back to $3,500,000.",
            "One red day at AMD or Nebius doesn't mean a worse outlook; **not every holding** has to rise on the same day for the portfolio to benefit.",
            "Centrus Energy $79.84 (+0.19%): Amazon signed a huge nuclear power contract with Vistra, and Vistra will order HALEU from Centrus. More enrichment capacity means opportunity and heavy investment.",
            "Tesla closed at $391.54 (-0.46%) near the day's low after touching $406.20, so sellers appeared at the top of the range. IREN fell 4.8%.",
            "Intraday quotes: Palantir $205.80 (+0.75%), Oracle $121.39 (+0.77%) after almost +24% last week, SoFi $13.18 (+0.38%), Robinhood $73.26 (+0.16%).",
        ],
        "quote": {"text": "Sa ne bucuram de revenire, fara sa o transformam in EUFORIE.", "cite": _W},
        "watch": None,
        "names": [
            _n("Centrus Energy (LEU)", "HALEU orders from Vistra are the link that matters; expansion needs heavy investment.", "WATCHING", "Medium"),
            _n("Vistra (VST)", "Signed a nuclear power contract with Amazon and will order HALEU from Centrus."),
            _n("Amazon (AMZN)", "Buyer in the nuclear power contract with Vistra."),
            _n("Tesla (TSLA)", "Sellers appeared above $400.", "WATCHING"),
            _n("Oracle (ORCL)", "Up almost 24% last week.", "WATCHING"),
            _n("Palantir (PLTR)", "Price update only.", "WATCHING"),
            _n("SoFi (SOFI)", "Price update only.", "WATCHING"),
            _n("Robinhood (HOOD)", "Price update only.", "WATCHING"),
            _n("IREN (IREN)", "Down 4.8% on Monday.", "WATCHING"),
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F4B5", "tag": "Portfolio", "title": "Use the rebound to rebuild cash instead of buying what has already jumped."},
    {"icon": "\U0001F3D7️", "tag": "AI infra", "title": "Judge Nebius on energized capacity at Vineland and Butler Township, not on its backlog."},
    {"icon": "\U0001F3AF", "tag": "Markets", "title": "Set rebalancing prices for your winners in advance, as a marker for action rather than a forecast."},
    {"icon": "\U0001F4E1", "tag": "Space", "title": "Ask for schedule, users and revenue before valuing a satellite partnership."},
    {"icon": "⚛️", "tag": "Energy", "title": "Follow the Amazon-Vistra-Centrus chain to see whether AI power demand becomes HALEU orders."},
]

HOT_TAKES = [
    {"take": "o crestere de cel putin 10X pentru SPCX in urmatorii 5-10 ani este realista.", "cite": _W, "why": "A numeric, dated call on the largest position."},
    {"take": "Elon nu construieste companii, ci scrie codul unei civilizatii prospere.", "cite": _W, "why": "Treats seven businesses as one system."},
    {"take": "uneori, din experienta mea, motivul este ca altcineva, mult mai puternic, vrea sa cumpere actiunile acelei companii mai ieftin.", "cite": _W, "why": "Questions the motives behind analyst downgrades."},
    {"take": "Consider ca ingrijorarile Cantor sunt intemeiate, dar s-a exagerat cu ratingul.", "cite": _W, "why": "Accepts the facts, rejects the downgrade."},
    {"take": "Cred ca oamenii inteleg doar 0,1% din impactul acestui lucru.", "cite": _W, "why": "On ultra-abundance from cheap intelligence and labor."},
]


def _c(claim, metric, target, by, condition, entity, who="GrowYourWealth"):
    return {"who": who, "claim": claim, "metric": metric, "target": target, "by": by, "condition": condition, "entity": entity}


CLAIMS = [
    _c("SpaceX stock could double in at most two years, or by the end of 2027 in an optimistic scenario.", "SPCX price", "2X", "2028-12", None, "SpaceX (SPCX)"),
    _c("SpaceX stock can rise at least 10X in the next 5-10 years.", "SPCX price", "10X", "5-10 years", None, "SpaceX (SPCX)"),
    _c("Personal Nvidia target of $200 for a possible 2027 rebalance.", "NVDA price", "$200", "2027", None, "Nvidia (NVDA)"),
    _c("Personal AMD target of $600 for a possible 2027 rebalance.", "AMD price", "$600", "2027", None, "AMD (AMD)"),
    _c("Personal Broadcom target of $440 for a possible 2027 rebalance.", "AVGO price", "$440", "2027", None, "Broadcom (AVGO)"),
    _c("Nebius could fall back toward its $90 support in the short term.", "NBIS price", "$90", "short term", None, "Nebius (NBIS)"),
    _c("Nebius quarterly revenue reaches $4.52B in Q4 2027, an $18B annualized pace.", "quarterly revenue", "$4.52B", "2027-12", "if estimates are confirmed", "Nebius (NBIS)"),
    _c("Nebius will miss even the low end of management's guided range, putting the $12-13B 2027 goal at risk.", "2027 revenue goal", "below $12B", "2027-12", None, "Nebius (NBIS)", "Cantor (cited by GrowYourWealth)"),
    _c("Temporary gas generators at Vineland are phased out by 16 April 2027.", "generator phase-out", "complete", "2027-04-16", "if the reported DataOne agreement is confirmed", "Nebius (NBIS)"),
    _c("AST SpaceMobile's direct-to-phone commercial service launches in 2027.", "commercial service", "launched", "2027", None, "AST SpaceMobile (ASTS)"),
    _c("The Starship upper-stage recovery attempt takes place on the evening of 22 December.", "upper-stage recovery", "attempted", "2026-12-22", None, "SpaceX (SPCX)"),
    _c("November PCE decides the next move: below expectations supports the rally, above them lifts yields and pressures tech.", "PCE inflation", "vs expectations", "2026-12-23", None, None),
]


def _r(a, rel, b, note):
    return {"from": a, "rel": rel, "to": b, "note": note}


RELATIONS = [
    _r("Microsoft (MSFT)", "customer_of", "Nebius (NBIS)", "remaining capacity to be delivered at Vineland"),
    _r("Bloom Energy (BE)", "supplies", "Nebius (NBIS)", "fuel cells for the Vineland site"),
    _r("Amazon (AMZN)", "customer_of", "Vistra (VST)", "nuclear power contract"),
    _r("Vistra (VST)", "customer_of", "Centrus Energy (LEU)", "will order HALEU"),
]

OTHER_NEWS = [
    {"icon": "\U0001F4F0", "title": "Sources cited: Reuters, Spaceflight Now, Interesting Engineering, Cantor Fitzgerald, Baird and the Bureau of Economic Analysis, plus Alex's Nebius analysis from the previous day.", "tag": "Sources"},
]

GLOSSARY = [
    {"term": "Kardashev scale", "def": "Ranks civilizations by the energy they can use: a planet's (Type I), a star's (Type II) or a galaxy's (Type III)."},
    {"term": "HALEU", "def": "High-assay low-enriched uranium, fuel for many advanced reactor designs."},
    {"term": "Short squeeze", "def": "A price jump amplified when short sellers are forced to buy shares back."},
    {"term": "SOX", "def": "The Philadelphia Semiconductor Index, a benchmark for US-listed chip stocks."},
    {"term": "Asset-light model", "def": "Growing with capacity or fees that don't require the company to own all the infrastructure."},
]
