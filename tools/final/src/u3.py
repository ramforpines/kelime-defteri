from common import *
TEXT="""
Everyone experiences failure at some point. We fail a test, lose a game, or make a mistake at work. What matters, psychologists say, is not the failure itself but how we respond to it. This ability to recover from difficulties is called resilience — and the good news is that it can be learned. People can face very different kinds of difficulties in their personal, academic, or professional lives. What feels like a small problem to one person may be much more difficult for another.
Consider Maya, a long-distance runner. Two years ago, a serious injury stopped her from competing, and doctors said she might never run again. "It was the biggest setback of my life," she remembers. "For weeks I wanted to give up." But instead of quitting, she slowly rebuilt her strength and worked hard to overcome her injury. Her experience changed the way she thought about her goals, and she began to see progress differently. Last spring, she finished her first marathon since the injury. "The pain taught me patience," she says.
Failure can also lead to success in business. When Tom opened his first café, it closed within a year. He had lost his savings and felt like a complete failure. However, he refused to let one mistake define him. The experience stayed with him for a long time, and he thought carefully about what he had learned from it. He studied what went wrong, changed his plan, and opened a second café. Today it is one of the most popular in his city. "Every obstacle taught me something useful," he explains. His experience also gave him the motivation to try again.
Experts believe that a positive mindset is the key. People with resilience don't see failure as the end; they see it as a lesson. They understand that difficult experiences can affect their confidence and emotions, but they try to keep these experiences in perspective. They also know how to cope with stress by asking for help, staying hopeful, and focusing on small steps forward. People who persevere through difficult periods are often better prepared to bounce back from future challenges.
Building resilience takes time and practice. It can develop gradually as people experience challenges and learn more about how they respond to them. The next time you face a difficult moment, remember Maya and Tom. Success is rarely a straight line. Often, the people who achieve the most are simply the ones who refused to give up trying.
"""
LIS=SC("""
F: This is A Fresh Start, the programme about adapting to change. Today two students tell us how they got used to a big move. Aylin moved to another country to study, and Marco moved from a small village to a big city. Aylin?
F2: Moving to another country left me feeling homesick. Everything was unfamiliar, and I was too shy to ask questions, which made the situation even more difficult.
F: So what changed?
F2: I joined a photography club. That turned out to be the turning point for me. I met people there and gradually the place started to feel like home.
M: For me the problem was the city itself. It was so big and busy. What helped was creating a routine. I studied, cooked and exercised at the same time every day, and following that routine gave me a much stronger sense of control.
F: Has the move changed you?
M: Definitely. It took me out of my comfort zone, and I've become much more independent.
F2: Me too, although I couldn't have done it alone.
M: No, having support from other people makes change much easier.
F2: I completely agree.
""")
UNIT=dict(id='u3',t='Unit 3 · Challenges',
vocab=rows("""
resilience|dayanıklılık, toparlanma gücü|Her resilience helped her finish the race.
setback|aksilik, geriye düşüş|Losing the job was a big setback.
overcome|üstesinden gelmek|She overcame her fear of speaking.
failure|başarısızlık|He saw failure as a chance to learn.
bounce back|toparlanmak|Children bounce back quickly.
cope (with)|başa çıkmak|I cope with stress by exercising.
persevere|azimle devam etmek|If you persevere, you'll improve.
mindset|bakış açısı, zihniyet|A positive mindset makes challenges easier.
obstacle|engel|Money was the biggest obstacle.
give up|pes etmek, vazgeçmek|Don't give up after one mistake.
confidence|özgüven|Small successes built her confidence.
motivation|motivasyon|Their support gave me motivation.
adapt|uyum sağlamak|It took time to adapt to a new country.
adjust|alışmak, ayak uydurmak|She's slowly adjusting to university.
challenge|zorluk, meydan okuma|Living alone was a real challenge.
routine|rutin, günlük düzen|A daily routine made him feel in control.
homesick|sıla hasreti çeken|In the first week I felt homesick.
unfamiliar|yabancı, alışılmadık|Everything felt unfamiliar.
gradually|yavaş yavaş|Gradually, the place felt like home.
support|destek|My roommate was a great source of support.
comfort zone|konfor alanı|Joining a club took me out of my comfort zone.
struggle|zorlanmak, mücadele etmek|At first she struggled to make friends.
get used to|alışmak|You'll get used to the noise.
independent|bağımsız|Moving away made me independent.
"""),
lang=[('Öneri sıralama',["I think … should be number one because…","The first thing they should do is…","That would help because…","I'd put … higher because…","I agree, but I think … is more important.","I don't think … would help because…"]),
('Hikâye anlatma',["One challenge I faced was…","At first, I felt…","The biggest obstacle was…","To overcome it, I…","It taught me…","My advice to others is…"]),
('Tavsiye verme',["Our first tip is…","We chose this because…","They should try to…","This can help them adjust because…","We think this is more important than…"])],
parts=[
GAPBOX('u3-gap','resilience · setback · overcome · failure · bounce back · cope · persevere · mindset · obstacle · give up',"""
A positive ___ helps you see problems as lessons.|mindset|positive mindset = olumlu bakış
If you ___, you'll finish the project eventually.|persevere|azimle devam edersen
Losing all his money was a huge ___, but he didn't quit.|setback|büyük aksilik
She managed to ___ her fear and speak on stage.|overcome|overcome fear = korkuyu yenmek
Never ___ just because something is hard.|give up|pes etme
The main ___ to her success was a lack of time.|obstacle|obstacle to = …e engel
People with ___ recover quickly from difficulties.|resilience|çabuk toparlanma = dayanıklılık
He learned to ___ with pressure by taking breaks.|cope|cope with
One ___ is not the end of the world.|failure|tek bir başarısızlık
Good athletes always ___ after a bad game.|bounce back|toparlanır
"""),
MC('u3-read','Okuma: Bouncing Back',[
("What is the writer's main message?",["Failure is something that should be avoided at all costs.","How we respond to failure matters more than the failure itself.","Resilience is a quality that can only be developed by professional athletes.","Taking up running is one of the best ways to maintain good health."],'B',"İlk paragraf: önemli olan başarısızlık değil, tepkimiz.",'gist'),
('In the context of the text, "setback" is closest in meaning to:',["an unexpected success or achievement","a challenging event in which people compete","a difficulty that prevents or delays further progress","a choice made after carefully considering possibilities"],'C',"setback = ilerlemeyi geciktiren zorluk.",'vocab'),
("What did Maya do after her injury?",["She decided to give up running permanently.","She decided to study medicine and become a doctor.","She changed careers and opened a café instead.","She gradually regained her strength and eventually completed a marathon."],'D',"Gücünü yavaşça geri kazandı ve maraton bitirdi."),
("What can we understand about Tom?",["He had never experienced failure or made mistakes.","He learned from his initial failure and was willing to make another attempt.","He failed to keep his second café open and closed it as well.","He had little or no interest in running a business."],'B',"Hatasını inceledi, ikinci kafeyi açtı.",'inference'),
("According to experts, how do resilient people cope with stress?",["Ignoring their difficulties until they disappear","Giving up when a situation becomes too challenging","Seeking support from others and focusing on manageable steps","Dealing with problems without relying on others"],'C',"Yardım istemek + küçük adımlar.")],TEXT),
MATCH('u3-who','Kim ne diyor?',['Maya','Tom','Experts'],[
("Difficulty taught me to be patient.",'Maya',"'The pain taught me patience.'"),
("Resilient people treat failure as a lesson, not an ending.",'Experts',"Uzman görüşü."),
("I studied my mistake and changed my plan.",'Tom',"İkinci kafe öncesi."),
("Doctors thought I might never do my sport again.",'Maya',"'she might never run again'"),
("Recovering from problems is a skill you can learn.",'Experts',"'it can be learned' (psikologlar).")],TEXT),
WM('u3-wm',['adapt','routine','homesick','unfamiliar','gradually','support','comfort zone','struggle','independent','adjust'],[
("sad because you are away from home",'homesick'),("help and encouragement from others",'support'),("slowly, over time",'gradually'),("to change to fit a new situation",'adapt'),("the usual way you do things each day",'routine'),("able to do things without help",'independent'),("strange; not known to you",'unfamiliar'),("to try hard to do something difficult",'struggle'),("a situation where you feel safe",'comfort zone'),("to get used to something by small changes",'adjust')]),
MC('u3-lis','Dinleme: A Fresh Start',[
("What are Aylin and Marco mainly talking about?",["How they adapted to a major change","The subjects they enjoy most","Ways to travel on a small budget","Their experiences with part-time jobs"],'A',"Büyük bir değişime nasıl uyum sağladıkları.",'gist'),
("How did Aylin start to make friends?",["By keeping in touch with her family","By spending more time in her room","By deciding to move back home","By joining a photography club"],'D',"Fotoğrafçılık kulübüne katıldı."),
("What helped Marco feel more in control?",["Taking the bus to school every day","Creating a regular daily routine","Moving back to his home village","Spending less time with other people"],'B',"Günlük rutin."),
('"Homesick" means:',["feeling tired after a long journey","feeling ill while travelling somewhere","feeling sad because you are away from home","feeling excited about living in a new place"],'C',"homesick = evden uzak olmanın üzüntüsü.",'vocab'),
("What do both students agree about?",["It is better to deal with problems on your own.","Having support from others can make change easier.","Moving to a new place is usually a bad idea.","Joining clubs is not helpful when things change."],'B',"İkisi de desteğin işi kolaylaştırdığını söylüyor.",'gist')],k='L',sc=LIS),
MATCH('u3-lm','Dinleme: Kim söyledi?',['Aylin','Marco'],[
("Moving to another country left me feeling homesick.",'Aylin',"Yurt dışına giden Aylin."),
("Following a daily routine gave me a stronger sense of control.",'Marco',"Rutin Marco'nun yöntemi."),
("Joining a club turned out to be a turning point for me.",'Aylin',"Fotoğraf kulübü."),
("Being too shy to ask questions made the situation more difficult.",'Marco',"Marco: in my first week I was too shy."),
("The move helped me become much more independent.",'Marco',"Marco'nun sözü.")],sc=LIS,k='L'),
])
UNIT['parts'][-1]['au']='u3-lis'
