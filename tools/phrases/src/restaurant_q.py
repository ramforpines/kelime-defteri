# Elle yazılmış kalıp soruları: Restoranda sipariş
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def N(ctx):return ctx+' What does the speaker mean?'
def _q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def _m(tr,c,w,e):return {'q':'Which phrase means “'+tr+'”?','c':c,'w':w,'e':e}
def _u(p,c,w,e):return {'q':'Which sentence uses “'+p+'” correctly?','c':c,'w':w,'e':e}
QX={}
QX["I'd like to book a table for ..."]=[
 _q("You phone a restaurant to reserve a table for your family of five on Saturday evening. What could you say?","I'd like to book a table for five on Saturday.",["Do you have a reservation for five on Saturday?","How long is the wait for five on Saturday?","We've booked a table for five on Saturday, sir."],"Önceden masa ayırtmak için 'I'd like to book a table for ...' denir; 'Do you have a reservation?' ise personelin sorusudur."),
 _m("... kişilik bir masa ayırtmak istiyorum","I'd like to book a table for ...",["Do you have a reservation?","Is this table free?","How long is the wait?"],"'Book a table' önceden masa ayırtmak demektir."),
 Q(N("Hello, I'd like to book a table for four tonight."),
   'I want to reserve places for us.',
   ['I want to buy a piece of furniture.', 'I want to read a book at a table.'],
   "'book' burada ayırtmaktır; kitap ya da masa satın almak değil.")]
QX["Have you got a table for two?"]=[
 _q("You and a friend walk into a restaurant without a booking. You speak to the host at the door. What could you say?","Good evening. Have you got a table for two?",["Good evening. Do you have a reservation for two?","Good evening. Could we have the bill for two?","Good evening. Is the service included for two?"],"Rezervasyonsuz gelen müşteri boş masa olup olmadığını sorar; rezervasyon sormak personelin işidir."),
 _m("İki kişilik boş masanız var mı?","Have you got a table for two?",["Do you have a reservation?","A table by the window, please.","How long is the wait?"],"'Have you got a table for ...?' boş masa olup olmadığını sorar."),
 Q(N('Good evening. Have you got a table for two?'),
   'Is there room for both of us?',
   ['Do you own two small tables?', 'Did you book one for us?'],
   'İki kişilik boş yer sorulur; mobilya sahipliği değil.')]
QX["Do you have a reservation?"]=[
 _q("You work as a host in a smart restaurant. Two guests come in and say they'd like to eat. You want to know if they booked. What could you say?","Good evening. Do you have a reservation?",["Good evening. Have you got a table for two?","Good evening. Could we see the menu, please?","Good evening. We've booked a table for two."],"Rezervasyonu soran taraf personeldir; diğerleri müşterinin sözleridir."),
 _m("Rezervasyonunuz var mı?","Do you have a reservation?",["We've booked a table under the name of ...","Have you got a table for two?","Is this table free?"],"Bu soru resmî biçimde personel tarafından sorulur."),
 Q(N('Good evening, sir. Do you have a reservation?'),
   'Did you book in advance?',
   ['Do you have any doubts?', 'Would you like to book for next week?'],
   "'reservation' burada rezervasyondur; çekince değil.")]
QX["A table by the window, please."]=[
 _q("The host asks where you'd like to sit. You want to enjoy the view of the sea while you eat. What could you say?","A table by the window, please.",["A table near the door, please.","A table in the corner, please.","A table by the kitchen, please."],"Manzara için pencere kenarı istenir; diğer yerler manzarayı sağlamaz."),
 _m("Pencere kenarında bir masa, lütfen.","A table by the window, please.",["Is this table free?","Do you have a reservation?","How long is the wait?"],"'By the window' pencere kenarı demektir."),
 Q(N('A table by the window, please.'),
   "We'd like to sit next to it.",
   ['Please move the table through it.', 'Please buy us a table near it.'],
   "'by' yanında demektir; 'tarafından' değil.")]
