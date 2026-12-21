from common import *
TEXT="""
For most of human history, education was something that happened at the beginning of life. You went to school, perhaps to university, learned a trade or a profession, and then spent the next forty years doing more or less the same job. That world is disappearing fast. Technology now changes so quickly that the skills we learn in our twenties may be outdated by our forties. As a result, a powerful new idea has taken hold: learning should never stop. "Lifelong learning" — the habit of gaining new knowledge and skills throughout our entire lives — is no longer a luxury for the curious few. For many people, it has become a necessity.
Fatima's story shows why. She spent nearly twenty years working as a travel agent, until the rise of booking websites slowly made her job disappear. At forty-two, frightened but determined, she decided to retrain completely. Using free and low-cost online courses, she taught herself the basics of computer coding, studying late at night after her children were asleep. It was not easy. "There were moments when I wanted to give up," she admits. "But I kept reminding myself that it's never too late to start again." Two years later, she works as a junior web developer — and earns more than she ever did before.
Education experts are not surprised. Professor Okonkwo, who studies the future of work, argues that adaptability is now the most valuable skill of all. "In the past, a single qualification could last a lifetime," she explains. "Today, employers care less about the certificate you earned years ago and more about your willingness to keep learning. The people who succeed are not always the cleverest; they are the ones who stay curious and flexible." She believes schools should focus less on filling students with facts and more on teaching them how to learn independently.
Fortunately, learning has never been more accessible. A generation ago, gaining a new skill often meant expensive courses or years back at university. Today, a person with a smartphone can watch world-class lectures, follow tutorials, and join online communities — often for free. Yet experts warn that this freedom brings its own challenges. Without a teacher watching over them, learners need real self-discipline and motivation to keep going. "The hardest part isn't finding the information," notes Ben, who creates free online lessons. "It's finding the effort to show up every day when nobody is forcing you to." The tools are there; the determination must come from within.
In the end, lifelong learning is as much about attitude as ability. It means treating curiosity not as a childish habit we grow out of, but as a lifelong strength we develop. It means being willing to feel like a beginner again, even as experienced adults — which can be uncomfortable, but also deeply rewarding. The world our children will work in is impossible to predict, and the safest preparation is not a single set of skills, but the ability and the desire to keep up with learning. As Fatima puts it, "Your education isn't something that ends. It's something you carry with you, and keep building, for the rest of your life."
"""
LIS=SC("""
F: Should students use AI? That's today's radio debate: whether these tools should be used and how they affect learning. I have Ms Delgado, a teacher, and Sam, a student. Ms Delgado?
F2: I'm not against AI tools. An app can work like a personal tutor, give personalised explanations and give instant feedback. But my biggest worry is that students will rely on it and stop thinking for themselves.
F: Sam, how do you use it?
M: Mostly when I find a topic confusing. I ask it to explain the idea in a different way until I understand it. I know some students use it as a shortcut, though.
F2: Yes, and if you hand in a whole assignment written by AI and say it's your own, that's cheating.
M: I agree. And if I let AI think for me, I'm really cheating myself. I might get a good mark, but I wouldn't actually understand anything.
F: So should schools ban it?
F2: No. It's a valuable support, but it carries serious risks.
M: It all depends on how students choose to use it.
F2: On that, Sam, we agree completely.
""")
TALK=SC("""
F: Today's short lecture is about artificial intelligence in education. First, AI can work like a tutor when students need extra help with difficult topics. Second, one clear benefit is that students can get feedback quickly on their work, instead of waiting for days. However, some students use AI as a shortcut when they want to finish their work faster. Using AI to produce a complete assignment may be considered cheating if students present the work as their own. There is another risk. Students who rely on it too much may stop solving problems independently, and too much use of AI may prevent them from developing their critical thinking skills. Finally, despite these problems, some teachers do not think that schools should ban AI tools completely.
""")
SPK=SC("""
M: Speaker one. When a chapter in my textbook is really hard, I ask AI to explain it to me. But I always write my own homework. I want help understanding, not someone to do it for me.
F: Speaker two. I write my essays myself first. Then I give them to AI and ask what's weak. For me, the comments on work I've already done are the most useful thing about it.
M2: Speaker three. Before a lesson, I ask AI for a short overview, and before a test it makes practice questions for me. I feel much better prepared than I used to.
F2: Speaker four. Once it gave me a date for a history project that was completely wrong. My teacher noticed. Since then I've been far more careful and I check everything.
M: Speaker five. I realised I couldn't even start a paragraph without asking it. That scared me, so now I only open it once or twice a week.
""")
UNIT=dict(id='u8',t='Unit 8 · Knowledge',
vocab=rows("""
lifelong learning|yaşam boyu öğrenme|Lifelong learning is now a necessity.
acquire|edinmek, kazanmak|She acquired new skills online.
retrain|yeni bir meslek için eğitim almak|He decided to retrain as a nurse.
curiosity|merak|Her curiosity kept her learning.
qualification|yeterlik belgesi, diploma|One qualification no longer lasts a lifetime.
outdated|modası geçmiş, güncelliğini yitirmiş|Some skills become outdated quickly.
self-taught|kendi kendine öğrenmiş|He is a self-taught programmer.
motivated|istekli, motive|Online learners must be motivated.
opportunity|fırsat|The internet offers learning opportunities.
flexible|esnek|Employers value flexible workers.
develop|geliştirmek|We should develop our skills continually.
keep up (with)|ayak uydurmak, geri kalmamak|It's hard to keep up with new technology.
AI tool|yapay zekâ aracı|Many students now use AI tools.
tutor|özel öğretmen|The app works like a personal tutor.
assignment|ödev, görev|I finished my assignment early.
cheat|kopya çekmek, hile yapmak|Copying an AI essay is a way to cheat.
rely on|güvenmek, bel bağlamak|Don't rely on AI to think for you.
personalized|kişiye özel|AI can give personalized explanations.
critical thinking|eleştirel düşünme|Critical thinking helps you spot mistakes.
shortcut|kestirme yol|Using AI as a shortcut stops you learning.
feedback|geri bildirim|The tool gives instant feedback.
ban|yasaklamak; yasak|Some schools want to ban these tools.
engage|(dikkatle) katılmak|Good lessons engage every student.
effort|çaba|Real learning always takes effort.
"""),
lang=[('Münazara',["I think AI makes students more independent because…","I see this as a sign of dependence because…","The strongest argument for this side is…","I see your point, but…","That depends on how the student uses AI.","There is a difference between getting support and relying on AI.","Without AI, the student would have to…"])],
parts=[
GAPBOX('u8-gap','lifelong learning · acquire · retrain · curiosity · qualification · outdated · self-taught · motivated · opportunity · flexible',"""
Many older skills become ___ as technology changes.|outdated|eskimiş, geçersiz
She had to ___ completely when her job disappeared.|retrain|yeni meslek öğrenmek
Free online courses give everyone the ___ to learn.|opportunity|opportunity to = fırsat
He never took a class — he is completely ___.|self-taught|kendi kendine öğrenmiş
Employers today want ___ workers who can adapt.|flexible|uyum sağlayan = esnek
It takes time to ___ a new language.|acquire|dil edinmek
___ means never stopping your education.|lifelong learning|yaşam boyu öğrenme
A single ___ used to last a whole career.|qualification|tek diploma
Online learners must be ___ to keep going alone.|motivated|istekli olmalı
Children are full of ___ about the world.|curiosity|merak
"""),
MC('u8-read','Okuma: The Age of Lifelong Learning',[
("The main idea of the text is that…",["lifelong learning has become easier mainly because education is online","lifelong learning is essential because people need to adapt to a changing world","people should focus on gaining new qualifications throughout their lives","learning new skills is becoming more important than professional experience"],'B',"Değişen dünyaya uyum için şart.",'gist'),
("Why did Fatima decide to retrain?",["She wanted a career with better pay than her previous job.","She became interested in coding while still working as a travel agent.","Her job was disappearing because more people used booking websites.","She believed her existing qualification was outdated."],'C',"Rezervasyon siteleri işini yok etti."),
('In the text, "outdated" means…',["no longer useful or suitable because it belongs to an earlier time","still useful but less valuable than newer skills","difficult to use because it requires rare knowledge","less popular because people prefer other skills"],'A',"outdated = artık işe yaramayan, eski.",'vocab'),
("What is Professor Okonkwo's main point?",["Workers with formal qualifications still have the best chance.","Schools should give students more knowledge for future changes.","Being intelligent is important, but workers also need new qualifications.","Being willing and able to keep learning is especially valuable today."],'D',"Uyum sağlayabilme en değerli beceri."),
('Which sentence best expresses the meaning of "The determination must come from within"?',["Learners need suitable resources before they can study alone.","Learners can study independently but need a teacher to stay focused.","Learners need their own motivation to continue even when nobody makes them.","Learners continue when courses are interesting and easy."],'C',"Kimse zorlamadan kendi isteğinle devam etmek.",'inference')],TEXT),
CLOZE('u8-cloze',"""
Learning does not have to stop when people finish school or university. Today, many adults believe in lifelong learning because they want to improve their skills and stay active in their careers. For example, people can (1) ______ new skills through online courses, workshops, or practical experience. This can be especially important when the knowledge people learned years ago becomes (2) ______. In some jobs, workers may need to (3) ______ if they want to move into a different career. Online education can give them an (4) ______ to learn without leaving their current jobs. It is also important for workers to keep up (5) ______ changes in their field. People who are curious and (6) ______ to learn are often more willing to try new things. However, learning as an adult is not always easy. People may have jobs, families, and other responsibilities, so they need to manage their time carefully. Those who (7) ______ learning regularly can gradually develop new abilities. In the past, education was often limited to schools and universities, but today there (8) ______ many more ways to learn.
""",[
(['acquire','achieve','attend','receive'],'A',"acquire skills"),
(['flexible','outdated','motivated','personalized'],'B',"eskiyen bilgi"),
(['retrain','qualify','develop','engage'],'A',"yeni meslek için eğitim almak"),
(['effort','qualification','opportunity','feedback'],'C',"an opportunity to learn"),
(['for','about','with','from'],'C',"keep up with"),
(['motivated','outdated','self-taught','flexible'],'A',"motivated to learn"),
(['continue','avoid','prevent','refuse'],'A',"continue learning"),
(['is','are','was','has'],'B',"there are many more ways (çoğul)")]),
SENT('u8-sent',"""
Rethinking Knowledge in the Age of AI
In the past, acquiring knowledge was a slow and effort-intensive process. People had to spend hours in libraries, reading thick books and memorizing long lists of facts to master a subject. (1) ______ Knowing information by heart was considered the main sign of intelligence.
However, the rise of artificial intelligence tools has completely transformed this traditional system. Today, AI assistants can answer complex queries, write summaries, and generate ideas in just a few seconds. (2) ______ Consequently, the challenge is no longer finding information, but receiving it instantly. Because access to facts is now effortless, the core skills required for learning are also changing. Simply remembering data is no longer as valuable as it used to be. (3) ______ In this new era, asking the right questions and checking the accuracy of responses have become essential abilities.
Despite these amazing advantages, relying entirely on AI for knowledge carries significant risks. AI models do not actually "understand" facts; they process patterns and can sometimes present incorrect information as truth. (4) ______ Therefore, users must remain cautious and double-check important details with reliable sources. Furthermore, over-reliance on smart technology might weaken our critical thinking skills over time. If we let algorithms make all decisions and solve every problem for us, our brains get less exercise. (5) ______ Maintaining a personal effort in learning is vital for mental growth.
In conclusion, AI is not destroying knowledge, but redefining what it means to be knowledgeable. (6) ______ By combining human curiosity with technological power, we can learn more efficiently than ever before.
""",["This rapid technology requires users to pay high monthly subscription fees.","Instead, modern learners must focus on analyzing and evaluating the content provided to them.","This instant availability of data has shifted knowledge from our memories to our screens.","These traditional libraries were often closed on weekends and public holidays.","This dangerous flaw means that unverified answers can easily spread false information.","This intellectual laziness can make it harder for people to form independent opinions.","This allows technology to assist our minds rather than replace them.","This traditional approach meant that educated individuals were walking databases."],
'HCBEFG',["Ezberleyen insan = 'walking databases'","Saniyeler içinde cevap → bilgi ekranlara taşındı","Ezber yerine analiz (Instead)","'incorrect information' → 'This dangerous flaw'","'brains get less exercise' → 'intellectual laziness'","yeniden tanımlama → teknoloji zihne yardım eder"]),
WF('u8-wf',"""
Students should evaluate information ___ instead of accepting everything AI tells them.|Critical|critically|fiili niteleyen zarf: critically
Some students become too ___ on AI tools when completing assignments.|Rely|reliant|be reliant on = bağımlı olmak (sıfat)
AI tools can ___ learning activities according to students' individual needs.|Personalized|personalize/personalise|can + fiilin yalın hali
Active ___ in classroom discussions can improve learning.|Engage|engagement|active + isim: engagement
A complete ___ on AI tools may prevent students from benefiting from new technology.|Banned|ban|a ban on = yasak (isim)
Students who need additional academic support can attend ___ sessions after class.|Tutor|tutoring|tutoring sessions = etüt dersleri
Teachers should give students clear ___ before they begin their tasks.|Assign|assignments|clear + çoğul isim: assignments
The experienced speaker answered all the questions ___, without needing much time to think.|Effort|effortlessly|zarf: effortlessly
"""),
MC('u8-lis','Dinleme: Should Students Use AI?',[
("What is the debate mainly about?",["Whether AI tools should be used and how they affect learning","Why students are becoming dependent on technology","Which digital learning methods are most effective","How AI is changing the responsibilities of teachers"],'A',"Sunucunun giriş cümlesi.",'gist'),
("What is Ms Delgado's biggest worry?",["Teachers may struggle to recognise AI work.","Students may receive inaccurate explanations.","Schools may find it difficult to control access to AI.","Students may depend on AI instead of thinking independently."],'D',"'students will rely on it and stop thinking'",'attitude'),
("What is Ms Delgado's overall view of AI tools?",["They are useful mainly for students who struggle.","They offer valuable support but also present serious risks.","They should be restricted until cheating can be prevented.","They create more problems than benefits for most students."],'B',"'valuable support, but serious risks'",'attitude'),
("How does Sam mainly use AI?",["To check whether his teachers explained a subject correctly","To complete difficult assignments more quickly","To receive alternative explanations when he finds a topic confusing","To find information unavailable in his course materials"],'C',"Farklı bir anlatım istiyor."),
('When Sam says letting AI think for him means "cheating myself", he means that he would…',["struggle to show his knowledge to teachers","become less confident answering in class","risk receiving incorrect information","achieve results without developing his own understanding"],'D',"Not alır ama anlamaz.",'inference'),
("What do Ms Delgado and Sam finally agree on?",["The benefits of AI depend largely on how students use it.","Students should check every AI-generated answer.","Schools should allow AI for all learning activities.","AI should be limited to explaining difficult concepts."],'A',"'It all depends on how students choose to use it.'",'gist')],k='L',sc=LIS),
COMPL('u8-sc',"""
AI can work like a (1) ______ when students need extra help with difficult topics.
One benefit of AI is that students can get (2) ______ quickly on their work.
Some students use AI as a (3) ______ when they want to complete their work faster.
Using AI to produce a complete assignment may be considered (4) ______ if students present the work as their own.
Students who (5) ______ AI too much may stop solving problems independently.
Too much use of AI may prevent students from developing their (6) ______ skills.
Some teachers do not think schools should (7) ______ AI tools completely.
""",[('tutor',"'work like a tutor'"),('feedback',"'get feedback quickly'"),('shortcut',"'use AI as a shortcut'"),('cheating',"'may be considered cheating'"),('rely on',"'rely on it too much'"),('critical thinking',"'critical thinking skills'"),('ban',"'should ban AI tools completely'")],TALK),
MATCH('u8-spk','Dinleme: Konuşmacı – ifade',[
"I use AI to help me understand difficult material rather than to complete my work for me.","I became more careful about AI after discovering that some of its information was incorrect.","I find AI most useful when it gives me feedback on work I have already produced.","I find AI particularly useful when writing poems for a club I belong to.","I have found that AI can help me prepare more effectively for lessons and exams.","I decided to reduce my use of AI because I was becoming too dependent on it."],
[('Speaker 1',"I use AI to help me understand difficult material rather than to complete my work for me.","Anlamak için kullanıyor, ödevi kendi yazıyor."),
('Speaker 2',"I find AI most useful when it gives me feedback on work I have already produced.","Yazdığına yorum istiyor."),
('Speaker 3',"I have found that AI can help me prepare more effectively for lessons and exams.","Ders ve sınav hazırlığı."),
('Speaker 4',"I became more careful about AI after discovering that some of its information was incorrect.","Yanlış tarih verince dikkatli oldu."),
('Speaker 5',"I decided to reduce my use of AI because I was becoming too dependent on it.","Bağımlı olduğunu fark edip azalttı.")],sc=SPK,k='L',ins='Her konuşmacı için uygun ifadeyi seç. Bir ifade fazladır.'),
])
