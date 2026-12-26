def T(id,tags,color,badge,status,title,lead,bullets,q=None,watch=None,names=None): return dict(id=id,tags=tags,color=color,badge=badge,status=status,title=title,lead=lead,bullets=bullets,quote=q and {"text":q[0],"cite":"— "+q[1]},watch=watch,names=names)
H=lambda t,w,th:{"take":t,"cite":"— "+w,"why":"","theme":th}
R=lambda k,n,b,x:{"kind":k,"name":n,"by":b,"note":x}
A=lambda t,g:{"title":t,"tag":g}
P=lambda n,w,*s:{"name":n,"when":w,"steps":list(s)}
G=lambda t,d:{"term":t,"def":d}
N=lambda n,b,w,s,c=None,h=None:{"name":n,"blurb":b,"who":w,"stance":s,"conviction":c,"horizon":h}
C=lambda who,claim,metric,target,by,entity,theme,cond=None:dict(who=who,claim=claim,metric=metric,target=target,by=by,condition=cond,entity=entity,theme=theme)
CLAIMS=[];RELATIONS=[];LEADS=[];REFERENCES=[];OTHER_NEWS=[];GLOSSARY=[];PLAYBOOK=[];HOT_TAKES=[]
NR="Naval Ravikant"
META={"title":"Why You Need To Let Go Of Your Old Life | Naval Ravikant","channel":"The Shifted Archives","speakers":"Naval Ravikant (guest), Chris Williamson (host of the main source interview)","date":"2026-12-11","video_url":"https://www.youtube.com/watch?v=FLDzqZ5DNJY","thread_line":"6 threads · decide slowly on the few big things · play that looks like work · self-esteem and the past · optional suffering · learning by iteration · attention as the real currency","category":"life","region":""}
SNAPSHOT=["A compilation of Naval Ravikant interview clips about choosing your own life and dropping what no longer fits.",
"Three decisions shape most others: who you are with, what you do and where you live. People spend far too little time on them.",
"The test for work: it feels like play to you and looks like work to others.",
"Self-esteem is a reputation you have with yourself, built by living up to your own code and by sacrificing for someone.",
"Looking back, Ravikant would do everything the same, only with less anger and less inner suffering.",
"Mastery takes many corrected attempts, not hours of repetition.",
"Attention, not money or time, is what you really spend."]
THEMES=[
T("big-decisions",["mindset","career"],"green","Framework","WHO, WHAT, WHERE","Spend a year on a four-year decision",
"We commit for years after thinking for weeks, and each choice limits the next ones.",
["Early in life three choices matter most: **who you are with, what you do and where you live**. The city gets the least thought, though it decides your friends, partners, work, air and distance from family.",
"If you can't decide, the answer is no.",
"If two options look equal, take the one that hurts more now. The mind exaggerates pain that is close.",
"Choose what will leave you calmer in the long run, with less talking to yourself.",
"The biggest mistake with so many options is committing too early. Explore fast, cut losses, then go all in when you find the match.",
"You are free to change city, work and people. The best time to work it out was before; the second best is now."],
("If you can't decide, the answer is no.",NR)),
T("play-work",["career","mindset"],"green","Principle","PRODUCTIZE YOURSELF","Find what feels like play to you and looks like work to others",
"You beat people who are working because you aren't.",
["The more natural the work is to you, the less competition you have. Chris Williamson has 900 podcast episodes because he enjoys talking to people; a book would have flopped, in this view.",
"Ravikant's summary of success in two words is productize yourself: find what you naturally do that the world might want, then scale it.",
"Many goals are borrowed. René Girard's mimetic desire, known to Ravikant through Peter Thiel, explains law school, business school and guilt.",
"Half a desire produces half an effort. Drop most wants and keep one overarching problem.",
"The ideal day is unscheduled: four hours of hard problems, four of movement or meetings, four winding down with the children.",
"Doing what you enjoy is already retirement. Money is for taking risks and building things others can't."],
("You escape competition through authenticity",NR)),
T("self-esteem",["mindset","relationships"],"green","Personal story","CUT THE KNOT","Self-esteem is your reputation with yourself",
"You are always watching what you do, so keep your own code and do something for others.",
["Low self-esteem may come from not being loved unconditionally as a child, and it makes everything outside harder.",
"Have a moral code and live up to it strictly. Breaking the rules you hold others to does the damage.",
"Ravikant's proudest moments are sacrifices for someone or something loved, not money or knowledge. If you aren't loved, give love.",
"Ravikant had a tough childhood and thought about it only to get rid of it, not to build an identity. Like Alexander with the Gordian knot, at some point you cut it.",
"Pride is the enemy of learning. People stay in a bad trade, job or marriage because they can't say they were wrong."],
("self-esteem is a reputation you have with yourself",NR)),
T("suffering",["mindset","health"],"amber","Counterintuitive take","SAME LIFE, LESS ANGER","Most suffering is optional",
"Pain is real; suffering is mostly not wanting to do what is in front of you.",
["The exercise: put yourself back 5, 10 and 20 years, with your present temperament but no new information. What would you do differently? Ravikant's answer is the same things, with less emotion.",
"Someone who works peacefully is more effective than someone in turmoil.",
"Nothing is a problem until your mind calls it one. When something triggers you, ask whether you want to spend energy on this one.",
"Meditation, therapy, a journal or a long walk all give the same thing: a small gap between you and your thoughts.",
"You can't change other people. They change through trauma or their own insight, on their own schedule.",
"Happiness is feeling that nothing is missing now. Asked when they were happy for a long stretch, most people were doing some kind of nothing."],
("there are no problems in the real world other than maybe things that inflict pain on your body",NR)),
T("iterations",["mindset","career"],"green","Principle","CORRECTION, NOT REPETITION","Ten thousand corrections, not ten thousand hours",
"What drives learning is changing something after each try.",
["Repeating does the same thing again. Iterating changes it with what you learned.",
"Inspiration is perishable: write, read or solve at the moment of curiosity. An hour booked for later finds you in another mood. That is why little from school stays.",
"For mental things, understanding matters more than discipline. Once you see something clearly, behaviour changes at once. For the body, discipline still counts.",
"Wisdom can't be handed over, or five philosophy books would make us all wise. You need your own experience to see it.",
"Success stories are unique and often tidied up afterwards, so don't copy the path.",
"Starting over is the hardest part. Successful people want it enough to climb down and try another route."],
("it's actually 10,000 iterations to mastery",NR),"Discipline fans such as Jocko Willink would object, Ravikant admits."),
T("attention",["mindset"],"green","Principle","THE REAL CURRENCY","Wasted time is time you weren't there for",
"Money can't buy time, and time without attention is worth little.",
["Ask Warren Buffett or Michael Bloomberg how much time money can buy.",
"If you want to do it and you are fully there, it isn't wasted. If your mind is running from it, it is.",
"Following the news spends the same currency. That is fine if you choose a problem there and work on it.",
"Don't take yourself too seriously, or you lock yourself into a small set of behaviours.",
"Only the respect of the very few people you respect is worth wanting. Pretending keeps away those who would like the real you."],
("the real currency of life is attention",NR))]
TAKEAWAYS=[A("Write down why you live in your city. If the answer is chance, give it a real review.","Life"),A("Say no by default to anything you can't decide on.","Decisions"),A("When curiosity arrives, start in the same minute.","Learning"),A("Do the 5, 10 and 20 years back exercise and keep the advice you'd give yourself.","Mindset"),A("After each attempt, name the one thing you will change in the next.","Learning")]
HOT_TAKES=[H("If you can't decide, the answer is no.",NR,"big-decisions"),H("I think understanding is way more important than discipline.",NR,"iterations"),H("trying to demand respect from the masses is a fool's errand",NR,"attention"),H("pride is the enemy of learning",NR,"self-esteem"),H("wisdom is the set of things that that cannot be transmitted",NR,"iterations")]
REFERENCES=[R("person","René Girard",NR,"Mimetic desire: we want what others want. Known through Peter Thiel."),R("person","Malcolm Gladwell",NR,"Popularised 10,000 hours; Ravikant prefers iterations."),R("person","Jocko Willink",NR,"The opposite view on discipline.")]
OTHER_NEWS=[{"icon":"💼","title":"On hiring: always overpay, then expect the best.","tag":"Business"}]
GLOSSARY=[G("Mimetic desire","Wanting something because other people want it."),G("Local maximum","A place that is better than everything nearby but not the best; to do better you first have to go down."),G("Equanimous","Calm and at peace, whatever happens.")]
PLAYBOOK=[P("Decide between two options","for a real change","If you can't decide, say no.","If both look equal, choose the one that is harder right now.","Check which one leaves you calmer in the long run.","For who, what and where, give it months, not days."),P("Learn from your past self","once a year","Picture yourself 5, 10 and 20 years ago: people, work, feelings.","Use only your temperament of today, no hindsight on prices.","Write what you would do differently.","Apply that to this year.")]
