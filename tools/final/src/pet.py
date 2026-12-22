# PET (B1 Preliminary 2020) biçiminde 3 deneme: okuma 6 bölüm (32), dinleme 4 bölüm (25). Doğru şık hep ilk yazılır; build.py karıştırır.
from common import *
def R1(t,qs):  # (tür 'sign'|'msg', metin, soru, [doğru, y1, y2], açıklama)
    return P(t+'-r1','Okuma 1 · Kısa metinler','mc',ins='Metni oku ve ne anlattığını en iyi veren seçeneği bul.',q=[dict(id=t+'-r1-%d'%i,x=x,xs=s,q=q,o=o,a=0,tg=['purpose'],e=e) for i,(s,x,q,o,e) in enumerate(qs,1)])
def R2(t,texts,qs):  # texts: (ad, metin), qs: (kişi, doğru ad, açıklama)
    names=[n for n,_ in texts]
    d=MATCH(t+'-r2','Okuma 2 · Eşleştirme',names,qs,ins='Her kişiye en uygun seçeneği bul. Üç seçenek fazladır.')
    d['nm']='Okuma 2 · Eşleştirme'
    for o,(n,x) in zip(d['opts'],texts):o.append(x)
    return d
def R3(t,title,text,qs):
    d=MC(t+'-r3','Okuma 3 · Uzun metin',[(q,o,'A',e,g) for q,o,e,g in qs],text,ins='Metni oku, soruları cevapla.');d['title']=title;return d
def R4(t,title,text,opts,ans,es):
    d=SENT(t+'-r4',text,opts,ans,es);d.update(t='Okuma 4 · Cümle yerleştirme',nm='Okuma 4 · Cümle yerleştirme',title=title);return d
def R5(t,title,text,qs):
    d=CLOZE(t+'-r5',text,[(o,'A',e) for o,e in qs]);d.update(t='Okuma 5 · Kelime seçme',nm='Okuma 5 · Kelime seçme',title=title);return d
def R6(t,title,text,ans):
    return P(t+'-r6','Okuma 6 · Boşluk doldurma','open',ins='Her boşluğa TEK kelime yaz.',title=title,p=paras(text),a=[a.split('/') for a,e in ans],tg=[['coherence']]*len(ans),e=[e for a,e in ans])
def L1(t,qs):  # (soru, script, [doğru, y1, y2], açıklama)
    return P(t+'-l1','Dinleme 1 · Kısa kayıtlar','mc','L','Her soru için kısa kaydı dinle.',q=[dict(id=t+'-l1-%d'%i,q=q,sc=SC(s),o=o,a=0,tg=['detail'],e=e) for i,(q,s,o,e) in enumerate(qs,1)])
def L2(t,qs):
    return P(t+'-l2','Dinleme 2 · Kısa konuşmalar','mc','L','Her konuşmayı dinle, doğru seçeneği işaretle.',q=[dict(id=t+'-l2-%d'%i,q=q,sc=SC(s),o=o,a=0,tg=['attitude'],e=e) for i,(q,s,o,e) in enumerate(qs,1)])
def L3(t,notes,ans,script):
    d=COMPL(t+'-l3',notes,ans,SC(script));d.update(t='Dinleme 3 · Not tamamlama',nm='Dinleme 3 · Not tamamlama',ins='Dinle ve her boşluğa TEK kelime ya da sayı yaz.');return d
def L4(t,title,script,qs):
    d=MC(t+'-l4','Dinleme 4 · Röportaj',[(q,o,'A',e,g) for q,o,e,g in qs],sc=SC(script),k='L',ins='Röportajı dinle, soruları cevapla.');return d
EXAMS=[]

