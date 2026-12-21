from common import *
TEXT="""
Not long ago, turning an idea into a real product was expensive and slow. Today, thanks to cheap technology like 3D printers, almost anyone can become a maker. Around the world, more and more young people are designing inventions in their bedrooms and garages, and some are even becoming entrepreneurs and starting their own companies. Many young makers are motivated by everyday problems rather than complicated scientific questions. They often start small, using materials that are easy to find and learning as they go. For some, the experience is more important than creating a perfect product on the first try.
Take Leila, a seventeen-year-old from Manchester. When her grandmother struggled to open jars because of arthritis, Leila designed a simple plastic tool to help. She built her first prototype using a 3D printer in her school's workshop. At first, the tool was uncomfortable to hold, so she went back to her original design and made several small changes. After many failed attempts, she finally created something that worked. "I was so determined to solve the problem," she says. "I didn't give up." Her affordable invention is now sold online, and the demand keeps growing.
Others focus on protecting the planet. Diego, aged nineteen, noticed how much plastic his family threw away. He decided to tackle the problem by turning old bottles into innovative furniture. He launched a small business and began by making a few pieces for people in his local community. Gradually, his products attracted attention from other customers. "I wanted to prove that being green can also be good business," he explains. His products are expensive to make, so his profit is still small — but he believes it will grow.
Experts say this "maker movement" is changing how young people think about work. Instead of waiting for the perfect job, they create their own. This approach encourages students to take more responsibility for their own ideas. They can decide what they want to explore and learn to deal with unexpected problems along the way. Schools are helping too, by opening workshops where students can build and experiment. "Young makers aren't afraid to fail," one teacher notes. "Every mistake teaches them something." Their experiences can also inspire other students to turn their own ideas into projects.
Of course, not every idea becomes successful. For some young makers, the biggest reward is not becoming famous or making a lot of money. It is seeing an idea develop from something on paper into something that people can actually use. But even those who fail learn valuable skills. As Leila puts it, "You don't need to be a genius to be a maker. You just need a problem you really want to fix — and the patience to keep trying."
"""
LIS=SC("""
F: Welcome to our panel discussion: can machines be creative? With me are Sara, a painter, and Dr Chen, who studies artificial intelligence. Sara, what did you think when you first saw AI art?
F2: To be honest, I wasn't excited at all. I was worried that it might be the end of human art. It looked impressive, and that's what frightened me.
F: Dr Chen, how does a machine actually produce a picture?
M: It studies millions of existing works and then makes something similar. It doesn't have an imagination like ours.
F2: Exactly. So it's clever imitation, but it has no feelings and no story behind it.
M: I'd agree it imitates, in other words it copies things closely. But when photography arrived, painting didn't die. New technology usually creates new opportunities too. I think AI will change how designers work, not replace them.
F2: Well, I do use it now to try out ideas. But the final emotion in my art still comes from me.
M: And that's the point. The artists who succeed will learn to use these tools.
F2: So perhaps humans and AI can work well together, as long as people stay in charge.
M: I couldn't agree more.
""")
UNIT=dict(id='u2',t='Unit 2 · Makers',
vocab=rows("""
invention|icat|The wheel is one of the greatest inventions.
entrepreneur|girişimci|At 19, she became a successful entrepreneur.
prototype|ilk örnek, prototip|He built a prototype before the real product.
launch|piyasaya sürmek, başlatmak|They will launch the app next month.
affordable|uygun fiyatlı|The company makes affordable tools.
innovative|yenilikçi|It's an innovative way to recycle plastic.
determined|kararlı, azimli|She was determined to finish her project.
tackle|(sorunun) üstesinden gelmeye çalışmak|This invention tackles food waste.
profit|kâr|In the first year they made little profit.
workshop|atölye|He tests his ideas in the workshop.
inspire|ilham vermek|Her story inspired other young people.
demand|talep|There is huge demand for cheaper technology.
artificial intelligence|yapay zekâ|AI can now write music and paint pictures.
generate|üretmek, oluşturmak|The program can generate a poem in seconds.
algorithm|algoritma|The app uses an algorithm to choose songs.
original|özgün, orijinal|Is an AI painting really original?
imitate|taklit etmek|The machine imitates famous artists' styles.
replace|yerini almak|Will robots replace human workers?
impressive|etkileyici|The results were surprisingly impressive.
threat|tehdit|Some see AI as a threat to creative jobs.
tool|alet, araç|AI is just a tool that helps artists.
debate|tartışma, münazara|There is a big debate about AI and art.
imagination|hayal gücü|Machines don't have imagination like humans.
skill|beceri|Storytelling is a skill machines can't copy.
"""),
lang=[('Ürün tanıtımı (pitch)',["Have you ever…?","Our invention tackles the problem of… We designed…","It works by…","The best thing about it is…","It would be affordable because…","It is a … that helps students …"]),
('AI tartışması',["AI could help us by…","We could use AI to…","The artist should…","I don't think AI should…","The advantage is… The problem might be…","I agree because… / I'm not sure because…","We would use AI to…, but we would let the human artists…"]),
('Resim anlatma',["In this picture, … The AI image generator is… It makes me think…"])],
parts=[
GAPBOX('u2-gap','invention · entrepreneur · prototype · launch · affordable · innovative · determined · tackle · profit · workshop',"""
This clever, ___ design won a prize for its originality.|innovative|originality ödülü → yenilikçi
Before selling it, she tested the first ___ at home.|prototype|satıştan önce denenen ilk örnek
He wants to ___ the problem of plastic in the ocean.|tackle|tackle a problem = sorunla uğraşmak
A good ___ isn't afraid to start a new business.|entrepreneur|iş kuran kişi
They will ___ their new gadget online next week.|launch|piyasaya sürmek
The tools are cheap and ___ for everyone.|affordable|ucuz ve herkesin alabileceği
She was so ___ that she never gave up.|determined|asla pes etmeyen = kararlı
After paying all the costs, their ___ was small.|profit|masraflardan sonra kalan = kâr
Students build and repair things in the school ___.|workshop|yapım-onarım yeri = atölye
The smartphone is probably the most important ___ of our time.|invention|zamanımızın en önemli icadı
"""),
MC('u2-read','Okuma: The Rise of Young Makers',[
("What is the text mainly about?",["Young people who are developing their own inventions and turning them into businesses","The steps involved in setting up a successful furniture business","The reasons why 3D printers remain expensive","The historical development of modern technology"],'A',"Genç mucitler ve icatlarını işe çevirmeleri.",'gist'),
('In the context of the text, the word "prototype" refers to:',["A facility where products are manufactured on a large scale","A copy of a well-known commercial product","An initial version of a product developed for testing and improvement","A detailed plan for establishing a new business"],'C',"Prototip = deneme ve geliştirme için ilk sürüm.",'vocab'),
("Why did Leila design her tool?",["She needed to create an original product for a school examination.","She wanted to generate income as quickly as possible.","She wanted to find a way to reduce the amount of plastic people use.","She wanted to make it easier for her grandmother to open jars."],'D',"Büyükannesi artrit yüzünden kavanoz açamıyordu.",'purpose'),
("What can we understand about Diego's business?",["It has already become highly profitable.","It has a meaningful purpose, although it has not generated much profit so far.","It operates exclusively through online sales.","It has failed completely despite his efforts."],'B',"Çevreci amaçlı; kârı henüz küçük.",'inference'),
("According to the text, how are schools helping?",["By providing students with financial support for their projects","By helping students find employment after graduation","By providing workshops where students can create, test and experiment","By marketing and selling students' inventions on their behalf"],'C',"Okullar atölye açıyor.")],TEXT),
MATCH('u2-who','Kim ne diyor?',['Leila','Diego','Expert / Teacher'],[
("I wanted to show that being eco-friendly can be good business.",'Diego',"'being green can also be good business'"),
("Young makers learn from every mistake.",'Expert / Teacher',"Öğretmen: 'Every mistake teaches them something.'"),
("I refused to give up until it worked.",'Leila',"'I didn't give up.'"),
("You just need a problem you really want to fix.",'Leila',"Metnin son cümlesi Leila'nın."),
("The maker movement is changing how young people see work.",'Expert / Teacher',"'Experts say…'")],TEXT),
WM('u2-wm',['generate','algorithm','original','imitate','replace','threat','tool','debate','imagination','impressive'],[
("a serious discussion of opinions",'debate'),("to copy the way something is done",'imitate'),("something that could cause harm",'threat'),("to produce or create something",'generate'),("the ability to form new ideas",'imagination'),("steps a computer follows to solve a problem",'algorithm'),("new and not copied",'original'),("to take the place of something",'replace'),("something you use to do a job",'tool'),("something admired for being very good",'impressive')]),
MC('u2-lis','Dinleme: Can Machines Be Creative?',[
("What is the main question of the discussion?",["How to become a successful artist","How to build a working algorithm","Whether machines can truly be creative","Why paintings are expensive"],'C',"Panelin adı: Can machines be creative?",'gist'),
("How does Dr Chen say AI produces art?",["It studies millions of existing works and makes something similar.","It copies the style of one famous painting.","It asks human artists for help.","It uses its own imagination."],'A',"Milyonlarca eseri inceleyip benzerini üretiyor."),
("What was Sara's first reaction to AI art?",["She was excited about the new technology.","She thought the art looked ugly.","She didn't really care about it.","She was worried it might end human art."],'D',"'worried that it might be the end of human art'",'attitude'),
('"Imitate" is closest in meaning to:',["improve something","copy something closely","destroy something","sell something"],'B',"imitate = yakından kopyalamak.",'vocab'),
("What do both guests seem to believe by the end?",["AI will replace all human artists.","AI should be banned from art.","Humans and AI can work well together.","Art is no longer important."],'C',"İkisi de birlikte çalışılabileceğinde anlaşıyor.",'gist')],k='L',sc=LIS),
MATCH('u2-lm','Dinleme: Kim söyledi?',['Sara','Dr Chen'],[
("AI is clever imitation, but it has no feelings or story.",'Dr Chen',"Dr Chen explains that AI only imitates."),
("The final emotion in my art still comes from me.",'Sara',"Ressam olan Sara."),
("New technology usually creates new opportunities too.",'Dr Chen',"Fotoğraf örneğini veren Dr Chen."),
("Artists who succeed will learn to use these tools.",'Sara',"Sara says it when asked about creative jobs."),
("AI will change how designers work, not replace them.",'Dr Chen',"Dr Chen'in görüşü.")],sc=LIS,k='L'),
])
UNIT['parts'][-1]['au']='u2-lis'
