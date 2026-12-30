# -*- coding: utf-8 -*-
# A2 Çalışma 6 (dinleme): hafta sonu / yüzme havuzu / cumartesi sabahı
D=lambda s:[tuple(x.split(': ',1)) for x in s.split(' | ')]
E=lambda e:e.replace('{','"').replace('}','"')
def Q(sc,q,right,wrong,tg,e):
    d=dict(q=q,right=right,wrong=wrong,tg=[tg],e=E(e))
    if sc:d['sc']=D(sc)
    return d
S={'lv':'A2','n':6,
'L1':dict(t='Around town',q=[
Q("M: Excuse me, is the post office next to the bank? | F: It was there before. Now the bank has got a new neighbour, a shoe shop. The post office is opposite the library, across the road.",
 'Where is the post office now?','opposite the library',['next to the bank','next to the shoe shop'],'detail','Bankanın yanında artık ayakkabıcı var: {The post office is opposite the library}.'),
Q("F: Would you like some soup, Peter? Or I can make you an egg. | M: No, thanks. I had soup at lunch, and I don't really want an egg. Is there any salad left? That's what I'd like.",
 'What would Peter like to eat?','salad',['soup','an egg'],'detail','Çorbayı öğlen içmiş, yumurta istemiyor: {Is there any salad left?}'),
Q("M: Happy birthday, Anna! Did your parents give you the camera you wanted? | F: Not yet. Maybe next year. They got me a new watch. My brother gave me a book about photos.",
 'What did Anna get from her parents?','a watch',['a camera','a book'],'detail','Fotoğraf makinesi henüz yok, kitap kardeşinden: {They got me a new watch}.'),
Q("F: Good morning. This is the city train station. The ten o'clock train to Oxby is twenty minutes late. The next train on platform two goes to the airport. We're sorry for the problem.",
 'What time will the Oxby train leave now?','at 10.20',['at 10.00','at 10.02'],'detail','On treni yirmi dakika geç: {twenty minutes late}.'),
Q("M: Which one is your new teacher? The tall woman with glasses? | F: No, that's the head teacher. Mine is short and she has long black hair. She isn't wearing glasses today.",
 'Which woman is the new teacher?','a short woman with long hair',['a tall woman with glasses','a short woman with glasses'],'detail','Uzun ve gözlüklü olan müdür: {Mine is short and she has long black hair}. Bugün gözlük takmıyor.'),
]),
'L2':dict(t='Small talk',q=[
Q("F: We can walk to the museum from here. It's only two kilometres. | M: Look at those black clouds! And I haven't got a coat. Let's wait for the number three bus.",
 'Why does the man want to take the bus?','He thinks it is going to rain.',['His feet hurt after a long walk.','The museum is too far to walk.'],'inference','Kara bulutlar var ve montu yok: {Look at those black clouds!}'),
Q("M: I made this cake for Grandma, but look, the middle has gone down. It's terrible. | F: Put some fruit and cream on top. She'll never see the hole, and it'll taste lovely.",
 'What is the woman doing?','helping him to hide a problem',['asking him to make a new cake','laughing at his bad cooking'],'purpose','Üstünü meyveyle kapatmayı öneriyor: {Put some fruit and cream on top}.'),
Q("F: Dad, can I sleep at Mia's house tonight? | M: On a school night? No, love. But she can come here on Friday, and you two can watch a film.",
 'What is true about the father?','He says no but has another idea.',['He thinks Mia is not a good friend.','He wants to watch a film tonight.'],'inference','Bu gece olmaz ama cuma Mia gelebilir: {she can come here on Friday}.'),
Q("M: Hi, it's Leo. I've got your blue jumper. You left it on the chair at my party. I can bring it to work on Monday, or do you need it before then?",
 'Why is Leo calling?','to tell someone about a jumper',['to invite someone to a party','to borrow something for work'],'purpose','Partide unutulan kazağı haber veriyor: {I\'ve got your blue jumper}.'),
Q("F: Did you enjoy your first cooking class? | M: I didn't want to go, you know. But the people were so friendly, and I made real bread! I've already paid for ten more lessons.",
 'How does the man feel about the class now?','very pleased with it',['not sure about it','sorry that he paid'],'attitude','Başta istememiş ama on ders daha almış: {I\'ve already paid for ten more lessons}.'),
]),
'L3':dict(t='A weekend with Carla',sc=D(
"M: Today I'm talking to Carla Diaz. She's a nurse at a big hospital. Carla, do you work at weekends? | "
"F: Sometimes. I work one weekend every month. The other weekends are free, and I love them. | "
"M: What time do you get up on a free Saturday? | "
"F: I don't use my alarm clock, but that doesn't help, because of my dog. He jumps on the bed at seven, so I get up and take him to the river. | "
"M: And after that? | "
"F: I have a big breakfast, and then I clean the flat. I don't like it, but I want to finish it early. | "
"M: What do you do on Saturday afternoons? | "
"F: I used to play tennis, but my knee hurts now. These days I work in my sister's garden. She's got no time for it, and I haven't got a garden. So we're both happy. | "
"M: Do you go out in the evening? | "
"F: Not often. I'm on my feet all week, so I like to stay at home. My friends come to me, and we cook together. | "
"M: And Sunday? | "
"F: On Sunday I visit my grandfather. He's ninety. He teaches me card games, and he always wins. | "
"M: Is there anything new you'd like to do at weekends? | "
"F: Yes! I want to learn to sail. There's a club on the lake, and lessons start in May."),
q=[
Q(None,'Why does Carla get up at seven on free Saturdays?','Her dog wakes her up.',['Her alarm clock rings.','She has to go to work.'],'detail','Saat çalmıyor, köpek yatağa atlıyor: {He jumps on the bed at seven}.'),
Q(None,'Why does Carla clean the flat in the morning?','to finish the job early',['because she enjoys it','because friends are coming'],'detail','Temizliği sevmiyor, erken bitirmek istiyor: {I want to finish it early}.'),
Q(None,'What does Carla do on Saturday afternoons now?','She helps in a garden.',['She plays tennis.','She works in her own garden.'],'detail','Tenisi bırakmış, kendi bahçesi yok: {I work in my sister\'s garden}.'),
Q(None,'Why doesn\'t Carla often go out in the evening?','She is tired after standing all week.',['Her friends live very far away.','She does not like cooking with others.'],'inference','Bütün hafta ayakta: {I\'m on my feet all week}.'),
Q(None,'What would Carla like to start doing?','learning to sail',['learning card games','joining a tennis club'],'detail','Yeni istediği şey yelken: {I want to learn to sail}.'),
]),
'L4':dict(t='Welcome to Greenfield Pool',sc=D(
"F: Good morning, and welcome to Greenfield Pool. My name's Ruth. Before you swim, I'll tell you a few things. The pool opens at seven every day, and it closes at nine in the evening. On Sundays we close at five. Please have a shower before you get into the water. You need a swimming cap too. If you haven't got one, you can buy one at the front desk. Your locker takes a coin, and you get it back later. Glass bottles aren't allowed near the water, but plastic ones are fine. There are lessons for children on Tuesdays and for adults on Thursdays. The small pool is warm, and it's very good for babies. When you finish, you can have a hot drink in our cafe on the second floor. Members get ten per cent off."),
notes=[
('On Sundays the pool closes at ___.','five',E('Pazar kapanış beş: {On Sundays we close at five}.'),['four','fifteen']),
('You need a swimming ___.','cap',E('Bone gerekiyor: {You need a swimming cap too}.'),['cup','cape']),
('The locker takes a ___.','coin',E('Dolap bozuk parayla: {Your locker takes a coin}.'),['card','corn']),
('No ___ bottles near the water.','glass',E('Cam şişe yasak: {Glass bottles aren\'t allowed near the water}.'),['grass','gas']),
('Adult lessons are on ___.','Thursdays',E('Yetişkin dersleri perşembe: {for adults on Thursdays}.'),['Saturdays','Wednesdays']),
]),
'L5':dict(t='Saturday morning',ins='Beş kişi cumartesi sabahları ne yaptığını anlatıyor. Her konuşmacı için sabahın en güzel yanını seç.',speakers=[
('F',"On Saturdays I go to the market with my neighbour. We don't buy much. She knows all the farmers, so we stop and chat at every table. It takes three hours, and I enjoy every minute.",
 'talking to different people',E('Az alışveriş, her tezgahta sohbet: {we stop and chat at every table}.')),
('M',"I work hard from Monday to Friday, and my boys go to their grandma's on Friday night. So on Saturday I stay in bed until eleven. No alarm, no noise, nobody asking for breakfast. Wonderful.",
 'having a long, quiet rest',E('Sessizlik ve uzun uyku: {I stay in bed until eleven}.')),
('F2',"I run in the forest early. I'm not fast, and I don't want to win anything. But it's so green there, and I can hear the birds. In town I only hear cars.",
 'being out in nature',E('Ormanın yeşili ve kuş sesleri: {I can hear the birds}.')),
('M2',"Saturday is pancake day in our house. My daughter does the eggs, and I do the rest. She makes a big mess, and we laugh a lot. She's usually busy with her phone, so this is our time.",
 'doing something with a child',E('Kızıyla birlikte geçirilen zaman: {so this is our time}.')),
('M3',"Saturday morning is when I paint old chairs in the garage. Last month I finished a little desk. When I look at something ugly on Friday and it's beautiful on Sunday, I feel really proud.",
 'seeing the result of your work',E('Çirkin eşya güzelleşince gurur duyuyor: {I feel really proud}.')),
]),
}
