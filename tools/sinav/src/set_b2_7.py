# -*- coding: utf-8 -*-
# B2 Çalışma 7 (dinleme): turizmin yerel hayata etkisi / rehberli kıyı gezisi / tatilden öğrenilenler
D=lambda s:[tuple(x.split(': ',1)) for x in s.split(' | ')]
E=lambda e:e.replace('{','"').replace('}','"')
def Q(sc,q,right,wrong,tg,e):
    d=dict(q=q,right=right,wrong=wrong,tg=[tg],e=E(e))
    if sc:d['sc']=D(sc)
    return d
S={'lv':'B2','n':7,
'L1':dict(t='Changes of plan',q=[
Q("F: Did you manage to see the doctor? | M: Eventually. The surgery rang first thing to say mine was off sick, and would I like to come next week. I didn't fancy waiting with this cough, so they offered me a nurse at eleven or a different doctor on the phone at four. I wanted someone to actually listen to my chest, so I went in before lunch.",
 'Who examined the man?','a nurse at the surgery',['his usual doctor','a doctor he spoke to by phone'],'inference','Kendi doktoru hasta, telefonla dinletemez; öğleden önce gitmiş: {a nurse at eleven}.'),
Q("F: Welcome, everyone, to this afternoon's plant sale. Before the gates open, a word about paying. The card machine has decided not to cooperate, so for the first hour at least it's cash only. If you haven't got any, don't leave. Write your name on a label, stick it on what you want, and we'll keep it by the shed until you've been to the bank.",
 'What can people without cash do?','reserve plants and pay for them later',['use the card machine by the shed','come back after the first hour is over'],'detail','Etikete ad yazıp ayırtabiliyorlar: {we\'ll keep it by the shed}.'),
Q("M: What happened to your bike? | F: Nothing, for once. It's in the hall with two perfectly good tyres. I left it there because they were digging up the whole of Mill Road on my way to work, and the signs sent cyclists on a route that goes right round the reservoir. The bus was going the same long way, so I put on some decent shoes and cut across the fields.",
 'How did the woman get to work?','She walked across the fields.',['She cycled round the reservoir.','She took a bus on a longer route.'],'inference','Bisiklet evde, otobüs de dolanıyor: {put on some decent shoes}.'),
Q("F: Have you chosen a picture for the front of the newsletter? | M: I wanted the one of the mayor cutting the ribbon, but half his face is behind a balloon. There's a sharp one of the new building, except there's nobody in it and it looks like a car park. So I've gone for the children painting the fence. It's slightly blurred, but you can tell they're having a wonderful time.",
 'Which picture will go on the front?','some children painting',['the mayor opening the building','the new building on its own'],'detail','Başkanın yüzü balonun arkasında, bina boş: {I\'ve gone for the children painting}.'),
Q("M: We're out of the blue wool, I'm afraid. I can order it, but the supplier's on holiday until the twentieth. | F: The baby's due on the eighteenth. | M: Then you've got two choices. There's a green that's very close in weight, or our other branch in Kirby had three balls of the blue on Saturday. | F: It has to be blue. My sister painted the whole room to match.",
 'What will the woman probably do?','try the shop in Kirby',['wait for the order to arrive','buy the green wool instead'],'inference','Mavi şart ve sipariş geç kalıyor: {our other branch in Kirby}.'),
]),
'L2':dict(t='Attitudes and intentions',q=[
Q("F: You've seen the new timetable, then? | M: I have. My classes now start at eight instead of nine. | F: I thought you'd be furious. | M: So did I. But the car park's empty at that hour, I'm home before the traffic, and it turns out the students are too sleepy to argue. Don't tell the head, though. I complained quite loudly, and I'd hate to disappoint her.",
 'How does the man feel about the earlier start?','He has found that it suits him.',['He is still angry with the head.','He is worried about tired students.'],'attitude','Park yeri boş, trafiğe kalmadan evde: {I\'m home before the traffic}.'),
Q("M: I'm thinking of lending Jake the money for his van. | F: Are you expecting it back? | M: Of course. He's my brother. | F: He was your brother when he borrowed your camera. Look, help him if you want to. I'd just decide now whether you could bear never seeing it again. If you couldn't, write something down that you both sign.",
 'What is the woman doing?','urging him to protect himself',['telling him to refuse his brother','suggesting he ask for the camera'],'purpose','Yardım edebilir ama geri gelmeyebileceğini düşünüp yazılı anlaşma yapmasını öneriyor: {write something down}.'),
Q("F: Hello, it's Mrs Dunn, from the flat below. I'm not ringing to complain. Well, not exactly. Your washing machine seems to be walking across the floor, and my light's swinging. I've had one do that, and if you don't stop it, it'll pull the hose off the wall and we'll both be mopping. Do give me a knock.",
 'Why does Mrs Dunn phone her neighbour?','to warn him of possible water damage',['to complain about noise late at night','to ask him to mend her kitchen light'],'purpose','Hortum kopabilir: {we\'ll both be mopping}.'),
Q("M: That was my old school friend on the phone. | F: The one who wants to meet? | M: Saturday. It's been twenty years. What if we've got nothing to say? He was so clever, and I expect he's done all sorts of things. | F: He rang you. | M: He did, didn't he? Still, maybe we'll go somewhere with a film afterwards, just in case.",
 'What can we understand about the man?','He is anxious that the meeting will be awkward.',['He would prefer not to see his friend at all.','He is jealous of what his friend has achieved.'],'inference','Konuşacak şey kalmamasından korkuyor, film yedek plan: {What if we\'ve got nothing to say?}'),
Q("F: The museum guide was very thorough, wasn't she? | M: She certainly was. I now know the date of every window. | F: You yawned during the chapel. | M: Twice. It's not that she didn't know her stuff. I just kept wishing she'd stop for half a minute and let us look at the thing she was talking about.",
 'What is the man\'s criticism of the guide?','She left visitors no time to look.',['She did not know enough about the place.','She spoke too quietly to be followed.'],'attitude','Bilgisi iyi ama hiç susmamış: {let us look at the thing}.'),
]),
'L3':dict(t='Living in a postcard',sc=D(
"M: My guest is Elena Marsh, who has run a bakery in the harbour village of Porthwell for twenty-one years. Elena, your village has become rather famous. How did that happen? | "
"F: A television drama was filmed here. It was a modest little series about a vet, and nobody expected much. I let the crew use my kitchen for their breaks, and that was the extent of my interest. The following summer there were people photographing my neighbour's front door because a character had walked through it. | "
"M: That must have been good for business. | "
"F: It was, and I won't pretend otherwise. I'd been close to shutting. That first August I took more than in the whole of the previous year, and I was able to employ two local girls who'd otherwise have left. | "
"M: But? | "
"F: But you can't buy a light bulb here any more. The hardware shop became a place selling scented candles. Then the butcher went. Each change made sense for the person making it. It's only when you add them up that you notice there's nothing left that you'd need on a wet Tuesday in February. | "
"M: Is the crowding the worst part, as people often assume? | "
"F: Not for me. A busy street in summer I can live with; it's cheerful, mostly. It's the houses. So many are let to visitors by the week that the young woman who teaches at our school lives twelve miles away, and she's on the last bus before the children's concert has finished. | "
"M: Some residents want a charge for every visitor. Do you? | "
"F: I used to think it was greedy. I've changed my mind, on one condition. If the money disappears into some general fund, it'll achieve nothing except annoy people. If it pays for homes that only residents can rent, I'd collect it myself at the top of the hill. | "
"M: And the visitors themselves? What would you ask of them? | "
"F: Nothing very grand. People worry terribly about being tourists, and they needn't. Come. We're glad. Just stay a night if you can, rather than two hours, because someone who stays eats here and talks to us. The coach that unloads for ninety minutes leaves us its litter and very little else. | "
"M: Would you ever leave? | "
"F: I've thought about it in July. Then October comes, the car parks empty, and the same eight people are arguing in my shop about the price of flour. I wouldn't swap that. There's a real village underneath the postcard that's still going, and I intend to be one of the people who keep it that way."),
q=[
Q(None,'What does Elena say about the first summer after the series?','It probably saved her business.',['It made it hard to find staff.','It was less profitable than expected.'],'detail','Kapanmanın eşiğindeymiş: {I\'d been close to shutting}.'),
Q(None,'What point does Elena make about the changes to the shops?','It is their total that does harm.',['Shop owners made foolish decisions.','Visitors have no use for everyday goods.'],'inference','Her karar tek başına mantıklı, toplamı sorun: {when you add them up}.'),
Q(None,'What does Elena consider the most serious problem?','Local workers cannot find homes nearby.',['The streets are too crowded in summer.','The buses no longer run in the evening.'],'detail','Asıl sorun evler; öğretmen uzakta oturuyor: {It\'s the houses}.'),
Q(None,'What is Elena\'s opinion of a visitor charge?','She supports it if the money is used well.',['She still thinks that it would be greedy.','She doubts that anyone would be willing to collect it.'],'attitude','Koşullu destek: para yerlilere ev olursa: {on one condition}.'),
Q(None,'What does Elena ask visitors to do?','spend longer in the village',['try not to behave like tourists','avoid coming in the summer'],'detail','Mümkünse bir gece kalın: {stay a night if you can}.'),
]),
'L4':dict(t='A walk along the cliffs',sc=D(
"F: Morning, everybody. I'm Ros, and I'll be taking you along the coast today. It's about eight kilometres, and we should be back by three. Before we set off, have a look at your feet. Sandals won't do, I'm afraid, because the path is loose in places. We start by climbing to the lighthouse, which was built after a terrible winter when seven ships were lost. It's closed to the public, but we can walk round it. From there we drop down to Smugglers' Bay. There's a story that barrels were hidden in the caves. I rather doubt it, since the caves flood twice a day, which brings me to the tide. We must cross the beach before noon, so please don't linger. If you're lucky, you'll see seals on the rocks. Please watch them from the path. They may look friendly, but they have their pups at this time of year. We'll have our picnic beside the old chapel, which has no roof but makes an excellent shelter from the wind. After lunch the route turns inland through a farm. There are cows, so anyone with a dog should keep it on a lead, and the last person through each gate closes it. Finally, my whistle. One blast means wait for me. Three means come back at once. You won't get a phone signal for most of the way, so stay where you can see someone."),
notes=[
('___ are not suitable for this walk.','Sandals',E('Sandaletle yürünmez: {Sandals won\'t do}.'),['Scandals','Saddles']),
('The first climb is up to the ___.','lighthouse',E('İlk tırmanış deniz fenerine: {climbing to the lighthouse}.'),['lifeboat','warehouse']),
('Walkers may see ___ on the rocks.','seals',E('Kayalarda fok görülebilir: {you\'ll see seals}.'),['sails','snails']),
('Lunch will be eaten next to the old ___.','chapel',E('Piknik eski şapelin yanında: {beside the old chapel}.'),['channel','castle']),
('Three blasts of the ___ mean return immediately.','whistle',E('Düdük işareti: {Finally, my whistle}.'),['missile','thistle']),
]),
'L5':dict(t='What the holiday taught me',ins='Beş kişi bir tatilden ne öğrendiklerini anlatıyor. Her konuşmacı için öğrendiği şeyi seç.',speakers=[
('M',"Two weeks in a tent with my three children. I'd packed for every disaster, and the one thing I'd forgotten was the games. For a day I panicked. Then they invented something involving pine cones with rules so complicated that I still don't follow them. I'd been organising their every free minute for years, and it turns out they never needed me to.",
 'Children can entertain themselves.',E('Oyun unutulunca çocuklar kendileri oyun icat etmiş: {they never needed me to}.')),
('F',"I'd always travelled with friends, mainly because I assumed I couldn't face a restaurant table on my own. Then my friend broke her ankle and I went to Lisbon alone. The first dinner was agony. By the fourth I had a book, a favourite waiter and no wish to discuss with anyone where we should eat.",
 'I can enjoy my own company.',E('Yalnız yemek yemekten korkarken keyif almış: {I went to Lisbon alone}.')),
('M2',"We had eleven sights listed for four days. On the second morning my wife's feet gave out, so we sat in a square and watched a man repair the same awning until lunch. I can describe that square in enormous detail. The cathedral we rushed round the day before is a complete blank. I've torn up the list for next year, and she's delighted.",
 'Seeing less can mean remembering more.',E('Tek meydanı ayrıntısıyla hatırlıyor, koşarak gezdiği katedrali hiç: {is a complete blank}.')),
('F2',"I don't speak a word of Greek, and the village bus had no timetable that I could find. An old woman drew the times on my hand, with a pen, and then missed her own errand to make sure I got on. I'd been brought up to think that bothering people was rude. Apparently some people like to be asked.",
 'Asking for help is nothing to fear.',E('İnsanları rahatsız etmek ayıp sanıyormuş: {some people like to be asked}.')),
('F3',"We went back to the island where I'd spent my childhood summers. The beach was about a third of the size I'd described to my husband, and the famous ice cream was ordinary. I was crushed for an afternoon. I think what I'd been missing all those years wasn't the island at all. It was being nine.",
 'A memory cannot be revisited like a place.',E('Özlediği ada değil, çocukluğuymuş: {It was being nine}.')),
]),
}
