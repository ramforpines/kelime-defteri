# Elle yazılmış sorular: Talimat vermek ve uyarmak
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def N(ctx):return ctx+' What does the speaker mean?'
QX={}
QX["It's very easy."]=[
 Q("A nervous friend asks whether the new app is hard to use. You want to reassure them. What could you say?","Not at all. It's very easy to use.",["I'm afraid it's very difficult.","Mind your step when you open it."],"Rahatlatmak için 'It's very easy.' denir; diğerleri zorluk bildirir ya da uyarır."),
 Q("Which phrase means “Çok kolay.”?","It's very easy.",["Is that clear?","Mind your step."],"'It's very easy.' bir işin kolay olduğunu söyler; diğerleri anlama kontrolü ve uyarı."),
 Q(N("“Don't look so worried. It's very easy.”"),
   'You will be able to do it without trouble.',
   ['You are able to take it all very calmly now.', 'It is not at all simple, so be careful.', 'It will not cost you a lot of money.'],
   "'easy' burada 'kolay'dır; 'sakin ol' (take it easy) ya da 'ucuz' değildir.")]
QX["Let's do it together."]=[
 Q("A friend has never baked bread and feels unsure. You offer to bake it with them. What could you say?","Let's do it together. I'll show you.",["Sorry, I'm too busy to help you.","I'll do it alone. Don't watch me."],"'Let's do it together.' birlikte yapmayı önerir; diğerleri yardım etmemeyi anlatır."),
 Q("Which phrase means “Hadi birlikte yapalım.”?","Let's do it together.",["It's very easy.","Can you repeat that, please?"],"'Let's do it together.' ortak yapmayı önerir; diğerleri kolaylık bildirir ve tekrar ister."),
 Q(N("“You don't have to clean the garage alone. Let's do it together.”"),
   'I suggest that the two of us share the job.',
   ['You must do it while I am with you in the house.', 'Let me do it all for you while you rest.', "Let's decide together whether it needs doing."],
   "'Let's do it together' işi birlikte yapmayı önerir; tek başına yapmayı üstlenmek değildir.")]
QX["First of all, ..."]=[
 Q("A friend asks how to make the sauce. You begin by giving the very first step. What could you say?","First of all, chop the onions.",["Finally, chop the onions.","After that, chop the onions."],"İlk adımı 'First of all, ...' başlatır; 'Finally' en sonu, 'After that' sonraki adımı anlatır."),
 Q("Which phrase means “Her şeyden önce, ...” (ilk adım)?","First of all, ...",["Finally, ...","After that, ..."],"'First of all, ...' ilk adımı bildirir; 'Finally' son adımı, 'After that' sonrasını."),
 Q(N('“First of all, read the whole recipe.”'),
   'This is what you should do before anything else.',
   ['This is the most difficult thing you have to do.', 'Everyone in the group should read this recipe.', 'This is the last thing that you will need to do.'],
   "'First of all' sırayla ilk adımı gösterir; 'all' herkes anlamında değildir.")]
QX["After that, ..."]=[
 Q("You have just told your friend to heat the oil, and there are still several steps left. The friend asks, “And then?” What could you say?","After that, add the tomatoes.",["First of all, add the tomatoes.","Finally, add the tomatoes."],"Sıradaki adım için 'After that, ...'; 'First of all' ilk, 'Finally' en son adım için."),
 Q("Which phrase means “Bundan sonra, ...”?","After that, ...",["First of all, ...","Finally, ..."],"'After that, ...' bir sonraki adımı anlatır; diğerleri ilk ve son adım."),
 Q(N('“Boil the water. After that, add the pasta.”'),
   'Put the pasta in once the first step is done.',
   ['Put the pasta in before you heat the water.', 'Put the pasta in while you are boiling the water.', 'Look after the pasta because it is in the water.'],
   "'After that' 'ondan sonra' demektir; önce ya da aynı anda değil."),]
