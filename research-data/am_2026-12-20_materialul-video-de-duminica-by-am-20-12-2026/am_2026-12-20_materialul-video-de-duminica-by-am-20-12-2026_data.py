META = {
    "title": "Materialul Video de Duminica by AM (20.12.2026)",
    "channel": "AM",
    "speakers": "AM",
    "date": "2026-12-20",
    "video_url": "",
    "thread_line": "6 threads · half the capital in TLT and the volatility view · the AI bottleneck moves to energy · OpenAI's IPO and the Oracle position · Ethereum over everything else in crypto · chart calls on AI and growth names · space, politics and the Democratic Senate",
    "category": "market",
    "region": "ro",
}

_W = "— AM"


def _n(name, blurb, stance="CASUAL MENTION", conviction="None", horizon=None):
    return {"name": name, "blurb": blurb, "stance": stance, "conviction": conviction, "horizon": horizon}


SNAPSHOT = [
    "Source note: built from an AI-generated text version of the Sunday video, which warns it may contain errors; a few names and figures are unclear in it.",
    "AM keeps **half of the capital in TLT** for cash flow and as a reserve to rebalance from, which allows aggressive positions elsewhere.",
    "The core thesis: the AI bottleneck has moved from chips to energy, with Vistra as the chosen holding.",
    "OpenAI's recent releases made AM rethink how far away AGI is; an IPO is expected in summer 2027, with Oracle as the direct beneficiary.",
    "Oracle exposure is about 10% of the portfolio in shares and options, and the stock could reach the 200 zone.",
    "In crypto, Ethereum comes first (about 73 held, aiming for 100). AM owns no Bitcoin now and gives the current low a small chance of holding.",
    "Volatility collapsed in five days, so a market pullback is possible; at VIX 14 AM will urge followers to adjust portfolios.",
]

