def T(id,tags,color,badge,status,title,lead,bullets,q=None,watch=None,names=None): return dict(id=id,tags=tags,color=color,badge=badge,status=status,title=title,lead=lead,bullets=bullets,quote=q and {"text":q[0],"cite":"— "+q[1]},watch=watch,names=names)
H=lambda t,w,th:{"take":t,"cite":"— "+w,"why":"","theme":th}
R=lambda k,n,b,x:{"kind":k,"name":n,"by":b,"note":x}
A=lambda t,g:{"title":t,"tag":g}
P=lambda n,w,*s:{"name":n,"when":w,"steps":list(s)}
G=lambda t,d:{"term":t,"def":d}
N=lambda n,b,w,s,c=None,h=None:{"name":n,"blurb":b,"who":w,"stance":s,"conviction":c,"horizon":h}
C=lambda who,claim,metric,target,by,entity,theme,cond=None:dict(who=who,claim=claim,metric=metric,target=target,by=by,condition=cond,entity=entity,theme=theme)
CLAIMS=[];RELATIONS=[];LEADS=[];REFERENCES=[];OTHER_NEWS=[];GLOSSARY=[];PLAYBOOK=[];HOT_TAKES=[]
AK="Andreas Kling"
META={"title":"“The GitHub Era Is Over” — Andreas Kling on Building a Browser With Rust, AI & $500K a Year","channel":"JetBrains","speakers":"Andreas Kling (creator of the Ladybird browser, guest), JetBrains interviewer","date":"2026-12-15","video_url":"https://www.youtube.com/watch?v=-2K4OPYI3Ho","thread_line":"6 threads · a browser on $500K a year · no more code from strangers · moving to Rust with agents · how Kling works with agents · asking for money · rehab, Sweden and starting again","category":"dev","region":""}
SNAPSHOT=["Andreas Kling left Apple, went through rehab and started an independent browser, Ladybird, now built by seven paid people on about $500,000 a year.",
"Ladybird stopped accepting pull requests on June 5. Code is now cheap to make, but code from strangers is as risky as ever.",
"With AI agents, 25,000 lines moved from C++ to Rust in two weeks, for about $400 in tokens.",
"Kling chooses languages by what suits agents, not by what is pleasant to write.",
"Writing software by hand for a salary has no future, in Kling's view.",
"AI helps a small team more than a thousand people in one codebase.",
"The first alpha is promised before the end of 2026."]
THEMES=[
T("indie-browser",["software"],"green","Shipped project","SEVEN PEOPLE, OWN ENGINE","A browser without Chromium and without selling its users",
"Browsers live on search money. Ladybird tries to live without it.",
["Opera and Internet Explorer gave up their engines for Chromium. Ladybird writes its own, so it doesn't change when others do.",
"Google paid Apple about **$20 billion** in one year to be the default search engine. Ladybird refuses that model and lives on donations through a nonprofit.",
"Mozilla dropped a similar promise in 2025. If Ladybird breaks its own, Kling says, the project should be shut down.",
"Most sites work. It is still slower than the others, which have had 20 years of tuning.",
"The hardest part is the long tail: a small restaurant's old page that nobody on the team will ever open. Agents can now go and test such sites.",
"Non-technical people shouldn't switch yet.",
"The alpha waits for packaging on Linux and macOS, automatic updates and a privacy policy that should fit in a couple of sentences."],
("you can put me anywhere and I'll make you a browser",AK)),
T("closed-gate",["dev-workflow","software"],"amber","Contested","THE DOOR CLOSED ON JUNE 5","Code from strangers is no longer worth the risk",
"The value of a contribution fell with the cost of writing it. The risk stayed.",
["A pull request used to prove someone had invested time. Now it may only prove they have a $20 AI subscription.",
"The new trade: describe the bug or the feature well, and the team builds it with its own intentions.",
"Two months earlier Kling had called closing the gate unsustainable, and now admits getting that wrong.",
"Before June, 40 or 50 people contributed in some months, many of them once.",
"It remains open source under a BSD licence. Open code and open contribution are different things.",
"How new people will enter open source is still open. Kling's guess is through good issue reports."],
("The GitHub era of open source is over.",AK),"JetBrains, the host, sells developer tools."),
T("rust-port",["dev-workflow","software"],"green","Shipped project","25,000 LINES, TWO WEEKS, $400","How the JavaScript engine moved to Rust",
"They chose a part with clear input and output, then proved both versions were identical.",
["C++ couldn't be made safe. Their own language and then Swift stalled for the same reason: improving the browser always beat rewriting it.",
"Agents removed that choice. The parser and compiler were ported line by line, not in elegant Rust.",
"Old and new ran in lockstep while Kling browsed the web, comparing every output down to line and column.",
"Correctness was good. The waste was in speed: the agent made copies of text everywhere.",
"It paid off at once: scripts now load in the background while the page keeps working.",
"Kling still finds Rust clunky and its community difficult, and no longer cares, because agents write it. The code is now 36% C++ and 29% Rust."],
("human ergonomics don't matter anymore. What matters is agent ergonomics",AK)),
T("agent-work",["dev-workflow","career"],"green","Workflow","ONE SMART PARTNER","Talk to the smartest agent and let it delegate",
"Keep the main conversation clean and let cheaper agents do the grunt work.",
["Projects run for a day or two without constant prompting. The limit is computers for building and testing, not the AI.",
"Tell the agent which three machines it may use and it will divide the work itself.",
"If things are slow, ask the agent why. It once pointed to a test timeout nobody had questioned.",
"Use the by-the-way command to ask what it's doing without filling the context.",
"AI scales with expertise. Knowing browsers mattered more than knowing Rust.",
"Kling spent weeks on two agent tools of their own and dropped both: the big labs care more.",
"No loyalty to any lab. AI is becoming a utility like water and electricity."],
("it's certainly irresponsible to have only human review of code",AK)),
T("ask-for-money",["career","software"],"green","Hard truth","PROGRAMMERS DON'T LIKE MARKETING","Open source gets funded when someone goes and asks",
"Attention came from years of showing the work, not from the code.",
["GitHub co-founder Chris Wanstrath gave $1 million, helped set up the nonprofit and sat on its board for the first year.",
"The money paid for people: from two to seven.",
"Shopify and Cloudflare sponsor too. A sponsor gets a logo and a thank-you, no influence. Those who asked for more mostly paid anyway.",
"Many sponsors means one can leave.",
"In 2022 Kling earned about $4,200 a month and was burning savings."],
("money is not going to come to you",AK)),
T("starting-again",["health","mindset","career"],"green","Personal story","FROM APPLE TO REHAB TO SERENITY","One sentence from a wife broke through the addiction",
"Without that detour, Kling thinks, there would be no Ladybird.",
["Free time after Apple went to drugs. Being called a slave to them is what got through.",
"Group therapy ended the belief of being a special case: everyone told the same stories.",
"The worst was the lying, and remembering who had been told what.",
"The counsellor's advice was to solve one problem at a time. Eating too many cinnamon buns could wait.",
"When the programme ended, the days were too long. Programming filled them, and became an operating system, SerenityOS, and later the browser.",
"In Sweden free health care lets people risk a change of life. In the US a good job with insurance keeps you in your lane. Kling sees part of the success of Spotify, Minecraft and Klarna there.",
"Kling reads technical criticism even when it's rude, and ignores the culture war."],
("wow, my problem is not special at all",AK))]