QX["Once you've done that, ..."]=[
 Q("You tell your friend to mix the flour and eggs, then explain that the milk comes right after the mixing is complete. What could you say?","Once you've done that, add the milk.",["Before you do that, add the milk.","If you haven't, don't add the milk."],"'Once you've done that, ...' bir adım bittikten sonrasını anlatır; diğerleri sıra ya da anlam açısından uymuyor."),
 Q("Which phrase means “Bunu yaptıktan sonra, ...”?","Once you've done that, ...",["Mind your step.","Better safe than sorry."],"'Once you've done that, ...' önceki adım bitince ne yapılacağını söyler; diğerleri uyarı ve atasözü."),
 Q(N("“Fill in the form. Once you've done that, take it to desk two.”"),
   'Go to the desk after you have completed it.',
   ['Go to the desk one time and then fill it in.', 'If you have done it once, do not do it again.', 'Take it to the desk while you are filling it in.'],
   "'Once you've done that' 'bunu yapınca' demektir; 'once' burada 'bir kez' değildir.")]
QX["Finally, ..."]=[
 Q("You are giving the very last step of a recipe, and a friend asks if there is more. There isn't. What could you say?","Almost. Finally, serve it with rice.",["Almost. First of all, serve it with rice.","Almost. Once you've done that, start again."],"Son adımı 'Finally, ...' verir; diğerleri ilk adım ya da yeniden başlamak."),
 Q("Which phrase means “Son olarak, ...”?","Finally, ...",["First of all, ...","Once you've done that, ..."],"'Finally, ...' son adımı bildirir; diğerleri ilk adım ve bir adım sonrası."),
 Q(N('“Finally, press the green button and wait.”'),
   'This is the last step that you need to take.',
   ['At last you are able to do what you wanted.', 'This is the most important step of them all.', 'This is the step that you should take first.'],
   "Talimatta 'Finally' son adımı gösterir; 'nihayet, sonunda başardın' anlamında değildir.")]
QX["Make sure you ..."]=[
 Q("A friend is the last to leave your flat. You want to remind them to lock up. What could you say?","Make sure you lock the door when you leave.",["Thank you for having me.","Let me show you around the flat."],"Bir şeyi yaptığından emin olmasını istemek için 'Make sure you ...'; diğerleri teşekkür ve gezdirme."),
 Q("Which phrase means “... olduğundan emin ol”?","Make sure you ...",["Mind your step.","Better safe than sorry."],"'Make sure you ...' bir şeyi yapmayı garanti etmeyi ister; diğerleri adım uyarısı ve atasözü."),
 Q(N('“Make sure you lock the door when you leave.”'),
   'Do not forget to do this, as it matters.',
   ['Check whether someone else has locked it.', 'I am certain that you are going to lock it.', 'You may lock it if you feel unsure about it.'],
   "'Make sure you ...' 'mutlaka yap' demektir; konuşanın emin olduğu anlamına gelmez.")]
QX["Take care not to ..."]=[
 Q("A friend is carrying your best plates to the table. You want to warn them. What could you say?","Take care not to drop them.",["Thank you for carrying them.","Let's wash them together."],"Bir şeyin olmaması için uyarmak amacıyla 'Take care not to ...'; diğerleri teşekkür ve öneri."),
 Q("Which phrase means “... -memeye dikkat et”?","Take care not to ...",["Mind your step.","Finally, ..."],"'Take care not to ...' kaçınılması gereken bir şeyi söyler; diğerleri adım uyarısı ve sıra bildirir."),
 Q(N('“Take care not to burn your hand on that pan.”'),
   "Be careful, so that you don't get hurt.",
   ["Don't bother to look after your burnt hand.", 'You should not take the pan out of the kitchen.', "Don't worry, because that pan will not burn you."],
   "'Take care not to' '-memeye dikkat et' demektir; 'bakım yapma' ya da 'almayın' değildir.")]