THEMES = [
    {
        "id": "tlt-volatility",
        "tags": ["finance", "macro-rates"],
        "color": "amber",
        "badge": "Defensive core",
        "status": "OWNS TLT — PULLBACK POSSIBLE",
        "title": "Half the capital sits in TLT, so the rest can be aggressive",
        "lead": "The bond position pays cash flow and funds rebalancing, which matters because volatility has fallen fast enough to snap back.",
        "bullets": [
            "**TLT** is there for cash flow and growth with less pain. If anything falls, AM can rebalance out of it.",
            "Volatility dropped very hard in just five days, which can lead to a pullback useful for new purchases by anyone with cash left. Spring may or may not bring a new low.",
            "At **VIX 14** AM will urge followers to adjust their portfolios. That isn't a call to sell everything: anyone who felt bad during the last drop should resize while the market is up, because it's cyclical.",
            "The S&P 500 rose very fast into a high zone that rejected it once. A direct break could run hard before a pause; AM also wants to see distribution volume.",
            "Tech can still spike higher. The Russell 2000 and speculative companies lag, and catching up would help balance; the Dow looks fine. A dollar that breaks up, falls back into its range and then drops would be excellent for stocks.",
            "Know why you own each company before you buy it, and avoid large positions in a single name.",
        ],
        "quote": {"text": "Sunt agresiv intr-o parte pentru ca am siguranta ca, oricat s-ar intampla, ma pot rebalansa din TLT.", "cite": _W},
        "watch": "AM says plainly that nobody can know what the market does; the spring low is framed as a maybe.",
        "names": [
            _n("TLT", "Half of the capital; cash flow, growth potential and a source of funds for rebalancing.", "OWNS", "High"),
        ],
    },
    {
        "id": "energy-bottleneck",
        "tags": ["energy", "ai-infra"],
        "color": "green",
        "badge": "High conviction",
        "status": "OWNS VISTRA — PHASE TWO OF AI",
        "title": "The AI bottleneck has moved from chips to energy",
        "lead": "Chips have stabilized and compute has become more predictable; phase two depends on solving power, and large contracts show it is being solved.",
        "bullets": [
            "AI development can continue only if the energy problem is solved. AM points to big contracts involving **Meta, Amazon, Google, Microsoft and NextEra** as proof of progress.",
            "Constellation Energy and Vistra are already selling their capacity.",
            "AM decided to hold a healthy proportion of **Vistra**: its Texas location, where most data centers are being built, favors it. It fell sharply in autumn on political changes in Texas.",
            "On the chart, Vistra is being accepted in its zone; confirmation would open the upper zones.",
            "Bloom Energy's contract with SpaceX revived interest that had faded. Vertiv and other components are also of interest.",
            "The method is to look for an asymmetric bet, study competitors for a fast disruptor and prefer companies the market **depends on**.",
        ],
        "quote": {"text": "Eu consider ca bottleneck-ul s-a mutat din zona de cipuri in zona de energie.", "cite": _W},
        "watch": "AM holds Vistra. Part of the case came from a friend's analysis of a political combination around Bridgewater and energy, whose details aren't given.",
        "names": [
            _n("Vistra (VST)", "Healthy portfolio share; Texas location near data-center growth.", "OWNS", "High"),
            _n("Constellation (CEG)", "Already selling its capacity.", "POSITIVE VIEW", "Low"),
            _n("Bloom Energy (BE)", "SpaceX contract revived interest.", "WATCHING", "Low"),
            _n("Vertiv (VRT)", "Of interest as part of the power and components theme.", "WATCHING", "Low"),
            _n("NextEra (NEE)", "Named among the large energy contracts."),
        ],
    },
    {
        "id": "openai-oracle",
        "tags": ["ai-infra", "finance"],
        "color": "green",
        "badge": "Owns",
        "status": "OWNS ORACLE — ABOUT 10% OF PORTFOLIO",
        "title": "OpenAI's comeback changes the AGI view, and Oracle is the way to own its IPO",
        "lead": "Strong new OpenAI releases made AM revisit the belief that AGI was far away, and a 2027 listing could reignite the AI wave.",
        "bullets": [
            "The press narrative says SoftBank could go bankrupt because of OpenAI. AM's reminder: **Masayoshi Son** has fallen more than 90% at least twice and recovered each time with concentrated bets.",
            "After Anthropic's Claude launches, OpenAI had gone a long time without a major release, then shipped several strong ones. That shifted AM's view.",
            "AM expects OpenAI to list around **summer 2027**. The IPO could restart the wave the company began, and Oracle benefits directly.",
            "Oracle is accumulating, has jumped above AM's reference zone after serious capitulation volume and could reach the 200 zone.",
            "Combined exposure is about 10% of the portfolio in shares and options: roughly eight puts sold and closed at a 50-60% profit on the premium, and eight calls bought about 50% cheaper.",
        ],
        "quote": {"text": "Pana atunci credeam ca AGI e departe, iar acum e momentul sa reanalizez.", "cite": _W},
        "watch": "Oracle is AM's own position, and part of it is in options; AM warns against copying that without understanding them.",
        "names": [
            _n("Oracle (ORCL)", "About 10% combined exposure in shares and options; could reach the 200 zone.", "OWNS", "High", "2027"),
            _n("OpenAI", "Strong recent releases; IPO expected around summer 2027.", "POSITIVE VIEW", "Medium", "summer 2027"),
            _n("SoftBank", "Bankruptcy narrative tied to OpenAI, set against Son's record of recoveries.", "UNCERTAIN", "Low"),
            _n("Anthropic (ANT)", "Its Claude launches were the bar OpenAI had to answer."),
        ],
    },
    {
        "id": "crypto",
        "tags": ["crypto"],
        "color": "amber",
        "badge": "Contested",
        "status": "ACCUMULATING ETH — NO BITCOIN YET",
        "title": "Ethereum first: long-term trust, little faith in the current low",
        "lead": "Bitcoin and Ethereum have proven themselves over time; AM is building Ethereum while doubting that crypto's present low will hold.",
        "bullets": [
            "AM holds about 73 Ethereum (the figure is unclear in the text) and wants 100. Bitcoin holdings are zero, with a goal of **one to three**.",
            "Ethereum came out low risk in every scenario of AM's quantum-computing research and has held up better than Bitcoin.",
            "Solana is now going through the **test of time**; AM gives neither it nor Arbitrum the same weight as Ethereum and Bitcoin.",
            "BitMine was bought in tranches because AM expected it to break lower. A recovery points to the 18 zone; it approved a buyback and has a different model from MicroStrategy.",
            "For equity exposure AM would consider Robinhood, SoFi, Circle, Coinbase, BitMine or Bitcoin ETFs, but not MicroStrategy.",
            "Long-term view: much of **real estate** will trade in crypto because transfers are easier and fees lower, and Ethereum could be the infrastructure.",
        ],
        "quote": {"text": "Crypto incearca o acumulare, dar probabilitatea ca acest minim sa tina este mica in ochii mei", "cite": _W},
        "watch": "Two views sit side by side: this low probably doesn't hold, yet crypto is much more likely to be nearer its bottom than its top. AM also holds Ethereum and BitMine.",
        "names": [
            _n("Ethereum (ETH)", "About 73 held, aiming for 100; preferred crypto and possible real-estate infrastructure.", "BUYING-ADDING", "High", "long term"),
            _n("Bitcoin (BTC)", "None held now; wants one to three.", "WATCHING", "Medium", "long term"),
            _n("BitMine Immersion (BMNR)", "Added in tranches; a recovery points to the 18 zone.", "OWNS", "Medium"),
            _n("Solana (SOL)", "Still going through the test of time.", "UNCERTAIN", "Low"),
            _n("Arbitrum (ARB)", "Not given the same importance as Ethereum and Bitcoin."),
            _n("MicroStrategy (MSTR)", "Explicitly left out of the equity routes to crypto.", "NEGATIVE VIEW", "Medium"),
            _n("Circle (CRCL), Coinbase (COIN), SoFi (SOFI)", "Listed as possible equity exposure to crypto.", "POSITIVE VIEW", "Low"),
        ],
    },
    {
        "id": "chart-calls",
        "tags": ["ai-infra", "semis", "software"],
        "color": "blue",
        "badge": "Developing",
        "status": "WATCH — BREAKOUTS AND PULLBACKS",
        "title": "Chart calls: AMD and Nebius could break records, Robinhood needs crypto euphoria",
        "lead": "Several growth names look like they are accumulating or rebounding, and AM owns up to selling Meta and AppLovin.",
        "bullets": [
            "AMD shows a familiar pattern of news gap, pullback to the gap and explosion, and could go above its **all-time high**. Palantir's earnings zone was a buying moment.",
            "**Nebius** won the community's deep-dive vote with 53% of 1,300 votes. Its 2027 growth estimates are aggressive and come with high capex and negative free cash flow. If the wave continues, AM thinks it breaks its record.",
            "AM doesn't own Nebius but is considering longer-dated options while implied volatility is low, risking a few thousand dollars rather than 20,000-50,000.",
            "Meta was a good sale overall, though with an acknowledged mistake; a breakout would bring regret, but the decision stands. Selling **AppLovin** was a bad decision.",
            "Robinhood has had about 10 negative weeks and needs major crypto euphoria to clear its zone; February could get complicated. Google diluted shareholders, and a small recovery is likely if its zone holds.",
            "Cloudflare is back at a record a week after AM said it would fall; the thesis remains growing **cyberattacks**. CoreWeave is back near its IPO price.",
            "IREN lags Rocket Lab and Nebius with more risk, though capitulation volume may mark a local bottom. An unnamed position could return toward $6 on a double bottom if it doesn't dilute.",
        ],
        "quote": {"text": "cand accelerezi agresiv, nu poti avea si profitabilitate mare.", "cite": _W},
        "watch": None,
        "names": [
            _n("Nebius (NBIS)", "Not owned; may buy long-dated options, sees a possible record high.", "WATCHING", "Medium", "2027"),
            _n("AMD (AMD)", "Gap-and-pullback pattern; could pass its all-time high.", "POSITIVE VIEW", "Medium"),
            _n("Palantir (PLTR)", "The post-earnings zone was a buying moment.", "POSITIVE VIEW", "Low"),
            _n("Meta (META)", "Sold; a good exit overall that AM is sticking with."),
            _n("AppLovin (APP)", "Sold, and regretted."),
            _n("Robinhood (HOOD)", "About 10 negative weeks; needs crypto euphoria.", "WATCHING", "Low", "February 2027"),
            _n("Alphabet (GOOGL)", "Diluted; small recovery if its zone holds.", "WATCHING", "Low"),
            _n("Cloudflare (NET)", "At a record; backed by growing cyberattacks.", "POSITIVE VIEW", "Medium"),
            _n("CoreWeave (CRWV)", "Back near its IPO price."),
            _n("IREN (IREN)", "Lagging and riskier; possible local bottom.", "WATCHING", "Low"),
        ],
    },
    {
        "id": "space-politics",
        "tags": ["space", "policy"],
        "color": "gray",
        "badge": "Speculative",
        "status": "WATCH — DEMOCRATIC SENATE THEMES",
        "title": "Space names rebound, and the next theme may come from Democratic policy",
        "lead": "AM is constructive on the space charts and wants to look for companies that a Senate shift toward the Democrats would favor.",
        "bullets": [
            "Rocket Lab pulled back after a new **$6-7 billion** acquisition paid entirely in stock, with the target's name unclear in the text. Its technology is strong and the recovery was quick; AM doesn't own it.",
            "SpaceX is interesting if it holds above its zone. Tesla is back toward 400 after a large gap, with talk again of the merger **Elon Musk** wants.",
            "AM's feeling is that the Senate is shifting toward the **Democrats**, which points to themes backed by government spending. Netflix is singled out.",
            "Many fear regulation, including in crypto and AI. AM is preparing an analysis of companies that donated to Democratic organizations.",
            "One example is EOS: good contracts and a small market cap, but AM doesn't want a large position.",
        ],
        "quote": {"text": "Sentimentul meu este ca Senatul se schimba in favoarea democratilor.", "cite": _W},
        "watch": None,
        "names": [
            _n("Rocket Lab (RKLB)", "Not owned; strong technology and a quick recovery after the acquisition pullback.", "POSITIVE VIEW", "Medium"),
            _n("SpaceX (SPCX)", "Interesting if it holds its zone.", "WATCHING", "Low"),
            _n("Tesla (TSLA)", "Back toward 400 with merger talk.", "WATCHING", "Low"),
            _n("Netflix (NFLX)", "Singled out among politically favored themes.", "WATCHING", "Low"),
        ],
    },
]

