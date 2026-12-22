from common import *
TEXT="""
Modern life can feel incredibly hectic. Many people wake up to a long list of tasks, rush through the day, and fall into bed exhausted. Between work, study, social activities, and constant notifications, there is often very little time left to simply pause. People may feel that they always need to be doing something, even during their free time. In recent years, however, a growing number of people have decided to cut back on this fast pace. They are part of what is known as the "slow living" movement.
Slow living does not mean being lazy or doing everything slowly. Instead, it means being more mindful about how we spend our time and energy. People who choose this lifestyle try to focus on their real priorities rather than filling every moment with activity. They may think more carefully about which activities are important to them and which ones simply make their days busier. They deliberately make time to savour simple pleasures, such as cooking a meal, reading a book, or talking with a friend. For some people, this can also mean enjoying a quiet morning, taking a walk, or spending an evening without a busy schedule.
Anna, a graphic designer from Berlin, felt completely overwhelmed by her schedule two years ago. She often felt that one busy day simply followed another, leaving her with little energy for herself. "I was always tired and never happy," she explains. "So, I decided to change. I reduced my working hours and started saying no to commitments I didn't enjoy." Now she has more time to recharge and feels much healthier. She has also discovered that having more free time allows her to enjoy ordinary parts of her day that she used to overlook.
Not everyone finds it easy. Marco, a student, admits that slowing down is difficult when your phone is full of messages and your calendar is cluttered with deadlines. Like many students, he has to balance different responsibilities and often feels pressure to keep up with everything. "The idea is wonderful," he says, "but in reality, university life doesn't always allow it." Although he likes the idea of having a calmer lifestyle, he knows that changing his routine is not always simple.
Experts say that even small changes can help. Turning off your phone during meals, or spending ten minutes outside, can create a better balance. Other simple habits, such as taking short breaks or leaving some free time between activities, may also help people feel less rushed. The goal is not to completely change your lifestyle overnight. Instead, people can begin by making small adjustments to the way they use their time. In a world that never seems to stop, learning to slow down may be one of the most valuable skills of all.
"""
UNIT=dict(id='u1',t='Unit 1 · Lifestyles',
vocab=rows("""
hectic|yoğun, koşuşturmalı|My week was so hectic that I forgot to call my sister.
mindful|bilinçli, farkında|Try to be mindful of how much time you spend online.
priority|öncelik|Family and sleep are my main priorities.
deliberately|bilerek, kasten|She deliberately left her phone at home to relax.
overwhelmed|bunalmış, altında ezilmiş|I felt completely overwhelmed by all my deadlines.
cut back (on)|azaltmak, kısmak|He decided to cut back on his working hours.
clutter|dağınıklık, ıvır zıvır|Her desk was full of clutter, so she couldn't focus.
savour|tadını çıkarmak|I like to savour my coffee before work.
commitment|taahhüt, verilmiş söz, sorumluluk|Too many commitments made her tired.
recharge|enerji toplamak, şarj olmak|A weekend in nature helps me recharge.
screen time|ekran süresi|My screen time went down after I deleted two apps.
notification|bildirim|I turned off notifications so I could study.
distraction|dikkat dağıtıcı şey|My phone is my biggest distraction.
addictive|bağımlılık yapan|Social media can be very addictive.
willpower|irade gücü|I didn't have the willpower to stop scrolling.
boundary|sınır|Setting boundaries with technology helps my mood.
constantly|sürekli|He's constantly checking his messages.
disconnect|bağlantıyı kesmek, internetten uzaklaşmak|We disconnect every Sunday and go outside.
productivity|verimlilik|Fewer distractions improved my productivity.
urge|dürtü, güçlü istek|I felt an urge to check my phone during dinner.
scroll|ekranı kaydırmak|She scrolled through videos for an hour.
habit|alışkanlık|Checking your phone in bed is a common habit.
"""),
lang=[('Fikir söyleme ve tartışma',["I'd put … first because…","I think … would be harder because…","I agree/disagree because…","I think … would work because…","The main problem might be…","We could make it easier by…","This would help us … because…","I agree, but…","I'm not sure that would work for me because…"]),
('Plan sunma',["My life is hectic because…","My top priority is…","First, I will… Then, I will… Finally, I will…","This will help me recharge because…","I think this is realistic because…"])],
parts=[
GAPBOX('u1-gap','hectic · mindful · priorities · deliberately · overwhelmed · cut back · clutter · savour · commitment · recharge',"""
After a busy month, I need a holiday to ___.|recharge|enerji toplamak için tatil
My life has been really ___ since I started two jobs.|hectic|iki iş = koşuşturmalı
She ___ turned off notifications to concentrate.|deliberately|bilerek kapattı
Too many emails made him feel ___.|overwhelmed|feel overwhelmed = bunalmak
I try to ___ every bite of a good meal.|savour|her lokmanın tadını çıkarmak
We should ___ on plastic to help the planet.|cut back|cut back on = azaltmak
Health and sleep are my top ___.|priorities|top priorities = en önemli öncelikler
Being ___ means noticing the present moment.|mindful|anı fark etmek = mindful
A tidy room has less ___ and feels calmer.|clutter|toplu oda = az dağınıklık
Going to the gym three times a week is a big ___.|commitment|a big commitment = ciddi bir sorumluluk
"""),
MC('u1-read','Okuma: The Art of Slowing Down',[
("What is the main purpose of the text?",["To explain the main reasons behind the increasingly fast pace of modern life","To describe a lifestyle choice that emphasizes doing less while focusing on quality","To encourage people to give up their careers and stop working completely","To examine the differences between the lifestyles of two German cities"],'B',"Metin 'slow living' hareketini tanıtıyor: daha az ama daha nitelikli.",'gist'),
('In the text, "cut back on" is closest in meaning to:',["reduce the amount of something","increase the amount of something","completely eliminate something from your life","make greater use of something"],'A',"cut back on = miktarını azaltmak; tamamen bırakmak değil.",'vocab'),
("Why did Anna change her lifestyle?",["She was unexpectedly forced to leave her job.","She decided to start a new life after moving to Berlin.","She had become increasingly exhausted and dissatisfied with her life.","She was advised by her doctor to adopt a slower lifestyle."],'C',"\"I was always tired and never happy.\""),
("What can we understand about Marco's opinion?",["He is convinced that slow living is ultimately harmful.","He finds the concept appealing, although he struggles to put it into practice.","He has successfully transformed every aspect of his lifestyle.","He is largely indifferent to the idea and its potential benefits."],'B',"Fikri harika buluyor ama üniversite hayatı izin vermiyor.",'attitude'),
("According to experts, what can help people find balance?",["Giving up higher education and focusing on personal interests","Avoiding daily responsibilities and spending most of the day resting","Introducing manageable changes, such as having meals without using phones","Purchasing more products in order to make everyday life more convenient"],'C',"Uzmanlar küçük değişiklikleri öneriyor: yemekte telefonu kapatmak gibi.")],TEXT),
MATCH('u1-who','Kim ne diyor?',['Anna','Marco','Experts'],[
("Even small changes in our daily routines can make a real difference.",'Experts',"'even small changes can help'"),
("I stopped agreeing to things that I didn't really enjoy or find meaningful.",'Anna',"Sevmediği sorumluluklara hayır demeye başladı."),
("Slow living is an appealing idea, but it can be difficult for students to put it into practice.",'Marco',"Öğrenci olan Marco uygulamakta zorlanıyor."),
("I now feel much healthier and have more energy than I did before.",'Anna',"'feels much healthier'"),
("Turning off your phone during meals can help create a healthier balance in everyday life.",'Experts',"Uzman önerisi.")],TEXT),
WM('u1-wm',['notification','addictive','willpower','boundaries','constantly','urge','disconnect','productivity','distraction','scroll'],[
("a strong sudden wish to do something",'urge'),("limits you set to protect your time",'boundaries'),("all the time",'constantly'),("a message that appears on your phone",'notification'),("hard to stop using",'addictive'),("how much useful work you do",'productivity'),("the ability to control your actions",'willpower'),("something that stops you concentrating",'distraction'),("to stop using the internet for a while",'disconnect'),("to move through content on a screen",'scroll')]),
MC('u1-lis','Dinleme: Life Behind the Screen',[
("What is the interview mainly about?",["Choosing the right phone for everyday use","Building a healthier relationship with screens","Understanding why students fail exams","Exploring how the internet has changed over time"],'B',"Konu ekranlarla daha sağlıklı bir ilişki kurmak.",'gist'),
("How many hours a day does the average adult spend on screens?",["around three","around five","around seven","around ten"],'C',"Sunucu: 'around seven hours a day'."),
("According to Elena, what is the real problem?",["Having too many apps on our devices","Checking our phones repeatedly throughout the day","Spending too much money on new technology","Depending on a fast internet connection"],'B',"Elena: asıl sorun gün boyu tekrar tekrar bakmak."),
('"I don\'t have the willpower to stop" means Tom:',["is unsure how to change his habit","finds it difficult to control the habit","doesn't see any reason to change","has already managed to break the habit"],'B',"willpower yok = alışkanlığı kontrol etmekte zorlanıyor.",'inference'),
("What can we understand about Tom by the end?",["Changing his habits was too difficult for him.","Making one small change made a noticeable difference.","He remained unconvinced by Elena's advice.","He decided to stop using his phone completely."],'B',"Telefonu yatak odası dışında bırakınca uykusu ve verimi arttı.",'inference')],k='L',sc=SC("""
F: Welcome to Life Behind the Screen. Today we're talking about how to have a healthier relationship with our screens. Research suggests the average adult now spends around seven hours a day looking at one. With me are our expert, Elena, and Tom, a student. Elena, is the problem simply that we have too many apps?
F2: Not really. Apps are designed to keep us engaged for as long as possible, but the real problem is that we check our phones again and again throughout the day. Each check breaks our concentration.
M: That's me. I check mine constantly. I find it really hard to break the habit. I know it's bad, but I just don't have the willpower to stop.
F2: You don't need to rely on willpower alone, Tom. Try one small change. For example, leave your phone outside the bedroom at night. That can lead to much better sleep.
M: Actually, I tried that last month, after we first talked. I was surprised. I sleep better, and since I changed my screen habits I've become more productive.
F2: That's great. And you don't have to cut out screens completely. The ultimate goal is to find a healthier balance.
""")),
MATCH('u1-lm','Dinleme: Kim söyledi?',['Elena','Tom'],[
("Apps are designed to keep us engaged for as long as possible.",'Elena',"Uzman Elena söylüyor."),
("I find it difficult to break the habit of checking my phone.",'Tom',"Tom kendi alışkanlığından bahsediyor."),
("Leaving your phone outside the bedroom can lead to better sleep.",'Elena',"Elena'nın önerisi."),
("Since I changed my screen habits, I've become more productive.",'Tom',"Tom sonucu anlatıyor."),
("You don't have to cut out screens completely — the ultimate goal is to find a healthier balance.",'Elena',"Elena'nın kapanış sözü.")],sc=None,k='L'),
])
UNIT['parts'][-1]['sc']=UNIT['parts'][-2]['sc']; UNIT['parts'][-1]['au']='u1-lis'
