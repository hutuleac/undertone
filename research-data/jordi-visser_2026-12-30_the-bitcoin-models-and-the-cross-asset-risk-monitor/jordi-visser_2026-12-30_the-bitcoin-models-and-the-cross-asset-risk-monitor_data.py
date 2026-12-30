META = {
    "title": "The Bitcoin Models and the Cross-Asset Risk Monitor",
    "channel": "Jordi Visser",
    "speakers": "Jordi Visser",
    "date": "2026-12-30",
    "video_url": "https://www.youtube.com/watch?v=Ui48I_fWmSg",
    "thread_line": "5 threads · Bitcoin trading models built with AI · crypto bull market · bank hacks and trust · self-custody and speed of money · liquidity vs M2",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Visser believes crypto is at the **beginning stages of a bull market**, as bank hacks push money and assets on-chain.",
    "Visser's fast Bitcoin model returned 151% in a five-year backtest, about 20% a year, while Bitcoin itself was roughly unchanged.",
    "The slow model, filtered by the cross-asset risk monitor, tested **best overall** and averages about 5.7 signals a year.",
    "After a long risk-off washout, Bitcoin was higher six months later in **seven of seven** cases since 2014.",
    "Money supply is the wrong Bitcoin gauge for Visser: what counts is **what investors expect liquidity to do**.",
    "US banking rests on trust: $200 trillion of assets against $20 trillion of deposits, by Visser's figures.",
    "Being able to move money in seconds is a **defense**, so Visser would split savings across a bank, multi-sig, cold storage and a spending wallet.",
]

