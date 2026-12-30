# -*- coding: utf-8 -*-
# A2 Çalışma 7 (dinleme): yeni daire / kütüphane kafesi / evin en sevilen yeri
D=lambda s:[tuple(x.split(': ',1)) for x in s.split(' | ')]
E=lambda e:e.replace('{','"').replace('}','"')
def Q(sc,q,right,wrong,tg,e):
    d=dict(q=q,right=right,wrong=wrong,tg=[tg],e=E(e))
    if sc:d['sc']=D(sc)
    return d
S={'lv':'A2','n':7,
'L1':dict(t='Plans and things',q=[
Q("F: Are you flying to Rome, Marco? | M: I looked at planes, but the tickets were too expensive. My cousin offered to drive me, but his car's broken. So I'm taking the night train.",
 'How is Marco going to Rome?','by train',['by plane','by car'],'detail','Uçak pahalı, araba bozuk: {I\'m taking the night train}.'),
Q("M: Good afternoon, shoppers. We've got some good prices today. Apples and bananas are the same as usual, but all our oranges are half price until six o'clock. Come to the fruit table by the door.",
 'Which fruit is cheaper today?','oranges',['apples','bananas'],'detail','Elma ve muz aynı fiyat: {all our oranges are half price}.'),
Q("F: I need a present for Uncle Tom. A tie? | M: He never wears one. And he's already got lots of socks. Let's get him a big mug, because he broke his last week.",
 'What are they going to buy?','a mug',['a tie','some socks'],'detail','Kravat takmıyor, çorabı çok: {Let\'s get him a big mug}.'),
Q("M: Is your sister a dentist, Julia? | F: No, but she works with one. He's her husband. She answers the phone there on Mondays. The rest of the week, she drives a school bus.",
 'What is the sister\'s job on most days?','driving a school bus',['answering a dentist\'s phone','looking after people\'s teeth'],'detail','Telefona yalnız pazartesi bakıyor: {The rest of the week, she drives a school bus}.'),
Q("F: The match starts at three, doesn't it? | M: That's what the ticket says, but they've changed it because of the hot weather. It's at five now. Let's meet at half past four.",
 'What time does the match start?','at five o\'clock',['at three o\'clock','at half past four'],'detail','Üç eski saat, dört buçuk buluşma: {It\'s at five now}.'),
]),
'L2':dict(t='Feelings and ideas',q=[
Q("M: I've written to my penfriend three times since June, and she hasn't answered. | F: Maybe she's moved to a new house. Why don't you ask her brother? You've got his email.",
 'What does the woman think the man should do?','write to someone in the family',['send a fourth letter to the girl','look for a different penfriend'],'purpose','Kardeşine sormasını öneriyor: {Why don\'t you ask her brother?}'),
Q("F: Did you win the race, Harry? | M: No, I was number eight. But last year I had to stop in the middle, and this time I ran all the way to the end!",
 'How does Harry feel about the race?','happy with what he did',['sad that he did not win','angry about his place'],'attitude','Geçen yıl yarıda bırakmış, bu yıl bitirmiş: {this time I ran all the way to the end}.'),
Q("F: Hello, this is Sofia at Flat 6. The water in my kitchen won't stop running. I've tried to turn it off, but I can't. Please come quickly. The floor is already wet!",
 'Why is Sofia calling?','She needs help with a problem.',['She wants to invite a neighbour.','She has a question about her rent.'],'purpose','Mutfakta su durmuyor: {Please come quickly}.'),
Q("M: Why are you taking your umbrella? It's so sunny! | F: You said that on Saturday, and I came home completely wet. I'm not listening to you this time. I'm taking it with me.",
 'What can we understand about the woman?','She got wet because she trusted him.',['She likes to carry it against the sun.','She forgot to look out of the window.'],'inference','Cumartesi onun sözüne inanıp ıslanmış: {You said that on Saturday}.'),
Q("F: Our new neighbour's son plays the trumpet every evening. | M: Are you going to complain? | F: Well, he's only learning, and he always stops at seven. I can live with that.",
 'What does the woman think about the noise?','It is not a serious problem.',['She must complain about it.','It goes on too late at night.'],'attitude','Çocuk öğreniyor ve yedide bırakıyor: {I can live with that}.'),
]),
'L3':dict(t='A new home',sc=D(
"F: This morning I'm with Daniel Price. He moved into a new flat last month. Daniel, where did you live before? | "
"M: I lived with my parents, in a big house with a garden. My new flat is small, but it's mine. | "
"F: Why did you move? | "
"M: I got a job at a hotel by the sea. It was two hours from my parents' house, and that's too far to travel every day. | "
"F: Tell me about the flat. | "
"M: It's on the fourth floor. There's one bedroom, a living room with a little kitchen in it, and a bathroom. There isn't a lift! | "
"F: Was it hard to move your things? | "
"M: Carrying the bed up the stairs was OK, because my friends helped. The sofa was the problem. It didn't go through the door, so it's at my parents' house again. | "
"F: So where do you sit? | "
"M: On two big cushions. I'm going to buy a smaller sofa when I get my money at the end of the month. | "
"F: What do you like about your new home? | "
"M: The window in the bedroom. I can see the boats when I wake up. | "
"F: And is there anything difficult? | "
"M: Cooking. At home my mum made dinner. Now I eat a lot of eggs! | "
"F: Do you miss your family? | "
"M: A bit. But my parents are coming on Sunday, and my mum is bringing food."),
q=[
Q(None,'Why did Daniel move to a new flat?','His new job was too far away.',['His parents sold their big house.','He wanted to have a garden.'],'detail','Yeni işi iki saat uzakta: {that\'s too far to travel every day}.'),
Q(None,'What does Daniel say about his flat?','You have to use the stairs.',['It has got two bedrooms.','The kitchen is a separate room.'],'detail','Dördüncü katta ve asansör yok: {There isn\'t a lift}.'),
Q(None,'What happened to the sofa?','It went back to his parents\' house.',['His friends broke it on the stairs.','He sold it to buy a smaller one.'],'detail','Kapıdan geçmemiş: {it\'s at my parents\' house again}.'),
Q(None,'What does Daniel like about the flat?','the bedroom view',['the two big cushions','the little kitchen'],'attitude','Uyanınca tekneleri görüyor: {I can see the boats when I wake up}.'),
Q(None,'What will happen on Sunday?','His parents will visit him.',['He will cook for his mother.','He will buy a new sofa.'],'detail','Annesiyle babası geliyor, yemeği annesi getiriyor: {my parents are coming on Sunday}.'),
]),
'L4':dict(t='Our new library cafe',sc=D(
"M: Hello, everyone, and thank you for coming. I'm Paul, and I work here at the library. Today we're opening our new cafe. It's on the ground floor, where the newspapers were before. The newspapers are upstairs now. The cafe is open from Monday to Saturday, from ten until four. We've got coffee, tea and fresh juice, and Mrs Lee makes a different soup every day. You can take your library books to the tables, but please keep them away from your drinks. If you want to talk, this is the right place, because the reading room must be quiet. On Wednesday afternoons there's a story hour for children. There's also a box near the door. You can leave your old magazines in it. And this week, if you show your library card, you get a free biscuit."),
notes=[
('The newspapers are now ___.','upstairs',E('Gazeteler üst kata taşınmış: {The newspapers are upstairs now}.'),['outside','downstairs']),
('The cafe closes at ___.','four',E('Ondan dörde kadar açık: {from ten until four}.'),['five','three']),
('Mrs Lee cooks a different ___ each day.','soup',E('Her gün farklı çorba: {makes a different soup every day}.'),['soap','salad']),
('The children\'s story hour is on ___ afternoons.','Wednesday',E('Masal saati çarşamba: {On Wednesday afternoons}.'),['Tuesday','Thursday']),
('Show your library ___ for a free biscuit.','card',E('Kütüphane kartı gösterene bisküvi: {if you show your library card}.'),['car','code']),
]),
'L5':dict(t='My favourite place at home',ins='Beş kişi evde en sevdiği yeri anlatıyor. Her konuşmacı için orayı neden sevdiğini seç.',speakers=[
('F',"Mine is the big chair by the window. From there I can see the whole street. I know when the baker opens and who's got a new dog. I don't need the television!",
 'It is good for watching the street.',E('Pencereden sokağı izliyor: {From there I can see the whole street}.')),
('M',"I share a bedroom with my brother, and my sisters are very loud. So I go to the bathroom, close the door and have a long bath. Nobody can ask me anything there.",
 'It is the only quiet place.',E('Kalabalık evde tek kaçış: {Nobody can ask me anything there}.')),
('F2',"I like the kitchen table. It's old and it isn't pretty. But my children do their homework there while I cook, and they tell me all about their day. It's the best hour for me.",
 'It is where the family talks.',E('Çocukları orada ödev yapıp gününü anlatıyor: {they tell me all about their day}.')),
('M2',"My place is the balcony. It's tiny, but I've got tomatoes, peppers and lots of herbs in pots. Every morning I look for new flowers. Last night I ate my first red tomato.",
 'It is a good place to grow things.',E('Saksıda domates, biber yetiştiriyor: {Every morning I look for new flowers}.')),
('M3',"For me it's the small room under the stairs. My wife calls it a cupboard. All my tools are there, and when something breaks, I sit inside and repair it. Yesterday it was our old radio.",
 'It is a good place to fix things.',E('Aletleri orada, bozulanları onarıyor: {sit inside and repair it}.')),
]),
}
