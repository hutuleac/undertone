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
META={"title":"Do it YOUR Way | Old School Motivation | Rick Rubin","channel":"Old School Motivation","speakers":"Rick Rubin (guest), with unnamed interviewers","date":"2026-11-27","video_url":"https://www.youtube.com/watch?v=JOx_OLH0v-I","thread_line":"5 threads · trust your own taste · the phases of making something · nerves at the start · the stories we invent · all in, then away","category":"life","region":""}
SNAPSHOT=["Music producer Rick Rubin on making things by your own taste, in an edited compilation of interview clips.",
"The key skill is knowing how you feel when everyone around you feels differently.",
"Work has phases. Collecting ideas has no deadline; finishing needs one.",
"Rubin is anxious at the start of every project, although something has always turned up.",
"We explain everything with stories we made up, then remember them as facts.",
"Advice describes the life of the person giving it, not yours."]
THEMES=[
T("own-taste",["mindset","career"],"green","Principle","WHICH ONE DO YOU WANT TO FINISH?","Choose like you taste food, not like you guess an audience",
"Most creative decisions are a simple comparison: which of these two do I like better?",
["Taste two dishes and you know at once. Add salt, taste again, and you know if it's too much. Asking how it will do on social media is another question.",
"If everyone says A and you hear B, you have to be able to say B.",
"Rubin has only made what was missing as a fan: nobody else was making it.",
"Feedback is information. Sometimes a bad reaction means go further the same way. Ignore anything that blurs your connection to the work.",
"Doubt can sink you or push you past good enough. The difference is whether you still make the thing.",
"Bending your taste for a commercial idea defeats the reason for making art."],
("I'm doing me and I'm showing you who I am and you can like it or not.",RR)),
T("phases",["career","mindset"],"green","Framework","SEEDS, EXPERIMENTS, FINISHING","Each phase of work needs its own rules",
"Rubin used to give everything unlimited time. Writing a book showed that only some phases need it.",
["**Seeds:** collect anything that interests you, always, with no deadline. If you look for a film on a subject and there isn't one, that may be your project.",
"**Experiments:** plant, water and wait. You set the stage and see what each seed wants to become.",
"**Finishing:** saying it's done is a commitment, because tomorrow it could always be a little better.",
"Use the next project as the reason to let go of this one.",
"The principles in the book were worked out backwards, by asking why an instinct had worked."],
("In the seed phase, there's no deadlines.",RR)),
T("nerves",["mindset"],"amber","Personal story","IT HAS NEVER NOT COME","Every project starts with anxiety, even after decades",
"The outcome is out of your hands; showing up ready isn't.",
["Rubin prefers to have no backup plan. If there is one, it only serves to calm the nerves.",
"Usually in the first day or two a thread appears. It's like a map that says you are here, without the directions.",
"Then you try things instead of discussing them. Each attempt takes you closer or further away, and both help.",
"In the studio the aim is a real moment rather than a perfect take, as in jazz, where everyone listens because nobody knows what comes next."],
("I'm always anxious when I start a new project",RR)),
T("stories",["mindset"],"amber","Counterintuitive take","WRESTLING IS REAL","Most of what you know is a story you made up",
"The mind explains the unknown fast, relaxes, and forgets it was guessing.",
["You see someone running, decide they must be chasing a dog, and tell it later as fact.",
"When something works, it's one way that worked once, not the right way.",
"Advice from experienced people comes from their data, not yours. Rubin was vegan for 22 years and lost weight only after changing diet; other methods that worked for everyone else had failed.",
"Pro wrestling is closest to reality, the joke goes, because everyone knows it's made up.",
"Beginners have an edge: Rubin broke rules early on without knowing they existed."],
("Wrestling's real and the world's fake.",RR)),
T("all-in",["career","mindset"],"green","Recommendation","TWENTY MINUTES OR FIVE HOURS","Give it everything, then leave it alone",
"Total focus while working, and no contact with the work in between.",
["Rubin takes no unfinished recordings home and doesn't look for ideas during the day.",
"The best break is another project that takes all of your attention, before you return to the first the next day.",
"Hold problems lightly. Chewing on them doesn't solve them.",
"Learn what interests you without asking what it's for. It often finds its way into the work.",
"If three people recommend the same thing, pay attention."],
("to stew over a problem is not the way to solve a problem",RR))]
TAKEAWAYS=[A("Put two versions side by side and pick the one you'd want more of.","Creativity"),A("Keep one place for seeds and never give it a deadline.","Creativity"),A("Name the next project to help you finish this one.","Work"),A("When given advice, ask what in that person's life made it work.","Mindset")]
HOT_TAKES=[H("Wrestling's real and the world's fake.",RR,"stories"),H("you can doubt your way to a great work",RR,"own-taste"),H("if you think you know what's going on, chances are you're being deceived",RR,"stories")]
REFERENCES=[R("person","Grateful Dead",RR,"A recent discovery: live, songs change every time, which the albums don't show."),R("book","Rubin's book on creativity",RR,"Principles worked out from past projects that succeeded.")]
GLOSSARY=[G("Seed phase","The open-ended stage of collecting anything that interests you."),G("Reverse engineering","Starting from something that worked and finding out why.")]
PLAYBOOK=[P("Take a project from seed to release","for any creative work","Collect what interests you, with no deadline.","Try several seeds in small experiments and see which grow.","Follow the one that makes you lean forward.","Work on it fully, then stay away from it until next time.","Set the finish by naming what you want to make next.")]
