def T(id,tags,color,badge,status,title,lead,bullets,q=None,watch=None,names=None): return dict(id=id,tags=tags,color=color,badge=badge,status=status,title=title,lead=lead,bullets=bullets,quote=q and {"text":q[0],"cite":"— "+q[1]},watch=watch,names=names)
H=lambda t,w,th:{"take":t,"cite":"— "+w,"why":"","theme":th}
R=lambda k,n,b,x:{"kind":k,"name":n,"by":b,"note":x}
A=lambda t,g:{"title":t,"tag":g}
P=lambda n,w,*s:{"name":n,"when":w,"steps":list(s)}
G=lambda t,d:{"term":t,"def":d}
N=lambda n,b,w,s,c=None,h=None:{"name":n,"blurb":b,"who":w,"stance":s,"conviction":c,"horizon":h}
C=lambda who,claim,metric,target,by,entity,theme,cond=None:dict(who=who,claim=claim,metric=metric,target=target,by=by,condition=cond,entity=entity,theme=theme)
CLAIMS=[];RELATIONS=[];LEADS=[];REFERENCES=[];OTHER_NEWS=[];GLOSSARY=[];PLAYBOOK=[];HOT_TAKES=[]
CS="Codie Sanchez"
META={"title":"Everything I Learned from Being Around the Top 0.01%","channel":"Codie Sanchez","speakers":"Codie Sanchez (host, solo)","date":"2026-12-06","video_url":"https://www.youtube.com/watch?v=_k3mY2g0cEs","thread_line":"6 threads · decide what you won't trade · make your own game · think at a larger size · take the risk · build where love, skill and money meet · turn the hard part into the plan","category":"life","region":""}
SNAPSHOT=["Codie Sanchez picks one lesson from each of 15 very wealthy people met over the year.",
"Daymond John turned down a $1.3 billion credit line to be there for a nine-year-old daughter.",
"Bryan Johnson's advice: don't try to be number one, be number zero.",
"An idea you never tried gets heavier every year. A mistake becomes a dinner story.",
"The size of the problem you take on sets the size of the reward.",
"Poppi's founder and Dave Ramsey both built on the thing that nearly stopped them."]
THEMES=[
T("the-trade",["family","mindset","career"],"green","Principle","$1.3 BILLION, NO THANKS","Decide what you won't give up before the offer arrives",
"Success isn't the trap. Succeeding at the wrong thing is.",
["**Daymond John**, founder of FUBU, had missed two older children growing up because of work. With the third, the answer to the bank was no.",
"Most people chase a number without ever asking why that number.",
"Every yes is also a no to something else, so write down what is not for sale.",
"Set tenacity in advance too. Kelly Loeffler, raised on a farm, decided before any rejection that work goes on until it's done."],
("Succeeding at the wrong thing is the trap.",CS)),
T("own-game",["career","mindset"],"amber","Counterintuitive take","DON'T BE FIRST, BE ZERO","Build something the scoreboard has no column for",
"Being number one means playing by someone else's rules.",
["**Bryan Johnson**, who sold Braintree to PayPal for $800 million, would rather define a new category than win an old one.",
"The founder of Trilogy Software puts it this way: an MBA sees a cell in the spreadsheet that doesn't work and drops the deal. An entrepreneur sees the same cell and changes it.",
"Numbers can only confirm what you've already built.",
"Many rules are imaginary. At **Bilt**, junior staff weren't sure where the crew could film. Founder Ankur Jain said wherever you want."],
("Don't try to be number one, try to be zero.",CS)),
T("bigger",["mindset","career"],"green","Personal story","SMALL HAD INFECTED THE THINKING","Your picture of what's possible may be out of date",
"Being realistic for years makes you grateful for what's in front of you.",
["**Bill Perkins**, author of Die with Zero, told Sanchez that years of buying small businesses had made the thinking small.",
"**Tony Robbins** puts strategy last: first your state, then the story you tell yourself, only then the plan.",
"Another course won't help if you've decided people like you don't get rich.",
"**Joe Lonsdale**, co-founder of Palantir, looks for big problems because they pay better. The example is **Saronic**, which builds small autonomous naval ships.",
"The gap, in Sanchez's figures: America built 18,000 ships in one war year. Last year the Navy built eight and retired 12, while China has 250 times the capacity."],
("solve big problems. They pay better",CS),"Sanchez is also an investor in Saronic."),
T("risk",["mindset","finance"],"green","Recommendation","POKER AT THE OFFICE","Not moving costs more than moving",
"Regret grows around what you never tried.",
["**Bill Gurley**, an early Uber investor, says older people regret inaction, not mistakes.",
"Gurley also passed on what Jeff Bezos looks for before backing someone: a person who will do this come hell or high water.",
"**Jenny Just** runs the investment firm PEAK6 like a poker game and, Sanchez says, hasn't had a losing year in 28 years.",
"Poker teaches you to read people, weigh the odds and lose without falling apart. Just taught Sanchez's whole team after being turned down twice."],
("unlaunched ideas are the most expensive thing you'll ever carry",CS)),
T("overlap",["career","mindset"],"green","Framework","THREE CIRCLES","Passion alone isn't enough, and neither is expertise",
"Look for a problem you can't stop thinking about, not for a feeling.",
["**Sean Rad**, founder of Tinder, draws three circles: what you love, what you're good at and what people pay for.",
"Passionate people ignore the money. Practical people ignore love and burn out.",
"**Ryan Serhant**, with about $14 billion in property sales, says wealthy clients pay for confidence rather than information.",
"Two people know the same things. The one who sounds sure wins the deal."],
("confidence is your currency",CS)),
T("constraint",["career","mindset"],"green","Personal story","STUCK IN MARCH 2020","What blocks you can become the plan",
"The way around the obstacle is often better than the first route.",
["**Allison Ellsworth** launched the drink Poppi in the first week of COVID. With events and shops closed, it went all in on TikTok before other drinks did.",
"Celebrity deals were too expensive, so Ellsworth sent boxes for two years until Kylie Jenner posted one unasked. PepsiCo later paid $1.95 billion.",
"**Kendra Scott** lost a credit line in 2008 and opened a first shop two years later, while others were closing.",
"**Dave Ramsey** went bankrupt at 28 with a newborn, and built a debt-free company on that experience.",
"What you learned the hard way is your authority. Build on it instead of hiding it."],
("The constraint is the strategy.",CS))]
TAKEAWAYS=[A("Write one sentence about what you wouldn't trade for any sum.","Life"),A("Name the idea you've carried longest and take its first step this week.","Career"),A("Check your work against the three circles and see which one is empty.","Career"),A("List the rules that hold you back and ask who actually made them.","Mindset"),A("Pick your hardest experience and use it as the start of your story.","Career")]
HOT_TAKES=[H("Don't try to be number one, try to be zero.",CS,"own-game"),H("Your expertise though is pretty worthless if you communicate like you're not sure it's worth anything.",CS,"overlap"),H("the size of your problem that you're willing to take on is pretty much a direct line to the size of your bank account",CS,"bigger")]
LEADS=[{"name":"Saronic","heard":None,"who":CS,"tie":"invested","sector":"robotics","what":"Builds small, armed, fully autonomous ships for the US Navy to offset China's much larger shipbuilding capacity.","quote":"He recently backed Saronic, an AI autonomous ship company that I'm actually an investor in it too.","theme":"bigger"}]
REFERENCES=[R("book","Die with Zero",CS,"Bill Perkins on spending your money and energy while you can enjoy them."),R("person","Jenny Just",CS,"PEAK6 co-founder who teaches poker as training for decisions."),R("person","Bill Gurley",CS,"On regret and on what Bezos looks for.")]
GLOSSARY=[G("Ikigai","A Japanese word for the place where what you love, do well and can live from meet."),G("Bootstrapping","Building a company without outside investors.")]
PLAYBOOK=[P("Set your limits before the offer","once a year","Write down why you want the number you're chasing.","List what you won't give up for it.","Read the list when a big opportunity arrives.","If it asks for something on the list, say no."),P("Turn a constraint into a plan","when the normal route is closed","Name exactly what you can't do.","Ask who has the same block and what they ignore.","Pick the channel others look down on.","Play it for years, without asking for favours.")]