THEMES = [
    {
        "id": "models",
        "tags": ["crypto", "finance"],
        "color": "green",
        "badge": "Back-tested",
        "status": "WAITING FOR SIGNALS",
        "title": "Two Bitcoin models beat holding in backtests; the slow one tested best",
        "lead": "Visser's fast Bitcoin model made 151% over five flat years for Bitcoin; the slow one, gated by the risk monitor, was the best overall.",
        "bullets": [
            "The fast model returned 151% over five years, an annual return of 20, while Bitcoin ended basically unchanged.",
            "Adding the cross-asset risk monitor to the slow model brought a **major jump in total return** without much more volatility, so the Sharpe ratio rose.",
            "The slow model averages **about 5.7 signals a year**, roughly three in and three out; the fast one trades much more often.",
            "The monitor forced **14 early exits** in the test; they helped except for one period in 2019.",
            "The first risk-on after a washout has come only **seven times in 12 years**. Bitcoin was higher six months later in all seven.",
            "A third version trades only when both models agree, or on the slow model's call: fewer orders and a higher Sharpe ratio.",
            "The monitor did not help the fast model, and mining and hash-rate data added nothing.",
        ],
        "quote": {"text": "More importantly, sitting in Bitcoin for the five years has done nothing.", "cite": "— Jordi Visser"},
        "watch": "Visser searched many permutations for models that had worked, and says a good backtest doesn't mean they will work in the future. The monitor data is part of Visser's paid subscription.",
        "names": [
            {"name": "Bitcoin (BTC)", "who": "Jordi Visser", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": "2027",
             "blurb": "Expected to share in a crypto bull market, but traded in and out on model signals rather than held; Visser is waiting for signals."},
        ],
    },
    {
        "id": "bull-market",
        "tags": ["crypto", "finance"],
        "color": "green",
        "badge": "High conviction",
        "status": "EARLY STAGE",
        "title": "Bank hacks could speed up a crypto bull market that is just starting",
        "lead": "Visser sees crypto at the beginning of a bull market, with bank hacks now adding to AI agent commerce and tokenization as triggers.",
        "bullets": [
            "Visser expects the crypto ecosystem to **gather steam in the coming year** as banks themselves move to blockchain, tokenization and stablecoins.",
            "Agent-driven commerce plus tokenization was the trigger Visser first expected; the hackings now **speed up the decision making**.",
            "The chain of broken trust started with the **\"SaaS apocalypse\"**, is spreading to banks, and then reaches money and stocks.",
            "Visser's crypto index tracks **46 names in 10 sectors**. Bitcoin, Ethereum, Solana, Near and Zcash are among them.",
            "Its agents and machine economy sector is up 12% over 7 days versus Bitcoin, up 13% over 30 days and down 30% over 90.",
            "Visser finds signals work better in a bull market that **very few people are in**, especially in a space this small.",
        ],
        "quote": {"text": "This is why I believe we're at the beginning stages of a bull market in crypto.", "cite": "— Jordi Visser"},
        "watch": "On timing, Visser says the only question is how long it takes.",
        "names": [
            {"name": "Ethereum (ETH)", "who": "Jordi Visser", "stance": "POSITIVE VIEW", "conviction": "Low", "horizon": None,
             "blurb": "Named among the coins that would receive money moving on-chain."},
            {"name": "Solana (SOL)", "who": "Jordi Visser", "stance": "POSITIVE VIEW", "conviction": "Low", "horizon": None,
             "blurb": "Named among the coins that would receive money moving on-chain."},
            {"name": "Near (NEAR)", "who": "Jordi Visser", "stance": "POSITIVE VIEW", "conviction": "Low", "horizon": None,
             "blurb": "Part of Visser's 46-name crypto basket."},
            {"name": "Zcash (ZEC)", "who": "Jordi Visser", "stance": "POSITIVE VIEW", "conviction": "Low", "horizon": None,
             "blurb": "Part of Visser's 46-name crypto basket."},
        ],
    },
    {
        "id": "banks",
        "tags": ["finance", "policy"],
        "color": "red",
        "badge": "High conviction",
        "status": "STRUCTURAL RISK",
        "title": "The one-vault banking system will break under AI, Visser says",
        "lead": "The US system stacks $200 trillion of assets on $20 trillion of deposits, by Visser's figures, and shared software lets one hack spread.",
        "bullets": [
            "Visser counts $200 trillion of US assets against $20 trillion of deposits: \"it's all based on trust\".",
            "If trust goes and cash moves under the mattress or into money market funds, the economy **slowly deleverages**, as in a recession.",
            "Banks that share a software provider can fall together: **one gets hit, and all of them can get hit**.",
            "Upgrading every bank globally is the only fix Visser sees for the current system, and it would take too much time.",
            "The alternative is **one global ledger**, upgraded once, with fewer banks connected to it and no domino effect.",
            "People on Wall Street point to incidents at Coinbase and Binance as proof that banks are safer. Visser says that confuses **an application with the asset**.",
        ],
        "quote": {"text": "Eventually, this will just break and succumb to the pressure of AI.", "cite": "— Jordi Visser"},
        "watch": "Visser doesn't claim the replacement is perfectly safe: \"Nothing will be 100% safe ever.\"",
        "names": [
            {"name": "JPMorgan (JPM)", "stance": "CASUAL MENTION", "conviction": None, "horizon": None,
             "blurb": "The example bank: comparing it with Coinbase is not the same as comparing it with Bitcoin."},
            {"name": "Coinbase (COIN)", "stance": "CASUAL MENTION", "conviction": None, "horizon": None,
             "blurb": "Its hack is cited by Wall Street as proof crypto is less safe; Visser separates the app from the asset."},
            {"name": "Binance", "stance": "CASUAL MENTION", "conviction": None, "horizon": None,
             "blurb": "Also cited by Wall Street skeptics for its incidents."},
        ],
    },
    {
        "id": "speed",
        "tags": ["crypto", "finance"],
        "color": "green",
        "badge": "Framework",
        "status": "SELF-CUSTODY",
        "title": "Split your savings across wallets: moving money fast is a defense",
        "lead": "Visser would divide $50,000 between a bank, a multi-sig wallet, cold storage and a spending wallet, each with different keys.",
        "bullets": [
            "In the $50,000 example, $25,000 sits in cold storage, which Visser calls **the safest place**.",
            "It copies what savers did in the financial crisis: $2.5 million spread over 10 banks to keep each under the $250,000 FDIC limit.",
            "Visser's access times: spending wallet **under a second**, bank 1-2 seconds, cold storage 5-10 seconds, two-tier multi-sig 15-30 seconds.",
            "Speed cuts both ways: it **helps a hacker**, but it also lets owners move money away and lets networks patch quickly, including for quantum resistance.",
            "Tokenized stocks could be turned into cash and spent **at a coffee shop** within seconds, which ordinary shares can't do.",
        ],
        "quote": {"text": "Speed of money is a defense, and that is the thing.", "cite": "— Jordi Visser"},
        "watch": "The times assume you are near a computer. Cold storage is called \"100% untouchable\", yet Visser notes the small device is also easier to lose.",
        "names": None,
    },
    {
        "id": "liquidity",
        "tags": ["macro-rates", "crypto"],
        "color": "amber",
        "badge": "Contrarian",
        "status": "FED STILL TIGHTENING",
        "title": "Bitcoin follows liquidity expectations, not money supply or a four-year cycle",
        "lead": "Visser says anyone trading Bitcoin off M2 charts lost a lot this year, because investors expected tighter liquidity while money supply grew.",
        "bullets": [
            "Money supply hasn't fallen enough to **justify the fall in Bitcoin**, so the M2 link broke this year.",
            "China is the counterexample: money supply has been growing rapidly and **the stock market has done nothing**.",
            "Since around June, investors have felt liquidity draining, on top of a tightening Fed and **uncertainty over AI**.",
            "The four-year cycle arguably worked again, but **four signals are too few** to be robust.",
            "Real two-year rates are rising because of the Fed, while **market inflation expectations are coming down**.",
            "Visser sees AI as deflationary and expects the risk monitor to turn **before the Fed and the market agree** again.",
            "The monitor was heading toward a red-arrow thrust signal on recording day, though Visser was not sure yet.",
        ],
        "quote": {"text": "If investors don't take risk, the money that's going into the system does nothing.", "cite": "— Jordi Visser"},
        "watch": "Visser expects liquidity expectations to improve for assets, but doesn't know what that means for the Fed.",
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "🎯", "tag": "Crypto", "title": "Decide your Bitcoin entry and exit rules before the move, then test them with trading costs included"},
    {"icon": "🌊", "tag": "Macro", "title": "Read real two-year rates and the dollar alongside M2 before calling liquidity loose"},
    {"icon": "🔐", "tag": "Security", "title": "Check how much of your cash depends on one bank, one app or one key"},
    {"icon": "🧪", "tag": "AI research", "title": "Have a second AI model audit any backtest the first one produced"},
    {"icon": "🧭", "tag": "Markets", "title": "Learn the crypto sectors now, so a rotation makes sense when it comes"},
]