# ---------- DENEME 1 (Ünite 1-3) ----------
t='pet1'
EXAMS.append(dict(id=t,t='PET Deneme 1 · Ünite 1–3',parts=[
R1(t,[
('sign',"LIBRARY QUIET ZONE\nPlease switch your phone to silent.\nCalls may be taken in the entrance hall.","What should you do here?",["Go to the entrance hall if you want to talk on your phone.","Leave your phone in the entrance hall before you come in.","Turn your phone off completely while you are in the building."],"Telefonlar sessize; konuşmak için giriş holü."),
('msg',"Sam,\nI can't make it to the workshop at 4 because my 3D print isn't finished.\nCan you save me some materials?\nLeila","Why has Leila written to Sam?",["to ask him to keep something for her","to invite him to see her 3D print","to tell him the workshop time has changed"],"'save me some materials' = benim için malzeme ayır."),
('sign',"MAKER FAIR\nEntry free for students with ID card.\nOthers £3. Book online by Friday.","What does the notice say?",["Students don't have to pay if they can prove who they are.","Everyone has to book online before they can get in.","Students pay £3 unless they book before Friday."],"Kimlik gösteren öğrenciye ücretsiz."),
('msg',"Hi Marco, I know you're overwhelmed with deadlines, so I've copied my history notes for you. Collect them from my desk. Don't stay up all night!\nAnna","Anna wants Marco to",["pick up some notes she has prepared for him.","lend her his notes for the history deadline.","meet her tonight to study history together."],"Notları masasından alacak."),
('sign',"GYM NOTICE\nThe Tuesday yoga class moves to Room 2 from next week.\nSame time. No need to book again.","What has changed about the class?",["the place where it is held","the day and time it starts","the way people book a place"],"Sadece oda değişti.")]),
R2(t,[('Screen-Free Saturdays',"A monthly walking group in the hills. Phones are collected at the start and returned at the end. No experience needed."),
('Young Founders Club',"Meet weekly with people who run small businesses. Learn how to price a product and find your first customers."),
('Fix It Lab',"Use 3D printers and tools to build prototypes of your own inventions. Helpers are there, but you do the work yourself."),
('Slow Kitchen',"Cook a simple meal together and eat it without hurrying. One evening a week, ideal for people with busy days."),
('Bounce Back Group',"A small, friendly group for students who have failed an exam. Talk about setbacks and make a realistic new plan."),
('New in Town',"Weekend events for people who have just moved here: city tours, games and a chance to make friends."),
('AI Art Evenings',"Try programs that generate pictures from words, and discuss whether machines can really be creative."),
('Morning Runners',"Fast training runs at 6 a.m. five days a week for runners preparing for a marathon.")],[
("Deniz has just moved to a new city, feels homesick and would like to meet people.",'New in Town',"Yeni taşınanlar için arkadaşlık etkinlikleri."),
("Ece has designed a tool for her grandfather and needs equipment to make a first version.",'Fix It Lab',"Prototip = ilk sürüm; 3D yazıcı."),
("Kerem checks his phone constantly and wants a day outdoors where he can't use it.",'Screen-Free Saturdays',"Telefonlar toplanıyor, yürüyüş."),
("Selin did badly in her exams and wants help to start again.",'Bounce Back Group',"Başarısızlık sonrası yeni plan."),
("Mert sells handmade bags and would like advice on how to make a profit.",'Young Founders Club',"Fiyatlandırma ve müşteri bulma.")]),
R3(t,"From bedroom to business","""
When I was sixteen, I broke my wrist and couldn't tie my shoes for six weeks. It was annoying rather than serious, but it made me think about people who have that problem all their lives. That summer I decided to design a shoe fastener which could be closed with one hand.
My first attempt was a disaster. It looked fine on the computer, but it broke the first time I walked in it. So did the second. After the fifth failure, I put everything in a box and told my parents I was finished. I didn't open the box for two months. What changed my mind was a message from a neighbour who had heard about my idea and asked whether she could try it for her son.
Testing it with a real user taught me more than any video. The boy didn't care how clever the design was; he cared that it was comfortable and didn't take long. I made it simpler, and it worked.
People now call me an entrepreneur, which still sounds strange. I sell about forty a month, and after paying for materials there isn't much money left. I'm not worried. I've learned that I can stay with a problem longer than I thought, and that is worth more to me than the profit.
""",[
("Why did the writer first become interested in the problem?",["Because of an injury that made an everyday task difficult.","Because a neighbour asked for help with her young son.","Because a school project required a new invention.","Because of a serious illness that lasted all summer."],"Bileği kırılınca ayakkabı bağlayamadı.",'detail'),
("What does the writer say about the early versions?",["They failed when they were actually used.","They looked wrong even on the computer.","They were too expensive to make at home.","They worked until the fifth one was tested."],"Bilgisayarda iyi, yürürken kırıldı.",'detail'),
("What made the writer start working again?",["Someone showed a practical interest in the idea.","Her parents persuaded her not to give up.","She watched videos that solved the design problem.","Two months of rest gave her a completely new idea."],"Komşunun mesajı.",'inference'),
("What did the writer learn from testing with the boy?",["Users want something that is easy and comfortable.","Users are impressed by clever and unusual designs.","Videos are as useful as testing with real people.","Children need a fastener that looks attractive."],"Zekice olması değil, rahat ve hızlı olması.",'detail'),
("How does the writer feel about the business now?",["The personal lesson matters more than the money.","She is anxious because the profit is still so small.","She is proud to be making a good living from it.","She finds it dull and wants to try something else."],"Kârdan değerli olan sabretmeyi öğrenmek.",'attitude')]),
R4(t,"My year without notifications","""
Last January I turned off every notification on my phone. (1) ______ I was constantly picking up the phone to check whether I had missed something. (2) ______ After about two weeks, however, the urge became weaker.
The biggest surprise was my evenings. (3) ______ Now I cook properly and I've started drawing again.
Not everything was easy. (4) ______ I solved this by asking them to phone me if something was really urgent.
Would I recommend it? Yes, but don't try to change everything at once. (5) ______ That is enough to show you how much time you have.
""",["At first, it made things worse rather than better.","Some days I did this more than a hundred times.","They used to disappear while I scrolled through videos.","My friends complained that I replied too slowly.","Start with one app, or one meal without your phone.","So I bought a newer phone with a much larger screen.","My teachers asked me to use my phone in every lesson.","Notifications are the most useful thing a phone can do."],'ABCDE',["'At first' → sonraki cümlede daha çok bakması","'this' = telefonu eline alması","'They' = akşamlar","'them' = arkadaşlar","'That is enough' = küçük bir başlangıç"]),
R5(t,"Bouncing back","Everyone (1) ______ a mistake sometimes. What matters is how we (2) ______ to it. Some people give (3) ______ quickly, but others see a problem as a chance to learn. They (4) ______ with stress by talking to friends and by (5) ______ on small steps. This ability, called resilience, can be (6) ______ with practice.",[
(['makes','does','has','gets'],"make a mistake"),(['respond','answer','reply','return'],"respond to = tepki vermek"),(['up','in','off','out'],"give up"),(['cope','deal','manage','face'],"cope with"),(['focusing','looking','thinking','aiming'],"focus on"),(['developed','grown up','raised','increased'],"resilience can be developed")]),
R6(t,"An email to a new student","Hi Jo,\nI'm glad you're joining us. When I arrived, I felt homesick (1) ______ about a month. Everything was different (2) ______ home. What helped me most (3) ______ joining a club. I didn't know (4) ______ there at first, but people were kind. Try not (5) ______ stay in your room. You'll soon get used (6) ______ the new routine.\nSee you soon,\nPat",[
('for',"for about a month"),('from/to/than',"different from"),('was',"What helped me was…"),('anyone/anybody',"olumsuz cümlede anyone"),('to',"try not to"),('to',"get used to")]),
L1(t,[
("What will the woman do this weekend?","F: I was going to study all weekend, but I've been so overwhelmed lately that I've changed my plans. I'm not even going to the cinema. I'm taking a long walk by the lake, without my phone.",["go for a walk without her phone","study for her exams all weekend","watch a film at the cinema"],"Ders ve sinemayı eledi; yürüyüş."),
("What did the man build first?","M: People know me for my solar charger, but that came much later. My very first invention was a box that reminded me to water plants. I tried making a lamp too, but I never finished it.",["a box that helped him water plants","a charger that used power from the sun","a lamp that switched itself on"],"'very first invention'"),
("Why was the girl late?","F: Sorry I'm late. The bus was on time, for once, and I didn't oversleep. I just started scrolling through videos at breakfast and didn't notice the clock.",["She spent too long looking at her phone.","She had to wait a long time for the bus.","She got up later than she had planned."],"Otobüs ve uyku elendi."),
("What is the man's advice?","M: You failed the test. Fine. Don't start studying again tonight, and don't compare marks with the others. First find out which questions went wrong. That's where your plan should begin.",["look at your mistakes before planning","start revising again the same evening","ask other students about their marks"],"Önce hataları bul."),
("Which subject does the speaker find most difficult to get used to?","F: University is fine. The classes are interesting and I like my roommate, so no problem there. It's the food. I still can't get used to eating dinner so early.",["the meal times","the lessons","her roommate"],"Akşam yemeğinin erken olması."),
("How much is the workshop now?","M: The maker workshop used to be eight pounds a session. They were going to raise it to ten, but after students complained, it's been reduced to six.",["six pounds","eight pounds","ten pounds"],"'reduced to six'"),
("What does the woman say about AI pictures?","F: I don't think they're ugly. Some are beautiful, actually. But when I look at them I don't feel there's a person trying to tell me something, and for me that's what art is.",["They can look good but lack a personal message.","They are unattractive and badly made.","They are better than most paintings by people."],"Güzel ama arkasında insan yok.")]),
L2(t,[
("You will hear two friends talking about a phone challenge. How does the boy feel about it now?","F: How's the no-phone-at-meals challenge?\nM: I thought it would be impossible. The first days were strange, but now I actually enjoy talking to my family.",["pleasantly surprised","still very annoyed","bored by it"],"Zor sanıyordu, hoşuna gitti."),
("You will hear two students talking about a pitch. What does the girl think the boy should improve?","M: So, what did you think of my pitch?\nF: The idea's great and you spoke clearly. But I didn't understand how the thing actually works.\nM: OK, I'll explain that.",["the explanation of how it works","the way he uses his voice","the idea for the product"],"'didn't understand how it works'"),
("You will hear a woman telling a friend about a race. Why is she pleased?","M: Did you win?\nF: Nowhere near! But after my injury I didn't think I'd ever finish a race again, and I did.",["She was able to complete it.","She came first in her group.","She ran faster than before."],"Bitirebildi."),
("You will hear two people talking about a job. What do they agree about?","F: Starting your own business sounds exciting.\nM: It does, but the money's uncertain.\nF: Very uncertain. Still, you'd learn a lot.\nM: No question about the learning.",["It would teach you many things.","It would bring a steady income.","It would be rather dull."],"İkisi de öğretici olacağında hemfikir."),
("You will hear two friends discussing a weekend. What does the man suggest?","F: I've got work, football, two parties and my cousin's visit.\nM: Do you really need both parties? Say no to one and sleep.",["refusing one of her invitations","asking her cousin not to come","giving up playing football"],"'Say no to one'"),
("You will hear a boy talking about living abroad. What was hardest at first?","F: Was the language the problem?\nM: I'd studied it, so not really. Making friends was. Everyone already had their own group.",["getting to know people","understanding the language","finding somewhere to live"],"Arkadaş edinmek.")]),
L3(t,"""
Young Makers' Day
Date: Saturday (1) ______ May
Place: the school (2) ______
Each team needs: (3) ______ members
Bring: your own (4) ______
Prize for the winners: a 3D (5) ______
Register with Mrs (6) ______
""",[('12th/12/twelfth',"'the twelfth of May'"),('library',"spor salonu değil kütüphane"),('four/4',"üç değil dört"),('laptop',"'bring your own laptop'"),('printer',"'3D printer'"),('Green',"'Mrs Green, G-R-E-E-N'")],
"""F: Listen carefully, everyone. Young Makers' Day is on Saturday the twelfth of May. Last year we used the sports hall, but this time we'll meet in the school library. Teams of three are too small, so each team needs four members. We'll provide the materials, but please bring your own laptop. The winners will get a 3D printer for their club. If you want to take part, register with Mrs Green. That's G, R, double E, N."""),
L4(t,"Interview","""
F: Today I'm talking to Arda, who started a repair club at his university. Arda, why did you start it?
M: My headphones broke and I was going to throw them away. A friend mended them in ten minutes. I thought, why don't more of us know how to do that?
F: Was it popular at once?
M: Not at all. Only three people came to the first meeting, and two were my flatmates.
F: What changed?
M: We moved from a classroom to the canteen at lunchtime. People saw us working and stopped to ask questions.
F: What do you enjoy most?
M: Fixing things is nice, but the best part is watching someone who says they're useless with tools repair something alone.
F: Any problems?
M: Money's fine, and we have enough volunteers. Finding time is the difficulty, especially during exams.
F: And your plans?
M: I don't want a bigger club. I'd like to help students at another university start their own.
""",[
("What gave Arda the idea for the club?",["seeing how easily something could be repaired","reading about clubs at other universities","needing money to buy new headphones","being asked by his flatmates to help them"],"Kulaklık 10 dakikada tamir edildi.",'detail'),
("What does he say about the first meeting?",["Very few people attended it.","It was held in the canteen.","His flatmates refused to come.","It attracted curious students."],"Sadece üç kişi.",'detail'),
("The club became popular when",["people could see what members were doing.","a teacher advertised it in a classroom.","it started offering food at lunchtime.","it moved its meetings to the evening."],"Yemekhanede çalışırken görüldüler.",'inference'),
("What does Arda enjoy most?",["seeing others gain confidence","repairing difficult objects","teaching in front of a group","collecting useful tools"],"Beceriksizim diyenin başarması.",'attitude'),
("What is difficult for the club at the moment?",["finding enough time","raising enough money","getting enough volunteers","finding a suitable room"],"Özellikle sınav döneminde zaman.",'detail'),
("What does he hope to do next?",["help a similar club start elsewhere","make his own club much bigger","open a repair business","leave the club to his friends"],"Başka üniversitede kulüp.",'detail')])]))
