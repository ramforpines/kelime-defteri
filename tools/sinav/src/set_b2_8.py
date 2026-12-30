# -*- coding: utf-8 -*-
# B2 Çalışma 8 (dinleme): uyku ve sağlıklı yaşam / mahalle sağlık programı / bırakılan ya da edinilen alışkanlık
D=lambda s:[tuple(x.split(': ',1)) for x in s.split(' | ')]
E=lambda e:e.replace('{','"').replace('}','"')
def Q(sc,q,right,wrong,tg,e):
    d=dict(q=q,right=right,wrong=wrong,tg=[tg],e=E(e))
    if sc:d['sc']=D(sc)
    return d
S={'lv':'B2','n':8,
'L1':dict(t='Who, what and why',q=[
Q("M: So who's presenting the figures on Thursday? | F: It should've been Victor, since he put the whole thing together, but his jury service has been extended. I suggested the director, who likes that sort of thing. She said she'd only get the numbers wrong, and that as I'd checked every one of them, I was the obvious choice. I've been practising on the cat.",
 'Who will present the figures on Thursday?','the woman who checked them',['Victor, who prepared them','the director of the company'],'inference','Victor jüride, müdür istemiyor; sayıları kontrol eden kadın sunacak: {I was the obvious choice}.'),
Q("F: Attention, campers. The storm that was forecast for tonight is now expected to arrive by late afternoon. You needn't leave the site. However, please take down any large awnings, and move cars out from under the trees to the gravel area by the gate. The hall will be open all night for anyone who'd rather not sleep under canvas.",
 'What are campers asked to do?','move their cars away from the trees',['leave the site before the afternoon','spend the night inside the hall'],'detail','Siteden ayrılmak gerekmiyor, salon isteğe bağlı: {move cars out from under the trees}.'),
Q("M: Your driving test was this morning, wasn't it? | F: Don't ask. Actually, do. I'd been dreading reversing round the corner, and it was perfect. I even spotted a cyclist that the examiner hadn't. Then on the way back into the centre, I was so pleased with myself that I sailed past a stop sign. So I'll be seeing him again in June.",
 'What happened in the driving test?','The woman failed to stop at a sign.',['She nearly hit a passing cyclist.','She reversed badly round a corner.'],'inference','Geri manevra mükemmel, bisikletliyi görmüş; dur levhasını geçmiş: {I sailed past a stop sign}.'),
Q("F: Is the shelf up? | M: It was up. I found the drill, I borrowed a level from next door, and I measured twice. It looked superb. What I hadn't considered was that the wall in there isn't really a wall, it's more of a board with paint on. I put the cookery books on it and went to make a coffee. I hadn't reached the kettle.",
 'Why did the shelf fall?','The wall was too weak to hold it.',['It had not been measured properly.','The man had used the wrong drill.'],'inference','Duvar aslında boyalı bir levhaymış: {it\'s more of a board with paint on}.'),
Q("M: We've got your table for eight o'clock, madam, but I'm afraid the terrace is being used for a private party. | F: Oh. It's my parents' anniversary, and they had their first meal together out there. | M: In that case, come at seven. The party doesn't start until half past eight, and I can put you at the corner table with time to have your main course.",
 'What will the woman probably do?','bring her parents an hour earlier',['move the dinner to another evening','book a table inside for eight'],'inference','Teras anne babası için önemli; yedide gelirlerse oturabilirler: {come at seven}.'),
]),
'L2':dict(t='Between friends and neighbours',q=[
Q("F: I can't decide whether to tell Ana her soup was far too salty. She's cooking it for twelve people on Saturday. | M: Did she ask you? | F: She asked if I liked it. I said it was lovely. | M: Then ring and ask for the recipe. When she reads it out, you can wonder aloud about the salt. She gets to fix it, and nobody's been told anything.",
 'What does the man suggest?','raising the matter in an indirect way',['admitting that she had not told the truth','saying nothing until after the dinner'],'purpose','Tarif isteyip tuzu dolaylı yoldan sormak: {you can wonder aloud about the salt}.'),
Q("M: You're giving up the allotment? | F: Who said that? | M: There's a card on the noticeboard about your tools. | F: I'm selling the big spade and the barrow. My back's had enough of digging. I'm putting in raised beds, and frankly I can't wait. I should have done it years ago.",
 'How does the woman feel about the change?','enthusiastic about a new way of gardening',['sad to be leaving her garden behind','annoyed that people are talking about her'],'attitude','Bırakmıyor, yükseltilmiş yataklara geçiyor: {frankly I can\'t wait}.'),
Q("F: This is a reminder from Parkside Dental that Jamie is due for a check-up. We've noticed the last two appointments were cancelled. If coming during school hours is the difficulty, we now open until seven on Wednesdays. And if he's nervous, do say. We can book a first visit where nobody looks in his mouth at all.",
 'What is the purpose of the message?','to remove obstacles to attending',['to charge for missed appointments','to announce shorter opening hours'],'purpose','Saat ve korku engellerine çözüm sunuluyor: {we now open until seven on Wednesdays}.'),
Q("M: How's the new kitten? | F: Asleep, now. She was up at three attacking my feet, at four she knocked a glass off the table, and at five she sat on my face. I had a meeting at nine that I don't remember. | M: Regretting it? | F: Look at her, though. Look at those paws.",
 'What can we understand about the woman?','She is tired but very fond of the kitten.',['She is thinking of giving the kitten back.','She is worried that the kitten is unwell.'],'inference','Uykusuz kalmış ama patilerine bakıp eriyor: {Look at those paws}.'),
Q("F: Did you go to the residents' meeting? | M: Two hours on where to put the bins. | F: And? | M: And they're staying where they are. To be fair, the chairman let everyone have their say, but some people had their say four times. Somebody needs to tell him that listening and letting things go round in circles aren't the same.",
 'What is the man\'s opinion of the chairman?','He should control discussions more firmly.',['He does not let people express their views.','He made the wrong decision about the bins.'],'attitude','Herkesi dinlemiş ama tartışma dönüp durmuş: {letting things go round in circles}.'),
]),
'L3':dict(t='Why we lie awake',sc=D(
"F: With me is Dr Samuel Ortiz, who runs a sleep clinic. Dr Ortiz, people seem more worried about sleep than ever. Are we really sleeping so badly? | "
"M: Some of us are. But I also meet a lot of people who sleep reasonably well and have been persuaded that they don't. They've read that they need exactly eight hours, they get seven and a quarter, and they lie there doing sums. By the time they reach me, the sums are doing more harm than the missing minutes. | "
"F: Isn't eight hours the rule? | "
"M: It's an average that's been promoted to a rule. Needs vary. The better question is how you are during the day. If you're alert and reasonably cheerful, I'm not very interested in the number. | "
"F: What about the watches that measure it for us? | "
"M: They're decent at telling when you went to bed and got up. They're much weaker at judging what kind of sleep you had. I've had patients who woke up feeling fine, looked at their wrist, and then felt exhausted. I'm not against the things, but if checking it has become the first thing you do, I'd put it in a drawer for a fortnight. | "
"F: So what keeps people awake? | "
"M: All sorts, but one thing I see constantly is effort. Sleep is one of the few activities that gets worse the harder you try. People go to bed earlier to give themselves a better chance, then spend the extra hour awake and learn that bed is a place for worrying. It's perfectly logical behaviour, which is why it's so hard to talk anyone out of it. | "
"F: What do you tell them to do? | "
"M: Something they don't care for at first. Go to bed later, not earlier. Get up at the same time every morning, weekends included. And if you're wide awake in the night, leave the bed, sit somewhere dim and do something dull until you're drowsy. The first week is usually miserable, and I warn people, because otherwise they assume it isn't working and stop. | "
"F: Phones are usually blamed. Are you with the critics? | "
"M: Partly. The light probably matters less than we once thought. What matters is that there's always one more thing. A book has chapters that end. A phone is designed so that there's no natural place to put it down, especially when you're too tired to decide. | "
"F: Do you sleep well yourself? | "
"M: Not always, and patients find that oddly comforting. I had a poor night before coming here. The difference is that I no longer treat it as an emergency. You'll manage a day on five hours. It's believing you can't that tends to produce the next bad night."),
q=[
Q(None,'What does Dr Ortiz say about some of the people he meets?','Their sleep is better than they believe.',['They need far more sleep than others.','They refuse to admit they sleep badly.'],'detail','Uyuyan ama uyumadığına inandırılmış kişiler: {have been persuaded that they don\'t}.'),
Q(None,'How should people judge whether they sleep enough?','by how they feel during the day',['by counting the hours they get','by what their watch records'],'detail','Sayı değil gündüz hali: {how you are during the day}.'),
Q(None,'What problem does Dr Ortiz describe with trying to sleep?','It can make bed a place of anxiety.',['It leads people to get up too early.','It only affects people who go out late.'],'inference','Erken yatıp uyanık kalınca yatak kaygıyla eşleşiyor: {bed is a place for worrying}.'),
Q(None,'What is his advice to someone who is wide awake at night?','to get up and do something boring',['to stay in bed and rest quietly','to read something exciting in bed'],'detail','Yataktan çıkıp sıkıcı bir şey yapmak: {leave the bed}.'),
Q(None,'What does Dr Ortiz think about one bad night?','It is not something to be alarmed about.',['It will probably be followed by another.','It should be made up for the next day.'],'attitude','Artık acil durum gibi görmüyor: {I no longer treat it as an emergency}.'),
]),
'L4':dict(t='Healthy Streets',sc=D(
"M: Evening, all. Thanks for squeezing in. I'm Kareem, and I coordinate Healthy Streets, which is a grander name than it deserves. It's a free programme for anyone who lives in this neighbourhood, and you don't need a letter from your doctor or any particular level of fitness. Here's what's on offer this spring. On Monday mornings there's a gentle walk, which starts from the bakery and finishes there too, not by accident. On Tuesday evenings we have cooking on a budget, in the school kitchen. You take home what you make, so bring a container. Thursday is gardening at the plot behind the clinic. We've got gloves, but please wear boots. New this year is swimming for adults who never learned. Those sessions are limited to eight people, and six places have already gone. A nurse will be here on the first Saturday of every month to check blood pressure. No appointment needed; just roll up your sleeve. What we don't do is weigh anyone. People asked us not to, and we agreed. Finally, we're short of volunteers, particularly drivers who could give a lift to neighbours who can't get here. If you can spare an hour, see Lucia by the door. She has the forms, and she also has biscuits, which may help you decide. Everything we run is in the leaflet on your chair, so take it home, and do bring a neighbour who couldn't be here tonight."),
notes=[
('The Monday walk starts from the ___.','bakery',E('Yürüyüş fırından başlıyor: {starts from the bakery}.'),['library','gallery']),
('Bring a ___ to the cooking class.','container',E('Yapılanı eve götürmek için kap: {so bring a container}.'),['computer','contract']),
('Gardeners are asked to wear ___.','boots',E('Bahçede bot giyilmeli: {please wear boots}.'),['boats','suits']),
('A nurse visits on the first ___ of each month.','Saturday',E('Hemşire ayın ilk cumartesi günü: {on the first Saturday of every month}.'),['Sunday','Friday']),
('The programme especially needs ___.','drivers',E('Özellikle şoför aranıyor: {particularly drivers}.'),['divers','trainers']),
]),
'L5':dict(t='Old habits, new habits',ins='Beş kişi bir alışkanlığı bıraktığını ya da edindiğini anlatıyor. Her konuşmacı için neyin belirleyici olduğunu seç.',speakers=[
('F',"I'd promised myself a hundred times that I'd stretch in the mornings. What did it in the end was leaving the mat unrolled in front of the coffee machine. I can't get to my first cup without stepping on the thing, and once I'm standing on it, I feel silly not doing anything. It's laziness working in my favour.",
 'Changing where an object was kept did the trick.',E('Matı kahve makinesinin önüne koyması yetmiş: {leaving the mat unrolled in front of the coffee machine}.')),
('M',"I smoked for twenty years and no leaflet ever touched me. Then my daughter, who was five, was playing at being me. She took a crayon, went out to the back step, coughed, and sighed exactly the way I did. She looked so pleased with her performance. I haven't had one since that afternoon, and it wasn't even difficult.",
 'Seeing myself through someone else\'s eyes changed me.',E('Kızı onu taklit edince kendini görmüş: {playing at being me}.')),
('M2',"Swimming stuck for me, and the gym never did, for one dull reason. My neighbour goes at half past six and he hasn't got a car. So if I turn over and go back to sleep, there's a man standing on his step in the dark with a towel. I've wanted to turn over about two hundred times.",
 'Knowing somebody is relying on me keeps me going.',E('Komşusu onu beklediği için gidiyor: {there\'s a man standing on his step}.')),
('F2',"Biting my nails. Willpower lasted until lunchtime, every single time. What I finally did was carry a notebook and put a mark down whenever I caught myself, and what was going on. It was nearly always when I was waiting: for a page to load, for a bus. Once I could see that, I knew when to have something else in my hands.",
 'Noticing when it happened gave me control.',E('Ne zaman olduğunu not edince çözmüş: {nearly always when I was waiting}.')),
('F3',"I tried to read more by setting myself fifty books a year, and hated every page. In January I changed it to one page a night, which is frankly pathetic. But I can't find an excuse to skip one page, and most nights I don't stop there. I've read more since than in the previous three years.",
 'Making the goal very small was the answer.',E('Hedefi bir sayfaya indirmiş: {one page a night}.')),
]),
}
