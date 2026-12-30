# -*- coding: utf-8 -*-
# B2 Çalışma 5 (dinleme): iş ve özel hayat dengesi / paylaşımlı ofis / işi bırakma nedeni
D=lambda s:[tuple(x.split(': ',1)) for x in s.split(' | ')]
E=lambda e:e.replace('{','"').replace('}','"')
def Q(sc,q,right,wrong,tg,e):
    d=dict(q=q,right=right,wrong=wrong,tg=[tg],e=E(e))
    if sc:d['sc']=D(sc)
    return d
S={'lv':'B2','n':5,
'L1':dict(t='Arrangements and mishaps',q=[
Q("F: Did the sofa arrive? | M: The van came on Tuesday as promised, and the two men were very polite. The colour's right and there isn't a scratch on it. The trouble is that our staircase turns sharply halfway up, and however they held it, it wouldn't go round. So it's spending the week in our neighbour's garage while I find someone to take it in through the window.",
 'What was the problem with the delivery?','It could not be got up the stairs.',['The sofa was damaged on the way.','The van turned up on the wrong day.'],'detail','Gün, renk ve durum sorunsuz; merdiven dönüşünden geçmemiş: {it wouldn\'t go round}.'),
Q("M: This is an announcement for passengers on the four fifteen ferry to Harris Point. The crossing will go ahead, although the sea is rather rough. However, our cafe will stay closed, as hot drinks can't be served safely in these conditions. Cold snacks are available from the machine on the upper deck, and we apologise to anyone who was looking forward to soup.",
 'What are passengers told about this crossing?','No hot drinks will be sold on board.',['It will leave later than planned.','The upper deck will be closed.'],'detail','Sefer yapılıyor, yalnızca kafe kapalı: {hot drinks can\'t be served safely}.'),
Q("F: So how did the flat viewing go? | M: The rooms are bigger than they looked online, and I could live with the old kitchen. Even the rent is just about manageable. What put me off was that the agent kept talking over the traffic, and when she finally shut the window, we could still hear every lorry. I work nights, so I need to sleep during the day.",
 'Why has the man decided against the flat?','It would be too noisy for him.',['The rent is more than he can pay.','The kitchen needs to be replaced.'],'inference','Kira ve mutfak idare eder; gündüz uyuması gerek ve gürültü var: {we could still hear every lorry}.'),
Q("F: I was supposed to give my grandmother's recipe book back on Sunday, and I've only copied half of it. Her handwriting is so small! I thought of photographing the pages, but she says I'll never look at photos. So I've asked if I can hang on to it until her birthday next month, and she's agreed, provided I cook her something from it that evening.",
 'What has been agreed about the recipe book?','The woman can keep it for longer if she cooks.',['The woman will photograph it before Sunday.','The grandmother will copy the rest of it herself.'],'detail','Gelecek aya kadar kalabilir, şartı yemek yapması: {provided I cook her something from it}.'),
Q("M: Excuse me, I booked a bicycle for the whole weekend. | F: Yes, Mr Lowe. I'm afraid the model you chose came back yesterday with a bent wheel. I can give you an electric one for the same price, or the same model in a smaller size. | M: I'm nearly two metres tall, so I think we both know the answer. I just hope the battery lasts.",
 'What will the man probably ride this weekend?','an electric bicycle',['the model he originally chose','a smaller bicycle'],'inference','İstediği bozuk, küçük beden boyuna uymaz; pili dert ediyor: {I just hope the battery lasts}.'),
]),
'L2':dict(t='Reading between the lines',q=[
Q("M: I've rewritten the speech for my sister's wedding six times. | F: Read me the first one. | M: It's not very polished. It's mostly about the summer she taught me to swim. | F: That's the one, then. You've been sanding it down until there's nothing left of you in it. Nobody wants clever; they want to hear that it's her brother talking.",
 'What does the woman advise the man to do?','go back to his original version',['add some clever jokes to the latest one','ask his sister what she would like'],'purpose','İlk hali seçmesini söylüyor: {That\'s the one, then}.'),
Q("F: You're very quiet about the choir concert. | M: Well, we got to the end together, which I wouldn't have bet on a week ago. The high notes were a bit hopeful, and someone's phone went off. But my father, who's never sat through anything longer than a weather forecast, stayed for the whole thing and asked when the next one was.",
 'How does the man feel about the concert?','It went better than he had expected.',['It was spoiled by a ringing phone.','It was a perfect performance.'],'attitude','Kusurlar var ama beklediğinden iyi: {which I wouldn\'t have bet on a week ago}.'),
Q("F: Good morning, this is a message for the residents of Ashby Court. The lift will be repaired on Monday. We know some of you can't manage the stairs, so if you need shopping or medicine brought up that day, please put your name on the list by the post boxes before Friday. It's much easier for us to arrange help in advance than to find it at short notice.",
 'What is the main purpose of the message?','to get people who need help to sign up',['to ask for volunteers to repair the lift','to warn residents not to use the stairs'],'purpose','Merdiven çıkamayanların listeye adını yazması isteniyor: {put your name on the list}.'),
Q("M: Your plant's looking a bit sorry for itself. | F: Don't. Carla gave me that when she moved abroad, and she always asks after it. I've watered it, I've moved it, I've even talked to it. | M: Maybe it's the watering. The soil's like a wet sponge. | F: Is it? I thought the more it drooped, the more it wanted.",
 'What can we understand about the woman?','Her efforts may have been harming the plant.',['She does not really care what happens to it.','She has been forgetting to give it water.'],'inference','Sarktıkça daha çok su vermiş, toprak çamur olmuş: {The soil\'s like a wet sponge}.'),
Q("F: How are you finding the new neighbour? | M: Generous. On Monday he brought round a cake, on Wednesday some eggs, and yesterday he wanted to show me forty pictures of his chickens. I was standing there with my dinner going cold. He means well, and the eggs are superb, but I've started checking the path before I open my own front door.",
 'What is the man\'s attitude to his neighbour?','He likes him but finds him a bit much.',['He suspects him of wanting something.','He is annoyed that the gifts are poor.'],'attitude','İyi niyetli ama fazla gelmiş: {He means well}.'),
]),
'L3':dict(t='Leaving work at work',sc=D(
"F: My guest today is Martin Hale, who manages a small team of designers and has spent the last two years trying to stop working in the evenings. Martin, what made you try? | "
"M: I'd love to say it was a health scare or a row at home, but it was much smaller. My son was about eight, and he drew a picture of our family. Everyone had a face except me. I had a rectangle. He wasn't making a point; that's simply what he saw at the table. | "
"F: So you switched your phone off? | "
"M: For about three days. The trouble with a rule like that is that nothing happens to the work. It just waits, and I'd lie in bed imagining it. I was at home, but I wasn't any more present. | "
"F: What worked instead? | "
"M: Something that sounds rather dull. At half past four I write down everything that isn't finished, and next to each item, when I'll do it. Once it's on paper with a time, my head seems prepared to drop it. | "
"F: Did your team object? After all, their manager had suddenly become harder to reach. | "
"M: I expected them to. What actually happened is that they stopped sending me things at ten at night, and several told me they'd only been doing it because I did. I'd never asked anyone to. I'd just assumed that my habits were my own business. | "
"F: Some people say balance is only possible if you're senior enough to choose your hours. | "
"M: And they've got a point. I wouldn't tell someone with two jobs to take up pottery. Where I disagree is when people in my position use that argument as a reason to change nothing. If anyone can afford to leave on time, it's us, and others watch what we do. | "
"F: Do you ever break your own rule? | "
"M: Of course. Before a deadline I'll work late for a week. I don't feel guilty, provided it has an end. What wore me down before wasn't long days as such, it was that there was no day when they were over. | "
"F: And what do you do with the evenings now? | "
"M: That was the unexpected part. I thought I'd learn Italian or get fit. Mostly I cook badly and listen to my son explain things at enormous length. For a while I worried that I wasn't using the time properly, until I realised that was the office talking."),
q=[
Q(None,'What first made Martin want to change?','the way his child saw him',['a warning about his health','an argument with his family'],'detail','Sağlık ya da kavga değil, oğlunun çizdiği resim: {I had a rectangle}.'),
Q(None,'Why did switching off his phone not solve the problem?','He went on thinking about his work.',['His colleagues called at home instead.','He soon fell behind with his projects.'],'detail','İş bekliyor, o da yatakta onu düşünüyor: {I\'d lie in bed imagining it}.'),
Q(None,'What did Martin discover about his team?','They had been copying his behaviour.',['They resented being unable to reach him.','They preferred to do their work at night.'],'detail','Gece mesajı atmaları onun yüzündenmiş: {they\'d only been doing it because I did}.'),
Q(None,'What is Martin\'s view about senior staff?','They have a special duty to set an example.',['They have less freedom than people think.','They should not give advice about balance.'],'attitude','Vaktinde çıkabilecek olanlar onlar ve diğerleri onları izliyor: {others watch what we do}.'),
Q(None,'What does Martin now think about using his free time?','It does not need to achieve anything.',['It should be spent learning a new skill.','It is harder to enjoy than he had hoped.'],'inference','Zamanı verimli kullanma kaygısı ofisten kalmaymış: {that was the office talking}.'),
]),
'L4':dict(t='Welcome to The Loft',sc=D(
"F: Morning, everyone, and welcome to The Loft. I'm Dana, and I look after the building. You've all signed up for a month, so let me show you how we rub along. The front door opens with your phone from seven in the morning, and the last person out locks it by ten at night. Desks on this floor aren't reserved. Sit where you like, but please clear your things when you leave, so the next person gets an empty table. If you need quiet, go up to the library, where talking isn't allowed at all, not even in whispers. For calls there are four small booths next to the stairs. Please don't take calls in the kitchen; people go there to get away from them. Speaking of which, coffee and tea are included, but milk isn't, so label yours. On Wednesdays we have lunch together at one. Someone different cooks each week, and there's a rota on the fridge. It's how most members get to know each other, and more than one business partnership has started over a bowl of lentils. The meeting room has to be booked a day ahead, and your membership covers three hours a month. Printing is charged by the page. Lastly, if you've brought a bike, leave it in the courtyard rather than the hallway, which is our fire exit. Any questions?"),
notes=[
('Use your ___ to open the front door.','phone',E('Kapı telefonla açılıyor: {opens with your phone}.'),['foam','code']),
('No talking is permitted in the ___.','library',E('Kütüphanede konuşmak yasak: {go up to the library}.'),['laundry','gallery']),
('The call booths are beside the ___.','stairs',E('Kabinler merdivenin yanında: {next to the stairs}.'),['stores','chairs']),
('The shared lunch takes place on ___.','Wednesdays',E('Ortak öğle yemeği çarşamba: {On Wednesdays we have lunch together}.'),['Tuesdays','Mondays']),
('Bicycles should be left in the ___.','courtyard',E('Bisikletler avluya: {leave it in the courtyard}.'),['car park','cupboard']),
]),
'L5':dict(t='Time to move on',ins='Beş kişi işini neden bıraktığını ya da değiştirdiğini anlatıyor. Her konuşmacı için asıl nedeni seç.',speakers=[
('M',"People assume I left the bank over money, but the salary was fine, and so was my boss. The thing was that I'd get to Friday and struggle to say what existed because I'd been there. Now I build garden walls. I earn less and my back complains, but I walk past one and think, that wasn't there in March.",
 'wanting to see what my work produced',E('Ortaya somut bir şey koymak istiyor: {that wasn\'t there in March}.')),
('F',"I was at the hotel nine years and I was good at it. When they offered me the manager's post, everyone congratulated me, and I realised I'd have to do the same thing with more paperwork until I retired. I could already describe my fiftieth birthday. So I turned it down and applied to train as a paramedic.",
 'dreading a future that was too predictable',E('Geleceğini şimdiden görebiliyormuş: {I could already describe my fiftieth birthday}.')),
('F2',"I loved the school, and I still miss the children. But it's an hour and twenty minutes each way, and since my mother's been unwell, I need to be able to get to her at lunchtime. The new place is duller, frankly, and the children are replaced by invoices. It's also at the end of her road, so I can have lunch with her.",
 'needing to be close to a relative',E('Annesine yakın olması gerekiyor: {It\'s also at the end of her road}.')),
('M2',"It wasn't the hours, though they were long. I raised a problem with our delivery system in my second month. Everyone agreed, and nothing changed. I raised it again the next year, and the year after. In the end I noticed I'd stopped mentioning things altogether, and I didn't like the person who just shrugged. My new firm argues about everything, which suits me fine.",
 'feeling that speaking up made no difference',E('Sorunu defalarca dile getirmiş, hiçbir şey değişmemiş: {nothing changed}.')),
('F3',"I translated manuals at home for six years. It paid well and nobody bothered me, which was exactly the difficulty. Some weeks the only person I spoke to was the man who delivered parcels. I've taken a job on a museum information desk, where people ask me where the toilets are all day, and I'm delighted.",
 'missing contact with other people',E('Evde yalnız çalışmak zor gelmiş: {the only person I spoke to}.')),
]),
}
