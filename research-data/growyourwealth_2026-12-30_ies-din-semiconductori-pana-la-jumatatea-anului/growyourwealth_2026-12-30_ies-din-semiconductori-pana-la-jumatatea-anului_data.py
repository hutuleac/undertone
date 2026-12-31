META = {
    "title": "Ies din semiconductori până la jumătatea anului",
    "channel": "GrowYourWealth",
    "speakers": "GrowYourWealth",
    "date": "2026-12-30",
    "video_url": "",
    "thread_line": "6 threads · exit from Nvidia, AMD and Broadcom by mid-2027 · bank stock picks for 2027 · Treasury yields above 5% · SpaceX and Nvidia chips · Nebius and Oracle financing · how to spot a market bottom",
    "category": "market",
    "region": "ro",
}

_W = "— GrowYourWealth"


def _n(name, blurb, stance="CASUAL MENTION", conviction="None", horizon=None, who="GrowYourWealth", levels=None):
    n = {"name": name, "blurb": blurb, "who": who, "stance": stance, "conviction": conviction, "horizon": horizon}
    if levels:
        n["levels"] = levels
    return n


SNAPSHOT = [
    "Source note: built from GrowYourWealth's pasted written note of 30 December (no video), so figures are as the author states them.",
    "The author will leave semiconductors gradually by **mid-2027**, moving from companies that build AI to companies that profit from it.",
    "Nvidia is absent from all ten bank lists in the note, while Broadcom is the most frequent pick, with five banks.",
    "The 10-year Treasury yield touched **5.105%**, its highest since 4 December. The author sees yields as a more lasting risk than the Cuba conflict.",
    "The Fed funds range is 4.00-4.25%, with an 82.7% estimated chance of another hike in January.",
    "Second straight decline on 29 December: S&P 500 -0.34%, Nasdaq -0.61%, Dow -0.05%, Russell 2000 -0.22%. All four are still up for the year.",
    "Press reports put possible 2027 SpaceX purchases of Nvidia chips at up to $250B; the author leaves them out of estimates until confirmed.",
]