QX["Is this table free?"]=[
 _q("The restaurant is full. You see an empty table with nobody sitting there and ask a waiter nearby, pointing at it. What could you say?","Excuse me, is this table free?",["Excuse me, do you have a reservation?","Excuse me, could we have the bill?","Excuse me, is the service included?"],"Gösterilen belirli masanın boş olup olmadığı 'Is this table free?' ile sorulur."),
 _m("Bu masa boş mu?","Is this table free?",["Do you have a reservation?","A table by the window, please.","Could we see the menu, please?"],"'This table' tek bir belirli masayı gösterir."),
 Q(N('Excuse me, is this table free?'),
   'Is it empty, so I can sit?',
   ['Can I have it without paying?', 'Are you giving it away today?'],
   "'free' boş demektir; ücretsiz değil.")]
QX["We've booked a table under the name of ..."]=[
 _q("You arrive at a restaurant where you made a reservation last week. The host asks if you booked. Your surname is Demir. What could you say?","Yes, we've booked a table under the name of Demir.",["Yes, I'd like to book a table for Demir.","Yes, we'd like a table by the window, Demir.","Yes, have you got a table for Demir?"],"Daha önce yapılmış rezervasyon 'We've booked a table under the name of ...' ile bildirilir."),
 _m("... adına masa ayırttık","We've booked a table under the name of ...",["I'd like to book a table for ...","Have you got a table for two?","Do you have a reservation?"],"'Under the name of' rezervasyonun kimin adına olduğunu söyler; 'I'd like to book' ise yeni rezervasyondur."),
 Q(N("We've booked a table under the name of Aydın."),
   'Our reservation is listed as Aydın.',
   ['Aydın is written below the table.', 'A person called Aydın booked it against us.'],
   "'under the name of' 'adına' demektir; masanın altı değil.")]
QX["How long is the wait?"]=[
 _q("A waiter says every table is taken. You and your friends are happy to wait, but you want to know for how long. What could you say?","How long is the wait?",["Is this table free?","Do you have a reservation?","What time do you close?"],"Bekleme süresi 'How long is the wait?' ile sorulur."),
 _m("Ne kadar beklememiz gerekir?","How long is the wait?",["Is this table free?","Do you have a reservation?","A table by the window, please."],"Bu soru bekleme süresini sorar."),
 Q(N("It's very busy. How long is the wait?"),
   'When will we be able to sit?',
   ['How heavy is it going to be, then?', 'How long have you been open?'],
   "'wait' bekleme süresidir; 'weight' (ağırlık) ile karışmasın.")]
QX["Could we see the menu, please?"]=[
 _q("You have just sat down at your table and the waiter has walked away. You want to read the list of dishes. What could you say when he returns?","Excuse me, could we see the menu, please?",["Excuse me, could we have the bill, please?","Excuse me, do you have a reservation?","Excuse me, we've been waiting a long time."],"Yemek listesini görmek için 'Could we see the menu, please?' denir."),
 _m("Menüye bakabilir miyiz, lütfen?","Could we see the menu, please?",["What do you recommend?","What's the dish of the day?","Do you have any vegetarian dishes?"],"'See the menu' yemek listesine bakmak demektir; diğerleri belirli yemek hakkında sorudur."),
 Q(N('Could we see the menu, please?'),
   'May we look at the list of food?',
   ['May we visit the kitchen, please?', "May we see today's special dish?"],
   "'menu' yemek listesidir.")]
QX["I'd like ..."]=[
 _q("A waiter asks, “Are you ready to order?” You want a cup of tea with lemon. What could you say?","Yes, I'd like a cup of tea with lemon, please.",["Yes, could we have the bill, please?","Yes, do you have a reservation, please?","Yes, I think there's a mistake, please."],"Sipariş verirken 'I'd like ...' kullanılır; diğer sözler başka işlevlere aittir."),
 _m("... istiyorum","I'd like ...",["I'm allergic to ...","Does it come with ...?","Could I pay by ...?"],"'I'd like' nazik bir istek bildirir."),
 Q(N("I'd like the chicken soup."),
   'Please bring me that.',
   ['I enjoy it in general.', 'I want to learn to cook it.'],
   "'I'd like' sipariştir; 'I like' (severim) farklıdır.")]