QX["Mind your step."]=[
 Q("A customer enters the shop right after the floor was mopped. You want to warn them. What could you say?","Mind your step. The floor is wet.",["Enjoy your visit! The floor is wet.","Hurry up and run! The floor is wet."],"'Mind your step.' dikkatli yürümesi için uyarır; diğerleri uyarı değil ya da tersini söyler."),
 Q("Which phrase means “Adımına dikkat et.”?","Mind your step.",["Is that clear?","Don't forget to ..."],"'Mind your step.' yürürken dikkat etmeyi söyler; diğerleri anlama kontrolü ve hatırlatma."),
 Q(N("“Mind your step, the floor isn't level here.”"),
   'Watch where you put your feet.',
   ['Think about what you do next in life.', 'Please look after that step for me.', "I hope you don't mind climbing a step."],
   "'Mind your step' 'adımına dikkat et' demektir; 'rahatsız olur musun' değildir.")]
QX["Better safe than sorry."]=[
 Q("It isn't raining yet, but the sky is dark. You want your friend to take an umbrella anyway. What could you say?","Take an umbrella. Better safe than sorry.",["Leave the umbrella. Better late than never.","Leave the umbrella. We'll be fine."],"'Better safe than sorry.' önlem almayı öğütler; diğerleri umursamazlığı anlatır."),
 Q("Which phrase means “İhtiyatlı olmakta fayda var.”?","Better safe than sorry.",["Whatever you do, don't ...","Don't forget to ..."],"'Better safe than sorry.' önlemli olmayı öğütler; diğerleri sıra ve adım uyarısı."),
 Q(N("A: Why are you taking a torch? It's still light. B: Better safe than sorry."),
   'It is wiser to be careful now than to regret it later.',
   ['It is better to say sorry than to put yourself in danger.', 'A torch is safer than the other things I could take.', 'I am sorry, but this place is not safe after dark.'],
   "Deyim 'tedbirli olmak pişman olmaktan iyidir' demektir; 'özür dile' anlamında 'sorry' değildir.")]
QX["Don't forget to ..."]=[
 Q("A friend is leaving your house and you want to remind them about their keys on the table. What could you say?","Bye! Don't forget to take your keys.",["Bye! Thank you for having me.","Bye! Is that clear?"],"Bir şeyi hatırlatmak için 'Don't forget to ...'; diğerleri teşekkür ve anlama kontrolü."),
 Q("Which phrase means “... -meyi unutma”?","Don't forget to ...",["Take care not to ...","Mind your step."],"'Don't forget to ...' yapılacak bir şeyi hatırlatır; diğerleri kaçınmayı ve yürürken dikkati söyler."),
 Q(N("“Don't forget to feed the fish while I'm away.”"),
   'Please remember that you need to do this.',
   ['Please stop thinking about the fish for now.', 'You did not remember to do this last time.', 'Do not remember me only when you see the fish.'],
   "'Don't forget to' hatırlatmadır; geçmişte unuttuğunu söylemez.")]
QX["Whatever you do, don't ..."]=[
 Q("Your friend asks if they can press anything on the control panel. The red emergency button must never be pressed. What could you say?","Whatever you do, don't touch the red button.",["You can press anything, including the red button.","Make sure you touch the red button first."],"Kesin yasağı 'Whatever you do, don't ...' bildirir; diğerleri izin veriyor ya da yapmasını istiyor."),
 Q("Which phrase means “Ne yaparsan yap, ... -me”?","Whatever you do, don't ...",["Mind your step.","Better safe than sorry."],"'Whatever you do, don't ...' kesin yasaktır; diğerleri adım uyarısı ve atasözü."),
 Q(N("“Whatever you do, don't open that box.”"),
   'Opening it is the one thing you must avoid.',
   ['You can do anything you like, including opening it.', 'It does not matter whether you open it.', 'You never open it, whatever you are doing.'],
   "Kalıp çok güçlü bir uyarıdır; 'fark etmez' anlamı taşımaz.")]
