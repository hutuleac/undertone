def T(id,tags,color,badge,status,title,lead,bullets,q=None,watch=None,names=None): return dict(id=id,tags=tags,color=color,badge=badge,status=status,title=title,lead=lead,bullets=bullets,quote=q and {"text":q[0],"cite":"— "+q[1]},watch=watch,names=names)
H=lambda t,w,th:{"take":t,"cite":"— "+w,"why":"","theme":th}
R=lambda k,n,b,x:{"kind":k,"name":n,"by":b,"note":x}
A=lambda t,g:{"title":t,"tag":g}
P=lambda n,w,*s:{"name":n,"when":w,"steps":list(s)}
G=lambda t,d:{"term":t,"def":d}
N=lambda n,b,w,s,c=None,h=None:{"name":n,"blurb":b,"who":w,"stance":s,"conviction":c,"horizon":h}
C=lambda who,claim,metric,target,by,entity,theme,cond=None:dict(who=who,claim=claim,metric=metric,target=target,by=by,condition=cond,entity=entity,theme=theme)
CLAIMS=[];RELATIONS=[];LEADS=[];REFERENCES=[];OTHER_NEWS=[];GLOSSARY=[];PLAYBOOK=[];HOT_TAKES=[]
RR="Rick Rubin"
META={"title":"The Only 31 Minutes You Need To Take Back Control Of Your Life | Rick Rubin Motivation","channel":"Aerondight","speakers":"Rick Rubin (guest), with an unnamed doctor and podcast host","date":"2026-12-22","video_url":"https://www.youtube.com/watch?v=4yUn8DoJfwY","thread_line":"5 threads · you first, then outward · criticism without the person · the audience comes last · how little we know · depression, sauna and ice","category":"life","region":""}
SNAPSHOT=["Rick Rubin talks with a doctor who hosts a podcast, about changing your life, working with artists and getting through depression.",
"Look after yourself first, then family, then the neighbourhood. You can't start with the planet.",
"Criticism works when you both look at the thing, not at each other.",
"The audience comes last because it wants the best you can make.",
"Johnny Cash's first album with Rubin was the living-room demo, not the studio version.",
"Rubin has had two bouts of depression. Sunlight, a new schedule, food and training helped."]
THEMES=[
T("small-circles",["mindset","relationships","career"],"green","Principle","YOUR OWN MASK FIRST","You have more choices than your story allows",
"If work or a relationship brings no joy, change it. Going through the motions helps nobody.",
["Someone else might do your job with passion.",
"To help the world, begin small: yourself, family, neighbourhood, town.",
"**Metta meditation** works the same way: a year of wishing yourself well, a year for your family, and by the fifth year the planet.",
"Many of us repeat yesterday. Living artfully means making each choice count, also with partners and children.",
"The question isn't whether you're Da Vinci, but whether you're better than yesterday."],
("If you want to save the world, save yourself",RR)),
T("not-personal",["relationships","career"],"green","Recommendation","THESE LYRICS, NOT YOUR LYRICS","Put the work on the table and criticise it together",
"It's how to be honest with someone 20,000 people cheer for every night.",
["Your words aren't good enough is an attack. Can we make these lyrics better is teamwork.",
"Be specific and talk about something outside you both. A model on the table is easier to discuss than an idea in the air.",
"Listen well and people tell you who they are and what they want, right after saying they don't know.",
"When you're too close to your work, ask someone what it makes them feel. If it's the opposite of what you meant, change it.",
"The same goes for how you talk to yourself. Athletes taught Rubin to replace I can't with I haven't done it yet."],
("we're working together for the best thing to occur",RR)),
T("audience-last",["career","mindset"],"amber","Counterintuitive take","IN SERVICE TO THE AUDIENCE","The audience comes last, for its own good",
"Making something for others waters it down.",
["Music began as a hobby. The only hope was to sell enough to make the next record.",
"**Linkin Park** had outgrown their style. Rubin encouraged them to make what interested them. It split the fans and gave the band a longer future.",
"Radiohead's Kid A disappointed Rubin at first too, and is now a favourite.",
"Keep the first fragment that excited you and compare. If the finished work isn't at least as good, the effort was wasted.",
"With **Johnny Cash**, the songs played on a guitar in the living room beat every studio version, so the demo became the album.",
"More hours don't mean better. You can go past the best version."],
("In service to the audience, they have to come last.",RR)),
T("not-knowing",["mindset","health"],"amber","Counterintuitive take","EMBRACE HOW LITTLE WE KNOW","Rules give you an average result",
"A rule can be useful, but it's there to be tested.",
["A brain surgeon friend removed a tumour next to the speech area while the patient kept talking. The patient still spoke past the point the textbook called the limit, so the surgeon went on.",
"Asked how much of medical teaching is right, the surgeon said maybe half.",
"Rubin doesn't like hearing you're right, because then someone else is wrong.",
"Limits you choose for one project are different: they give it a shape.",
"Stuck in old patterns? Try another instrument, another tuning, someone else's beat. Failed tries teach too."],
("I'm not sure that average is anything to aspire to.",RR),"The surgery is a friend's story, retold by Rubin."),
T("depression",["health","mindset"],"green","Personal story","BEFORE AND AFTER","Depression made Rubin more grounded",
"One harmless comment touched something never touched before, and it lasted a long time.",
["It felt like dying and had nothing to do with outside events. That is what separates it from ordinary difficulties: hopelessness without a reason.",
"Before, nothing seemed to touch Rubin, and other people's problems were hard to understand. Empathy came afterwards.",
"There was a second, milder bout, and none since changing schedule, sunlight and diet.",
"Four rounds of very hot sauna and very cold water bring the best mood of Rubin's life. Worries disappear in the heat.",
"Rubin once weighed about 100 pounds more and hardly moved, until athletes offered to train together."],
("nothing else in your life will be a challenge",RR),"This is one person's experience; sauna and ice came long after the first depression.")]
TAKEAWAYS=[A("Replace I can't with I haven't done it yet for a week.","Mindset"),A("In your next feedback talk, put the work between you and say this, not your.","Relationships"),A("Save the first version that excited you and compare before you finish.","Creativity"),A("If you're stuck, change the tool before you change the goal.","Creativity")]
HOT_TAKES=[H("the audience comes last",RR,"audience-last"),H("Longer does not make",RR,"audience-last"),H("You may run out of energy, but not creativity.",RR,"not-knowing"),H("I don't want to be right. I just want to know.",RR,"not-knowing")]
HOT_TAKES.pop(1)
REFERENCES=[R("other" if 0 else "show","Kid A, by Radiohead",RR,"An album that disappointed at first and became a favourite."),R("person","Johnny Cash",RR,"The living-room demos became the first album they made together."),R("person","Linkin Park",RR,"Changed direction, lost some fans and gained a longer career.")]
OTHER_NEWS=[{"icon":"🎸","title":"The host, who wants to write songs after five books, is told to treat it as a hobby and expect to find a voice around the fifth album.","tag":"Creativity"}]
GLOSSARY=[G("Metta meditation","Repeating wishes of kindness, first for yourself and later for wider circles of people."),G("Nu metal","A style from around 2000 that mixes metal with rap.")]
PLAYBOOK=[P("Criticise work without hurting the person","before any feedback talk","Put the work where you can both see it.","Say what it makes you feel, not whether it is good.","Be specific: this line, this part.","Ask whether that is what they meant.","Look for the improvement together."),P("Break an old pattern","when everything you make sounds the same","List how you usually start.","Change one tool: instrument, place or format.","Try several, including ones that will fail.","Keep what surprised you.")]