QX["I'll have the ..."]=[
 _q("A friend orders the grilled fish, and the waiter turns to you. You decide to order the lamb. What could you say?","Thanks. I'll have the lamb, please.",["Thanks. Could you heat the lamb up, please?","Thanks. Could we have the bill for the lamb?","Thanks. Do you have a reservation for the lamb?"],"Menüden bir yemek seçip sipariş etmek için 'I'll have the ...' kullanılır."),
 _m("... alacağım","I'll have the ...",["Could we see the menu, please?","What do you recommend?","Is the service included?"],"'I'll have the ...' verilen kararı bildirir, yani sipariştir."),
 Q(N("I'll have the steak."),
   "That's my order.",
   ['I own it already.', "I'll cook it later."],
   "Restoranda 'I'll have' sipariş verir; sahiplik ya da gelecek planı değil.")]
QX["What do you recommend?"]=[
 _q("You don't know the local food and you want the waiter to suggest a good dish. What could you say?","I don't know this food. What do you recommend?",["I don't know this food. Do you have a reservation?","I don't know this food. Could we have the bill?","I don't know this food. Is the service included?"],"Garsonun önerisini istemek için 'What do you recommend?' kullanılır."),
 _m("Ne tavsiye edersiniz?","What do you recommend?",["Does it come with ...?","Could you bring us ...?","I'll have the ..."],"'Recommend' tavsiye etmek demektir."),
 Q(N('Everything looks good. What do you recommend?'),
   'Which dish do you think I should try?',
   ['Which dish would you like me to buy you?', 'Which dish do you want to complain about?'],
   'Garsonun önerisi istenir.')]
QX["What's the dish of the day?"]=[
 _q("You want to try a special dish that the kitchen prepares only today. What could you ask the waiter?","Excuse me, what's the dish of the day?",["Excuse me, what's the bill of the day?","Excuse me, could we pay separately?","Excuse me, do you have a reservation?"],"Günün özel yemeği 'the dish of the day' ile sorulur."),
 _m("Günün yemeği nedir?","What's the dish of the day?",["What do you recommend?","Do you have any vegetarian dishes?","Could we see the menu, please?"],"'Of the day' sadece bugüne özel yemeği belirtir."),
 Q(N("What's the dish of the day?"),
   "What is today's special food?",
   ['Which plate do you use today?', 'What food is eaten in daytime?'],
   "'dish' burada yemektir; tabak değil.")]
QX["Does it come with ...?"]=[
 _q("You are about to order a steak and want to know whether a side dish is included in the price. What could you ask?","Does it come with vegetables?",["Do you take vegetables?","Could we pay by vegetables?","Is this table free for vegetables?"],"Yemeğin yanında ne geldiği 'Does it come with ...?' ile sorulur."),
 _m("... ile birlikte mi geliyor?","Does it come with ...?",["What do you recommend?","Could you bring us ...?","I'm allergic to ..."],"'Come with' yemeğin yanında servis edilmesi demektir."),
 Q(N('Does it come with chips?'),
   'Are they included with the meal?',
   ['Do they arrive before the meal?', 'Do you travel here with them?'],
   "'come with' yanında gelmek, dahil olmaktır.")]
QX["I'm allergic to ..."]=[
 _q("The waiter asks if there is any food you must avoid because it makes you ill. You react badly to eggs. What could you say?","Yes, I'm allergic to eggs.",["Yes, I'd like some eggs.","Yes, I'll have the eggs.","Yes, does it come with eggs?"],"Sağlık sorunu olan yiyecek 'I'm allergic to ...' ile belirtilir."),
 _m("... alerjim var","I'm allergic to ...",["Does it come with ...?","I'd like ...","Could I pay by ...?"],"'Allergic' alerjik demektir."),
 Q(N("Be careful with my order, please. I'm allergic to nuts."),
   'Eating them can make me ill.',
   ["I simply don't enjoy them.", "I'd like extra ones, please."],
   "'allergic' sağlık sorunudur; sevmemekten ciddidir.")]