TAKEAWAYS = [
    {"icon": "⚖️", "tag": "Portfolio", "title": "Resize while the market is up if the last drop felt unbearable; don't wait for the next one."},
    {"icon": "⚡", "tag": "Energy", "title": "Look for power producers with capacity near data-center growth, not just more chip exposure."},
    {"icon": "\U0001F6DF", "tag": "Risk", "title": "Pair aggressive bets with a cash-paying reserve you can rebalance from."},
    {"icon": "\U0001F4DD", "tag": "Discipline", "title": "Write down why you own each company before buying it."},
    {"icon": "\U0001F504", "tag": "Sentiment", "title": "When everyone sees the same direction, examine the other side."},
]

HOT_TAKES = [
    {"take": "Eu consider ca bottleneck-ul s-a mutat din zona de cipuri in zona de energie.", "cite": _W, "why": "Moves the AI trade from semis to power."},
    {"take": "Consider ca in viitor real estate-ul se va tranzactiona in mare parte in crypto", "cite": _W, "why": "A big structural call on property."},
    {"take": "Ma astept ca OpenAI sa se listeze undeva in vara", "cite": _W, "why": "Dated IPO call."},
    {"take": "atunci cand toata lumea vede aceeasi directie, e bine sa te uiti in cealalta parte.", "cite": _W, "why": "Contrarian rule from a crypto event in Singapore."},
    {"take": "AppLovin: regret ca nu am tinut-o, a fost o decizie proasta.", "cite": _W, "why": "Public admission of a mistake."},
]


