def T(id,tags,color,badge,status,title,lead,bullets,q=None,watch=None,names=None): return dict(id=id,tags=tags,color=color,badge=badge,status=status,title=title,lead=lead,bullets=bullets,quote=q and {"text":q[0],"cite":"— "+q[1]},watch=watch,names=names)
H=lambda t,w,th:{"take":t,"cite":"— "+w,"why":"","theme":th}
R=lambda k,n,b,x:{"kind":k,"name":n,"by":b,"note":x}
A=lambda t,g:{"title":t,"tag":g}
P=lambda n,w,*s:{"name":n,"when":w,"steps":list(s)}
G=lambda t,d:{"term":t,"def":d}
N=lambda n,b,w,s,c=None,h=None:{"name":n,"blurb":b,"who":w,"stance":s,"conviction":c,"horizon":h}
C=lambda who,claim,metric,target,by,entity,theme,cond=None:dict(who=who,claim=claim,metric=metric,target=target,by=by,condition=cond,entity=entity,theme=theme)
CLAIMS=[];RELATIONS=[];LEADS=[];REFERENCES=[];OTHER_NEWS=[];GLOSSARY=[];PLAYBOOK=[];HOT_TAKES=[]
GH="Gregor Hohpe"
META={"title":"Google & AWS Veteran: What Top Tier Software Architects Do Differently","channel":"Beyond Coding","speakers":"Gregor Hohpe (architect and author, formerly at Google and AWS, guest), Beyond Coding host","date":"2026-01-21","video_url":"https://www.youtube.com/watch?v=F8X9_Dp3ZUk","thread_line":"6 threads · make others smarter · agree on the map first · draw to find the gaps · old expertise goes stale · spend trust on one fight · reasoning beats answers","category":"dev","region":""}
SNAPSHOT=["Gregor Hohpe, who worked at Google and AWS, on what separates good architects from people with the title.",
"A good architect amplifies the team instead of answering for it.",
"Most technical fights happen because people hold different maps of the problem.",
"A rough sketch forces decisions that words let you avoid.",
"Rules learned ten years ago are dangerous when the limits behind them have changed.",
"There is no good or bad architecture, only suitable or not.",
"Pasting AI output into an architecture document can only lose. Reasoning is what people pay for."]
THEMES=[
T("amplifier",["career","dev-workflow"],"green","Principle","AN AMPLIFIER, NOT AN ORACLE","Don't be the smartest person; make everyone else smarter",
"With good architects everything goes well and nobody knows exactly why. Bad ones are easier to spot.",
["Warning signs: buzzwords like cloud native, and wanting every decision to pass through them.",
"The job is to show blind spots and the trade-offs people are making without noticing.",
"The test is whether people come to think out loud with you and leave with an idea or a sketch.",
"Architects reduce risk, which has a price as in insurance. Banks often watch only whether the plan is followed, not whether users will like the result.",
"Engineer, manager and architect are three equally good paths. Hohpe likes staying hands-on without managing people, but with a large network.",
"Share all you know. If you ever run out of work, new problems turn up."],
("architects shouldn't try to be the smartest people, but they should make everybody else smarter",GH)),
T("same-map",["dev-workflow","software"],"green","Framework","FROM TWO OPTIONS TO FOUR","Agree on the map before arguing about the route",
"One person sees a circle, another a rectangle, and both are looking at a cylinder.",
["Split the question into its dimensions. Monolith against microservices is really two: how the design is structured and how it's deployed.",
"That gives four options, among them the **modular monolith**: well structured, simple to run.",
"People can also agree while picturing different things, and leave with different plans.",
"Some complexity is part of the problem, such as retries and timeouts in distributed systems. Don't hide it; make it intuitive to handle.",
"The rest is our own doing. Software you're afraid to touch is already legacy."],
("They think they agreed, but they actually walk out thinking very different things.",GH)),
T("sketch",["dev-workflow","career"],"green","Workflow","TWO PENS AND PAPER","Draw what others know but can't express",
"In words you can be vague. In a picture there is either a line or there isn't.",
["Work like a **police sketch artist**: the witness knows the face, you know how to draw. Neither can do it alone.",
"The best reaction is that's wrong, because now you'll hear how it works.",
"Two pens and paper offer about 20 ways to carry meaning: size, shade, nesting, position, order.",
"Go back and forth between logic and play: get it down, then look for a pattern or a missing dimension.",
"Give the picture a name so it sticks. That is what carries you from the engine room to the top floor, as long as you can defend every line.",
"Talent isn't needed. Practise with someone who does it well."],
("a picture doesn't have that fuzziness",GH)),
T("stale-rules",["career","software"],"amber","Hard truth","GOOD DECISIONS, OLD LIMITS","Check whether your rules of thumb still hold",
"A technical past makes you feel safe while the limits have moved.",
["Everything must scale out is an example: most companies' current data would fit in the memory of one large server.",
"A single central database looked like a bottleneck. A cloud database may scale more than you can afford.",
"Be a scout, not a cartographer. A full map of all systems is out of date when it's finished; answer one question with a small, fresh map.",
"Don't look for answers when nobody has a question.",
"Hohpe skipped the first 12 to 18 months of generative AI, then spent two days with a friend who builds with it.",
"Social media is poor for this, because everyone sells something. Buy a practitioner a coffee."],
("Too many architects try to find answers when they don't have a question.",GH)),
T("political-capital",["career","relationships"],"green","Framework","EARN FIRST, THEN SPEND","Pick one fight worth your credit",
"Architects have little formal power and a lot of influence, if people trust them.",
["Be the **court jester**: the one who tells the truth because there's nothing to gain, no budget and no headcount.",
"You earn trust by keeping promises, being fair and explaining what you do. Your manager can lend you some.",
"Use it on one large project you know will fail, not on small remarks everywhere.",
"Some projects are like the coyote who has run off the cliff and falls only when looking down.",
"Not everything will be perfect, and you still have to sleep at night."],
("you have to earn before you spend and you spend wisely",GH)),
T("reasoning",["career","dev-workflow"],"green","Principle","SUITABLE OR NOT SUITABLE","Judge the thinking, not the diagram",
"Architecture isn't good or evil. It does the job or it doesn't.",
["In a review, most of the work is finding out whether the team understood its needs and chose its trade-offs.",
"Even the big ball of mud, messy code thrown together, is quick, cheap and needs few skills. With a one-month deadline it may be right.",
"Beware of reviewers with an agenda: a vendor will always find you aren't using their latest product.",
"Executives won't check your configuration, but they smell a jump in logic. They ask what else you considered, how you'll measure success and what can wait.",
"With AI text, two questions are enough for the house of cards to fall. Use its output as the starting point and add your value on top.",
"When your sketch makes everything look obvious, you've succeeded. Hidden assumptions also look obvious, but only once someone has said them."],
("If it becomes a substitute.",GH))]
THEMES[5]["quote"]["text"]="your starting point, the output of the tool, that's your starting point"
TAKEAWAYS=[A("In the next argument, draw the options as two axes before anyone defends one.","Decisions"),A("Sketch a colleague's system from what they tell you and wait for the correction.","Communication"),A("List three technical rules you follow and check whether their reasons still exist.","Career"),A("Choose the one issue this quarter that deserves your credit.","Career"),A("Before a meeting with executives, prepare the alternatives, the measure of success and what can wait.","Career")]
HOT_TAKES=[H("a lot of modern business applications could run in a single server",GH,"stale-rules"),H("if you paste the output of the Liam into architecture document, you can only lose",GH,"reasoning"),H("Being quick and cheap is a very desirable quality",GH,"reasoning"),H("architecture isn't good or bad",GH,"reasoning")]
HOT_TAKES[1]["take"]="Use it as an amplifier of your own abilities, not as a substitute."
REFERENCES=[R("book","The Software Architect Elevator",GH,"Hohpe's idea of moving between the engine room and the top floor."),R("book","Platform Strategy",GH,"Hohpe's book; source of the point about unavoidable complexity."),R("article","Big Ball of Mud",GH,"The pattern was rewritten because people read it only as a warning.")]
GLOSSARY=[G("Modular monolith","Software that is well divided inside but runs as one piece."),G("Heuristic","A rule of thumb that is quick but only valid under certain conditions."),G("Political capital","The trust you've earned and can spend when you challenge something."),G("Big ball of mud","Software without clear structure, built fast and hard to maintain.")]
PLAYBOOK=[P("Settle a technical dispute","when two sides repeat themselves","Ask what each option actually changes.","Turn the answers into two dimensions and draw four boxes.","Agree on the map before discussing any box.","Place your real needs on it.","Choose, and write down what you give up."),
P("Draw out what a team knows","in the first meeting about a system","Ask them to explain it and draw as they talk.","Show it early, mistakes included.","Let them correct every line.","Ask what each arrow and box means.","Name the final picture."),
P("Refresh stale expertise","when a technology has moved on without you","Find someone who builds with it every day.","Prepare your old assumptions as questions.","Spend a day or two looking at real work.","Write down which rules no longer hold.")]