QX["Do you have any vegetarian dishes?"]=[
 _q("You never eat meat or fish. You look at the menu and see nothing suitable. What could you ask?","I don't eat meat. Do you have any vegetarian dishes?",["I don't eat meat. Do you have any special tables?","I don't eat meat. Do you take cards?","I don't eat meat. How long is the wait?"],"Etsiz yemek seçeneği 'vegetarian dishes' ile sorulur."),
 _m("Vejetaryen yemekleriniz var mı?","Do you have any vegetarian dishes?",["What's the dish of the day?","Does it come with ...?","I'm allergic to ..."],"'Vegetarian' etsiz beslenme demektir."),
 Q(N('Do you have any vegetarian dishes?'),
   'Is there food without meat?',
   ['Are your cooks vegetarians?', 'Is there food without any milk?'],
   "'vegetarian' etsizdir; sütsüz/hayvansalsız 'vegan' olur.")]
QX["Could we have some more water, please?"]=[
 _q("The water jug on your table is empty and you are still thirsty. You stop the waiter. What could you say?","Excuse me. Could we have some more water, please?",["Excuse me. Could we have the bill, please?","Excuse me. What's the dish of the day?","Excuse me. Do you have a reservation?"],"Su istemek için 'Could we have some more water, please?' denir."),
 _m("Biraz daha su alabilir miyiz, lütfen?","Could we have some more water, please?",["Could you heat it up, please?","Could you wrap this up, please?","Is the service included?"],"'Some more water' ek su istemektir."),
 Q(N('Could we have some more water, please?'),
   'Please bring us extra.',
   ["We've had too much, thanks.", 'Is there water nearby?'],
   'Kibar bir istektir; yer sormaz.')]
QX["Excuse me, we've been waiting a long time."]=[
 _q("You ordered forty minutes ago and no food has arrived. A waiter walks past. What could you say?","Excuse me, we've been waiting a long time.",["Excuse me, we've booked under the name of Kaya.","Excuse me, this isn't what I ordered.","Excuse me, we'd like the bill and a tip."],"Yemeğin gecikmesi 'we've been waiting a long time' ile şikâyet edilir; henüz yemek gelmediği için 'this isn't what I ordered' olmaz."),
 _m("Pardon, uzun zamandır bekliyoruz.","Excuse me, we've been waiting a long time.",["Could you wrap this up, please?","Could we see the menu, please?","This isn't what I ordered."],"'Waiting a long time' uzun süre beklemektir."),
 Q(N("Excuse me, we've been waiting a long time."),
   "We're politely complaining about the delay.",
   ["We're saying sorry for arriving so late.", "We're happy to stay here as long as needed."],
   "'Excuse me' dikkat çeker ve kibar bir şikâyet başlatır; özür değildir.")]
QX["I think there's a mistake."]=[
 _q("You look at the bill and see a dessert that nobody at your table ate. What could you say to the waiter?","I think there's a mistake. We didn't have a dessert.",["It's on me. We didn't have a dessert.","Keep the change. We didn't have a dessert.","Could we see the menu? We didn't have a dessert."],"Hesapta hata varsa 'I think there's a mistake' denir."),
 _m("Sanırım bir yanlışlık var.","I think there's a mistake.",["Excuse me, we've been waiting a long time.","Could we have a word with the manager?","Could you heat it up, please?"],"'Mistake' hata/yanlışlık demektir."),
 Q(N("I think there's a mistake on our bill."),
   'Something seems to be wrong with it.',
   ["I've made an error while paying it.", 'Something is missing from our table.'],
   'Kibarca hata bildirir; suçu konuşan üstlenmiyor.')]