QX["Is that clear?"]=[
 Q("You have just explained a rule to a new employee and want to check that they understood. What could you say?","You must hand in the report by Friday. Is that clear?",["You must hand in the report by Friday. Is that all?","You must hand in the report by Friday. Is that yours?"],"Anlaşılıp anlaşılmadığını 'Is that clear?' sorar; diğerleri başka şey sorar."),
 Q("Which phrase means “Anlaşıldı mı?”?","Is that clear?",["Can you repeat that, please?","Let me know if you get stuck."],"'Is that clear?' anlaşıldı mı diye sorar; diğerleri tekrar ister ve haber vermeyi söyler."),
 Q(N('“Everyone must be back by five. Is that clear?”'),
   'Have you all understood what I just said?',
   ['Is the sky going to be bright at five?', 'Can you hear my voice well from there?', 'Would you all like to choose another time?'],
   "'Is that clear?' kesin bir talimatın anlaşılıp anlaşılmadığını sorar; hava ya da ses netliği değildir.")]
QX["Do you see what I mean?"]=[
 Q("You are showing a friend how to hold a tool. You demonstrate and want to know if they get your point. What could you say?","Hold it like this. Do you see what I mean?",["Hold it like this. Do you see my bus?","Hold it like this. Do you see my phone?"],"Fikrini anlayıp anlamadığını 'Do you see what I mean?' sorar; diğerleri cisim sorar."),
 Q("Which phrase means “Ne demek istediğimi anlıyor musun?”?","Do you see what I mean?",["Can you repeat that, please?","Mind your step."],"'Do you see what I mean?' anlatılanın kavranıp kavranmadığını sorar; diğerleri tekrar ister ve uyarır."),
 Q(N('“The two lines look almost the same. Do you see what I mean?”'),
   'Can you understand the point I am making?',
   ['Can your eyes make out the two lines there?', 'Do you know how unkind I can sometimes be?', 'Have you seen the thing that I meant to buy?'],
   "'see what I mean' 'demek istediğimi anlıyor musun' demektir; 'mean' kaba değildir.")]
QX["Let me know if you get stuck."]=[
 Q("A friend says they can do the task alone. You're happy with that but offer help if needed. What could you say?","OK. Let me know if you get stuck.",["OK. Let me show you around.","OK. Don't forget I'm busy."],"Gerekirse yardım teklif etmek için 'Let me know if you get stuck.'; diğerleri bağlama uymuyor."),
 Q("Which phrase means “Takılırsan haber ver.”?","Let me know if you get stuck.",["Do you see what I mean?","Whatever you do, don't ..."],"'Let me know if you get stuck.' yardım teklifi; diğerleri anlama kontrolü ve sıra sözü."),
 Q(N('“Have a go at question four, and let me know if you get stuck.”'),
   "Ask me for help if you can't go on.",
   ['Tell me when you have finished it.', 'Call me if the paper sticks to you.', 'Tell me if you have to stay here late.'],
   "'get stuck' takılmak, işin içinden çıkamamak demektir; yapışmak ya da mahsur kalmak değildir.")]
QX["Can you repeat that, please?"]=[
 Q("A teacher gives a long instruction, and you missed the last step. What could you say?","Sorry, can you repeat that, please?",["Sorry, is that clear, please?","Sorry, let me know if you get stuck."],"Duymadığınızı bildirmek için 'Can you repeat that, please?'; diğerleri açıklayan kişinin sözleri."),
 Q("Which phrase means “Tekrar eder misin lütfen?”?","Can you repeat that, please?",["Is that clear?","Do you see what I mean?"],"'Can you repeat that, please?' tekrar ister; diğerleri anlaşılıp anlaşılmadığını sorar."),
 Q(N('“The line is bad. Can you repeat that, please?”'),
   'Would you say it one more time?',
   ['Are you able to do that task again?', 'Would you like me to say it again?', 'Could you explain why you said that?'],
   "'repeat' söyleneni tekrar etmektir; nedenini açıklatmak ya da işi yeniden yaptırmak değildir.")]
