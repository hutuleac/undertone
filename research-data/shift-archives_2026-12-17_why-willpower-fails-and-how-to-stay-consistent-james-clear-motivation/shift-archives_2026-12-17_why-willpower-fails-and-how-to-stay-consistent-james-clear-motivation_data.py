def T(id,tags,color,badge,status,title,lead,bullets,q=None,watch=None,names=None): return dict(id=id,tags=tags,color=color,badge=badge,status=status,title=title,lead=lead,bullets=bullets,quote=q and {"text":q[0],"cite":"— "+q[1]},watch=watch,names=names)
H=lambda t,w,th:{"take":t,"cite":"— "+w,"why":"","theme":th}
R=lambda k,n,b,x:{"kind":k,"name":n,"by":b,"note":x}
A=lambda t,g:{"title":t,"tag":g}
P=lambda n,w,*s:{"name":n,"when":w,"steps":list(s)}
G=lambda t,d:{"term":t,"def":d}
N=lambda n,b,w,s,c=None,h=None:{"name":n,"blurb":b,"who":w,"stance":s,"conviction":c,"horizon":h}
C=lambda who,claim,metric,target,by,entity,theme,cond=None:dict(who=who,claim=claim,metric=metric,target=target,by=by,condition=cond,entity=entity,theme=theme)
CLAIMS=[];RELATIONS=[];LEADS=[];REFERENCES=[];OTHER_NEWS=[];GLOSSARY=[];PLAYBOOK=[];HOT_TAKES=[]
JC="James Clear"
META={"title":"Why Willpower Fails and How to Stay Consistent | James Clear Motivation","channel":"Shift Archives","speakers":"James Clear (guest), with an unnamed interviewer","date":"2026-12-17","video_url":"https://www.youtube.com/watch?v=DQfQEkG-3eU","thread_line":"4 threads · distance beats discipline · groups and gathering your own · small choices over decades · five uncomfortable minutes","category":"life","region":""}
SNAPSHOT=["An edited cut of a James Clear interview. Much of it also appears in the Aerondight compilation from 20 December 2026; this brief covers what is new here.",
"People with strong self-control mostly meet fewer temptations.",
"A phone 30 seconds away stays there until lunch, although next to you it gets checked every three minutes.",
"If the right group doesn't exist, invite six to eight people and make it.",
"Procrastinating means choosing to delay a better future.",
"Two years of steady work on almost anything puts you near the top."]
THEMES=[
T("distance",["mindset","health"],"green","Recommendation","THE PHONE DOWN THE HALL","Put distance between you and the habit",
"Many bad habits shrink to the right size when they take a little effort.",
["Clear keeps the phone in another room until lunch and manages it about **70%** of the time.",
"It is only 30 seconds away, yet it never gets fetched. Next to you, it would be checked every three minutes.",
"The same goes for food or cigarettes in the house.",
"Look at your people too. You needn't drop anyone, but you can see some only in certain situations and others more often.",
"Ask where you are working against your surroundings and where they carry you."],
("Fewer temptations is the single biggest driver of exhibiting high self-control.",JC)),
T("gather",["relationships","career","mindset"],"green","Personal story","SOMEBODY HAS TO INVITE","Join a group where your habit is normal, or start one",
"When belonging and improving pull apart, belonging usually wins.",
["People mow the lawn for years, mostly so as not to be the sloppy neighbour. That is how strong a group's habits are.",
"With no authors or entrepreneurs in the family, Clear invited six to eight writers to share a rented house for two days and talk about books and audiences.",
"The fear was looking foolish. Everybody said yes, because they were waiting for someone to ask.",
"Look for people two or three years ahead of you."],
("They're waiting for somebody to gather people together.",JC)),
T("decades",["mindset"],"green","Principle","DIRECTION OVER POSITION","Time magnifies whatever you feed it",
"One day changes almost nothing; the direction changes everything.",
["Your bank balance, fitness and knowledge lag behind your habits, so work on the inputs.",
"Ten minutes of reading today means nothing. Going to bed a little smarter for 10 or 30 years does.",
"Luck and misfortune matter too, but only habits are under your control.",
"Two steady years on almost anything can put you in the top 1 to 5 percent. That won't get you into the NBA, but you'll be far better.",
"You also get better at what you practise by accident: getting angry online, being afraid, scrolling."],
("What am I training for?",JC)),
T("five-minutes",["mindset","health"],"amber","Counterintuitive take","THE RAINY CLASS","The hard part is five uncomfortable minutes, not the workout",
"Being willing to feel foolish or wet for a moment is a real advantage.",
["Clear's trainer expected eight people on a cold, rainy morning and got two. The workout was indoors and the same as always.",
"Steven Pressfield's wolf makes a territory its own by walking it every day. A gym feels strange at first and yours after years.",
"Your favourite athlete's first workout was as bad as yours. The low-stakes attempts prepare the big ones.",
"Do the small thing in front of you well. It earns you the right to do more."],
("Your favorite writer's first sentence was just as bad as yours.",JC))]
TAKEAWAYS=[A("Leave your phone in another room until lunch tomorrow.","Focus"),A("Invite six people who do what you want to do, and split the cost.","Relationships"),A("Write down what you practised today without meaning to.","Mindset"),A("On a bad day, commit only to getting there.","Habits")]
HOT_TAKES=[H("procrastinating is choosing to delay a better future",JC,"decades"),H("you don't need to try to be more disciplined",JC,"distance")]
REFERENCES=[R("book","Atomic Habits",JC,"The chapter on self-control is the source of the point about temptation."),R("person","Steven Pressfield",JC,"The wolf and its territory, about feeling like an impostor at the start.")]
GLOSSARY=[G("Lagging measure","A result that shows up long after the habits that produced it."),G("Friction","The small effort needed before you can do something.")]
PLAYBOOK=[P("Shrink a habit with distance","for phone, snacks or screens","Pick the habit you repeat without thinking.","Move its trigger to another room.","Aim for most days, not all.","If you never go and get it, you didn't really want it."),P("Gather your own group","when nobody near you does what you want to do","List six to eight people at your level or a little ahead.","Propose two days together and split the cost.","Bring one shared question.","Keep in touch afterwards.")]