QX["This isn't what I ordered."]=[
 _q("The waiter puts a plate of beef in front of you, but you asked for chicken. What could you say?","Sorry, but this isn't what I ordered. I asked for chicken.",["Sorry, but it's on me. I asked for chicken.","Sorry, but can we pay separately? I asked for chicken.","Sorry, but could we see the menu? I asked for chicken."],"Yanlış yemek gelince 'This isn't what I ordered.' denir."),
 _m("Bu benim sipariş ettiğim şey değil.","This isn't what I ordered.",["Could you heat it up, please?","What do you recommend?","Does it come with ...?"],"'What I ordered' sipariş ettiğim şeydir."),
 Q(N("Sorry, this isn't what I ordered."),
   "You've brought me the wrong food.",
   ["The food isn't as good as usual.", "I haven't ordered anything yet."],
   'Yanlış yemek geldiğini söyler; kalite şikâyeti değil.')]
QX["Could you bring us ...?"]=[
 _q("Your table has no forks. You see a waiter and want to ask him for some. What could you say?","Excuse me, could you bring us some forks, please?",["Excuse me, could we have the bill, please?","Excuse me, do you have a reservation?","Excuse me, is the service included?"],"Masaya bir şey getirilmesini istemek için 'Could you bring us ...?' kullanılır."),
 _m("Bize ... getirebilir misiniz?","Could you bring us ...?",["Could you heat it up, please?","Could you wrap this up, please?","Could we see the menu, please?"],"'Bring us' bize getirmek demektir."),
 Q(N('Could you bring us some bread?'),
   'Please take some to our table.',
   ['Please take the bread off our table.', 'Are you able to bake some?'],
   "'bring' getirmektir; 'take' götürmek olur.")]
QX["Could you heat it up, please?"]=[
 _q("Your pasta went cold while you were talking. You call the waiter. What could you say?","Sorry to bother you, but could you heat it up, please?",["Sorry to bother you, but do you take cards, please?","Sorry to bother you, but is this table free, please?","Sorry to bother you, but I'd like to book a table."],"Soğuyan yemeği ısıtmak için 'Could you heat it up, please?' denir."),
 _m("Bunu ısıtabilir misiniz, lütfen?","Could you heat it up, please?",["Could you wrap this up, please?","Could you bring us ...?","This isn't what I ordered."],"'Heat up' ısıtmak demektir."),
 Q(N('My soup is cold. Could you heat it up, please?'),
   'Please make it warm again.',
   ['Please make it more spicy.', 'Please bring a fresh cold one.'],
   "'heat up' ısıtmaktır; baharat için 'hot' anlamıyla karışmasın.")]
QX["Could you wrap this up, please?"]=[
 _q("You can't finish your big pizza and want to eat the rest at home tomorrow. What could you say?","Excuse me, could you wrap this up, please?",["Excuse me, could you heat this up, please?","Excuse me, is the service included, please?","Excuse me, do you have a reservation, please?"],"Yemeği eve götürmek için paketletmek 'wrap up' ile istenir."),
 _m("Bunu paket yapabilir misiniz, lütfen?","Could you wrap this up, please?",["Could you heat it up, please?","Could you bring us ...?","Could we have a word with the manager?"],"'Wrap up' paketlemek demektir."),
 Q(N("I can't finish it. Could you wrap this up, please?"),
   'Please pack it so I can take it home.',
   ['Please hurry and end the meal now.', 'Please take it away and throw it out.'],
   "'wrap up' burada paketlemektir; 'toplantıyı bitirmek' anlamı bağlama uymaz.")]
