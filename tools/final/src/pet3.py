from pet import *
# ---------- DENEME 3 (Ünite 7-9) ----------
t='pet3'
EXAMS3=dict(id=t,t='PET Deneme 3 · Ünite 7–9',parts=[
R1(t,[
('sign',"CITY WALL PROJECT\nPainting is allowed on this wall only with a permit.\nApply at the town hall.","What does the notice mean?",["You need official permission before you paint here.","Painting on this wall is not allowed for anyone.","You can get free paint from the town hall."],"İzinle boyanabilir."),
('msg',"Zara, the 8 o'clock showing is sold out, so I've got two tickets for 6. Can you leave work a bit early? If not, tell me and I'll change them.\nMarcus","Marcus wants to know if Zara",["can come to the earlier showing.","has already bought the tickets.","would prefer to watch at home."],"6'ya yetişebilir mi?"),
('sign',"LIBRARY COMPUTER COURSE\nFree for adults. Beginners welcome.\nPlaces are limited — sign up at the desk.","What should people do if they want to join?",["put their names down at the desk","pay a small fee before the course","bring their own computers"],"Masada kayıt."),
('msg',"Sam, I've read your essay. The ideas are good, but parts sound like a machine wrote them. Please rewrite the ending in your own words by Monday.\nMs Delgado","What is Ms Delgado asking Sam to do?",["write the last part again himself","use an AI tool to improve the ending","send his essay before Monday"],"Sonu kendi sözleriyle yazacak."),
('sign',"SMART BINS\nThese bins tell us when they are full.\nPlease do not leave bags on the ground beside them.","What does the sign ask people not to do?",["put rubbish next to the bins","fill the bins to the top","touch the sensors on the bins"],"Kutunun yanına poşet bırakmayın.")]),
R2(t,[('Walls Alive',"A weekend course where you learn to paint large murals and then help decorate a school, with permission."),
('Retrain Online',"Evening coding lessons for adults who want to change their job. Study at your own speed."),
('Film Friends',"We watch a film on the big screen every month and then discuss it in a café."),
('Home Screen Guide',"A website that suggests new films and series on streaming services, based on your taste."),
('Think First',"A short course on using AI tools for study while checking facts and writing your own work."),
("Tomorrow's Town","Public meetings where citizens discuss cameras, sensors and privacy with city planners."),
('Gallery Tours',"Guided visits to famous paintings in the national museum, with expert speakers."),
('Office Share',"Desks by the day for freelancers who want colleagues around them.")],[
("Gül works for herself at home and misses having people around.",'Office Share',"Serbest çalışanlar için masa."),
("Hakan has lost his job and wants to learn programming in the evenings.",'Retrain Online',"Akşam kodlama dersleri."),
("Irmak is worried about being watched in her city and wants to give her opinion.",'Tomorrow\'s Town',"Gözetim ve mahremiyet toplantıları."),
("Jale loves cinema and enjoys talking about films with other people.",'Film Friends',"Büyük ekran + sohbet."),
("Kaan wants to paint on a very large scale without breaking any rules.",'Walls Alive',"İzinli mural.")]),
R3(t,"Learning at fifty","""
I drove a bus for twenty-six years, and I liked it. When the company announced that some routes would be automated, I told everyone I was too old to learn anything else. I believed it, too.
My son signed me up for a basic computer course without asking. I was angry, and I only went because he had paid. The other students seemed much quicker than me. In the second week I pressed something and lost an hour's work. I nearly walked out.
What kept me there was the teacher, who said that nobody in the room had been born knowing this. She didn't do the work for me. She waited while I found the mistake myself.
I now help to run the city's control centre, where we follow the traffic in real time. My years on the road turned out to be useful: I know where the jams start before the screens show them. I still find new software difficult. The difference is that I no longer think "difficult" means "not for me".
""",[
("How did the writer react to the news about automation?",["He thought he was unable to retrain.","He was pleased to leave his job.","He started a course immediately.","He expected to keep the same route."],"'too old to learn'",'attitude'),
("Why did he go to the course at first?",["His son had already paid for it.","The bus company required it.","He wanted to use computers.","A friend had recommended it."],"Oğlu ödediği için.",'detail'),
("What did the teacher do?",["She let him solve the problem by himself.","She finished the difficult work for him.","She moved him to a slower group.","She told him the others were weaker."],"Kendisi bulana kadar bekledi.",'detail'),
("What does he say about his past experience?",["It helps him in his new job.","It is no longer of any value.","It made the course much easier.","It is shown on the screens."],"Yol bilgisi işe yarıyor.",'inference'),
("What has changed most for him?",["his attitude to difficult things","his skill with all new software","his opinion of his old company","his interest in driving buses"],"Zor = bana göre değil diye düşünmüyor.",'attitude')]),
R4(t,"The wall on Mill Street","""
The wall behind the old market used to be covered in ugly tags. (1) ______ Then a young artist asked the owner whether she could paint it.
The owner hesitated. (2) ______ She showed him drawings and promised to include local people.
The work took three weeks. (3) ______ One older man brought her tea every afternoon.
When it was finished, the newspaper printed a photograph. (4) ______ A bakery and a small gallery have opened since then.
Not everyone is happy. (5) ______ She replies that a wall nobody looked at is now one people talk about.
""",["The city painted over them, but they always came back.","He did not want more trouble.","During that time, neighbours often stopped to watch.","Soon visitors began to arrive from other districts.","Some say the bright colours do not suit such an old area.","The artist painted the wall secretly during the night.","The market was pulled down to build a car park.","Nobody has ever visited the street since."],'ABCDE',["'them' = tags","'hesitated' → sorun istemiyor","'that time' = üç hafta","fotoğraf → ziyaretçiler","'She replies' → eleştiri"]),
R5(t,"Keeping up","Technology changes so quickly that many skills soon (1) ______ outdated. Workers therefore need to (2) ______ up with new ideas. Some (3) ______ an online course; others learn from colleagues. It is not always easy to (4) ______ time for study, especially for people who (5) ______ a long way to work. Still, those who stay (6) ______ usually find new opportunities.",[
(['become','turn','grow into','change'],"become outdated"),(['keep','stay','hold','follow'],"keep up with"),(['take','make','get into','learn'],"take a course"),(['find','catch','reach','gain'],"find time"),(['commute','travel by','transport','journey'],"commute to work"),(['flexible','elastic','soft','loose'],"stay flexible")]),
R6(t,"A post about smart cities","My city has become much smarter in (1) ______ last five years. Traffic lights change by (2) ______, and an app tells me when the bus will arrive. However, there are cameras almost (3) ______. I don't know (4) ______ can see the information. I'm not against technology, (5) ______ I think there should be clear rules. What (6) ______ you think?",[
('the',"in the last five years"),('themselves',"by themselves = kendi kendine"),('everywhere',"her yerde"),('who',"kimin görebildiği"),('but/although/though',"karşıtlık"),('do',"What do you think?")]),
L1(t,[
("Which film genre does the man want to watch tonight?","M: Not another horror film, please, I didn't sleep last week. And we saw a comedy yesterday. How about some science fiction?",["science fiction","horror","comedy"],"Bilim kurgu."),
("What is the mural going to show?","F: We first thought of the old harbour, and somebody suggested famous people. In the end the school voted for birds from our own area.",["local birds","well-known people","the old harbour"],"Yerel kuşlar."),
("How did the woman learn to cook?","F: I never went to a class, and my mother hated cooking. I taught myself from videos, one dish at a time.",["by watching videos","by going to classes","by helping her mother"],"Videolardan kendi kendine."),
("What time will the bus arrive?","M: The app said quarter past eight, but there's a delay. Now it says twenty-five to nine, so we've got time for a coffee.",["8.35","8.15","8.25"],"twenty-five to nine = 8.35"),
("What is the teacher's rule about AI?","F: You may use it to explain ideas you don't understand. You may not use it to write your assignment. And don't forget to check what it says.",["It can explain, but it must not write the work.","It can be used for writing if facts are checked.","It must not be used for any school purpose."],"Açıklama serbest, ödev yazdırma yasak."),
("Why does the man like remote work?","M: I earn about the same as before, and I actually miss my colleagues. But I've stopped spending two hours a day on the road.",["He no longer has to travel to work.","He receives a higher salary now.","He sees his colleagues more often."],"Yolda geçen zaman bitti."),
("What will the woman cancel?","F: These subscriptions cost too much. I watch the film one every weekend, and the music one every day. The sports one I haven't opened since June.",["the sports subscription","the film subscription","the music subscription"],"Haziran'dan beri açmadığı.")]),
L2(t,[
("You will hear two friends talking about a film. What did they both like?","F: The story was a bit slow.\nM: Very slow. But the sound! I felt I was inside the storm.\nF: Me too, that was amazing.",["the sound","the story","the acting"],"Ses."),
("You will hear two people discussing graffiti. What is the man's opinion?","F: So you think all street art is wrong?\nM: Not at all. If the owner agrees, great. Without that, it's damage.",["It depends on whether permission was given.","It is always a form of vandalism.","It should be allowed on any wall."],"İzne bağlı."),
("You will hear two students talking about an online course. What problem does the girl have?","M: Is the course too hard?\nF: No, and the videos are clear. I just can't make myself start when nobody's checking.",["keeping herself motivated","understanding the videos","managing the difficult work"],"Kimse kontrol etmeyince başlayamıyor."),
("You will hear two colleagues talking about robots. How does the woman feel?","M: The new robots arrive next month.\nF: I know. I won't miss lifting those boxes, but I do wonder what they'll need us for.",["glad of the help but unsure about her job","angry that robots are being bought","certain that her job is completely safe"],"Hem memnun hem kaygılı."),
("You will hear two friends talking about a series. What does the man admit?","F: Did you finish your essay?\nM: Er, no. I said one episode, and then it was four in the morning and the season was over.",["He watched too much at once.","He did not enjoy the series.","He finished his essay late."],"Binge-watch."),
("You will hear two neighbours talking about new street lamps. Why is the woman pleased?","M: Those lamps only light up when you walk past.\nF: Yes, and finally my bedroom isn't bright all night.",["Her room is darker at night.","The street is brighter than before.","Her electricity bill has fallen."],"Odası gece aydınlık değil.")]),
L3(t,"""
Lifelong Learning Week
Opens on (1) ______ morning
First talk: the future of (2) ______
Speaker: Professor (3) ______
Coding class for beginners: Room (4) ______
Price of a week ticket: £(5) ______
Bring a (6) ______ to the coding class
""",[('Monday',"salı değil pazartesi"),('work',"'the future of work'"),('Brown',"'Brown'"),('18/eighteen',"'eighteen'"),('15/fifteen',"yirmi değil on beş"),('laptop',"'laptop'")],
"""F: Good evening. Lifelong Learning Week opens on Monday morning, not Tuesday as printed in the leaflet. Our first talk is about the future of work, and it will be given by Professor Brown. After lunch there's a coding class for beginners in Room eighteen. A ticket for the whole week was going to be twenty pounds, but thanks to the city council it's now just fifteen. And please bring a laptop to the coding class, because we don't have enough."""),
L4(t,"Interview","""
F: Today I'm talking to Theo, who paints murals. Theo, how did you start?
M: At school I was always drawing, but I planned to be an engineer. Then a café owner saw my sketches and asked me to paint her wall.
F: Were you confident?
M: Terrified. A drawing can go in the bin. A wall stays there.
F: How do you choose what to paint?
M: I don't arrive with my own idea. I spend a few days talking to people in the street first.
F: What's the hardest part?
M: People think it's working high up. It's actually the weather. Rain can destroy a day's work.
F: Do you use computers?
M: Yes, to see how colours will look. But I never let a program design the picture.
F: What would you like people to feel?
M: They don't have to think it's a masterpiece. I'd just like them to feel the street is theirs.
""",[
("How did Theo begin painting walls?",["A business owner noticed his drawings.","He studied art instead of engineering.","A school asked him to decorate a room.","He painted his own café at night."],"Kafe sahibi eskizleri gördü.",'detail'),
("How did he feel about his first mural?",["frightened","confident","bored","disappointed"],"'Terrified'",'attitude'),
("What does he do before choosing a subject?",["talks to local people","draws his own ideas","studies famous murals","asks the city council"],"Sokaktakilerle konuşuyor.",'detail'),
("What does he find most difficult?",["bad weather","working high up","finding walls","mixing colours"],"Hava.",'detail'),
("What does he say about computers?",["He uses them only to help with some choices.","He lets them design most of his pictures.","He refuses to use them for any part of work.","He thinks they will soon replace painters."],"Renkleri görmek için; tasarım yok.",'inference'),
("What does he hope people will feel?",["that the place belongs to them","that he is a great artist","that street art is valuable","that they want to paint too"],"Sokağın onların olduğunu hissetmeleri.",'gist')])])
