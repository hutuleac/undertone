def T(id,tags,color,badge,status,title,lead,bullets,q=None,watch=None,names=None): return dict(id=id,tags=tags,color=color,badge=badge,status=status,title=title,lead=lead,bullets=bullets,quote=q and {"text":q[0],"cite":"— "+q[1]},watch=watch,names=names)
H=lambda t,w,th:{"take":t,"cite":"— "+w,"why":"","theme":th}
R=lambda k,n,b,x:{"kind":k,"name":n,"by":b,"note":x}
A=lambda t,g:{"title":t,"tag":g}
P=lambda n,w,*s:{"name":n,"when":w,"steps":list(s)}
G=lambda t,d:{"term":t,"def":d}
N=lambda n,b,w,s,c=None,h=None:{"name":n,"blurb":b,"who":w,"stance":s,"conviction":c,"horizon":h}
C=lambda who,claim,metric,target,by,entity,theme,cond=None:dict(who=who,claim=claim,metric=metric,target=target,by=by,condition=cond,entity=entity,theme=theme)
CLAIMS=[];RELATIONS=[];LEADS=[];REFERENCES=[];OTHER_NEWS=[];GLOSSARY=[];PLAYBOOK=[];HOT_TAKES=[]
DH,TL,DS="David Heinemeier Hansson","Tobi Lütke","David Senra"
META={"title":"The Future of Software & The Power Of One Person | DHH & Tobi Lütke","channel":"David Senra","speakers":"David Heinemeier Hansson (co-owner of 37signals, creator of Ruby on Rails, guest), Tobi Lütke (founder and CEO of Shopify, guest), David Senra (host)","date":"2026-12-13","video_url":"https://www.youtube.com/watch?v=AabK-NTWK5s","thread_line":"7 threads · SaaS repriced · one person with an idea · prompting with open questions · starting from zero · why most software is bad · open models or two winners · earnest optimism","category":"market","region":""}
SNAPSHOT=["The creator of Ruby on Rails and the founder of Shopify say the Web 2.0 era is over and AI has reset the board.",
"Software valuations fell from about 30 times to about 2.5 times in five years, by Hansson's count.",
"Pure software companies could be wiped out within 18 months, and Hansson finds the idea of starting again exciting.",
"Ideas now matter more than access to engineers, so people who know a trade can build for themselves.",
"The best prompts describe a problem, not a solution.",
"Both fear a rerun of web and mobile, with two companies winning. Open models are their answer.",
"On AI, both argue for optimism that admits real costs, including lost jobs."]
THEMES=[
T("saas-repriced",["software","finance"],"red","Repricing","30x IN 2021, 2.5x NOW","The Web 2.0 software era is over",
"What looked like the industry's final form was the money and training that made AI possible.",
["Valuations peaked in 2021 at around 30 times. **Bending Spoons** now sets the price at two and a half.",
"Hansson says pure software could be zeroed out within 18 months, and includes 37signals in that.",
"Lütke sees Web 2.0 as the way to build up the capital and skills that started the AI age.",
"Senra mentions friends who took Amex's former travel business private for $6.8 billion, and a long talk with their technology chief about the mess in its old systems."],
("if there's ever been a moment where pure software could get zeroed out within the next 18 months",DH),
"Lütke runs Shopify and Hansson co-owns 37signals, so both speak about their own companies.",
[N("Bending Spoons (BSP)","Buys software companies cheaply and now sets the price for them, at about 2.5 times.",DH,"CASUAL MENTION"),
N("37signals","Hansson's own company of about 60 people. It could go bankrupt tomorrow, as an exercise in starting over.",DH,"UNCERTAIN"),
N("Shopify (SHOP)","Lütke's company: 7,000 people, handpicked, and a pleasure to run.",TL,"POSITIVE VIEW","High")]),
T("one-person",["software","dev-workflow"],"green","High conviction","NO LONGER A GATED CLUB","One person with an idea now has the leverage of a team",
"Early Web 2.0 needed skill or capital. Many people had ideas and got nowhere.",
["Engineers held a quiet veto over what got built. Hansson admits using it on business partner Jason Fried's ideas.",
"Fourth-generation shopkeepers knew retail far better than Lütke, but Lütke could write code. Now they can build their own prototype.",
"Being first sets the terms: Peter Steinberger defined a whole category with OpenClaw.",
"The first nine months of Rails were the best, before the map was drawn. Hansson didn't expect another chance.",
"37signals built its foundations with seven to nine people. Shopify was profitable with seven people after six years.",
"Could Shopify run with 300? Perhaps, says Lütke, but why would you want to?"],
("Now ideas are suddenly worth a lot more",DH),None,None),
T("open-prompts",["dev-workflow","ai-infra"],"green","Workflow","PLEASE DO INVESTIGATE","Give the agent the problem, not the plan",
"Ask for a specific thing and you may get it. Hand over a problem and you may get something you couldn't have imagined.",
["On the early Rails team, Hansson answered good ideas with **PDI**, please do investigate. Lütke calls that the original prompt.",
"Hansson used to pass on 20 years of advice. Now the prompts are almost childlike: this should be faster.",
"Lütke's trick: tell the agent a brilliant friend found a tenfold speedup and ask for help finding it. It came back with six times, on code already well tuned.",
"Agents are as good at strategy and studying competitors as at code, says Hansson.",
"You still choose. Two people with the same model and the same problem end up with different products.",
"The price: Hansson went from 40 hours a week to days of 16, and is losing patience with how slowly people talk."],
("I don't want to project manage. I want a PDI.",DH)),
T("zeroed-out",["career","mindset"],"green","Principle","WHAT IF IT ALL WENT TOMORROW?","Your skill is learning tools, not the tool you know",
"Imagine losing everything except what's in your head. Which tools would you want?",
["Hansson practises this stoic exercise for fun, and it has shaped a career.",
"If you mastered one valuable tool, you can master another. Not doing it is a choice.",
"Don't tie who you are to one project, even after 20 years of Rails.",
"Lütke would be thrilled to start again if Shopify no longer needed a founder.",
"Some people will lose their jobs; that is what productivity means. The answer is more pies, and plans B, C and D for people's careers.",
"Lütke burned out trying to code and run a public company, then went back to running it like an engineer, HR included."],
("their skill is clearly their ability to become masters of a tool of value",TL)),
T("bad-software",["software","consumer","geopolitics"],"amber","Contested","CHINA'S CARS, AMERICA'S SOFTWARE","Most software is bad because few people ever fought for it",
"Behind every smooth checkout is someone who cared and won.",
["Hansson's favourite software of the year is a supermarket self-checkout in Copenhagen, faster than getting your phone out.",
"Excellent people threaten careers around them, so companies push back. Agents need no budget, and a working prototype reaches the CEO.",
"Hansson puts 97% of the world's best developers in America. China and Japan make superb hardware and poor software.",
"Chinese cars are frightening for American industry. Even Ford's CEO didn't want to give one back.",
"Hansson says a ban has just passed on Chinese cars in America until 2042. Without the best rivals, skills fade.",
"If AI spreads the skill, the whole world's output should rise."],
("software is shittier than it's ever been",DH),None,
[N("Ford (F)","Its CEO drove a Chinese car and didn't want to go back to a Ford.",DH,"NEGATIVE VIEW","Low"),
N("Shopify (SHOP)","The checkout Hansson holds up as the standard others miss.",DH,"POSITIVE VIEW","Medium")]),
T("open-models",["ai-infra","policy","software"],"amber","Contested","FIGHT FOR OPEN WEIGHTS","Two companies win by default, unless models stay open",
"Web went to Google and Meta, mobile to Apple and Google. AI will repeat it without an effort.",
["Hansson wants models you can run yourself. Congress is weighing limits, as it once heard arguments against open source.",
"Sam Altman and Dario Amodei have trillions behind them, Hansson argues, so fearing open models shows a lack of confidence.",
"Rules in Washington bind only America. The rest of the world will do as it likes.",
"Microsoft was determined to kill open source and lost. The whole internet runs on it.",
"Lütke's frame is **Baptists and bootleggers**: sincere believers preach, and those who gain push from behind. In AI the believers are effective altruists, says Lütke.",
"Lütke wants broad participation, not intelligence locked away in one or two companies."],
("the two companies are going to dominate everything",DH),"Both have built careers and companies on open source.",
[N("Microsoft (MSFT)","The giant that tried and failed to kill open source.",DH,"CASUAL MENTION")]),
T("optimism",["mindset","policy"],"green","Principle","TEN THOUSAND YEARS OF EVIDENCE","Optimism is the harder position, and the better bet",
"Cynics never look foolish. Optimists risk it and have usually been too cautious.",
["Pessimists are useful when they name real dangers. Talk of extinction crowds out talk about schools and jobs, says Lütke.",
"Teaching everyone of the same age at the same speed made sense when teachers were scarce.",
"Accept the costs openly: about 42,000 people a year die on American roads, and nobody gives up cars.",
"Inventors are poor at predicting what follows. Nobody expected the bomb to bring a cold war.",
"After the 2001 crash, programmers washed dishes. Today's change comes without the ruins.",
"In 2025 Hansson was joking about potato farming. Lütke's internal letters changed that view.",
"To win people over, let them build something."],
("to be earnestly optimistic and work towards making that true",DH))]
TAKEAWAYS=[A("Rewrite your next prompt as a problem to solve and leave out the method.","AI workflow"),A("Ask yourself what you'd rebuild if your company were gone tomorrow, and with which tools.","Careers"),A("Value software companies on today's multiples, not on the 2021 memory.","Markets"),A("Follow the rules on open models in Washington. They decide how many winners there can be.","Policy"),A("When a policy seems absurd, look for who gains from it.","Policy")]
HOT_TAKES=[H("the two companies are going to dominate everything",DH,"open-models"),H("The high point of Web 2.0 was 2021.",DH,"saas-repriced"),H("Way more now.",DH,"one-person"),H("they've gotten themselves to a they're sort of a purity cycle going on",TL,"optimism"),H("Of course there's a bunch of people who are going to lose their job.",DH,"zeroed-out")]
del HOT_TAKES[2:4]
CLAIMS=[C(DH,"Pure software companies could be zeroed out within the next 18 months.","pure software businesses","zeroed out","2028-06",None,"saas-repriced"),
C(DH,"No Chinese cars will be sold in America until 2042 at the earliest.","Chinese cars sold in the US","none","2042",None,"bad-software"),
C(DH,"By default, two companies will dominate AI.","companies dominating AI","2",None,None,"open-models","if nobody puts in the effort to keep models open"),
C(TL,"Shopify's industry will have far more people who can make things worth having.","people able to build software","massively higher",None,None,"one-person")]
CLAIMS.pop()
RELATIONS=[{"from":"37signals","rel":"endorses","to":"Shopify (SHOP)","note":"Hansson holds up its checkout as the standard."}]
LEADS=[{"name":None,"heard":None,"who":DS,"tie":"knows_of","sector":"software","what":"Buyers who took American Express's former business travel company private for $6.8 billion and are now dealing with its old systems.","quote":"They took private in a $6.8 billion deal.","theme":"saas-repriced"}]
REFERENCES=[R("tool","Ruby on Rails",TL,"The framework that made one programmer able to outpace a hundred."),R("tool","Omarchy",DH,"Hansson's Linux system, used to give people a direct, positive experience of AI."),R("person","David Foster Wallace",DH,"Diagnosed the culture of irony and cynicism decades ago."),R("person","Marc Andreessen",DS,"Said the inventors of a technology are the wrong people to ask about its future."),R("person","Daniel Ek",DS,"Counts building in Stockholm, outside the echo chamber, as an advantage.")]
GLOSSARY=[G("Open-weight model","An AI model you can download and run on your own machines."),G("Baptists and bootleggers","Policies pushed by sincere believers in public and by those who profit behind the scenes."),G("Negative visualization","Imagining a loss in advance so it frightens you less."),G("Web 2.0","The wave of online software and social sites that began around 2003."),G("Valuation multiple","How many years of sales or profit a buyer pays for a company.")]
PLAYBOOK=[P("Prompt like PDI","when you want more than you can specify","State the problem or the wish in one plain sentence.","Leave out tools and methods.","Set the ambition higher than you think possible.","Look at what comes back and keep only what you want.","Push again with a new hunch.")]