QX["Could we have a word with the manager?"]=[
 _q("A waiter has made three mistakes and cannot fix the problem. You want to speak to the person in charge, politely. What could you say?","I'm sorry, but could we have a word with the manager?",["I'm sorry, but could we have the bill, please?","I'm sorry, but is this table free, please?","I'm sorry, but what do you recommend?"],"Sorumluyla konuşmak için resmî olarak 'Could we have a word with the manager?' denir."),
 _m("Müdürle görüşebilir miyiz?","Could we have a word with the manager?",["Excuse me, we've been waiting a long time.","I think there's a mistake.","Could we see the menu, please?"],"'Manager' müdür demektir."),
 Q(N('This is unacceptable. Could we have a word with the manager?'),
   "We'd like to speak to the person in charge.",
   ["We'd like the boss to write down one word.", "We'd like to thank the boss very briefly."],
   "'have a word with' konuşmak demektir; tek kelime değil.")]
QX["Could we have the bill, please?"]=[
 _q("You have finished dinner and want to leave. The waiter asks how everything was. What could you say after thanking him?","That was lovely, thank you. Could we have the bill, please?",["That was lovely, thank you. Do you have a reservation?","That was lovely, thank you. Could we see the menu, please?","That was lovely, thank you. Have you got a table for two?"],"Yemek bitince hesabı istemek için 'Could we have the bill, please?' denir."),
 _m("Hesabı alabilir miyiz, lütfen?","Could we have the bill, please?",["Is the service included?","Keep the change.","Do you take cards?"],"'The bill' hesaptır; diğerleri ödemeyle ilgili ama hesabı istemek değildir."),
 Q(N('Could we have the bill, please?'),
   "We're ready to pay.",
   ["We'd like a banknote.", 'May we see the food list?'],
   "'bill' hesaptır; banknot anlamı da vardır ama bağlam restoran.")]
QX["Is the service included?"]=[
 _q("The bill arrives and you can't see whether a tip has already been added. What could you ask?","Excuse me, is the service included?",["Excuse me, could we see the menu?","Excuse me, do you have a reservation?","Excuse me, what's the dish of the day?"],"Bahşişin/servisin hesaba dahil olup olmadığı 'Is the service included?' ile sorulur."),
 _m("Servis ücreti dahil mi?","Is the service included?",["Do you take cards?","Can we pay separately?","Keep the change."],"'Service' burada servis ücretidir."),
 Q(N('Is the service included?'),
   'Is the tip already in the price?',
   ['Is the waiter part of your family?', 'Is the food delivered to homes?'],
   "'service' burada servis ücretidir.")]
QX["Can we pay separately?"]=[
 _q("Four people at a table are not a group; each wants to pay for their own meal. What could you ask the waiter?","Excuse me, can we pay separately?",["Excuse me, could we have a word with the manager?","Excuse me, keep the change.","Excuse me, could we see the menu again?"],"Her kişinin ayrı ödemesi için 'Can we pay separately?' denir."),
 _m("Ayrı ayrı ödeyebilir miyiz?","Can we pay separately?",["Could I pay by ...?","Do you take cards?","Is the service included?"],"'Separately' ayrı ayrı demektir."),
 Q(N('Can we pay separately?'),
   'May each of us pay our own part?',
   ['May we pay at a later date?', 'May one of us pay for everyone?'],
   "'separately' ayrı ayrı demektir; sonra ödemek değil.")]
QX["Do you take cards?"]=[
 _q("The total is thirty pounds. You have no cash and want to know whether the restaurant accepts bank cards. What could you ask?","I haven't got any cash. Do you take cards?",["I haven't got any cash. Keep the change.","I haven't got any cash. Do you have a reservation?","I haven't got any cash. Could we see the menu again?"],"Kartın geçip geçmediği 'Do you take cards?' ile sorulur."),
 _m("Kart kabul ediyor musunuz?","Do you take cards?",["Is the service included?","Keep the change.","Can we pay separately?"],"'Take cards' kart kabul etmek demektir."),
 Q(N('Do you take cards?'),
   'Can I pay with a bank card?',
   ['Do you collect old postcards?', 'Will you carry my card for me?'],
   "'take' burada kabul etmektir.")]
