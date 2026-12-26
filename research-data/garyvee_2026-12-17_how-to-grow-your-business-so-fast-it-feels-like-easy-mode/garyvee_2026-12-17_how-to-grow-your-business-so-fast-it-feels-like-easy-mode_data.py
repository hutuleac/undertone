def T(id,tags,color,badge,status,title,lead,bullets,q=None,watch=None,names=None): return dict(id=id,tags=tags,color=color,badge=badge,status=status,title=title,lead=lead,bullets=bullets,quote=q and {"text":q[0],"cite":"— "+q[1]},watch=watch,names=names)
H=lambda t,w,th:{"take":t,"cite":"— "+w,"why":"","theme":th}
R=lambda k,n,b,x:{"kind":k,"name":n,"by":b,"note":x}
A=lambda t,g:{"title":t,"tag":g}
P=lambda n,w,*s:{"name":n,"when":w,"steps":list(s)}
G=lambda t,d:{"term":t,"def":d}
N=lambda n,b,w,s,c=None,h=None:{"name":n,"blurb":b,"who":w,"stance":s,"conviction":c,"horizon":h}
C=lambda who,claim,metric,target,by,entity,theme,cond=None:dict(who=who,claim=claim,metric=metric,target=target,by=by,condition=cond,entity=entity,theme=theme)
CLAIMS=[];RELATIONS=[];LEADS=[];REFERENCES=[];OTHER_NEWS=[];GLOSSARY=[];PLAYBOOK=[];HOT_TAKES=[]
GV="Gary Vaynerchuk"
META={"title":"How to Grow Your Business SO Fast it Feels Like EASY MODE","channel":"GaryVee","speakers":"Gary Vaynerchuk (speaker), audience questions","date":"2026-12-17","video_url":"https://www.youtube.com/watch?v=O_PHcRgBa28","thread_line":"5 threads · free attention won't last · fear is what stops you · live shopping as the next frontier · answers for five small businesses · luck, regret and gut","category":"life","region":""}
SNAPSHOT=["A talk and Q&A at a Brooklyn business conference: the method is known, so why aren't you doing it?",
"Vaynerchuk's team now makes 900 pieces of content a day across 10 platforms and 100 accounts.",
"Free reach is a window of about 20 years. Smart glasses will close it.",
"Live shopping is where social media was in 2008-2010, and the live hour doubles as a day of content.",
"When AI makes software and products easy to copy, what is left is communication.",
"The recording stops mid-sentence, during an answer about knowing what you are good at."]
THEMES=[
T("free-attention",["career","consumer"],"green","Recommendation","A 20-YEAR WINDOW","Social media is free attention, and it will end",
"TV, newspapers and direct mail cost a fortune. A post costs nothing, and one can change a business.",
["For anyone selling something physical, the advice is TikTok Shop, live selling and affiliates who earn a share of sales.",
"Use an AI agent to turn your material into about 100 pieces a week, and post them on Shorts, TikTok, Snapchat, LinkedIn, Facebook and Twitter.",
"If platforms had charged two cents a post, Vaynerchuk would happily pay $10 million a year.",
"Phones will give way to glasses, and the free opportunity goes with them.",
"Software was the moat for 70 years. In three or four years you'll describe an app and have it for a penny, and so will everyone else. Products get copied too, so **communication** is what's left.",
"Product still comes first: Apple is called bad at marketing with a far better product."],
("Communication, my friends, is what's left in this AI era.",GV),"Vaynerchuk runs an agency that makes social media content."),
T("insecurity",["mindset","career"],"amber","Hard truth","EASY TO KNOW, HARD TO DO","You know what to do; you're afraid of being judged",
"As with diet and exercise, the missing piece isn't information.",
["100 hours of homework on platforms and AI, spread over six weeks, is the easy part. All the answers are free.",
"Two months without results is where most people stop. You learn by playing, then watching the film and adjusting.",
"Afraid of the camera? Write. Can't write? Record audio. Or wear a mask.",
"Notice who listens to you complain: people who love you and enable it, or people waiting for their turn to complain.",
"Choosing a business only for the money doesn't last, which is why some people are on their 17th.",
"Being bad at something is fine. Making excuses for it is the problem."],
("Most people in this room are not doing it because you're stuck in high school.",GV)),
T("live-shopping",["consumer","career"],"green","Trend","THE QVC OF SOCIAL MEDIA","Live shopping is the open field now",
"There is plenty of attention and few sellers, so beginners still have an advantage.",
["TikTok Live and Whatnot together are put at **$50 billion** in sales this year in America.",
"A pupil in 11th grade sells films and records live from 5:30 to 11 p.m. and has reached about 3 to 4 million dollars in a year and a half.",
"The next step for the pupil: feed the whole recording to an AI agent that knows what works on social, and let it cut the clips.",
"An hour live with zero sales still gives around 13 clips.",
"Sales spikes show which sentence made people buy. Say it more, then use it in the rest of your content."],
("It's a double win.",GV),"Vaynerchuk sells comics this way and expects $10 million from it."),
T("five-answers",["career"],"green","Playbook","FROM THE Q&A","Five businesses, nearly the same answer",
"Most asked how to find investors, clients or demand. The answer was to be findable.",
["**Educator** with 154,000 followers and a new app: one post every other day is far too little to attract sponsors or investors.",
"**Financial adviser** wanting richer clients: write on LinkedIn what is legally allowed, such as what a new tax plan means for people making 5 million a year.",
"**Hair salon owner** at $150 an hour: raise the price by $50, work an hour less, spend that hour selling products live, for 24 months.",
"**Dessert maker** after nine years without demand: pop-ups won't scale. Post in English and Russian until one video reaches the right neighbourhood.",
"**AI services team** raising 1 to 10 million: send 5,000 personal messages to investors or wealthy people and expect about three replies. Most stop at 113."],
("what part of 5,000 did you not understand?",GV)),
T("luck-and-gut",["mindset"],"green","Personal story","NO DWELLING","Go with your gut, then don't look back",
"You never know what the other choice would have brought.",
["Vaynerchuk turned down Uber's angel round twice. A normal $25,000 cheque would have made $586 million by the IPO.",
"The reasoning looked sound: the founders weren't running it themselves, and similar set-ups had failed before.",
"The way to live with it is to imagine the other life ending badly. It is chosen optimism.",
"Ages 22 to 30 are for trying many random things, while you can live cheaply, but not on your parents' money.",
"Luck is real, starting with your parents and clean water, but it's no excuse for losing in business."],
("I go with my gut",GV))]
TAKEAWAYS=[A("Post the video you already make on every platform, even with zero followers there.","Content"),A("Do one live session this week and cut it into clips.","Content"),A("Raise your price before you try to add hours.","Business"),A("Count your outreach messages before you say outreach doesn't work.","Business"),A("Name whose opinion is stopping you.","Mindset")]
HOT_TAKES=[H("Software is about to be a commodity.",GV,"free-attention"),H("Because you're not shadow banned, you just suck at the content.",GV,"insecurity"),H("anyone who uses luck to justify them not winning is a loser",GV,"luck-and-gut"),H("Luck is the weapon of choice of the weak.",GV,"luck-and-gut"),H("Well, you should quit. Nothing good is going to happen there over the next 15 months.",GV,"live-shopping")]
CLAIMS=[C(GV,"TikTok Live and Whatnot together will do $50 billion in sales in America this year.","US live shopping sales, TikTok Live and Whatnot","$50 billion","2026-12",None,"live-shopping"),
C(GV,"Anyone will be able to describe an app to a phone and have it built for a penny in three to four years.","cost of building an app","a penny","3-4 years",None,"free-attention"),
C(GV,"Smart glasses will replace the phone and end free attention on social media.","main device","glasses","18-22 years",None,"free-attention")]
LEADS=[{"name":"charity: water","heard":None,"who":GV,"tie":"board","sector":"nonprofit","what":"Brings clean water to people who have none nearby.","quote":"I'm on the board of Charity Water.","theme":"luck-and-gut"}]
REFERENCES=[R("tool","Whatnot",GV,"Live selling app named next to TikTok and eBay Live."),R("person","Alix Earle",GV,"Example of a creator whose ordinary format took off at one moment."),R("person","Alex Hormozi",GV,"Example of a business built through free social media.")]
GLOSSARY=[G("Affiliate","Someone who promotes your product for a share of each sale."),G("GMV","The total value of goods sold through a platform."),G("Shadow ban","When a platform quietly shows your posts to fewer people.")]
PLAYBOOK=[P("Turn one live session into a week of content","weekly","Go live and sell or teach for an hour.","Mark the moments when sales or comments jumped.","Cut the recording into clips, by hand or with an AI agent.","Post every clip on all platforms.","Repeat the best lines in the next session."),P("Move from hours to products","over 24 months","Raise the hourly price.","Use the gain to work one hour less a day.","Spend that hour selling your product live.","Clip each session for social.")]
