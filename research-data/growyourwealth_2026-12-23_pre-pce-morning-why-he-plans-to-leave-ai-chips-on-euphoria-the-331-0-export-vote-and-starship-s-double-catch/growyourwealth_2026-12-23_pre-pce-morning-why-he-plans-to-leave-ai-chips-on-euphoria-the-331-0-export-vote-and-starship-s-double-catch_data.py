META = {
    "title": "Pre-PCE morning: why he plans to leave AI chips on euphoria, the 331-0 export vote and Starship's double catch",
    "channel": "GrowYourWealth",
    "speakers": "GrowYourWealth",
    "date": "2026-12-23",
    "video_url": "",
    "thread_line": "6 threads · the exit plan and algorithmic markets · FundaAI's post-2028 demand question · rates, debt and today's PCE · Starship and space names · chips after the export vote · neoclouds and the rest",
    "category": "market",
    "region": "ro",
}

_W = "— GrowYourWealth"


def _n(name, blurb, stance="CASUAL MENTION", conviction="None", horizon=None):
    return {"name": name, "blurb": blurb, "stance": stance, "conviction": conviction, "horizon": horizon}


SNAPSHOT = [
    "Source note: built from GrowYourWealth's pasted written note of 23 December (no video, untitled), so the headline is descriptive and figures are as the author states them.",
    "He plans to exit AMD, Nvidia, Broadcom, Nebius and IREN on a possible euphoric spike by **June-July 2027**, and may sell the whole portfolio if greed is extreme and VIX is under 14.",
    "FundaAI's question drives the plan: AI models are getting far cheaper to run just as hundreds of billions go into infrastructure, so demand could slow after 2028.",
    "Tuesday ended a four-day winning streak: S&P 500 -0.42%, Nasdaq -1.08%, after the House voted **331-0** for tougher chip-export controls.",
    "The Fed is boxed in: 10-year at 5.02%, inflation at 3.7%, two hikes already this year and over $1T of net interest in fiscal 2026.",
    "SpaceX caught both Starship stages in one orbital mission, a first, yet the stock closed down 0.94% at $150.35.",
    "Portfolio change: **Nvidia is in, Meta is out**. Broadcom gets a deliberately larger weight.",
    "November PCE at 15:30 Romanian time sets the tone for the last week of the year.",
]