QX["Could I pay by ...?"]=[
 _q("You have only a debit card in your pocket and want to pay with it. What could you say?","I've only got a debit card. Could I pay by card?",["I've only got a debit card. Keep the change.","I've only got a debit card. It's on me.","I've only got a debit card. Can we pay separately?"],"Ödeme yöntemi 'Could I pay by ...?' ile sorulur."),
 _m("... ile ödeyebilir miyim?","Could I pay by ...?",["Is the service included?","Can we pay separately?","Keep the change."],"'Pay by' ödeme yöntemini belirtir."),
 Q(N('Could I pay by credit card?'),
   'Is that way of paying possible?',
   ['Could I pay for the card itself?', 'Could you lend me some money?'],
   "'pay by' ödeme yöntemini belirtir.")]
QX["Keep the change."]=[
 _q("Your bill is 46 pounds. You give the waiter 50 pounds and want him to keep the extra. What could you say?","Here's fifty. Keep the change.",["Here's fifty. Could we have the change?","Here's fifty. Is the service included?","Here's fifty. Do you take cards?"],"Bozuk paranın alınmasını istemeyince 'Keep the change.' denir."),
 _m("Üstü kalsın.","Keep the change.",["It's on me.","Could we have the bill, please?","Can we pay separately?"],"'Change' para üstüdür."),
 Q(N("A: That's eighteen pounds. B: Here's twenty. Keep the change."),
   'You may have the extra money.',
   ["Please don't alter the order.", 'Please hold the coins for later.'],
   "'change' para üstüdür; değişiklik değil.")]
QX["It's on me."]=[
 _q("Your friend helped you move. You take him to dinner as a thank-you and want to pay for everything. What could you say?","Please, it's my treat. It's on me.",["Please, it's my treat. Let's split the bill.","Please, it's my treat. Can we pay separately?","Please, it's my treat. Is the service included?"],"Hesabı karşılamak için 'It's on me.' denir."),
 _m("Hesap benden.","It's on me.",["Keep the change.","Do you take cards?","Is the service included?"],"'On me' masrafı ben karşılıyorum demektir."),
 Q(N("Put your wallet away. It's on me."),
   "I'm going to pay for this.",
   ['The food has fallen on my clothes.', "It's my turn to choose the food."],
   "'It's on me' hesap benden demektir; üstüme döküldü değil.")]
QX["Let's split the bill."]=[
 _q("Two colleagues have had lunch together and each wants to pay half. What could one say?","Let's split the bill. Fifty-fifty?",["It's on me, so we'll pay fifty-fifty.","Keep the change, so we'll pay fifty-fifty.","Could we have a word with the manager? Fifty-fifty?"],"Hesabı eşit paylaşmak için 'Let's split the bill.' denir."),
 _m("Hesabı bölüşelim.","Let's split the bill.",["It's on me.","Keep the change.","Is the service included?"],"'Split' bölüşmek demektir."),
 Q(N("Let's split the bill."),
   'We should each pay a share.',
   ['We should tear up the paper.', 'We should argue about the cost.'],
   "'split' burada bölüşmektir; yırtmak ya da kavga değil.")]
QX["I'd like to settle the bill."]=[
 _q("In a smart restaurant, you are ready to pay and want to speak politely to the waiter. What could you say?","Excuse me, I'd like to settle the bill.",["Excuse me, I'd like a table by the window.","Excuse me, we've been waiting a long time.","Excuse me, is this table free?"],"Resmî biçimde hesabı ödemek için 'I'd like to settle the bill.' denir."),
 _m("Hesabı kapatmak istiyorum.","I'd like to settle the bill.",["Can we pay separately?","Keep the change.","Is the service included?"],"'Settle the bill' hesabı ödeyip kapatmaktır."),
 Q(N("I'd like to settle the bill."),
   'I want to pay what I owe now.',
   ['I want to argue about the total.', 'I want to sit down and read it.'],
   "'settle' hesabı ödeyip kapatmaktır; yerleşmek ya da tartışmak değil.")]