TAKEAWAYS=[A("Before a rewrite, find a part with clear input and output and run old and new side by side.","AI workflow"),A("Pick tools your agents know well, even if you wouldn't enjoy them.","AI workflow"),A("Ask outsiders for good problem descriptions instead of code.","Open source"),A("Show your work in public and ask directly for money.","Career"),A("When an agent is slow, ask it what is slowing it down.","AI workflow")]
HOT_TAKES=[H("The GitHub era of open source is over.",AK,"closed-gate"),H("eventually it will be irresponsible to have human reviews",AK,"agent-work"),H("Everybody is going to have to use AI or do something else.",AK,"agent-work"),H("it is more uh powerful for a small team than a big team",AK,"agent-work"),H("it will lead to everyone becoming a programmer",AK,"agent-work")]
CLAIMS=[C(AK,"The Ladybird alpha will come out in 2026.","Ladybird alpha release","released","2026-12",None,"indie-browser"),C(AK,"All the big open source projects will end up closing outside pull requests.","big projects accepting pull requests","none",None,None,"closed-gate"),C(AK,"Most of Ladybird's code will be Rust, sooner than people think.","share of Rust in Ladybird","more than half",None,None,"rust-port")]
REFERENCES=[R("tool","Rust",AK,"Chosen for safety, easier use of many cores and because agents know it."),R("tool","Codex and Claude Code",AK,"Used together, each criticising the other's work."),R("person","Chris Wanstrath",AK,"GitHub co-founder, first big donor.")]
GLOSSARY=[G("Pull request","A proposed code change that someone sends to a project for approval."),G("Memory safety","A language's guarantee that certain dangerous bugs with memory can't happen."),G("Browser engine","The part that turns a site's code into the page you see."),G("Agent ergonomics","How easy a language or tool is for an AI agent, instead of for a person.")]
PLAYBOOK=[P("Port old code to a new language with agents","when a rewrite keeps being postponed","Choose a piece with clear input and output.","Ask for a plain, line-by-line port first.","Run old and new in lockstep on real data until every output matches.","Then look for waste: copies and repeated work.","Only after that use what the new language offers."),P("Run long agent projects","for work that takes a day or more","Make the smartest agent your only conversation partner.","Explain the goal and make sure it understood.","Let it hand the small work to cheaper agents and split it across your machines.","Ask side questions outside the main context.","If it's slow, ask why.")]
OTHER_NEWS=[{"icon":"😄","title":"With time no longer the limit, Kling has almost emptied the idea list, including a messaging app for a nephew that can only say bro.","tag":"AI"}]