THEMES = [
    {
        "id": "exit-plan",
        "tags": ["finance", "ai-infra"],
        "color": "amber",
        "badge": "Strategy change",
        "status": "PLANNED — EXIT ON EUPHORIA BY JUNE-JULY 2027",
        "title": "Leave AI hardware on euphoria, because algorithms now move prices before fundamentals",
        "lead": "He wants to sell his five AI hardware names into strength, then wait for panic to rebuild, because market structure has changed.",
        "bullets": [
            "The planned exits are **AMD, Nvidia, Broadcom, Nebius and IREN**, by the second half of 2027, on a euphoric moment that could come by June-July.",
            "He is considering selling everything once the portfolio is highly profitable and above its prior all-time high, VIX is under 14 and greed is extreme. He would rebuild in extreme fear with VIX above 20.",
            "Hedge funds' gross equity exposure rose from $4.6T in 2024 to $8.7T in 2026 (Goldman Sachs). Quant funds hold $4.4T of it, up 124% in two years, versus $1.9T at traditional fundamental funds.",
            "A company can post great results and still fall 8% when volatility jumps, momentum flips or a trade gets crowded, because several funds liquidate the same positions and other algorithms follow.",
            "He isn't trying to beat these funds, only to use the prices they create. The individual's edge is being able to sit through **6-12 months** of volatility without a risk manager forcing a sale.",
        ],
        "quote": {"text": "Tocmai de aceea vreau sa ies de pe aceste pozitii pe euforie, nu pe panica.", "cite": _W},
        "watch": "Nvidia entered the portfolio only recently and is already on the exit list, so his ownership here is a trade with a planned end, not an open-ended hold.",
        "names": [
            _n("Goldman Sachs (GS)", "Source of the hedge-fund exposure figures."),
            _n("Meta (META)", "Left the portfolio last week; now followed only for how its AI budget affects suppliers."),
        ],
    },
    {
        "id": "ai-demand-2028",
        "tags": ["ai-infra"],
        "color": "amber",
        "badge": "Contested",
        "status": "OPEN QUESTION — DEMAND AFTER 2028",
        "title": "FundaAI asks whether AI demand can absorb the build-out after 2028",
        "lead": "Efficiency gains are arriving just as record capital goes into data centers; whether paid use grows fast enough is, for him, the central question of the AI thesis.",
        "bullets": [
            "FundaAI's figures: OpenAI cut inference hardware costs by **72%**, and DeepSeek cut long-term cache storage needs by 87.5%.",
            "Anthropic's training-spend growth could slow from 208% in 2027 to just 6% in 2030.",
            "Bear case: demand fails to absorb the new capacity, leading to lower GPU utilization, lower rental rates and weaker demand for memory and storage.",
            "His counterpoint: cheaper AI doesn't automatically mean less compute, because it becomes **profitable in uses** that made no financial sense before.",
            "FundaAI includes the same exception: lab demand could moderate after 2028 unless new paid workloads expand enough.",
        ],
        "quote": {"text": "pot adoptarea si monetizarea sa creasca suficient de repede incat sa absoarba volumul fara precedent de infrastructura construit acum?", "cite": _W},
        "watch": "He says outright that he doesn't know the answer.",
        "names": [
            _n("FundaAI", "Research firm behind the post-2028 AI infrastructure slowdown question."),
            _n("OpenAI", "Cut inference hardware costs by 72%, per FundaAI."),
            _n("DeepSeek", "Cut long-term cache storage needs by 87.5%, per FundaAI."),
            _n("Anthropic (ANT)", "Training-spend growth could slow to 6% in 2030; shares fell about 11% in two days.", "UNCERTAIN"),
        ],
    },
    {
        "id": "fed-debt-pce",
        "tags": ["macro-rates", "policy"],
        "color": "red",
        "badge": "Macro risk",
        "status": "WATCH — NOVEMBER PCE, 23 DECEMBER",
        "title": "The Fed can't rescue stocks, bonds and the economy at the same time",
        "lead": "Stocks and yields are rising together, so a strong market quietly makes US debt more expensive, and falling yields tend to need a stock scare.",
        "bullets": [
            "The S&P 500 had its best three-day run since April 2025 (+5.9%) in the same week the 10-year went back above 5%; it was 1.46% five years ago. Tuesday's yields: 10-year 5.02%, 2-year 4.85%, 30-year 5.41%.",
            "Net interest passed $1T in fiscal 2026 for the first time, more than military spending. Interest paid over 12 months was $1.4T, versus $565B five years ago; debt is $40.86T, and a ~5% average rate would mean about $2T a year.",
            "A 30-year mortgage costs 7.15%, versus 6.21% a year ago and 3.12% five years ago. On $400,000 that is about $2,702 a month, up from $2,452 and $1,712.",
            "The reverse case: from 4 November to 15 December the S&P fell 10.3% while the 10-year eased only from 4.90% to 4.84%. The top 10% of earners drive almost half of consumption, and November payrolls fell by 6,000.",
            "The Fed hiked in September and December to 4.00%-4.25%, with inflation at 3.7%. Governor **Christopher Waller** left another 25 bp in January open.",
            "PCE consensus: headline +0.1% m/m and 3.7% y/y; core +0.2% and 3.4%. Constructive is core at or below 0.2% and 3.3%, with the 10-year under 5%: hold core positions and don't chase a 6-8% open.",
            "Risk case is core at 0.3% or 3.5% and above, with the 10-year at 5.10%-5.15%: no panic selling, keep cash, and add only on pure price dislocations around NVDA $130, AVGO $378-380, SPCX $146 and NBIS $90.",
        ],
        "quote": {"text": "Actiunile si randamentele cresc impreuna. Asta e problema.", "cite": _W},
        "watch": None,
        "names": None,
    },
    {
        "id": "space",
        "tags": ["space"],
        "color": "green",
        "badge": "Milestone",
        "status": "CONFIRMED — BOTH STARSHIP STAGES CAUGHT",
        "title": "SpaceX caught both Starship stages, and the stock still closed lower",
        "lead": "Full reuse changes the 2027-2028 economics in his view, but the catch landed in the middle of systematic Nasdaq-100 selling.",
        "bullets": [
            "Flight 16 put 24 Starlink V3 satellites in orbit. The tower caught Booster 23 on Monday, 6.5 minutes after liftoff, and Ship 43 on Tuesday at 21:46 Romanian time. **Elon Musk** says both are in good shape and will fly again.",
            "SpaceX closed at $150.35 (-0.94%) after a December run from $113 to $157. Support 146-147, resistance 153-157.",
            "Full reuse should cut cost per kilogram, speed up V3 deployment, lift margins and lower NASA Artemis risk. For Q1 2027 he tracks how fast both vehicles fly again and the monthly V3 cadence.",
            "Rocket Lab fell 7.98% to $56.24 with no negative news of its own. The $8B **Iridium** deal closed on 20 December, a structural jump for Space Systems; Electron #104 (LOXSAT) was due today. Critical support 54-55.",
            "AST SpaceMobile fell 8.25% to $30.12 after +16.75% on Monday, and still leads the portfolio over a week (+31.07%). The AT&T, T-Mobile and Verizon venture agreed in principle to make it its first strategic direct-to-phone partner; definitive contracts are missing.",
        ],
        "quote": {"text": "Piata ne-a livrat cea mai mare reducere a riscului tehnologic din istoria SpaceX la un pret cu aproape 1% mai jos decat luni.", "cite": _W},
        "watch": None,
        "names": [
            _n("SpaceX (SPCX)", "Full Starship reuse radically improves the 2027-2028 case; $146 is a level for selective adding.", "OWNS", "High", "2027-2028"),
            _n("Rocket Lab (RKLB)", "Held; Iridium closed, critical support $54-55.", "OWNS", "Medium"),
            _n("AST SpaceMobile (ASTS)", "Held; carrier deal only in principle, commercial service estimated for 2027.", "OWNS", "Medium", "2027"),
            _n("Iridium (IRDM)", "Acquired by Rocket Lab in an $8B deal closed 20 December."),
            _n("AT&T (T), T-Mobile (TMUS), Verizon (VZ)", "Joint venture agreed in principle to partner with AST SpaceMobile."),
        ],
    },
    {
        "id": "chips-export",
        "tags": ["semis", "policy"],
        "color": "amber",
        "badge": "Owns",
        "status": "HOLDING — EXPORT BILL AWAITS TRUMP",
        "title": "Chips took the export vote and an Nvidia downgrade; Broadcom held up best",
        "lead": "Congress passed one of the harshest chip-control packages in US history, and the reaction separated Broadcom's buyers from AMD's disappointed ones.",
        "bullets": [
            "If Trump signs, China gets less access to advanced AI chips and fab equipment and can't even rent GPUs in data centers abroad. China has warned of retaliation; Micron and SanDisk sold off too.",
            "AMD fell 5.80% to $475.64 from $504.94, still +14.39% on the week. Supply-chain data points to ~1.28M MI400 accelerators in 2027, MI500 in Q1 2028 and EPYC rising from 3.6M in Q1 to 5.1M in Q4 2027. The key variable is **CoWoS** capacity in the second half.",
            "Nvidia fell 4.60% to $134.93. S&P Global Ratings cut it from AA to AA- with a negative outlook, citing internal-control weaknesses but no reporting errors, and Michael Burry left his calls. Support 130-133, then 118-122.",
            "Why he bought Nvidia: a ~$3.39T market cap against Q3 FY2027 revenue of $115.8B (+103%), data center $107.6B and a 74.92% gross margin. A further downgrade could hurt partners and neoclouds financed with its support.",
            "Broadcom fell only 2.71% to $388.94, bought up from $378.66 to within 75 cents of the day's high. Q4 FY2026 revenue was $35.44B (+96.7%), AI chips $22.3B (62.9%), and the Q1 guide is $38.7B.",
            "Broadcom's risk is **Anthropic**: it agreed to guarantee up to $72B in the capacity financing structure, so the credit quality of top AI customers becomes a real variable for 2027-2028.",
        ],
        "quote": {"text": "Calitatea creditului clientilor AI de top devine o variabila reala pentru 2027–2028.", "cite": _W},
        "watch": "He holds all three and plans to sell them on euphoria, so the positive case comes from a disclosed position.",
        "names": [
            _n("Nvidia (NVDA)", "Newly added; discount reflects known ASIC, China and governance risks. On the exit list.", "OWNS", "Medium", "exit on euphoria by mid-2027"),
            _n("AMD (AMD)", "Held; reads the drop as technical cooling. On the exit list.", "OWNS", "Medium", "exit on euphoria by mid-2027"),
            _n("Broadcom (AVGO)", "Deliberately larger weight on custom chips and Ethernet. On the exit list.", "OWNS", "High", "exit on euphoria by mid-2027"),
            _n("S&P Global (SPGI)", "Its ratings arm cut Nvidia to AA- with a negative outlook."),
            _n("Micron (MU), SanDisk (SNDK)", "Sold off with the sector after the export vote."),
        ],
    },
    {
        "id": "neoclouds-rest",
        "tags": ["ai-infra", "finance", "robotics"],
        "color": "amber",
        "badge": "Developing",
        "status": "HOLDING — BUILD-OUT AND FUNDING TESTS",
        "title": "Nebius fell on the day it won Israel's contract; the wider book held up",
        "lead": "For the neoclouds he sees demand as solved, and construction, power, GPUs and financing at a 5% 10-year as the real risks.",
        "bullets": [
            "Nebius signed a six-year, **$778M** sovereign compute contract with Israel's government, with delivery from November 2027, and closed down 6.38% at $93.03. It is under 2% of contracted orders; new contracts reached $12B in Q3 alone.",
            "Cantor Fitzgerald's 21 December downgrade cited $325M of one-off Q3 revenue and three customers making up about 70% of sales. The Israel deal addresses that concentration.",
            "IREN had the portfolio's biggest drop, -8.59% to $12.34. AI Cloud revenue was $200M (+182%), gross margin 86% and contracted orders $20.3B, against $4.8B of quarterly capex. The $4B ARR target slipped from December to January 2027.",
            "Ondas fell 8.54% to $4.71 after +10.04% on a US Army counter-drone framework for its DZYNE unit, capped at $500M. A cap isn't cash: he follows funded orders, gross margin and dilution, not Oppenheimer's $18 target.",
            "Tesla +0.16% to $392.16: a $40M Texas grant tied to an $8B chip facility, nearly 39,000 European and UK sales in November (+71%) and FSD (Supervised) starting in Germany. Piper Sandler's target is now $490.",
            "Oracle -2.41% to $118.06 after +25% in seven sessions, with $263B in additional data-center lease commitments and a reported $24B cash burn. Palantir -0.62% to $205.75 as Burry reopened a short near $208 and called its ~$492B valuation ridiculous.",
            "Robinhood +0.35% to $75.31, helped by Bitcoin; SoFi -0.61% to $12.98; Centrus Energy -3.11% to $77.36, with his HALEU thesis intact.",
        ],
        "quote": {"text": "Cand o actiune cade cu 6,38% in ziua unui contract suveran, pretul si valoarea s-au despartit.", "cite": _W},
        "watch": None,
        "names": [
            _n("Nebius (NBIS)", "Held; Israel contract eases concentration, 2027 construction is the test. On the exit list.", "OWNS", "Medium", "exit on euphoria by mid-2027"),
            _n("IREN (IREN)", "Held; watching the delayed $4B ARR target. On the exit list.", "OWNS", "Medium", "exit on euphoria by mid-2027"),
            _n("Ondas (ONDS)", "Held; wants funded orders, not contract caps.", "OWNS", "Low"),
            _n("Tesla (TSLA)", "Held; Texas grant, European sales and FSD in Germany.", "OWNS"),
            _n("Oracle (ORCL)", "Held; heavy lease commitments and cash burn.", "OWNS", "Low"),
            _n("Palantir (PLTR)", "Held; Burry is short again near $208.", "OWNS"),
            _n("Robinhood (HOOD)", "Held; helped by Bitcoin.", "OWNS"),
            _n("SoFi (SOFI)", "Held; no major news.", "OWNS"),
            _n("Centrus Energy (LEU)", "Held; HALEU thesis intact.", "OWNS", "Medium"),
            _n("Bitcoin (BTC)", "Rose 4.40% toward $46,964 on a down day for stocks."),
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F6AA", "tag": "Strategy", "title": "Decide which AI positions you would sell into euphoria before it arrives, and at what signals."},
    {"icon": "\U0001F50D", "tag": "AI demand", "title": "Track paid AI usage and GPU rental rates, not just capex announcements, to test demand after 2028."},
    {"icon": "\U0001F3E6", "tag": "Macro", "title": "Watch core PCE and the 10-year together: 5% is the line between his constructive and risk cases."},
    {"icon": "\U0001F4DD", "tag": "Markets", "title": "Separate contract caps and in-principle deals from funded orders, as with Ondas and AST SpaceMobile."},
    {"icon": "\U0001F91D", "tag": "Credit", "title": "Check who guarantees AI customers' financing; Broadcom's exposure to Anthropic is now part of its risk."},
]

HOT_TAKES = [
    {"take": "SUA nu mai pot salva simultan piata bursiera, piata obligatiunilor si economia. Cel putin unul dintre aceste elemente trebuie sacrificat pentru a le proteja pe celelalte.", "cite": _W, "why": "Says policy has run out of painless options."},
    {"take": "O piata bursiera puternica agraveaza, discret, problema datoriei Americii.", "cite": _W, "why": "Contrarian reading of a rally."},
    {"take": "incercarea de a gasi o explicatie fundamentala pentru fiecare miscare de pret va va aduce, pur si simplu, in pragul nebuniei.", "cite": _W, "why": "Dismisses daily fundamental explanations."},
    {"take": "Nu cumparam targeturi de 18$.", "cite": _W, "why": "Rejects Oppenheimer's Ondas target."},
    {"take": "Adevaratul risc, in opinia mea, nu este cererea. Este constructia la timp a centrelor de date in 2027, accesul la energie si GPU-uri si finantarea cu US10Y la 5,02%.", "cite": _W, "why": "Places Nebius's risk in execution, not demand."},
]


def _c(claim, metric, target, by, condition, entity, who="GrowYourWealth"):
    return {"who": who, "claim": claim, "metric": metric, "target": target, "by": by, "condition": condition, "entity": entity}


CLAIMS = [
    _c("He will exit AMD, Nvidia, Broadcom, Nebius and IREN by the second half of 2027.", "positions held", "zero", "2027-07", "on a euphoric market moment", "Nvidia (NVDA)"),
    _c("He would consider selling the whole portfolio at a new portfolio high with VIX under 14, then rebuild with VIX above 20.", "VIX", "<14 to sell, >20 to rebuild", None, "extreme greed, then extreme fear", None),
    _c("AI labs' demand growth could moderate after 2028.", "AI infrastructure demand growth", "slower", "after 2028", "unless new paid workloads expand enough", None, "FundaAI (cited by GrowYourWealth)"),
    _c("Anthropic's training-spend growth could slow from 208% in 2027 to 6% in 2030.", "training spend growth", "6%", "2030", None, "Anthropic (ANT)", "FundaAI (cited by GrowYourWealth)"),
    _c("US annual interest costs could reach about $2T at an average rate near 5%.", "annual interest bill", "~$2T", None, "average rate close to 5%", None),
    _c("Consensus expects November core PCE at 0.2% m/m and 3.4% y/y.", "core PCE", "0.2% m/m, 3.4% y/y", "2026-12-23", None, None),
    _c("Core PCE at or below 0.2% m/m and 3.3% y/y sends the 10-year under 5% and lets AI and space names recover much of Tuesday's drop.", "US 10-year yield", "<5.00%", "2026-12-23", "core PCE at or below 0.2% / 3.3%", None),
    _c("Core PCE at 0.3% m/m or 3.5% y/y and above pushes the 10-year toward 5.10%-5.15%.", "US 10-year yield", "5.10%-5.15%", "2026-12-23", "core PCE at 0.3% / 3.5% or higher", None),
    _c("Another 25 bp Fed hike in January remains possible.", "Fed hike", "25 bp", "2027-01", None, None, "Christopher Waller (cited by GrowYourWealth)"),
    _c("Supply-chain data points to AMD shipping about 1.28M MI400 accelerators in 2027 and debuting MI500 in Q1 2028.", "MI400 units / MI500 debut", "1.28M / Q1 2028", "2028-03", None, "AMD (AMD)"),
    _c("Broadcom guides Q1 FY2027 revenue to $38.7B, about +100% year on year.", "revenue", "$38.7B", "Q1 FY2027", None, "Broadcom (AVGO)", "Broadcom (cited by GrowYourWealth)"),
    _c("Nebius starts delivering Israel's sovereign AI capacity in November 2027.", "contract delivery", "$778M over six years", "2027-11", None, "Nebius (NBIS)"),
    _c("IREN's $4B ARR target has moved from December to January 2027.", "ARR", "$4B", "2027-01", None, "IREN (IREN)"),
    _c("AST SpaceMobile's commercial service is estimated for 2027.", "commercial service", "launched", "2027", None, "AST SpaceMobile (ASTS)"),
]


def _r(a, rel, b, note):
    return {"from": a, "rel": rel, "to": b, "note": note}


RELATIONS = [
    _r("Rocket Lab (RKLB)", "acquires", "Iridium (IRDM)", "$8B deal closed 20 December 2026"),
    _r("AST SpaceMobile (ASTS)", "partners_with", "AT&T (T)", "agreed in principle through the carriers' joint venture"),
    _r("AST SpaceMobile (ASTS)", "partners_with", "T-Mobile (TMUS)", "agreed in principle through the carriers' joint venture"),
    _r("AST SpaceMobile (ASTS)", "partners_with", "Verizon (VZ)", "agreed in principle through the carriers' joint venture"),
    _r("Broadcom (AVGO)", "partners_with", "Anthropic (ANT)", "guarantees up to $72B in the capacity financing structure"),
]

OTHER_NEWS = [
    {"icon": "\U0001F4C9", "title": "Tuesday's close: S&P 500 7,318.07 (6.41% below its 6 October record of 7,818.93), Dow 49,781.23 (-0.04%), Nasdaq 24,745.98, Nasdaq-100 27,528.26 (-1.33%), Russell 2000 2,676.87 (-0.70%), VIX 17.35. He calls it a defensive rotation, not panic, with the S&P and Nasdaq still in a confirmed uptrend.", "tag": "Markets"},
    {"icon": "\U0001F6E2️", "title": "He names oil as the second trigger for the selloff, after reports of four tankers hit in the Strait of Hormuz and attacks on Saudi energy infrastructure. His closing table shows WTI at $83.88 (-0.56%) and Brent at $90.70 (-3.43%), both down on the day.", "tag": "Energy"},
    {"icon": "\U0001F4DA", "title": "S&P 500 since 1928 (Hartford Funds / Ned Davis Research): the average bear market is -35% over 9.6 months, the average bull market +112% over 2.7 years. A $100,000 portfolio through one average cycle falls to $65,000, then reaches $137,800. The index recovered each time; individual companies may not.", "tag": "Markets"},
    {"icon": "\U0001F4F0", "title": "Sources cited: FundaAI, Goldman Sachs, S&P Global Ratings, Cantor Fitzgerald, Oppenheimer, Piper Sandler, Hartford Funds / Ned Davis Research, plus Bernstein, Melius Research, Wells Fargo and Cantor naming Broadcom a top chip pick.", "tag": "Sources"},
]

GLOSSARY = [
    {"term": "Gross exposure", "def": "The total of a fund's long and short positions, before netting one against the other."},
    {"term": "Inference", "def": "Running a trained AI model for users, as opposed to training it."},
    {"term": "Core PCE", "def": "US consumer inflation excluding food and energy, the Fed's preferred gauge."},
    {"term": "CoWoS", "def": "TSMC's advanced packaging that joins AI processors with high-bandwidth memory."},
    {"term": "ARR", "def": "Annualized recurring revenue, the yearly run rate of contracted or subscription income."},
    {"term": "HALEU", "def": "High-assay low-enriched uranium, fuel for many advanced reactor designs."},
]
