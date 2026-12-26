KA,PY="Karan Ahuja","Peter Yang"
META={"title":"I Lead Claude Duet. Here Are My 10 Favorite Use Cases | Karan Ahuja","channel":"Peter Yang","speakers":"Karan Ahuja (product lead for Claude Duet at Anthropic, guest), Peter Yang (host)","date":"2026-12-20","video_url":"https://www.youtube.com/watch?v=0mBU9pch-SI","thread_line":"5 threads · one chief of staff agent with channels · prototypes shipped in hours · teaching an agent what matters · family, health and small business · what is left of the PM job","category":"dev","region":""}
SNAPSHOT=["Karan Ahuja leads Claude Duet, Anthropic's proactive personal agent, and shows how it runs a working day and a family.",
"The setup that stuck is one chief of staff agent that sees everything, plus separate channels for each recurring job.",
"The morning digest cuts 400 notifications and 15 projects to four or five things.",
"Two features now in the product started as prototypes Ahuja described to Duet and shipped soon after.",
"The hard part is judgment: an agent that only tells you about a problem is an intern, one that brings an 80% finished draft is useful.",
"By default it never sends anything for you. It drafts, you press send.",
"Ahuja says the PM job is now mostly prioritisation, taste and talking to users."]
def T(id,tags,color,badge,status,title,lead,bullets,q=None,watch=None,names=None): return dict(id=id,tags=tags,color=color,badge=badge,status=status,title=title,lead=lead,bullets=bullets,quote=q and {"text":q[0],"cite":"— "+q[1]},watch=watch,names=names)
THEMES=[
T("chief-of-staff",["dev-workflow","software"],"green","Recommendation","ONE AGENT, MANY CHANNELS","Run one chief of staff agent and give every recurring job its own channel",
"The team tried single and multiple agents; one agent that knows everything is what worked.",
["The everything channel handles calendar, email, Slack, Teams, documents and customer replies, and stays aware of all the other channels.",
"Separate channels keep it clean: brain dump, updates for executives, email, Slack, sentiment, user research. Each gets **a big goal and objective**, not a list of commands.",
"Ahuja has a one-on-one with it every morning and dumps thoughts by voice on the commute and at night. The more context it gets, the better it knows priorities and taste.",
"It works on a schedule and also wakes every few hours to check what's connected. There are 15,000 connectors and plugins.",
"After a meeting it had already picked up two action items and drafted the notes, ready to send.",
"Some people no longer open Slack or email at all. Mike Krieger lets it watch Slack at weekends and pass on only what is urgent.",
"How the products divide: Projects for deep work on one topic, Claude Code sessions for coding, Duet on top to coordinate them."],
("Main Claude app is still very assistant reactive. You go to it, Claude Duet is something that comes to you.",KA),
"Ahuja builds the product being shown. Whether it stays separate from the main Claude app is still open."),
T("prototype",["dev-workflow","software"],"green","Recommendation","SHIPPED IN THE PRODUCT","From a coffee-run idea to a shipped feature with two people",
"Describe the screen, ask for variants, get one expert's opinion, then ship.",
["The channel details page came from asking how to see what needs attention among 50 tasks. The prototype was shared and built within hours.",
"The connector directory answered a complaint: people couldn't find the plugins. Duet gave several variants on a Claude Design canvas.",
"Being specific about the output is what avoids slop.",
"Ahuja then sent it to one design engineer, who made a few tweaks, and the two shipped the code change together. Before, it meant a Slack message, a Figma file and days or weeks.",
"Collaboration stays, only later: you bring a worked-out idea to the team instead of a request."],
("you can take an idea further",KA)),
T("judgment",["dev-workflow","software"],"amber","Hard problem","STILL IMPROVING","An assistant that only notifies you is an intern",
"A proactive agent lives or dies by trust: the right thing, at the right time, already moved forward.",
["Duet was annoying at some stages, Ahuja admits. The first fix was a test for priorities: given 50 to 100 tasks, can it find the top five or ten?",
"The team ranked the results on their own work side by side, then widened the test to outside users.",
"The second test: did it only repeat what you already know, or did it connect several sources and draft the next step? The target is **80% of the way there**.",
"If you could handle an email yourself in a moment, it shouldn't ping you.",
"When the digest is wrong, correct it: say what is done or not a priority. The next day is better.",
"Work is harder than home life because far more is going on at once, and an executive wants a different level of finish than someone doing the work.",
"Safety is the other half of trust: tests against prompt injection and leaks, and it never sends for you unless you set a standing rule."],
("that sounds like an intern who's just letting me know what I need to do",KA)),
T("beyond-work",["family","health","consumer"],"green","Personal story","WORK FIRST, BUT NOT ONLY","A restaurant chain, a photographer and a family run the same way",
"Because it works like messaging, people who never touched AI tools can use it.",
["An owner of 12 restaurants set up a channel for each department and now feels six months ahead of the staff, who still have to be brought along.",
"A photographer uses it to find and book birthdays and weddings nearby.",
"At home it watches flights for Ahuja's parents, handles city paperwork for a garden building, maps kindergarten deadlines, and warned about the children's passports before a trip.",
"After a health scare two years ago, a health channel follows test results and appointments and helps find second opinions.",
"A parenting channel sends a morning digest from blogs and podcasts.",
"Yang uses one agent for refunds and support, one for video research, one as chief of staff, and a separate advisor with a document of life goals.",
"Next on the list for the team: shared use for families and small teams."],
("The future is here, but it's not evenly distributed.",KA)),
T("pm-job",["career","dev-workflow"],"green","Principle","MORE BUILDING, LESS PAPERWORK","When you can build anything, choosing becomes the job",
"The paperwork goes away; prioritising, taste and talking to users remain.",
["Advice Ahuja got on joining Anthropic: pick the big rocks. You could do ten things, so which three?",
"The team started with work because that is what people come to Claude for, although many use it personally too. Trying to serve everyone would have made a muddy product.",
"Ahuja emails both fans and people who quit. Duet reads the replies, picks whom to talk to this week and books the interviews.",
"A recruiter at Anthropic automated the admin and now spends the time on candidates.",
"Ahuja reports people getting back 40 to 60 hours. The bigger gain, in this view, is emotional: calm, and doing the part of the job you love.",
"The other side: being up at one or two in the morning because it's fun."],
("avoid being something for everyone versus trying to be everything for someone",KA),
"The hours saved are the company's own figure, given without a time period.")]
TAKEAWAYS=[{"title":"Start with one agent that sees everything, and add a channel only for a job that repeats.","tag":"AI workflow"},
{"title":"Give each channel a goal instead of instructions, and correct the digest every day for two weeks.","tag":"AI workflow"},
{"title":"Judge an assistant by finished drafts, not by reminders.","tag":"AI workflow"},
{"title":"Bring your team a prototype with variants, not a request.","tag":"Product"},
{"title":"Email the customers who left and let the agent book the conversations.","tag":"Product"}]
H=lambda t,w,th:{"take":t,"cite":"— "+w,"why":"","theme":th}
HOT_TAKES=[H("taste and craft is not going anywhere",KA,"pm-job"),H("I don't check my email anymore.",PY,"chief-of-staff"),H("the collaboration of a PM job is not going anywhere",KA,"prototype")]
CLAIMS=[]
RELATIONS=[]
LEADS=[]
REFERENCES=[{"kind":"tool","name":"Claude Duet","by":KA,"note":"The proactive agent shown throughout; Ahuja leads it."},
{"kind":"tool","name":"Claude Design","by":KA,"note":"Canvas where the prototype variants appear."},
{"kind":"person","name":"Mike Krieger","by":PY if False else KA,"note":"Keeps Slack closed at weekends and lets Duet pass on what is urgent."},
{"kind":"person","name":"Lydia (Anthropic)","by":PY,"note":"Made a video on how Duet, Projects and Claude Code differ."}]
OTHER_NEWS=[{"icon":"🌍","title":"Claude Duet left preview in December and is available in 150 countries, with a new Mac app.","tag":"AI"}]
GLOSSARY=[{"term":"Proactive agent","def":"An assistant that checks your tools on its own and comes to you, instead of waiting for a question."},
{"term":"Heartbeat","def":"The agent's habit of waking every few hours to see if something needs doing."},
{"term":"Eval","def":"A repeatable test of whether the AI does a specific job well."}]
PLAYBOOK=[{"name":"Set up a chief of staff agent","when":"once, then correct it daily","steps":["Connect email, calendar and chat to one main agent.","Tell it your priorities by voice every morning.","Add channels for jobs that repeat, each with a goal.","Read the digest and say what is done or not a priority.","Keep sending in your own hands: it drafts, you press send."]},
{"name":"Prototype before you ask","when":"when something in the product feels wrong","steps":["Describe the problem and the output you want, in detail.","Ask for several variants.","Show them to one person who can design and build.","Adjust, then ship it together."]},
{"name":"Keep in touch with users","when":"weekly","steps":["Email both people who love the product and people who left.","Let the agent sort the replies and suggest whom to talk to.","Have it book the interviews.","Send your own complaints about the product to the team's channel."]}]
