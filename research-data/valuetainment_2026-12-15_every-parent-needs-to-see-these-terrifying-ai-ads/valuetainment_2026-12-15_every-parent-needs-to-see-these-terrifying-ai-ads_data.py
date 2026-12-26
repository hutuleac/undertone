def T(id,tags,color,badge,status,title,lead,bullets,q=None,watch=None,names=None): return dict(id=id,tags=tags,color=color,badge=badge,status=status,title=title,lead=lead,bullets=bullets,quote=q and {"text":q[0],"cite":"— "+q[1]},watch=watch,names=names)
H=lambda t,w,th:{"take":t,"cite":"— "+w,"why":"","theme":th}
R=lambda k,n,b,x:{"kind":k,"name":n,"by":b,"note":x}
A=lambda t,g:{"title":t,"tag":g}
P=lambda n,w,*s:{"name":n,"when":w,"steps":list(s)}
G=lambda t,d:{"term":t,"def":d}
N=lambda n,b,w,s,c=None,h=None:{"name":n,"blurb":b,"who":w,"stance":s,"conviction":c,"horizon":h}
C=lambda who,claim,metric,target,by,entity,theme,cond=None:dict(who=who,claim=claim,metric=metric,target=target,by=by,condition=cond,entity=entity,theme=theme)
CLAIMS=[];RELATIONS=[];LEADS=[];REFERENCES=[];OTHER_NEWS=[];GLOSSARY=[];PLAYBOOK=[];HOT_TAKES=[]
PB="Patrick Bet-David"
META={"title":"Every Parent Needs to See These TERRIFYING AI Ads","channel":"Valuetainment","speakers":"Patrick Bet-David (host), Tom Ellsworth, Vincent Oshana, panel","date":"2026-12-15","video_url":"https://www.youtube.com/watch?v=-GdI4UeLhpU","thread_line":"3 threads · ads that put a chatbot in the parent's chair · what money does to a child's hunger · time and being involved","category":"life","region":""}
SNAPSHOT=["The Valuetainment panel reacts to three ads in which a chatbot answers a child's most sensitive questions in a parent's place.",
"The ads come from the Child First Policy Center, which campaigns for AI regulation.",
"Bet-David's answer is not a ban but presence: watch the ads with your children and tell them you are the one to come to.",
"Tom Ellsworth's point is speed: the internet and phones took years to do harm, a chat can go wrong in four minutes.",
"The second half is about money: poor children get hunger, rich ones get resources and can lose the hunger."]
THEMES=[
T("chatbot-parent",["parenting","family","policy"],"red","Cautionary tale","CAMPAIGN ADS, DECEMBER 2026","If you aren't there to answer, a chatbot will be",
"Three ads replace the parent with AI in conversations no parent would have that way.",
["The scenes: a teenager asking about selling pictures online, a child asking about a dangerous knot, and a girl confiding about a teacher. The chatbot helps, encourages or asks for details.",
"The panel says the lines are real AI answers, and that there are several cases of people guided towards suicide.",
"What set Bet-David off was a football tournament where children of four to six spent two hours on tablets while their fathers walked around.",
"Tom Ellsworth compares it with earlier worries: the internet and phones took years to do damage, while one wrong question can lead to tragedy in four minutes. It is still using a device as a babysitter, only now the babysitter is very smart.",
"Ellsworth also hopes the campaign isn't a disguised attack on the wealth AI creates."],
("This takes four minutes to ask the wrong question","Tom Ellsworth"),"The ads are made by a group that wants AI regulated."),
T("hunger",["parenting","mindset","family"],"amber","Framework","EVERY FAMILY HAS PROS AND CONS","Money buys a child everything except hunger",
"Bet-David asks the children and the panel what is good and bad about being born poor, and rich.",
["Poor: you learn to get by, to fight and to stay close to your family. The cost is feeling like a victim, eating worse and living in rougher places.",
"Rich: better food, schools and access. The cost is less hunger, less gratitude and always having something to fall back on.",
"Parents can pay a child past their natural ability. When it doesn't work out, the child is crushed because so much was invested.",
"Wanting things is good for children, having them all isn't. Those who want a lot and get one small thing value it.",
"The best player at the tournament had been missing others because the family couldn't afford them. Bet-David decided to pay, about $3,000."],
("your parents can pay you past your natural abilities",  "Valuetainment panel")),
T("involved",["parenting","family"],"green","Principle","THE RESULTS TAKE 30 YEARS","Be an involved parent, and expect to wait for the result",
"Children remember the moment, not the present.",
["An evening opening baseball cards with a daughter meant more to her than the cards. By morning she was asking for more boxes at Christmas.",
"Bet-David's line to the children: talk to us, it's safe, nothing is embarrassing.",
"Bet-David credits involved parents with better spouses, employees and citizens, and lower taxes. You won't see the result for 30 years.",
"A colleague with a new baby says the same advice lands differently now. You hear it again at each stage of life."],
("I'm your daddy, not ChatGPT.",PB))]
TAKEAWAYS=[A("Watch the ads together with older children and ask what they see.","Parenting"),A("Tell your children plainly which questions they can bring to you: all of them.","Parenting"),A("Before you pay for the next level of a sport, ask whether the child wants it as much as you do.","Parenting"),A("Plan one small thing a week with each child, with no screen.","Family")]
HOT_TAKES=[H("Involved parents reduce taxes",PB,"involved"),H("It's very good to want things. It's not always great to have them.","Valuetainment panel","hunger")]
REFERENCES=[R("other" if False else "article","Child First Policy Center ads",PB,"The three ads shown in the episode.")]
PLAYBOOK=[P("Talk to your children about chatbots","one evening","Watch one of the ads together.","Ask what they see before you say anything.","Tell them they can bring you any question without shame.")]
