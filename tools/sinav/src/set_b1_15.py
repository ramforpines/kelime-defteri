# -*- coding: utf-8 -*-
# B1 Çalışma 15 · dinleme: yeni şehirde arkadaş edinmek, müze gezisi, hafta sonu
def q(sc,qu,right,wrong,tg,e):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e)
    if sc:d['sc']=sc
    return d

S={'lv':'B1','n':15,
'L1':dict(t='Around town',q=[
 q([('F',"Which bus goes to the airport from here? Is it the number five?"),('M',"The five only goes as far as the university. You could take the eighteen, but it stops everywhere. The one you want is the forty-two. It leaves from the other side of the road.")],
   'Which bus should the woman take?','number 42',['number 5','number 18'],'inference','Beş havaalanına gitmiyor, on sekiz her yerde duruyor: "The one you want is the forty-two".'),
 q([('M2',"What did you get up to yesterday? Were you at the match?"),('F2',"I had a ticket, but I gave it to my brother. Our neighbours were picking apples, and they needed another pair of hands. I meant to study in the evening, but I fell asleep.")],
   'What did the woman do yesterday?','She picked fruit.',['She watched a match.','She studied for a test.'],'inference','Bileti kardeşine vermiş, ders çalışamadan uyumuş; komşulara elma toplamada yardım etmiş: "they needed another pair of hands".'),
 q([('F3',"Welcome aboard. In a few minutes we'll be passing through the mountains, where the internet doesn't work very well. Hot drinks are available in carriage C. Unfortunately, the toilet in carriage A is out of order, so please use the one in carriage D.")],
   'Where can passengers buy a hot drink?','in carriage C',['in carriage A','in carriage D'],'detail','Sıcak içecekler C vagonunda: "Hot drinks are available in carriage C".'),
 q([('M',"Is that a new coat?"),('F',"No, it's my old brown one. You've just never seen it clean! The scarf's new, though. Mum made it for me. I was hoping she'd make a hat to go with it, but she says hats are too difficult.")],
   'Which thing is new?','the scarf',['the coat','the hat'],'detail','Mont eski, şapka yapılmamış: "The scarf\'s new".'),
 q([('M3',"Hello, this is Victor from the flower shop. I've got your order for Friday: twenty white roses for the restaurant. I'm afraid the white ones haven't arrived. I can send yellow or pink instead. Red ones would cost more, so I haven't suggested those.")],
   'What is the problem with the order?','A colour is not available.',['The delivery will be late.','The price has gone up.'],'inference','Beyaz güller gelmemiş: "the white ones haven\'t arrived".'),
]),
'L2':dict(t='Between the lines',q=[
 q([('F',"We're looking for someone to organise the office party. You did it so well last year."),('M',"That's kind of you. I spent three weekends on it, and then people complained about the music. I'm happy to bring a cake, and I'll even wash up.")],
   'How does the man feel about organising the party?','unwilling',['excited','uncertain'],'attitude','Geçen yıl yorulmuş, yalnız kek ve bulaşık öneriyor: "I\'m happy to bring a cake".'),
 q([('F2',"Grandpa, it's Mia. I tried your soup recipe last night, and it didn't taste like yours at all. Did you leave something out when you told me? Ring me back, because I want to make it again on Saturday.")],
   'Why is Mia calling?','to check a recipe',['to invite him to dinner','to thank him for some soup'],'purpose','Çorba aynı olmamış, eksik bir şey mi var diye soruyor: "Did you leave something out".'),
 q([('M2',"My back's been aching since we moved the office."),('F3',"Have you looked at your chair? You're much taller than Omar, who had it before. If your knees are higher than your seat, that could be the reason. Change that before you spend money on anything.")],
   'What does the woman suggest the man should do?','raise the height of his chair',['buy a more expensive chair','ask Omar to swap desks'],'inference','Dizleri oturaktan yukarıdaysa sandalye alçak; para harcamadan onu ayarlamasını söylüyor: "your knees are higher than your seat".'),
 q([('F',"So you finally saw the waterfall. Was it as good as the pictures?"),('M3',"We walked for two hours to get there. It hasn't rained since April, so there was hardly any water. I've seen more coming out of our shower. The picnic was nice, though.")],
   'How did the man feel about the waterfall?','let down',['frightened','impressed'],'attitude','Neredeyse hiç su yokmuş: "there was hardly any water".'),
 q([('M',"Why are you putting your name on your lunch box? We've all got our own."),('F2',"Because twice this week mine has walked out of the fridge. I don't think anyone's stealing it. Two of us have exactly the same blue box.")],
   'What does the woman think has happened?','Someone took her lunch by mistake.',['Someone stole her food on purpose.','She left her lunch box at home.'],'inference','Çalındığını düşünmüyor, aynı kutudan iki tane var: "I don\'t think anyone\'s stealing it".'),
]),
'L3':dict(t='New in town',sc=[
 ('M',"Today I'm joined by Aisha Rahman, who moved to our city last year without knowing a single person. Aisha, how were the first few weeks?"),
 ('F',"Harder than I'd imagined. Work kept me busy during the day, and my colleagues were polite, but they all had families to go home to. Weekdays were all right, because I was usually too tired to think. It was Sundays that felt endless. I used to walk round the supermarket just to hear people talking."),
 ('M',"What did you try first?"),
 ('F',"I downloaded an app for meeting people. I chatted with lots of them, but the plans were usually cancelled at the last minute. After a month I deleted it. It may work for others, of course. My cousin met her best friend that way."),
 ('M',"So what did work?"),
 ('F',"A choir. I can't really sing, but they didn't ask for any experience. The important thing was that it met every Tuesday. If you see the same faces each week, you don't have to start from the beginning every time. You can just carry on last week's conversation."),
 ('M',"Did you make friends immediately?"),
 ('F',"No. For about six weeks I sang, said goodbye and went home. Then one evening it was pouring, and a woman called Helen offered me a lift. We sat outside my flat talking for an hour. Now we have dinner together most Fridays."),
 ('M',"Have you done anything you wouldn't have done before?"),
 ('F',"I knocked on my neighbour's door to borrow a ladder. I actually had one, but I wanted an excuse. That sounds silly, doesn't it? He invited me in to meet his wife, and now they water my plants when I'm away."),
 ('M',"What would you tell someone who's just arrived?"),
 ('F',"Say yes when people ask you, even if you're tired. And don't wait to be invited. Ask somebody for a coffee. Most people are pleased, and if they're busy, it isn't the end of the world. You can always try again the following week."),
],q=[
 q(None,'When did Aisha feel most alone?','at the weekend',['during her working day','late on weekday evenings'],'inference','Zor olan pazarlar: "It was Sundays that felt endless".'),
 q(None,'Why did Aisha stop using the app?','Meetings often did not happen.',['Nobody wrote to her on it.','It cost too much each month.'],'detail','Planlar son anda iptal oluyormuş: "cancelled at the last minute".'),
 q(None,'What was most useful about the choir?','meeting the same people regularly',['learning how to sing well','performing for large audiences'],'detail','Her hafta aynı yüzleri görmek: "it met every Tuesday".'),
 q(None,'How did her friendship with Helen begin?','Helen drove her home.',['Helen cooked her dinner.','Helen sat next to her.'],'detail','Yağmurda arabayla bırakmayı teklif etmiş: "offered me a lift".'),
 q(None,'Why did Aisha ask to borrow a ladder?','to get to know her neighbour',['to repair something at home','to replace one she had broken'],'purpose','Merdiveni varmış, bahane arıyormuş: "I wanted an excuse".'),
]),
'L4':dict(t='A museum visit',sc=[('F',"Good morning, and welcome to the City History Museum. My name's Laura, and I'll be your guide for the next ninety minutes. Before we begin, please leave large bags in the cloakroom, which is free. You're welcome to take photographs, but don't use a flash, because it can damage the old colours. We'll start on the ground floor with the boats that once carried salt up our river. Then we'll go upstairs to see a kitchen from a hundred years ago. Children are allowed to touch the pots there, but not the clock. On the second floor is our most famous object, a golden comb that a farmer found in his field. Sadly, the map room is closed this week. After the tour, you might like to visit the café in the garden. If you show your ticket, you'll get a free cup of tea. And the shop by the exit sells postcards of almost everything you've seen. There's one more thing. The stairs are rather steep, so if anyone would prefer to use the lift, it's just behind the ticket desk. Please stay together, and do ask me questions at any time. Right, follow me, please.")],
 notes=[
 ('Do not use a ___','flash','Fotoğraf çekerken yasak olan: "don\'t use a flash".',['brush','glass']),
 ('The boats once carried ___','salt','Teknelerin taşıdığı: "boats that once carried salt".',['soap','sand']),
 ('The famous object is a golden ___','comb','En ünlü eser: "a golden comb".',['coin','crown']),
 ('The ___ room is closed this week','map','Kapalı oda: "the map room is closed".',['mat','mask']),
 ('With your ticket you get free ___','tea','Biletle ikram: "a free cup of tea".',['cake','coffee']),
]),
'L5':dict(t='My kind of weekend',ins='Beş kişi hafta sonlarını anlatıyor. Her konuşmacı için hafta sonunu en iyi anlatan seçeneği seç.',speakers=[
 ('M',"People imagine I'm free on Saturdays, but the shop is busiest then, so I'm behind the counter until seven. Sunday's the only day I've got, and half of that goes on washing my clothes and ironing for Monday. By the evening I'm already thinking about work.",
  "I don't get much free time.",'Cumartesi çalışıyor, pazarın yarısı çamaşıra gidiyor: "Sunday\'s the only day I\'ve got".'),
 ('F',"I don't set an alarm, and I don't promise anything to anyone. I might read in bed or wander round the market. After a week of meetings, the best thing is not knowing what I'll be doing at three o'clock. If nothing happens at all, that's fine too.",
  'I like having no plans.','Alarm yok, söz yok: "not knowing what I\'ll be doing".'),
 ('F2',"My sisters and I take turns to cook on Sundays. There are eleven of us round the table when everyone comes, including my gran. It's noisy, and somebody always argues about the washing-up, but I wouldn't miss it for anything in the world.",
  'I spend it with my relatives.','Pazarları kalabalık aile yemeği: "My sisters and I take turns to cook".'),
 ('M2',"As soon as I finish on Friday, I put my boots in the car and head for the hills. There's no phone signal up there. I sleep in a little tent beside a stream, and on Sunday night I come back muddy, tired and completely happy.",
  'I get away into nature.','Cuma günü tepelere gidiyor, çadırda uyuyor: "head for the hills".'),
 ('F3',"I've been trying to make my own clothes since the spring. At first everything had one arm longer than the other. Last Saturday I finished a skirt that I can actually wear outside, and I was far too pleased with myself. I've already bought the cloth for the next one.",
  'I practise a new skill.','Kendi kıyafetini dikmeyi öğreniyor: "trying to make my own clothes".'),
]),
}