def _c(claim, metric, target, by, condition, entity, who="AM"):
    return {"who": who, "claim": claim, "metric": metric, "target": target, "by": by, "condition": condition, "entity": entity}


CLAIMS = [
    _c("OpenAI goes public around summer 2027.", "IPO", "listed", "2027-08", None, "OpenAI"),
    _c("Oracle could reach the 200 zone.", "ORCL price", "~200", None, None, "Oracle (ORCL)"),
    _c("A BitMine recovery would lead toward the 18 zone.", "BMNR price", "~18", None, "if it recovers", "BitMine Immersion (BMNR)"),
    _c("AMD can go above its all-time high.", "AMD price", "above all-time high", None, None, "AMD (AMD)"),
    _c("Nebius breaks above its all-time high.", "NBIS price", "above all-time high", None, "if the wave doesn't stop", "Nebius (NBIS)"),
    _c("AM will urge followers to adjust portfolios when the VIX reaches 14.", "VIX", "14", None, None, None),
    _c("The market could make a new low in spring 2027, or not.", "market low", "new low possible", "2027-05", None, None),
    _c("Things may get complicated for Robinhood in February 2027.", "HOOD price", "at risk", "2027-02", "without major crypto euphoria", "Robinhood (HOOD)"),
]

RELATIONS = [
    {"from": "Bloom Energy (BE)", "rel": "supplies", "to": "SpaceX (SPCX)", "note": "contract that revived interest in Bloom"},
]

OTHER_NEWS = [
    {"icon": "\U0001F1F8\U0001F1EC", "title": "In Singapore last summer, bankers, traders and crypto people on stage all agreed on crypto's direction. AM took that unanimity as a reason to look the other way.", "tag": "Sentiment"},
    {"icon": "\U0001F4F0", "title": "Outside views referenced: a friend's political and energy analysis around Bridgewater, and Valentin's comparison of an unnamed position with Palantir.", "tag": "Sources"},
]

GLOSSARY = [
    {"term": "TLT", "def": "An ETF holding long-dated US Treasury bonds; it pays income and rises when long-term yields fall."},
    {"term": "Asymmetric bet", "def": "A position whose possible gain is much larger than its possible loss."},
    {"term": "Capitulation volume", "def": "Very heavy trading as holders give up and sell, often seen near a low."},
    {"term": "Implied volatility", "def": "The future price swing priced into options; when it is low, options cost less."},
    {"term": "Double bottom", "def": "A chart pattern where price tests the same low twice before rising."},
]