HOT_TAKES = [
    {"take": "This, in my opinion, cannot work. There is no chance that this can work.", "cite": "— Jordi Visser, on the banking system", "theme": "banks", "why": "flat dismissal of the system"},
    {"take": "I've never bought into this. I've also never bought into the four-year cycle.", "cite": "— Jordi Visser, on M2 charts for Bitcoin", "theme": "liquidity", "why": "contrarian within crypto"},
    {"take": "Everything to me must move on chain. The plumbing of the financial system is old.", "cite": "— Jordi Visser", "theme": "bull-market", "why": "absolute call"},
    {"take": "I don't see a solution for the banking system other than the upgrade of every bank globally.", "cite": "— Jordi Visser", "theme": "banks", "why": "strong claim"},
]

CLAIMS = [
    {"who": "Jordi Visser", "claim": "The on-chain world and crypto ecosystem start to gather steam in the coming year", "metric": "crypto bull market", "target": "gathers steam", "by": "2027", "condition": None, "entity": None, "theme": "bull-market"},
    {"who": "Jordi Visser", "claim": "The cross-asset risk monitor gives a red-arrow thrust signal", "metric": "risk monitor thrust signal", "target": "triggered", "by": "2026-12-30", "condition": "Not sure yet, but headed that way", "entity": None, "theme": "liquidity"},
]

RELATIONS = []
LEADS = []

REFERENCES = [
    {"kind": "article", "name": "When Wealth Becomes Money", "by": "Jordi Visser", "note": "Visser's own September paper on how tokenization changes M2 and monetary economics"},
    {"kind": "article", "name": "Why Bitcoin Matters (Marc Andreessen)", "by": "Jordi Visser", "note": "The 2014 essay that followed Visser's first contact with Bitcoin at Singularity University in 2013"},
    {"kind": "study", "name": "University of Michigan consumer confidence", "by": "Jordi Visser", "note": "Example of a gauge built to measure whether people have the confidence to take risk"},
    {"kind": "tool", "name": "ChatGPT (persistent mode)", "by": "Jordi Visser", "note": "Ran the long search for a Bitcoin model"},
    {"kind": "tool", "name": "Gemini", "by": "Jordi Visser", "note": "Used to go back through the numbers"},
    {"kind": "tool", "name": "Claude", "by": "Jordi Visser", "note": "Used to check the backtest work; Visser says it can build the models too"},
    {"kind": "tool", "name": "GitHub", "by": "Jordi Visser", "note": "Source of the highest-rated trading models used as raw material"},
]

OTHER_NEWS = []

GLOSSARY = [
    {"term": "Cross-asset risk monitor", "def": "Visser's index of correlation, dispersion, factors and breadth across assets, read as what investors expect liquidity to do."},
    {"term": "Ensemble model", "def": "A model of models: several signals vote, and volatility limits the position size."},
    {"term": "Washout", "def": "A long stretch of risk-off readings that leaves markets very oversold."},
    {"term": "Sharpe ratio", "def": "Return earned per unit of volatility."},
    {"term": "Multi-sig wallet", "def": "A crypto wallet that needs more than one key to move money."},
    {"term": "Cold storage", "def": "Crypto keys kept offline on a small device."},
]

PLAYBOOK = [
    {"name": "Build a trading model with AI, then have other AIs check it", "ai": "research", "kind": "workflow",
     "what": "Let one AI search and backtest until it finds something that works, then verify the numbers in another. Visser believes ChatGPT's persistent mode needs the $500 a month plan.",
     "steps": [
         "Ask the AI to find the highest-rated models on GitHub that use a diversified approach to signals.",
         "Have it run through permutations until an ensemble (breakout, buying pressure, trend) backtests well.",
         "Connect a data source and include trading costs.",
         "Add a market-regime filter and test whether it improves returns and drawdowns.",
         "Compare versions: fast, slow, and only when both agree.",
         "Take the work to a second AI to go back through the numbers.",
     ],
     "tool": "ChatGPT persistent mode, Gemini, Claude", "who": "Jordi Visser", "theme": "models"},
    {"name": "Get a daily model signal by email and text", "ai": "agents", "kind": "workflow",
     "what": "Automate the data run and the alert, so nothing has to be checked by hand.",
     "steps": [
         "Run the market data job at 3:45 each day.",
         "Generate the model signal from that output at 4:00.",
         "Send the signal by email and Twilio message.",
     ],
     "tool": "Twilio", "who": "Jordi Visser", "theme": "models"},
]
