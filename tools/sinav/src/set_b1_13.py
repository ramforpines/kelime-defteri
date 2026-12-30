# -*- coding: utf-8 -*-
# B1 Çalışma 13 · dinleme: yetişkinken müzik aleti, park gönüllüleri, para biriktirme
def q(sc,qu,right,wrong,tg,e):
    d=dict(q=qu,right=right,wrong=wrong,tg=[tg],e=e)
    if sc:d['sc']=sc
    return d

S={'lv':'B1','n':13,
'L1':dict(t='Daily life',q=[
 q([('F',"Are you going to the gym after work?"),('M',"Not tonight. I promised to help Nina move her sofa, but she's just sent a message to say her brother's done it. So I think I'll finally get my hair cut. The place on the corner is open until eight.")],
   'What is the man going to do this evening?','have a haircut',['go to the gym','move a sofa'],'inference','Spora gitmiyor, koltuk işi halledilmiş: "I\'ll finally get my hair cut".'),
 q([('M2',"Where did you find your keys in the end?"),('F2',"You won't believe it. I emptied my handbag and searched the car. I even looked in the fridge, because I did that once. They were in the front door, on the outside, all night!")],
   'Where were the keys?','in the door',['in her bag','in the fridge'],'detail','Çanta, araba, buzdolabı değil: "They were in the front door".'),
 q([('M3',"This is a message for Mrs Novak from the garage. Your car's ready. We've changed the two front tyres, as we agreed. We also noticed that one of your lights wasn't working, so we fixed that for free. The brakes are fine, by the way.")],
   'What did the garage do without charging?','repaired a light',['changed the tyres','checked the engine'],'detail','Far bedavaya yapılmış: "so we fixed that for free".'),
 q([('F',"Shall we take Aunt Rosa some flowers when we visit her in hospital?"),('M',"I rang the ward, and they don't allow flowers there. Chocolates aren't a good idea either, with her diet. She did say she was bored, so let's pick up a couple of magazines on the way.")],
   'What will they take to the hospital?','magazines',['flowers','chocolates'],'detail','Çiçek yasak, çikolata diyetine uygun değil: "a couple of magazines".'),
 q([('F3',"Listen, everyone, there's a change to tomorrow's school trip. We're still going to the castle, and the coach will still leave at half past eight. However, the café there is closed for repairs, so each of you must bring a packed lunch.")],
   'What is different about the trip now?','Pupils must take their own food.',['The coach is leaving earlier.','They are visiting another place.'],'inference','Yer ve saat aynı, kafe kapalı: "each of you must bring a packed lunch".'),
]),
'L2':dict(t='Feelings and reasons',q=[
 q([('M',"Did you watch the last part of that detective series?"),('F',"I did, and I'm cross. Six weeks of clever clues, and then the killer turns out to be someone we'd never even seen before. How was anybody supposed to guess that? My husband thought it was great, of course.")],
   'What does the woman think of the ending?','It was unfair.',['It was too obvious.','It was very clever.'],'attitude','Hiç görülmemiş biri katil çıkmış: "How was anybody supposed to guess that".'),
 q([('F2',"Hi Sam, it's Lucy. I've got your blue jacket. You left it on the back of a chair at the party. I'm seeing Ahmed on Wednesday, and he works in your building, so I could give it to him. Let me know if that's all right.")],
   'Why is Lucy calling?','to arrange returning a jacket',['to invite Sam to a party','to ask to borrow something'],'purpose','Unutulan ceketi ulaştırmak istiyor: "I could give it to him".'),
 q([('M2',"I've got to give a speech at my sister's wedding, and I keep forgetting it."),('F3',"Don't try to learn every word. Just write three things on a small card, maybe one funny story and one thing you love about her, and talk as you normally do.")],
   'What does the woman advise the man to do?','use short notes',['learn the whole speech','ask someone else to speak'],'inference','Kelime kelime ezberlemesin, küçük karta üç madde yazsın: "write three things on a small card".'),
 q([('F',"So your son's left for university. Is the house very quiet?"),('M3',"Terribly. I thought I'd love it: no loud music and no wet towels. But yesterday I cooked enough for three by mistake, and I stood there looking at his empty chair.")],
   'How does the man feel?','lonely',['relieved','worried'],'attitude','Sessizlik hoşuna gideceğini sanmış ama oğlunu özlüyor: "looking at his empty chair".'),
 q([('M',"You're reading the instructions? You never read instructions."),('F2',"I didn't read them for the last wardrobe, and you remember what happened. The doors were upside down, and we had six screws left over. This one cost twice as much.")],
   'Why is the woman reading the instructions?','to avoid another mistake',['to find out what it cost','to look for a missing part'],'inference','Geçen dolapta talimat okumamış, hata olmuş: "I didn\'t read them for the last wardrobe".'),
]),
'L3':dict(t='Learning the cello at forty',sc=[
 ('M',"My guest, Karen Walsh, is an accountant who began learning the cello at the age of forty. Karen, what made you start?"),
 ('F',"People expect me to say I'd dreamed of it since childhood, but I hadn't. My daughter gave up her violin lessons, and I'd already paid for the whole term. The teacher said she could teach me the cello in the same hour, so I thought, why not?"),
 ('M',"What were the first months like?"),
 ('F',"Painful for everyone. The dog left the room every time. I didn't mind the noise so much, because I expected that. What surprised me was how tired my back and shoulders were. I had to learn how to sit all over again."),
 ('M',"Is it harder to learn as an adult?"),
 ('F',"In some ways. Children don't worry about mistakes, and I worry about every one. On the other hand, nobody has to tell me to practise. I look forward to it all day, especially during busy weeks at the office."),
 ('M',"How do you find the time?"),
 ('F',"I used to plan an hour in the evening, and it never happened. Now I do twenty minutes before breakfast. The case stays open in the corner of the kitchen, so I don't have to get anything ready."),
 ('M',"Have you played for other people?"),
 ('F',"Once, at my teacher's summer concert. I was on between a boy of eight and a girl of ten, and they were both much better than me. My hands were shaking. But afterwards the boy told me I'd been very brave, which I'll never forget."),
 ('M',"What would you say to someone who's thinking about it?"),
 ('F',"Don't buy an instrument straight away. Hire one for a few months and find a patient teacher. If you still love it on a bad day, then spend the money."),
],q=[
 q(None,'Why did Karen start having lessons?','Her lessons were already paid for.',['She had wanted to since childhood.','Her daughter asked her to join in.'],'detail','Kızı bırakınca ödenmiş dersler kalmış: "I\'d already paid for the whole term".'),
 q(None,'What surprised Karen at the beginning?','how much her body ached',['how bad the sound was','how her dog behaved'],'detail','Sesi bekliyormuş; şaşırtan sırt ve omuz yorgunluğu: "how tired my back and shoulders were".'),
 q(None,'What does Karen say about practising as an adult?','She does it because she wants to.',['She worries less than children do.','She finds it boring after work.'],'attitude','Kimsenin hatırlatmasına gerek yok, gün boyu bekliyor: "nobody has to tell me to practise".'),
 q(None,'When does Karen practise now?','early in the morning',['late in the evening','during her lunch break'],'inference','Kahvaltıdan önce yirmi dakika: "twenty minutes before breakfast".'),
 q(None,'What does Karen advise new learners to do?','rent an instrument first',['buy a good instrument','play in concerts early'],'detail','Hemen satın almasınlar: "Hire one for a few months".'),
]),
'L4':dict(t='Volunteering in the park',sc=[('F',"Good morning! It's great to see so many new faces. I'm Julie, and I organise the volunteers here at Greenfield Park. We meet every Saturday at ten by the old fountain, and we usually work for about three hours. This month our main job is planting trees along the north path. In autumn we'll be cleaning the pond, but not yet, because there are baby ducks on it. You don't need any experience. We've got spades and other tools, and we'll lend you a pair of strong gloves. What you do need to bring is a bottle of water, especially on warm days. Please wear boots, as the ground near the river is still very muddy. Dogs are welcome in the park, of course, but please leave yours at home on working days. At the end of each morning, Mr Ferrari, who has a bakery across the road, brings us fresh biscuits. If you can't come one week, just send me a text. My number's on the board by the gate.")],
 notes=[
 ('Meet by the old ___','fountain','Buluşma yeri: "by the old fountain".',['mountain','station']),
 ('This month\'s job: planting ___','trees','Bu ayın işi: "planting trees along the north path".',['seeds','peas']),
 ('The group will lend you ___','gloves','Ödünç verilen: "we\'ll lend you a pair of strong gloves".',['clothes','goggles']),
 ('Bring a bottle of ___','water','Getirilecek: "a bottle of water".',['butter','juice']),
 ('Free ___ at the end','biscuits','Sabahın sonunda ikram: "brings us fresh biscuits".',['baskets','bananas']),
]),
'L5':dict(t='Saving money',ins='Beş kişi para biriktirmekten söz ediyor. Her konuşmacı için söylediğine uyan seçeneği seç.',speakers=[
 ('F',"Every coin I get in my change goes into a big glass jar by the front door. I never count it until December. Last year there was enough for all my presents, which surprised me, because each coin is worth so little.",
  'Little amounts soon add up.','Bozuk paraları kavanozda topluyor: "Every coin I get in my change".'),
 ('M',"My grandparents live in Canada, and I haven't seen them since I was twelve, when they moved there. The flight isn't cheap, so I've been working at a café on Sundays. I've got about half of what I need. Grandma's already planning the meals.",
  "I'm saving to visit my family.",'Kanada\'daki büyükanne ve büyükbaba için uçak parası: "I haven\'t seen them since I was twelve".'),
 ('F2',"I used to buy lunch near work every day. Then I added up what it cost in one month, and I was shocked. Now I cook extra at dinner and take it with me the next day in a box. It's usually nicer than anything from the shop, too.",
  'I spend less on meals.','Öğle yemeğini evden götürüyor: "take it with me the next day".'),
 ('M2',"On the day my salary arrives, the bank moves some of it to another account automatically. I don't have the card for that one, so I can't touch it easily. I've stopped noticing that the money's gone, to be honest, and the total just keeps growing.",
  'My saving happens without any effort.','Banka otomatik aktarıyor: "the bank moves some of it to another account automatically".'),
 ('M3',"When our washing machine broke, we had nothing put away, and we had to borrow from my brother. I hated asking him. Since then we've kept something back every month, just in case the fridge or the car goes next. I sleep much better.",
  'I want to be ready for surprises.','Beklenmedik arızalar için birikim: "just in case the fridge or the car goes next".'),
]),
}
