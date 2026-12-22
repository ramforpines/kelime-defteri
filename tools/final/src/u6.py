from common import *
TEXT="""
We often imagine that changing the world requires great wealth, power or talent. Yet a growing body of research suggests that some of the most meaningful differences are made by ordinary people performing small, everyday acts of kindness. Whether cleaning a local park, choosing to donate unwanted clothes, or helping a stranger carry heavy bags, these actions add up — and, surprisingly, they benefit the giver just as much as the receiver.
Sofia, a nineteen-year-old student, discovered this by accident. Feeling lonely after moving to a new city, she signed up to volunteer at a centre for elderly people. She expected it to be a chore, but instead it changed her life. "I made friends, I felt useful, and for the first time in months I wasn't thinking only about my own problems," she says. Volunteering provided a selfless and fulfilling sense of purpose. Sofia still volunteers every week, encouraging others with her simple lesson: "You don't need to be rich or famous to make someone's day better. You just need to care, and to show up."
Mr Adeyemi, who runs a community charity, has watched hundreds of volunteers pass through his doors. He argues that kindness is a skill that grows with practice. "When people first arrive, many are shy and unsure," he explains. "But after a few weeks they become more confident and more generous." He believes that strong communities are built not by governments alone, but by neighbours who are willing to spare a little of their time.
Scientists who study human behaviour agree that kindness has powerful effects. Psychologists have found that helping others can reduce stress, lower feelings of loneliness, and even improve physical health. When we do something generous, the brain releases chemicals that cause a "helper's high", leaving volunteers with profound gratitude. One psychologist notes, "Kindness feels good because, throughout human history, it has helped us survive."
Critics point out that a single donated coat will not end poverty, arguing that serious problems need serious solutions from those in power. Supporters respond that small actions and big changes are not enemies, as every successful campaign began with individuals acting for a good cause. Furthermore, a single kind gesture can spread through a community like a ripple across water, touching people the original giver will never even meet. Waiting for someone else to fix the world usually means nothing changes at all.
"""
LIS=SC("""
F: Too Good to Waste. Today we look at how people are trying to cut down on food waste, because roughly a third of all the food in the world is wasted. Hannah runs a small café. Diego has created a phone app. Hannah, what do you do with food you don't sell?
F2: If we can't sell it, we donate it. A local charity collects our surplus every evening. It only takes me ten extra minutes a day. Honestly, it's such a small effort for a big result. I wish I'd started years ago.
M: My way is different. Shops and restaurants use my app to sell what's left. Customers get a surprise bag of unsold food at a much lower price than usual.
F: So will apps solve the problem?
M: No. Apps help, but most food waste comes from ordinary households, so it's our habits at home that have to change. And don't be too proud to buy ugly fruit and vegetables. They taste exactly the same.
F2: I agree. And learn to love your leftovers. Remember, best before doesn't mean dangerous after. A lot of food is still perfectly safe to eat after that date.
""")
UNIT=dict(id='u6',t='Unit 6 · Goodness',
vocab=rows("""
volunteer|gönüllü olmak; gönüllü|She volunteers at a centre for elderly people.
charity|hayır kurumu|He gives to a local charity every month.
generous|cömert|It was very generous of them to help.
donate|bağışlamak|We donated our old clothes.
community|topluluk, mahalle halkı|Strong communities are built by neighbours.
cause|amaç, dava|She supports several good causes.
selfless|özverili|Volunteering is a selfless act.
fulfilling|tatmin edici|Helping others is deeply fulfilling.
spare|ayırabilmek (zaman, para)|Can you spare an hour to help?
gratitude|minnettarlık|The families showed real gratitude.
willing|istekli, gönüllü|Volunteers must be willing to give their time.
encourage|teşvik etmek|She encourages her friends to volunteer.
waste|israf etmek; israf|Food waste is a huge global problem.
leftovers|artan yemek|We turned the leftovers into lunch.
edible|yenebilir|The food was still fresh and edible.
surplus|fazlalık, artan miktar|The café gives its surplus food away.
expiry date|son kullanma tarihi|Always check the expiry date.
redistribute|yeniden dağıtmak|The charity redistributes unsold food.
campaign|kampanya|They started a campaign against food waste.
combat|mücadele etmek|The app helps combat waste.
packaging|ambalaj|Too much packaging creates rubbish.
portion|porsiyon|Cook smaller portions to avoid waste.
household|hane, ev halkı|Most food waste comes from households.
throw away|çöpe atmak|Don't throw away food you could eat.
"""),
lang=[('Kampanya sunma',["We noticed that many cadets feel…","Our main goal is to…","To solve this problem, we want to…","Cadets can support each other by…","A simple act of kindness is to…","We encourage everyone to…","This campaign will help because…","If we include everyone, academy life will be…","What do you think about this idea?"]),
('Katılma / katılmama',["I'd put … first because…","I think … should be more responsible because…","In my opinion, … has the biggest role because…","I agree because…","That's a good point.","I think you're right.","I'm not sure I agree.","I see your point, but…","On the other hand,…"])],
parts=[
GAPBOX('u6-gap','volunteer · charity · generous · donate · community · cause · selfless · fulfilling · spare · gratitude',"""
Every summer she gives her time to ___ at an animal shelter.|volunteer|gönüllü çalışmak
They decided to ___ their old furniture instead of selling it.|donate|satmak yerine bağışlamak
Protecting the environment is a ___ worth supporting.|cause|a cause worth supporting = desteklenmeye değer dava
Helping others is one of the most ___ things you can do.|fulfilling|tatmin edici
It was a ___ act — she asked for nothing in return.|selfless|karşılık beklemeyen = özverili
Can you ___ ten minutes to help me carry these?|spare|zaman ayırmak
The whole ___ came together to rebuild the park.|community|mahalle halkı
He works for a ___ that provides food to families in need.|charity|hayır kurumu
The old man's eyes filled with ___ when we helped.|gratitude|minnettarlık
Thank you — that was incredibly ___ of you.|generous|generous of you = çok cömertsin
"""),
MC('u6-read','Okuma: Small Acts, Big Difference',[
("The main idea of the text is that…",["Only wealthy and powerful people can make a real difference.","Small acts of kindness bring benefits to both the helper and the receiver.","Volunteering is usually a disappointing and exhausting task.","Research shows that helping others has no real impact."],'B',"İlk paragraf: verene de alana da faydalı.",'gist'),
("What can we infer about Sofia when she first started volunteering?",["She was a confident person who easily made new friends.","She decided to volunteer mainly to earn money.","She already had a lot of experience with elderly people.","She was feeling isolated and did not expect it to be very rewarding."],'D',"Yalnız hissediyordu ve angarya olacağını sanıyordu.",'inference'),
('The phrase "helper\'s high" refers to…',["the financial cost of voluntary work","a medical treatment used to reduce stress","the positive feeling people get from being generous","a dangerous activity volunteers should avoid"],'C',"Cömert davranınca beynin salgıladığı iyi hissetme.",'vocab'),
("Which sentence best expresses what supporters say to the critics?",["Personal actions are useless unless the government gets involved.","Major positive changes often start with caring individuals.","Only large international charities can fix social problems.","Ordinary citizens should wait for political leaders to act."],'B',"Her başarılı kampanya bireylerle başladı.",'inference')],TEXT),
TF('u6-tf',[
("Sofia decided to give up volunteering immediately after her very first experience at the elderly centre.",'F',"Hâlâ her hafta gidiyor."),
("Mr Adeyemi considers kindness to be a practical skill that develops as people gain more experience.",'T',"'a skill that grows with practice'"),
("Scientific research confirms that offering help to others can decrease stress and social isolation.",'T',"Stresi ve yalnızlığı azaltıyor."),
("Before managing the community charity, Mr Adeyemi spent several years working as a professional scientist.",'NG',"Geçmişiyle ilgili bilgi yok.")],TEXT),
MATCH('u6-who','Kim ne diyor?',['Sofia','Mr Adeyemi','The Psychologist','The Critics'],[
("Big social problems need serious solutions from powerful leaders, not just small individual actions.",'The Critics',"Eleştirmenlerin itirazı."),
("Being kind is like a skill that improves the more you practise it in daily life.",'Mr Adeyemi',"Adeyemi'nin görüşü."),
("You do not need money or fame to help others; you just need to care and be there for them.",'Sofia',"Sofia'nın dersi."),
("Helping others feels good today because cooperation was necessary for human survival in the past.",'The Psychologist',"Psikoloğun sözü.")],TEXT),
WM('u6-wm',['waste','leftovers','edible','surplus','expiry date','redistribute','campaign','portion','household','throw away'],[
("food that remains after a meal",'leftovers'),("safe and good to eat",'edible'),("the people who live together in one home",'household'),("throwing something away uselessly",'waste'),("to share something out again",'redistribute'),("an amount more than you need",'surplus'),("the amount of food served to one person",'portion'),("the date after which food shouldn't be used",'expiry date'),("to get rid of something you don't want",'throw away'),("organised actions to achieve a goal",'campaign')]),
MC('u6-lis','Dinleme: Too Good to Waste',[
("What is the programme mainly about?",["The process of setting up a café","Different ways people are trying to cut down on food waste","The origins and development of cooking","The various ways smartphones can be used"],'B',"Gıda israfını azaltma yolları.",'gist'),
("According to the presenter, roughly how much of the world's food is wasted?",["about a tenth","about a quarter","about a third","about a half"],'C',"'roughly a third'"),
("How does Hannah feel about the time she spends donating food?",["It is an excessive amount of work.","It is a minimal effort for a big result, and she wishes she'd started sooner.","Getting involved was a regrettable decision.","It is impossible to fit into her routine."],'B',"'small effort for a big result… wish I'd started years ago'",'attitude'),
("In Diego's app, what do customers receive?",["A free cooking lesson","Food delivered to their homes","A restaurant meal at full price","A \"surprise bag\" of unsold food at a much lower price"],'D',"Satılmayan yemekten sürpriz paket."),
("What is Diego's most important point?",["Most food waste comes from homes, so habits must change.","Apps could eliminate food waste completely.","Shops are essentially the only source of food waste.","Technology is of no use against food waste."],'A',"İsrafın çoğu evlerden.",'gist'),
("When Hannah says \"best before\" doesn't mean \"dangerous after\", she means:",["Food is unsafe once it has passed its best-before date.","Food can often be safe to eat after its best-before date.","Food should be thrown away as soon as it reaches the date.","The label is too unclear to understand."],'B',"Tarih geçse de çoğu yiyecek güvenli.",'inference')],k='L',sc=LIS),
MATCH('u6-lm','Dinleme: Kim söyledi?',['Hannah','Diego'],[
("Don't be too proud to buy 'ugly' fruit and vegetables.",'Diego',"Diego'nun tavsiyesi."),
("If we can't sell it, we donate it.",'Hannah',"Kafe sahibi Hannah."),
("Most food waste comes from ordinary households.",'Diego',"Diego'nun ana fikri."),
("It only takes me ten extra minutes a day.",'Hannah',"Hannah'nın sözü."),
("Learn to love your leftovers.",'Hannah',"Hannah'nın tavsiyesi.")],sc=LIS,k='L'),
])
UNIT['parts'][-1]['au']='u6-lis'
