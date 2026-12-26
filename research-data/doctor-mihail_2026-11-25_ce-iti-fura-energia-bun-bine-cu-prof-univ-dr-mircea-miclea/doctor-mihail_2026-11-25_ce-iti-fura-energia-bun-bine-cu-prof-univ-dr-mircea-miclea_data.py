def T(id,tags,color,badge,status,title,lead,bullets,q=None,watch=None,names=None): return dict(id=id,tags=tags,color=color,badge=badge,status=status,title=title,lead=lead,bullets=bullets,quote=q and {"text":q[0],"cite":"— "+q[1]},watch=watch,names=names)
H=lambda t,w,th:{"take":t,"cite":"— "+w,"why":"","theme":th}
R=lambda k,n,b,x:{"kind":k,"name":n,"by":b,"note":x}
A=lambda t,g:{"title":t,"tag":g}
P=lambda n,w,*s:{"name":n,"when":w,"steps":list(s)}
G=lambda t,d:{"term":t,"def":d}
N=lambda n,b,w,s,c=None,h=None:{"name":n,"blurb":b,"who":w,"stance":s,"conviction":c,"horizon":h}
C=lambda who,claim,metric,target,by,entity,theme,cond=None:dict(who=who,claim=claim,metric=metric,target=target,by=by,condition=cond,entity=entity,theme=theme)
CLAIMS=[];RELATIONS=[];LEADS=[];REFERENCES=[];OTHER_NEWS=[];GLOSSARY=[];PLAYBOOK=[];HOT_TAKES=[]
MM="Mircea Miclea"
META={"title":"Ce îți fură energia | Bun Bine | cu prof. univ. dr. Mircea Miclea","channel":"Doctor Mihail","speakers":"Mircea Miclea (professor of cognitive psychology, Babes-Bolyai University, guest), Doctor Mihail (host)","date":"2026-11-25","video_url":"https://www.youtube.com/watch?v=79eGw44Sw9k","thread_line":"6 threads · own the first hours of the day · simplify to what matters · you are what you do · emotion, habit and surroundings · tiredness as a message · better, never optimal","category":"life","region":"ro"}
SNAPSHOT=["Cognitive psychologist Mircea Miclea gives a live talk in Romania on having more energy and control. The one-word answer is simplify.",
"Jumping between small tasks costs more than staying with one hard task.",
"Start the day with what you chose the evening before. Messages and news come after.",
"More options make us less happy, because each choice leaves more roads not taken.",
"A habit takes between 18 and 360 repetitions, depending on how complex it is.",
"Rest works best as a different activity or time in nature, not as doing nothing.",
"Aim for a better version of yourself in one area, never the best one."]
THEMES=[
T("first-hours",["mindset","health","career"],"green","Recommendation","YOUR HAND ON THE CONTROLS","Begin the day with your own work, not other people's messages",
"Switching attention drains the same resource you need for thinking, planning and staying calm.",
["Going from one email to the next, then a text, a post and a headline looks easy, yet uses more than one demanding task. Reasoning, creativity and control over emotions suffer afterwards.",
"Decide the day before what you'll start with. For Miclea it is patients, reading or writing with a clear head.",
"The feeling of control matters for mental health. When you see no link between what you do and what happens to you, anxiety and depression follow (**learned helplessness**).",
"The director of a factory with 8,000 people solved ten problems before reaching the office at 6:20 and burned out, with a suicide attempt. The change was simple: nobody comes in between 8 and 10. Ten years later the director still calls to say thank you.",
"In an office job, group similar things: one morning only for one-to-ones, one afternoon only for suppliers."],
("esti personaj principal in viata ta, nu esti o nota de subsol la vietile altora",MM)),
T("simplify",["mindset","relationships"],"green","Principle","TWO QUESTIONS AT NIGHT","Cut life down to the few things that matter",
"Too many choices make us sadder than people who had fewer.",
["Pick one of three and you give up two; pick one of ten and you give up nine that might have been better. Psychologists call it **opportunity cost**.",
"We also give one event four interpretations, and then have to cope with all four.",
"Keep two lists of people: a short one whose opinion you spend energy on, and everyone else.",
"In a stressful period Miclea borrowed from Kant's starry sky and moral law, and asked only two things each evening: did I fight the good fight today, and can I still enjoy the bush in flower under my window?",
"Brancusi called simplicity complexity resolved. Einstein's notebooks from Bern have the word simplify in the margin again and again.",
"The Athenian elite worked in order to reach free time for thinking. The word school comes from it."],
("Am dus lupta cea buna sau nu?",MM)),
T("actions",["mindset","career"],"amber","Counterintuitive take","NO HIDDEN TRUE SELF","You are what you do, and you can overwrite it",
"Identity isn't buried in the past. You write it over and over through what you do.",
["Confidence comes mostly from results. Ask your brain whether to trust you and it checks the files: a day on a beach in Bali felt good but proves nothing.",
"Two people take the same photo on a summit. One climbed, the other was teleported there. Only the first learned something about themselves.",
"Avoid everything difficult and you become a collection of things you didn't do, which feels like emptiness.",
"If you stop acting, the past stays in charge, because nothing has been written over it.",
"Choose with reasons and with the heart. If imagining it doesn't move you, you may only be copying someone else's house or holiday."],
("Noi suntem ceea ce facem, mai ales ceea ce facem in mod repetat.",MM)),
T("follow-through",["mindset","health"],"green","Framework","THREE LEVERS","Emotion starts it, habit keeps it, surroundings protect it",
"Ten good arguments don't get you to the gym.",
["**Emotion:** picture how you will feel afterwards. The brain acts on emotions it expects, like the pride of being seen in a red convertible.",
"**Habit:** repeat it 18 to 360 times, until you do it without asking what you gain. A habit no longer depends on mood, just as you drive equally well when sad.",
"What looks like ambition is often routine: whoever reads three hours every day turns down the beer without a fight.",
"**Surroundings:** a patient who had to swim could only go at lunch, so the kit stood by the desk, at home and in the car boot.",
"Monks didn't reach virtue by willpower alone. They moved to a monastery, then to the desert, where there was less to tempt them.",
"Moving about 40 minutes, four times a week, has an effect similar in size to a drug for anxiety or depression.",
"All this raises your chances. It guarantees nothing."],
("Emotiile sunt principalul combustibil care ne mana.",MM)),
T("rest",["health","mindset"],"green","Recommendation","CHANGE ACTIVITY, DON'T LIE DOWN","Tiredness is a message: stop before you start repeating yourself",
"Push past it and you still produce, but only old solutions.",
["Creativity is the first thing to go when resources run out. The brain then reshapes answers from the past.",
"Do that for 20 years and an open mind becomes a rigid one. Nothing is damaged; it has been trained that way.",
"The best rest is a different activity: after hard reading, move your body. Using other areas quiets the tired ones.",
"In nature, attention is pulled from outside by wind, smells and colours, the reverse of concentrating on a goal. For the same reason, don't take Kant to the botanical garden.",
"Work that expresses who you are and is slightly above your level can bring **flow**, and then you hardly need a break.",
"For sleep, Miclea cites recent studies: six to seven hours are enough for an adult, not eight."],
("Oboseala e un mesaj din partea creierului.",MM)),
T("better",["mindset","career"],"green","Principle","VERSION 10.1, THEN 11.2","Aim for better, never for optimal",
"In a world that keeps changing, a best solution doesn't exist.",
["Evolution doesn't optimise either. It only produces something better than before, as Darwin and Dawkins describe. The Japanese Kaizen idea is the same.",
"Do it by area: you may be done proving yourself at work and still need to improve things with your children or your moods.",
"Everyday problems need a **bricoleur**: someone who takes bits from many places and combines them for the situation at hand.",
"When arguments balance out, psychologist Ellen Langer has students flip a coin and then make the choice a good one, an audience member recalled. You can't know the other road.",
"Managers often pick what is easiest to justify to the board, not what is best. Comparing yourself with other firms serves as the excuse."],
("Sa producem constant versiuni mai bune ale noastre.",MM))]
TAKEAWAYS=[A("Tonight, write down the one thing you'll start with tomorrow, and open the phone only after it.","Focus"),A("Put all meetings of one kind in the same block.","Work"),A("Write the short list of people whose opinion counts.","Relationships"),A("After hard mental work, walk or train instead of lying on the sofa.","Health"),A("Pick one area to improve this season and leave the others alone.","Mindset")]
HOT_TAKES=[H("Sunt gargara, n-are nicio baza stiintifica.",MM,"rest"),H("Sase, sapte, nu trebuie opt ore.",MM,"rest"),H("Identitatea nu este ceva fix.",MM,"actions"),H("N-are nicio legatura cu ambitia. Are legatura cu rutina.",MM,"follow-through")]
REFERENCES=[R("book","Creierul si natura",MM,"On how nature rests attention; translated into Romanian by Miclea's colleagues."),R("book","Linistea si creierul",MM,"Same author, on silence and the brain."),R("book","The Selfish Gene",MM,"Richard Dawkins, for the point that evolution improves but never optimises."),R("person","Ellen Langer","audience member","Harvard psychologist: flip a coin, then make the decision work."),R("person","Mihaly Csikszentmihalyi",MM,"Wrote the book on flow."),R("person","Constantin Brancusi",MM,"Simplicity is complexity resolved.")]
OTHER_NEWS=[{"icon":"🍅","title":"The Pomodoro method (25 minutes of work, 5 of break) has no scientific basis, in Miclea's view.","tag":"Productivity"}]
GLOSSARY=[G("Learned helplessness","Giving up because nothing you did in the past seemed to change anything."),G("Emotional forecasting","Imagining how you will feel after doing something, which already pushes you to act."),G("Somatic marker","A bodily signal, such as a faster heartbeat, that tells you a choice is really yours."),G("Lateral inhibition","When using one part of the brain quiets another."),G("Flow","Being so absorbed in fitting, slightly hard work that you don't feel tired.")]
PLAYBOOK=[P("Take back the morning","every day","The evening before, choose the one thing that matters most to you.","Do it first, without phone, mail or news.","Block the time so nobody can come in.","Then open the messages, in one go."),
P("Make a new habit stick","when you know what to do but don't do it","Picture clearly how you will feel once it's done.","Find the time of day that really fits your life.","Put the equipment where you'll trip over it.","Repeat at the same time until you no longer discuss it with yourself.","Spend time with people who already do it."),
P("Close the day with two questions","in stressful periods","Choose the two things that make a day good for you.","Answer yes or no each evening.","Ignore how many people clapped or complained.")]
