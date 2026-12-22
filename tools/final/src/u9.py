from common import *
TEXT="""
By the middle of this century, more than two-thirds of the world's population will live in cities. That growth brings enormous problems: crowded roads, dirty air, wasted energy and overflowing bins. To cope, engineers and governments are racing to build what they call "smart cities" — urban areas where thousands of connected sensors collect information in real time and use it to make daily life run more smoothly. The idea is simple but powerful: if a city can measure a problem the moment it appears, it can also solve it far faster.
The examples are already all around us. In a smart city, traffic lights can sense how many cars are waiting and change automatically to reduce jams. Street lamps brighten only when someone walks past, saving huge amounts of energy. Sensors inside rubbish bins send a message when they are full, so that collection trucks travel only where they are actually needed. "Everything is connected," explains Ms Larsson, a city planner. "When we can see the whole city's data at once, we can cut waste, lower pollution and save taxpayers' money. Good design is invisible — the city just works better, and people barely notice why."
For many residents, the benefits are real and immediate. Take Marco, who lives in a city that has invested heavily in smart technology. Every morning, an app tells him exactly when his bus will arrive, so he no longer wastes time waiting in the cold. If there is a delay, the system instantly suggests a faster route. "It sounds like a small thing," he says, "but it gives me back nearly an hour every week. The city feels like it's working for me, not against me. Honestly, I'd find it hard to go back to how things were before."
Not everyone, however, is convinced that constant connection is a good thing. To make a city "smart", it must watch its citizens closely — and that worries privacy experts. "We have to ask an uncomfortable question," warns Dr Bright, who studies technology and society. "Who owns all this information, and what else could it be used for? A network of cameras and sensors that tracks how a whole city moves is incredibly useful, but it is also a powerful tool for surveillance. Convenience is wonderful, but we should never hand over our privacy without thinking carefully about the price." For critics like her, the danger is that people accept constant monitoring simply because it is comfortable.
The truth is that smart cities are neither a perfect dream nor a frightening nightmare; they are a set of choices. Technology can make our streets cleaner, our journeys shorter and our energy greener — but only if it is designed with people, not just data, in mind. The cities of tomorrow will need clear rules about what information is collected and how it is protected. If we get the balance right, the smart city could be one of the great achievements of our age. If we get it wrong, we may wake up one day to discover that our cities know rather more about us than we ever intended. The technology is ready; the real question is what kind of future we choose to build with it.
"""
LIS=SC("""
F: This is Work in 2040, a programme about how technology may reshape our jobs and working lives. With me are Dr Amara, who studies the future of work, and Tom, a union adviser. Dr Amara, should we fear automation?
F2: I'm optimistic. Every big technology in the past created jobs that nobody had expected. Who imagined app designers fifty years ago?
M: Perhaps. My worry is the people who lose their jobs now. I'm not sure a factory worker of fifty will find one of these new jobs.
F2: That's why training can't stop at twenty. People need it all through their careers, so that they have the skills for new opportunities as they appear.
F: And what will be the most important skill?
F2: Adaptability itself. Being ready to change and to keep learning new things.
M: I can accept that technology brings opportunities, but only if the change is managed fairly. Otherwise workers will pay the price.
F2: There I completely agree with you. Managing it fairly is essential if we want to protect people.
""")
TALK=SC("""
F: Let's look at how work may change in the future. One major change is expected to result from automation. As technology develops, some traditional jobs may become redundant. Because of the growth of remote work, employees may not always need to work in an office. That also means fewer workers may have to commute every day. At the same time, artificial intelligence and clean energy are two areas where emerging careers are developing. Workers may need to reskill in order to move into different roles during their careers. Above all, I believe that adaptability will be particularly important for dealing successfully with changes at work.
""")
SPK=SC("""
F: Speaker one. I think machines will do a lot of the boring, repetitive jobs for me. That should make my working day much easier.
M: Speaker two. I don't want to sit in the same office every day. I'd love to work from a café one week and from another country the next.
F2: Speaker three. Whatever job I do, I want to keep learning. I'd hate to stop picking up new skills after university.
M2: Speaker four. A good career matters to me, but so do my family, my friends and my health. I don't want to give those up for work.
F: Speaker five. Some people love competition. I don't. I'd like a quiet, friendly workplace where nobody is fighting to be first.
""")
UNIT=dict(id='u9',t='Unit 9 · Ideas for Tomorrow',
vocab=rows("""
smart city|akıllı şehir|In a smart city, lights adjust automatically.
efficiency|verimlilik|The system improved the city's efficiency.
traffic|trafik|Smart lights can reduce traffic jams.
connected|bağlantılı|Connected sensors gather data.
infrastructure|altyapı|Cities are upgrading their infrastructure.
surveillance|gözetim|Cameras allow constant surveillance.
privacy|mahremiyet, gizlilik|People worry about losing their privacy.
citizen|vatandaş|Citizens want cleaner, safer streets.
innovation|yenilik|Smart cities depend on innovation.
sensor|sensör|A sensor tells the bin when it's full.
real time|gerçek zaman|The app shows buses in real time.
automated|otomatik|Many services are now automated.
automation|otomasyon|Automation is changing many industries.
remote work|uzaktan çalışma|Remote work became normal for millions.
robot|robot|Robots now build most cars.
redundant|işlevsiz kalan, işten çıkarılan|Some jobs are becoming redundant.
freelance|serbest (çalışan)|Many young people prefer freelance work.
reskill|yeni beceri öğrenmek|Workers may need to reskill several times.
workforce|iş gücü|The future workforce will keep learning.
commute|işe gidip gelmek|Remote work removed his daily commute.
career|kariyer|People change careers several times now.
emerging|gelişmekte olan, yeni ortaya çıkan|Emerging jobs appear all the time.
colleague|iş arkadaşı|She keeps in touch with colleagues online.
adaptability|uyum yeteneği|Adaptability may be the key future skill.
"""),
lang=[('Gelecek tartışması',["I think technology will create more job opportunities because…","I believe finding employment will become more challenging because…","The strongest argument for this side is…","I see your point, but…","That depends on the type of job and the skills required.","There is a difference between creating new jobs and replacing existing ones.","By 2040, companies might…","Even though some jobs may disappear, others could…","Workers who fail to adapt to new technologies may…","In the future, employers will probably place more importance on…"])],
parts=[
GAPBOX('u9-gap','smart city · efficiency · traffic · connected · infrastructure · surveillance · privacy · citizen · innovation · sensor',"""
A tiny ___ measures how full each rubbish bin is.|sensor|ölçen küçük cihaz
In a ___, technology helps daily life run smoothly.|smart city|akıllı şehir
Smart traffic lights improve ___ and save energy.|efficiency|verimlilik
Constant cameras mean constant ___.|surveillance|sürekli gözetim
Many people fear they are losing their ___.|privacy|mahremiyet
Every device is ___ to the internet.|connected|connected to
The city upgraded its old ___, such as roads and power lines.|infrastructure|yol, elektrik = altyapı
Every ___ has the right to a clean, safe city.|citizen|her vatandaş
Smart cities are built on technological ___.|innovation|teknolojik yenilik
Heavy ___ makes the morning journey slow.|traffic|yoğun trafik
"""),
MC('u9-read','Okuma: Welcome to the Smart City',[
("The text is mainly about…",["how connected technology solves traffic and energy problems","why smart cities need information about residents","how smart technology can improve city life while raising privacy concerns","why future cities depend mainly on collecting more information"],'C',"Fayda + gizlilik kaygısı.",'gist'),
('Why does Marco say the city "feels like it\'s working for me"?',["Smart technology makes his journeys easier and saves him time.","The transport system lets him control where buses travel.","His app lets him change route before any delays happen.","Smart technology has made his bus journeys much shorter."],'A',"Beklemiyor, haftada bir saat kazanıyor.",'inference'),
('In the text, "surveillance" means…',["collecting information to improve public services","using technology to protect residents' information","connecting cameras so city systems work together","closely watching people and collecting information about their movements"],'D',"surveillance = yakından gözetleme.",'vocab'),
("What is Dr Bright's main concern?",["Cities may not know how to use the information.","People may accept losing privacy because technology is convenient.","Governments may focus too much on technology.","Residents may not understand how technology helps."],'B',"Rahatlık yüzünden gözetimi kabullenmek.",'attitude'),
("Which sentence best summarizes the writer's message?",["Smart technology can solve problems if cities collect data better.","Smart cities help, but residents should decide what to share.","Smart cities bring benefits, but clear rules are needed to balance technology and privacy.","Technology will improve cities despite privacy concerns."],'C',"Denge için net kurallar.",'gist')],TEXT),
CLOZE('u9-cloze',"""
Tomorrow: Smart Cities and Future Work
Modern cities are changing fast to become every (1) ______'s dream by using new technology in daily life. At the heart of this change is a (2) ______ urban network where thousands of data points are checked all the time. To make this work, cities need physical (3) ______ like smart power grids, while small digital (4) ______ are placed around the streets to collect information in (5) ______. On the work front, the future of jobs is shifting quickly. With machines doing routine tasks, many traditional roles are becoming (6) ______, so workers need to update their skills. Many people now choose to (7) ______ through online training courses to keep up with the changing (8) ______.
""",[
(['colleague','citizen','workforce','robot'],'B',"every citizen's dream"),
(['outdated','freelance','connected','disconnected'],'C',"bağlantılı şehir ağı"),
(['innovation','efficiency','surveillance','infrastructure'],'D',"elektrik şebekesi = altyapı"),
(['sensors','commutes','careers','subways'],'A',"sensörler bilgi toplar"),
(['remote work','real time','traffic jam','automation'],'B',"in real time"),
(['automated','connected','emerging','redundant'],'D',"gereksiz kalan roller"),
(['innovate','reskill','commute','collaborate'],'B',"yeni beceri öğrenmek"),
(['real time','smart city','workforce','efficiency'],'C',"değişen iş gücü")]),
SENT('u9-sent',"""
Building the Cities of Tomorrow
As the global population grows, millions of people are moving into urban areas every year. Traditional urban infrastructure is struggling to handle this rapid growth, resulting in severe traffic jams, pollution, and high energy consumption. (1) ______ To solve these urgent challenges, urban planners are turning to the concept of "smart cities." The first major change in these futuristic cities is how people move around. Smart transport systems use connected sensors to monitor traffic flow in real time and adjust traffic lights automatically. (2) ______ Consequently, commuters spend much less time stuck in daily congestion and produce fewer emissions. Another essential pillar of smart cities is environmental sustainability and clean energy. Buildings will no longer just consume electricity; they will generate their own power using advanced solar panels and wind technology. (3) ______ In addition, smart bins will notify collection teams only when they are full, making waste management far more efficient.
However, operating an entire city through connected digital networks introduces serious concerns regarding privacy and security. Thousands of cameras and sensors continuously collect data about citizens' daily routines and locations. (4) ______ Without strong legal protections, this constant surveillance could threaten personal freedom. Furthermore, building smart infrastructure requires massive financial investment and technological upgrades. Cities must update their old roads, power grids, and public services with expensive new technology. (5) ______ Therefore, local governments must plan their budgets carefully before launching major projects. In conclusion, smart cities represent a promising plan for a cleaner and more organized future. (6) ______ When technology is designed around human needs, tomorrow's cities will be healthier places to live.
""",["These expensive upgrades can put a heavy strain on public funds.","These smart solar panels require regular cleaning to work properly.","This constant digital monitoring makes many residents worried about how their private information is used.","These traffic lights are often painted in bright colors to be easily seen.","This self-generated power drastically reduces the city's dependence on fossil fuels.","This intelligent adjustment allows public buses and electric vehicles to travel smoothly without stopping unnecessarily.","The ultimate goal is to create spaces where humans and technology work together harmoniously.","This overwhelming pressure requires innovative solutions to make modern cities livable again."],
'HFECAG',["Büyüme baskısı → 'This overwhelming pressure'","Işık ayarlama → 'This intelligent adjustment'","Kendi enerjisini üretme → 'This self-generated power'","Veri toplama → 'This constant digital monitoring'","Pahalı teknoloji → 'These expensive upgrades'","Sonuç cümlesi → 'The ultimate goal'"]),
WF('u9-wf',"""
Many factories are becoming more ___ as companies introduce machines that can perform repetitive tasks.|Automation|automated|more + sıfat: automated
The company introduced training programs to reduce the risk of ___ among its employees.|Redundant|redundancy|the risk of + isim: redundancy
Many designers prefer to work as ___ because they can choose their own clients.|Freelance|freelancers/freelancing|work as + kişi adı (çoğul)
Companies need ___ employees who can adapt to new technologies.|Reskill|reskilled/reskilling|isimden önce sıfat: reskilled
New career opportunities continue to ___ as technology develops.|Emerging|emerge|continue to + fiil
Employees who can ___ to new situations are more likely to succeed in a changing workplace.|Adaptability|adapt|can + fiil: adapt
Some factories use ___ arms to perform tasks that require great precision.|Robot|robotic|isimden önce sıfat: robotic
Public transportation is especially important for every ___ who travels to work every day.|Commute|commuter|işe gidip gelen kişi: commuter
"""),
MC('u9-lis','Dinleme: Work in 2040',[
("What is the programme mainly about?",["How businesses can reduce costs with automation","Why traditional jobs are disappearing","How technology may reshape jobs and working lives in the future","Which skills employers currently value most"],'C',"Sunucunun girişi.",'gist'),
("Why is Dr Amara optimistic about automation?",["Previous technological advances led to unexpected job opportunities.","Automation will remove the need for most workers.","New technology will make retraining unnecessary.","Machines will mainly replace jobs needing advanced skills."],'A',"Geçmişte beklenmedik işler doğdu."),
("How would you describe Tom's attitude?",["He believes automation will benefit workers in every industry.","He doubts that progress can create any new jobs.","He thinks workers should accept job losses.","He is cautious about whether displaced workers will find new jobs."],'D',"İşini kaybedenler için endişeli.",'attitude'),
("Why does Dr Amara emphasize training throughout people's careers?",["To help workers avoid changing professions","To ensure companies introduce automation without costs","To help workers gain the skills needed for changing job opportunities","To encourage employees to choose technical careers"],'C',"Yeni fırsatlar için beceri."),
('When Dr Amara says the key skill will be "adaptability itself", she means…',["workers should specialize in one skill","workers should adjust to change and keep learning new skills","employees should prioritize job security","technological knowledge will be the most valuable ability"],'B',"Değişime hazır olmak ve öğrenmek.",'inference'),
("What do Dr Amara and Tom both agree on by the end?",["Progress should be slowed until workers feel prepared.","Future employment depends mainly on individual effort.","Companies should protect existing jobs over innovation.","Managing technological change fairly is essential to protecting workers."],'D',"Adil yönetim şart.",'gist')],k='L',sc=LIS),
COMPL('u9-sc',"""
One major change in the future is expected to result from (1) ______.
As technology develops, some traditional jobs may become (2) ______.
Because of the growth of (3) ______, employees may not always need to work in an office.
In the future, fewer workers may have to (4) ______ to work every day.
Artificial intelligence and clean energy are two areas where (5) ______ careers are developing.
Workers may need to (6) ______ in order to move into different roles during their careers.
The speaker suggests that (7) ______ will be particularly important for dealing successfully with changes at work.
""",[('automation',"'result from automation'"),('redundant',"'become redundant'"),('remote work',"'growth of remote work'"),('commute',"'have to commute'"),('emerging',"'emerging careers'"),('reskill',"'need to reskill'"),('adaptability',"'adaptability will be important'")],TALK),
MATCH('u9-spk','Dinleme: Konuşmacı – beklenti',[
"I expect technology to take over some routine tasks and make my working life easier.","I think earning a high salary will be the most important part of my future career.","I would prefer to work in an environment that is calm and not too competitive.","I would like to continue developing new skills throughout my working life.","I want to have a successful career without giving up the other important parts of my life.","I would like the freedom to work from different places rather than always going to the same workplace."],
[('Speaker 1',"I would like the freedom to work from different places rather than always going to the same workplace.","wants to choose where to work"),
('Speaker 2',"I would prefer to work in an environment that is calm and not too competitive.","cooperation, not competition"),
('Speaker 3',"I would like to continue developing new skills throughout my working life.","expects to keep learning"),
('Speaker 4',"I expect technology to take over some routine tasks and make my working life easier.","automation for routine tasks"),
('Speaker 5',"I want to have a successful career without giving up the other important parts of my life.","work should not take over life")],sc=SPK,k='L',ins='Her konuşmacı için uygun ifadeyi seç. Bir ifade fazladır.'),
])
