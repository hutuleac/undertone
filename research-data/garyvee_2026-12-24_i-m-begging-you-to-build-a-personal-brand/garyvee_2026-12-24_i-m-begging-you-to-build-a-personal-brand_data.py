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
META={"title":"I'm Begging You to Build a Personal Brand","channel":"GaryVee","speakers":"Gary Vaynerchuk (speaker)","date":"2026-12-24","video_url":"https://www.youtube.com/watch?v=Y3irTNjtfxs","thread_line":"5 threads · brand as the last defence · ten thousand posts a day · pick your own format · train your feed · AI and the short working week","category":"life","region":""}
SNAPSHOT=["A keynote for people who live from affiliate and online sales: when technology comes for your business, only your name protects you.",
"Vaynerchuk's brand posts 600 to 900 pieces a day with a team of 30 and plans 10,000 a day by spring 2027.",
"Cheap AI will soon give everyone that volume, so what counts is being known and being good.",
"Not a camera person? Write on Substack, Beehiiv and LinkedIn, and let AI turn it into audio and video.",
"The danger isn't corporations firing people. It's ambitious entrepreneurs using AI against you.",
"In the long run Vaynerchuk expects two- or three-day working weeks at today's income."]
THEMES=[
T("brand-moat",["career","consumer"],"green","Principle","BE BEYONCÉ OR BE NIKE","A name people know is the only defence that lasts",
"Everything else you've built can be copied or replaced.",
["Vaynerchuk, by then an investor in Uber, once told taxi and limousine owners to build a brand. One laughed: 40 years in New York, the medallions, City Hall on their side.",
"The answer was money. Uber was about to raise hundreds of millions, and City Hall would follow the larger donor.",
"What cost the owners everything was their emotional attachment to how they earned.",
"In three years there could be 100 billion AI influencers selling next to you.",
"Your own name or a company brand both work. Having neither doesn't.",
"The most exposed are people having their best year who put off learning AI."],
("Brand is the moat.",GV),"Vaynerchuk runs an agency that builds brands on social media."),
T("volume",["career","dev-workflow"],"amber","Forecast","FROM 900 TO 10,000 A DAY","Volume is the entry ticket, and soon it will be free",
"Being better funded used to be the advantage. In two years it won't be.",
["Ten platforms, about 100 accounts, 30 people and $6 million a year, plus a set of connected AI tools.",
"Each account has its own angle: old wine clips, operations for managers, a younger voice for TikTok.",
"In 24 months anyone may be able to make 10,000 pieces a day for the price of a coffee.",
"Platforms already coped with more content by showing what interests you instead of whom you follow. They'll have to filter harder.",
"An idea Vaynerchuk never built and gives away: a network where you may post only once a day."],
("volume of output is a requirement to compete in the competition for attention",GV)),
T("own-format",["career","mindset"],"green","Recommendation","WRITERS ARE WELCOME","Know yourself, then pick the format that fits",
"Self-awareness and humility come before any content plan.",
["Substack is Vaynerchuk's favourite place for cheap attention now, next to Beehiiv and LinkedIn. All three are for writing.",
"Vaynerchuk can't write, by own account, yet has six bestsellers: speak, and have it turned into text.",
"AI does in 30 seconds what two full-time writers did. It also goes the other way, from text to audio and video without you in it.",
"Thirty posts without results don't mean a hidden ban. They mean the work isn't good enough yet."],
("Self-awareness is the most important thing.",GV)),
T("feed",["mindset","health"],"green","Workflow","NOT INTERESTED, THREE TIMES","Your feed shows what you've been looking at",
"The algorithm is a mirror, so change what you show it.",
["After a week of checking the rival team's injuries, Vaynerchuk's feed was full of Patriots fans. Three clicks on not interested ended it.",
"Then search for what you want more of, open a few posts and follow one person.",
"Pay attention to who is trying to frighten you and who cares about you."],
("There is no algorithm.",GV)),
T("ai-electricity",["career","policy","mindset"],"amber","Forecast","AS BIG AS ELECTRICITY","Put in the hours on AI, then expect more free time",
"Hating AI is often a way of not having to learn it.",
["Using a chatbot instead of a search engine isn't being into AI. Agents that work while you sleep are.",
"Start with 100 hours. A serious level takes 500 to 1,000.",
"Hollywood agents laughed in 2007 when told influencers would outshine film stars.",
"If a few companies earn nearly all the money, governments will step in. The result would mix capitalism and socialism, with two or three days of work a week.",
"Nobody after the war would have believed that the atomic bomb would be followed by 80 years without another one used.",
"Go all in, or choose a simple life with your family. The middle, complaining, is the worst place."],
("if you're not all in on AI right now, you've become your grandma",GV))]
TAKEAWAYS=[A("Decide whether you're building your own name or a company name, and put it everywhere.","Career"),A("Record a voice note today, turn it into a text and post it.","Content"),A("Clean your feed: three clicks on not interested, three searches for what you want.","Mindset"),A("If this is your best year ever, book the first ten hours of AI learning now.","AI")]
HOT_TAKES=[H("There is no algorithm.",GV,"feed"),H("The hands that are up are actually the ones I'm most worried about.",GV,"brand-moat"),H("we're going to be down to three and two and three day work weeks",GV,"ai-electricity"),H("the reason you hate AI is you don't want to put in the work to figure it out",GV,"ai-electricity")]
CLAIMS=[C(GV,"There will probably be 100 billion AI influencers on the internet within three years.","AI influencers","100 billion","2029-12",None,"brand-moat"),
C(GV,"Vaynerchuk's brand will post 10,000 pieces of content a day in the second quarter of 2027.","GaryVee posts per day","10,000","2027-06",None,"volume"),
C(GV,"Anyone will be able to make 10,000 pieces of content a day for a few dollars in 24 months.","cost of 10,000 pieces a day","$3.19","2028-12",None,"volume"),
C(GV,"People will work two or three days a week for about the same money as now.","working days per week","2-3","3-22 years",None,"ai-electricity"),
C(GV,"Every person will be able to compete in every category within a decade.","open competition in every category","reached","2036",None,"ai-electricity")]
REFERENCES=[R("tool","Substack",GV,"Favourite underpriced attention right now."),R("tool","Beehiiv",GV,"Second home for people who prefer to write."),R("tool","OpenClaw",GV,"Part of the agent set-up behind the content team.")]
GLOSSARY=[G("Moat","Something that keeps competitors from taking your business."),G("Interest graph","Showing you posts by topic instead of by the people you follow."),G("Taxi medallion","The costly permit needed to run a yellow cab in New York.")]
PLAYBOOK=[P("Reset your feed","when social media makes you feel worse","Click not interested on three posts of the kind you're tired of.","Search for a topic you want more of.","Open two or three posts and follow one person.","Repeat for two more topics."),P("Make one idea travel","for people who don't like the camera","Speak or write the idea in your most natural form.","Let AI turn it into the other one: text or audio.","Post the text on Substack or LinkedIn.","If it does well, make a video from it with visuals.")]