THEMES = [
    {
        "id": "semis-exit",
        "tags": ["semis", "ai-infra"],
        "color": "red",
        "badge": "High conviction",
        "status": "PLANNED — GRADUAL EXIT BY MID-2027",
        "title": "The author will exit semiconductors by mid-2027, including Nvidia, AMD and Broadcom",
        "lead": "The money is moving from companies that build AI to those that profit from it, and the author wants to be there before it is obvious.",
        "bullets": [
            "The exit is gradual, **not a panic sale**. In the last sessions of 2026 the author makes no impulsive trades, rebuilds cash and reviews total exposure to growth companies.",
            "The trigger is the way banks built their 2027 lists. The author calls Nvidia's absence the strongest signal in them.",
            "Nvidia faces three risks: trade restrictions, custom accelerators and whether customers' AI spending pays off. It closed at $140.11 (-1.23%) on 29 December.",
            "AMD is directly exposed to China export curbs. In 2027 the author tracks Instinct's market share, the ROCm ecosystem and Data Center margins, and wants firm orders as proof.",
            "Broadcom remains the important alternative through custom accelerators and networking, but an analysis raises a possible large increase in financing guarantees for its customers. Orders count only if customers can pay.",
            "**Trump** is letting the law limiting China's access to advanced AI chips pass without signing it. The author sees one more reason to cut exposure, but not a general export ban.",
        ],
        "quote": {"text": "accentul se muta de la cei care dezvolta inteligenta artificiala la cei care profita de pe urma ei", "cite": _W},
        "watch": "The author admits Broadcom is on five bank lists, so this is not a general retreat from the sector.",
        "names": [
            _n("Nvidia (NVDA)", "Held; to be sold gradually with the rest of the chip exposure by mid-2027.", "SELLING-REDUCING", "High", "by mid-2027"),
            _n("AMD (AMD)", "Held; part of the planned chip exit, with direct exposure to China curbs.", "SELLING-REDUCING", "Medium", "by mid-2027"),
            _n("Broadcom (AVGO)", "Held; part of the planned chip exit, though still called the important alternative in AI infrastructure.", "SELLING-REDUCING", "Medium", "by mid-2027"),
        ],
    },
    {
        "id": "bank-picks",
        "tags": ["finance", "software", "semis"],
        "color": "amber",
        "badge": "Contested",
        "status": "PUBLISHED — BANK PICKS FOR 2027",
        "title": "Ten banks' 2027 picks: Broadcom leads with five, Amazon and Microsoft have four, Nvidia none",
        "lead": "The author reads the lists as a shift toward companies that already earn money from AI, though six of the ten still include a chip stock.",
        "bullets": [
            "Most frequent: Broadcom 5 banks, Amazon 4, Microsoft 4, Alphabet 3, CrowdStrike 2, Eli Lilly 2. JPMorgan left Nvidia out of its 68 stocks with upside.",
            "**Goldman Sachs** goes against the crowd with undervalued stocks and energy: FSLR, CLF, CCL, SPHR, AGX, IBKR, KR.",
            "Morgan Stanley: MSFT (target $650), AAPL, GOOGL, KO, LLY, EQIX, CRWD, PANW. JPMorgan: META, AMZN, GOOGL, AVGO, LLY, SHOP, WMT, AXP.",
            "Bank of America: DIS, AVGO, MRVL, MU, SNPS, with a warning that chips could fall another 10-15% before the bottom. Wells Fargo: AMD first, AVGO, CRWD, with Micron downgraded.",
            "UBS picks companies already profiting from AI: GS, UNH, MMM, PLTR. Barclays: CAT (raised to overweight), AMZN, AVGO.",
            "Citi: UAL as top pick with 61% upside, TXN, MSFT, AZN. Evercore ISI: AMZN as top pick with a $355 target, MSFT, AVGO.",
            "Deutsche Bank is the most optimistic on the S&P 500, with a 9,000 target: MSFT, AMZN, GOOGL.",
        ],
        "quote": {"text": "Absenta NVDA mi se pare cel mai puternic semnal din toate aceste liste.", "cite": _W},
        "watch": "The lists only partly support a chip exit: the most frequent pick is a chip company, and Bank of America still backs the sector despite its warning.",
        "names": [
            _n("Microsoft (MSFT)", "Main software recommendation, target $650.", "POSITIVE VIEW", "High", "2027", "Morgan Stanley", [{"type": "target", "value": "$650", "date": None}]),
            _n("Amazon (AMZN)", "Top pick, target $355.", "POSITIVE VIEW", "High", "2027", "Evercore", [{"type": "target", "value": "$355", "date": None}]),
            _n("AMD (AMD)", "First on the bank's list.", "POSITIVE VIEW", "High", "2027", "Wells Fargo"),
            _n("Caterpillar (CAT)", "Raised to overweight.", "POSITIVE VIEW", "Medium", "2027", "Barclays"),
            _n("Palantir (PLTR)", "Picked among companies that already profit from AI.", "POSITIVE VIEW", "Medium", "2027", "UBS"),
            _n("CrowdStrike (CRWD)", "On two bank lists; the author calls cybersecurity the new consensus.", "POSITIVE VIEW", "Medium", "2027", "Morgan Stanley"),
            _n("Palo Alto Networks (PANW)", "Listed alongside CrowdStrike.", "POSITIVE VIEW", "Medium", "2027", "Morgan Stanley"),
            _n("Eli Lilly (LLY)", "On two bank lists.", "POSITIVE VIEW", "Medium", "2027", "JPMorgan"),
            _n("Micron (MU)", "On Bank of America's list, but downgraded by Wells Fargo."),
        ],
    },
    {
        "id": "yields-fed",
        "tags": ["macro-rates"],
        "color": "red",
        "badge": "Headwind",
        "status": "WATCH — FED MINUTES, 30 DECEMBER",
        "title": "Treasury yields above 5% worry the author more than Cuba",
        "lead": "The 10-year touched 5.105%, which cuts the value of future profits, makes bonds more attractive and raises funding costs.",
        "bullets": [
            "The 10-year reached its highest level since 4 December, per Reuters; Edward Jones put it near 5.06% late in the day.",
            "The $44B 7-year auction was weak: 4.985% against 4.971% expected, bid-to-cover 2.30 against 2.43 before, and indirect buyers at 50.5% against 58.2%.",
            "The Fed funds range is 4.00-4.25% and the estimated chance of a January hike is 82.7%. Much of a restrictive message is therefore priced in.",
            "Closes on 29 December: S&P 500 7,393.40 (-0.34%), Nasdaq 24,936.33 (-0.61%), Dow 50,455.94 (-0.05%), Russell 2000 2,686.33 (-0.22%). Year to date: +8.0%, +7.3%, +5.0% and +8.2%.",
            "Participation worsened: 862 NYSE stocks rose and 1,322 fell, a ratio of 0.65 against 0.81 the day before. About 58% of the S&P 500 closed lower, per Associated Press.",
            "Energy rose while Big Tech and chips fell. Alphabet lost about 1.6% after reports that the code of some Gemini models was compromised.",
            "On Cuba, which broke diplomatic ties after the US military intervention, Reuters says the lack of a significant military response and limited trade links eased economic fears.",
        ],
        "quote": {"text": "randamentele pot fi pentru noi un risc mai persistent decat conflictul militar limitat din Cuba.", "cite": _W},
        "watch": None,
        "names": [
            _n("Alphabet (GOOGL)", "Down about 1.6% on the Gemini code security reports; on three bank lists for 2027."),
        ],
    },
    {
        "id": "spacex-space",
        "tags": ["space", "ai-infra"],
        "color": "amber",
        "badge": "Developing",
        "status": "WATCH — UNCONFIRMED CHIP PURCHASE",
        "title": "SpaceX may buy up to $250B of Nvidia chips, just as capital gets more expensive",
        "lead": "The author won't add the reported purchase to Nvidia estimates until it is confirmed; Rocket Lab's 2027 comes down to execution.",
        "bullets": [
            "The $250B figure comes from the financial press. If confirmed, it means more demand for Nvidia and more computing power for SpaceX, but a very large need for capital.",
            "**Elon Musk** also commented on reports of possible price cuts, stressing that Nvidia's pricing is consistent.",
            "At SpaceX the author keeps tracking Starship, Starlink, Starshield, launch pace and income from orbital infrastructure.",
            "**Rocket Lab** will be decided by Neutron, Electron launch frequency, Space Systems contracts and turning orders into revenue.",
            "Security technology stays strategically relevant for SpaceX, Rocket Lab, Ondas and Palantir, but the author found no new confirmed contracts that justify changing estimates over Cuba.",
            "For AST SpaceMobile the points to follow are launches, the constellation, commercial service and funding.",
        ],
        "quote": None,
        "watch": None,
        "names": [
            _n("SpaceX (SPCX)", "Listed among the portfolio companies; tracks Starship, Starlink, Starshield and the capital need behind a possible chip program.", "WATCHING", "Medium", "2027"),
            _n("Rocket Lab (RKLB)", "Held; 2027 depends on Neutron, Electron cadence and turning orders into revenue.", "OWNS", "Medium", "2027"),
            _n("AST SpaceMobile (ASTS)", "Held; launches, commercial service and funding in focus.", "OWNS", "Low"),
        ],
    },
    {
        "id": "funding-test",
        "tags": ["ai-infra", "finance"],
        "color": "amber",
        "badge": "Execution test",
        "status": "HOLDING — FUNDING COSTS IN FOCUS",
        "title": "Nebius is hurt most by expensive capital, and Oracle must fund its own backlog",
        "lead": "The author holds Nebius, Oracle, Palantir, Tesla and Ondas; high yields hit hardest the companies that need outside money to grow.",
        "bullets": [
            "**Nebius** closed at $91.11 (-2.93%), about 14.18% below its 18 December close. The risk is heavy investment, funding cost and a strict commercial calendar; the author hasn't confirmed any new official data center delay.",
            "**Oracle**: a growing order book is not enough if fulfilling it damages the balance sheet. Watch OCI growth, conversion of contracts, capital spending, free cash flow and debt.",
            "**Palantir** is under pressure from yields above 5% because of its high multiple. Commercial revenue, AIP adoption and government contracts matter more than geopolitics.",
            "**Ondas** closed at $4.98 (+0.81%) against a falling Nasdaq, but well below its $5.33 high, a sign of selling at higher prices.",
            "**Tesla** is about to publish Q4 production and deliveries, to be read with demand, Robotaxi, FSD, Energy and robotics. China and yields are background risks.",
            "SoFi, Robinhood, Centrus and IREN: no sufficiently verified closing prices or new announcements. The points to follow are funding, credit quality, trading volumes, HALEU contracts and GPU supply.",
        ],
        "quote": {"text": "randamentele mari lovesc mai tare companiile care au nevoie de finantare externa ca sa creasca.", "cite": _W},
        "watch": "All of these appear under the author's portfolio companies, so the views come from a disclosed holder.",
        "names": [
            _n("Nebius (NBIS)", "Held; the most visible loser, down about 14% since 18 December.", "OWNS", "Medium"),
            _n("Oracle (ORCL)", "Held; AI infrastructure funding is the main problem.", "OWNS", "Medium"),
            _n("Palantir (PLTR)", "Held; strategically relevant, but its multiple suffers from yields above 5%.", "OWNS", "Medium"),
            _n("Tesla (TSLA)", "Held; Q4 production and deliveries are next.", "OWNS", "Medium"),
            _n("Ondas (ONDS)", "Held; stronger than the Nasdaq, with selling near $5.33.", "OWNS", "Medium"),
            _n("SoFi (SOFI)", "Held; funding cost, interest margin and credit quality.", "OWNS", "Low"),
            _n("Robinhood (HOOD)", "Held; volumes, crypto and customer activity.", "OWNS", "Low"),
            _n("Centrus Energy (LEU)", "Held; HALEU contracts and production capacity.", "OWNS", "Low"),
            _n("IREN (IREN)", "Held; AI infrastructure funding, GPU supply and Bitcoin.", "OWNS", "Low"),
        ],
    },
    {
        "id": "market-behavior",
        "tags": ["finance"],
        "color": "gray",
        "badge": "Method",
        "status": "WATCH — S&P 7,376.74 DOWN, 7,400 UP",
        "title": "How the author looks for a bottom: red opens that keep closing green",
        "lead": "In a correction, repeated weak opens followed by closes near the day's high show that buyers are taking over from sellers.",
        "bullets": [
            "In the falling phase the market opens green, every rise is sold and the day closes near its low.",
            "The change comes when it opens red, buyers step in and it closes near the high, **repeatedly**.",
            "Size matters: a day that opens at -3% and closes at -0.2% says more about buyers than one that opens at +3% and closes at +0.2%.",
            "For single stocks, buyers must stay active until the close, not just appear at some point.",
            "S&P 500 levels: 7,376.74 and 7,300 below, 7,418.03 and 7,430.93 above. A softer Fed message could bring it back over 7,400.",
            "The Santa rally had shrunk to about +0.20% after three sessions, with four left through 5 January.",
        ],
        "quote": {"text": "Deschidere pe rosu si inchidere pe verde: au castigat cumparatorii.", "cite": _W},
        "watch": None,
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F4C9", "tag": "Semis", "title": "Add up your total chip exposure and decide now what would make you cut it, and by when."},
    {"icon": "\U0001F9FE", "tag": "AI infra", "title": "Check whether a supplier's customers can pay, not only how many orders it has."},
    {"icon": "\U0001F4CA", "tag": "Markets", "title": "Compare opens with closes over several days before calling a bottom."},
    {"icon": "\U0001F3E6", "tag": "Macro", "title": "Follow the 10-year yield before adding companies that depend on outside funding."},
]

HOT_TAKES = [
    {"take": "Eu voi face asta pana la jumatatea anului, cu siguranta!!!", "cite": _W, "why": "Commits to a dated exit from semiconductors.", "theme": "semis-exit"},
    {"take": "Absenta NVDA mi se pare cel mai puternic semnal din toate aceste liste.", "cite": _W, "why": "Reads an omission as a sell signal.", "theme": "bank-picks"},
    {"take": "piata a recompensat pana acum potentialul, iar de acum ar putea recompensa mai mult companiile care il transforma in venituri, profit si flux de numerar.", "cite": _W, "why": "Calls a change of market regime.", "theme": "semis-exit"},
    {"take": "Nu conteaza doar cate comenzi primeste compania, ci si daca clientii au cu ce sa le plateasca.", "cite": _W, "why": "Questions the quality of Broadcom's orders.", "theme": "semis-exit"},
]


def _c(theme, claim, metric, target, by, condition, entity, who="GrowYourWealth"):
    return {"who": who, "claim": claim, "metric": metric, "target": target, "by": by, "condition": condition, "entity": entity, "theme": theme}


CLAIMS = [
    _c("semis-exit", "The author will be out of semiconductors by the middle of 2027.", "semiconductor exposure", "exited", "2027-06", None, None),
    _c("bank-picks", "Semiconductors could fall another 10-15% before reaching the bottom.", "semiconductor sector", "-10% to -15%", None, None, None, "Bank of America (cited by GrowYourWealth)"),
    _c("bank-picks", "The S&P 500 will reach 9,000.", "S&P 500", "9,000", "2027", None, None, "Deutsche Bank (cited by GrowYourWealth)"),
    _c("bank-picks", "Microsoft has a $650 price target.", "share price", "$650", "2027", None, "Microsoft (MSFT)", "Morgan Stanley (cited by GrowYourWealth)"),
    _c("bank-picks", "Amazon has a $355 price target.", "share price", "$355", "2027", None, "Amazon (AMZN)", "Evercore (cited by GrowYourWealth)"),
    _c("bank-picks", "United Airlines has 61% upside.", "share price", "+61%", "2027", None, "United Airlines (UAL)", "Citi (cited by GrowYourWealth)"),
    _c("yields-fed", "The estimated probability of a Fed hike in January is 82.7%.", "Fed hike probability", "82.7%", "2027-01", None, None),
    _c("spacex-space", "SpaceX could buy up to $250B of Nvidia chips in 2027, according to the financial press.", "chip purchases", "$250B", "2027", "if the program is confirmed", "SpaceX (SPCX)"),
    _c("market-behavior", "The S&P 500 can return above 7,400.", "S&P 500", ">7,400", None, "softer Fed minutes, steadier yields and a partial chip recovery", None),
    _c("market-behavior", "If the minutes point to more hikes, 7,376.74 becomes the S&P 500 level to watch.", "S&P 500", "7,376.74", None, "the minutes signal additional hikes", None),
    _c("yields-fed", "The Fed minutes are published on 30 December.", "Fed minutes", None, "2026-12-30", None, None),
]


def _r(a, rel, b, note):
    return {"from": a, "rel": rel, "to": b, "note": note}


RELATIONS = [
    _r("Broadcom (AVGO)", "competes_with", "Nvidia (NVDA)", "custom accelerators against general-purpose ones"),
]

LEADS = []

REFERENCES = [
    {"kind": "article", "name": "Reuters", "by": "GrowYourWealth", "note": "Source for the 10-year yield high and the limited economic effect of the Cuba conflict."},
    {"kind": "article", "name": "Associated Press", "by": "GrowYourWealth", "note": "Source for the share of S&P 500 stocks that closed lower."},
    {"kind": "study", "name": "2027 stock recommendations from ten investment banks", "by": "GrowYourWealth", "note": "The lists behind the decision to leave semiconductors."},
]

PLAYBOOK = [
    {"name": "Spot a possible market bottom", "when": "In a correction or a very volatile stretch",
     "steps": ["Note each day whether the market opens red or green and where it closes in the day's range.",
               "Look for a repeated switch from green opens that close near the low to red opens that close near the high.",
               "Weigh the size of the recovery from open to close, not only the color.",
               "On single stocks, check that buyers stay active until the close."]},
]

OTHER_NEWS = [
    {"icon": "\U0001F30F", "title": "China condemned the US intervention in Cuba, while foreign minister Wang Yi also spoke of progress with Washington. The author reads it as Beijing avoiding a direct confrontation.", "tag": "Geopolitics"},
    {"icon": "\U0001F52D", "title": "The author's opportunities of the decade are AI, space, autonomous drones, robotics and energy. The three risks for 2027 are restrictive Fed policy, the US-China technology conflict and AI infrastructure funding.", "tag": "Markets"},
]

GLOSSARY = [
    {"term": "Bid-to-cover ratio", "def": "Total bids divided by the amount sold at a bond auction; a lower number means weaker demand."},
    {"term": "Indirect bidders", "def": "Auction buyers who bid through dealers, often used as a gauge of foreign demand for US debt."},
    {"term": "RPO", "def": "Remaining performance obligations: signed contract value not yet recognized as revenue."},
    {"term": "Custom accelerator", "def": "An AI chip designed for one large customer's needs, as opposed to a general-purpose GPU."},
    {"term": "Overweight", "def": "An analyst rating that suggests holding more of a stock than its benchmark weight."},
]
