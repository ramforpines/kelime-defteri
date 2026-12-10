# Elle yazılmış kalıp soruları. f1: durum->kalıp, f2: Türkçe->kalıp, f4: doğru kullanım.
def S(q,c,w,e):return {'q':q+' What could you say?','c':c,'w':w,'e':e}
def M(tr,c,w,e):return {'q':'Which phrase means “%s”?'%tr,'c':c,'w':w,'e':e}
def U(k,c,w,e):return {'q':'Which sentence uses “%s” correctly?'%k.replace(' ...','').replace('...','').strip(),'c':c,'w':w,'e':e}
QX={}
QX.update({
"I'm sure (that) ...":[
 S("A friend asks if the bakery opens at eight. You are completely certain, because you saw the sign yesterday.","I'm sure it opens at eight. I saw the sign.",["I doubt it opens at eight. I saw the sign.","It's unlikely it opens at eight. I saw the sign."],"Kesin eminsin ve kanıtın var; 'I'm sure' kesinlik bildirir. 'I doubt' ve 'It's unlikely' şüphe bildirir."),
 M("... olduğundan eminim","I'm sure (that) ...",["I doubt (that) ...","It's unlikely that ..."],"'I'm sure (that)' eminlik bildirir; diğerleri şüphe/düşük ihtimal bildirir."),
 U("I'm sure (that) ...","I'm sure that Maria is at home. Her light is on.",["I'm sure that Maria is at home, so I think she is out.","I'm sure that I have no idea where Maria is."],"'I'm sure' bir şeyden emin olmayı anlatır; diğer cümlelerde anlam çelişiyor.")],
"It must be ...":[
 S("The doorbell rings at seven, exactly when your brother Ben always comes home. You are almost certain it is him.","It must be Ben. He always comes at seven.",["It can't be Ben. He always comes at seven.","I doubt it's Ben. He always comes at seven."],"Güçlü kanıta dayalı çıkarım 'must be' ile yapılır. 'Can't be' ve 'I doubt' bunun tersini söyler."),
 M("... olmalı (güçlü çıkarım)","It must be ...",["It can't be ...","It could be ..."],"'It must be' güçlü çıkarım; 'can't be' imkânsızlık, 'could be' zayıf olasılık bildirir."),
 U("It must be ...","It must be cold outside. Everyone is wearing thick coats.",["It must be cold outside. Everyone is wearing shorts and T-shirts.","It must be cold outside, but I have no idea at all."],"'It must be' kanıta dayalı güçlü çıkarım yapar; kanıt ve sonuç uyumlu olmalı.")],
"She must have ...":[
 S("Through the window you can see Sara's keys on her kitchen table. Now she is standing outside her locked door.","She must have left her keys inside.",["She can't have left her keys inside.","I doubt she left her keys inside."],"Kanıt (anahtarlar içeride) güçlü çıkarım gerektirir: 'must have + V3'. 'Can't have' ve 'I doubt' ters anlamlı."),
 M("... yapmış olmalı (geçmişe dair çıkarım)","She must have ...",["He can't have ...","It's bound to ..."],"'must have + V3' geçmiş hakkında güçlü çıkarım; 'can't have' yapmış olamaz demektir."),
 U("She must have ...","The street is wet, so it must have rained during the night.",["The street is dry, so it must have rained during the night.","The street is wet, so it must have been sunny all night."],"'must have' kanıttan geçmişi çıkarır; ıslak sokak yağmuru gösterir, kuru sokak veya güneş göstermez.")],
"It can't be ...":[
 S("A friend says the shop on your street is open at 3 a.m. You know it closes at six every evening.","That can't be right. It closes at six.",["That must be right. It closes at six.","That's bound to be right. It closes at six."],"Bildiğin bir şeyle çeliştiği için 'can't be' (olamaz) denir; 'must be' ve 'bound to' doğru olduğunu söyler."),
 M("... olamaz","It can't be ...",["It must be ...","It's bound to ..."],"'It can't be' imkânsızlık çıkarımıdır; 'must be' tam tersi, 'bound to' mutlaka olacak demektir."),
 U("It can't be ...","It can't be Jack at the door. He is on a plane to Spain.",["It can't be Jack at the door. He said he would come at six, and it's six.","It can't be Jack at the door, so I'm sure it's him."],"'It can't be' bir kişinin/şeyin olamayacağını söyler; gerekçe de buna uymalı.")],
"He can't have ...":[
 S("A friend says Tom was in the office at nine. You know his flight from Rome landed at ten.","He can't have been in the office at nine.",["He must have been in the office at nine.","I'm sure he was in the office at nine."],"Geçmişte imkânsız olan bir şey 'can't have + V3' ile söylenir; diğerleri doğru olduğunu söyler."),
 M("... yapmış olamaz","He can't have ...",["She must have ...","It must be ..."],"'can't have + V3' geçmişte yapmış olamaz demektir; 'must have' yapmış olmalı demektir."),
 U("He can't have ...","He can't have finished the test already. It started five minutes ago.",["He can't have finished the test already. He handed it in an hour ago.","He can't have finished the test already, so I'm sure he did."],"'can't have finished' ancak süre kısaysa mantıklıdır; diğerlerinde gerekçe çelişiyor.")],
"I'm positive (that) ...":[
 S("Your teacher asks if you sent the homework. You clearly remember clicking 'send' and you saw the confirmation.","I'm positive I sent it. I got a confirmation.",["I doubt I sent it. I got a confirmation.","It's possible I sent it. I got a confirmation."],"Net hatırlıyorsun; 'I'm positive' kesin eminlik bildirir. Diğerleri belirsizlik bildirir."),
 M("... olduğundan kesinlikle eminim","I'm positive (that) ...",["I doubt (that) ...","It's unlikely that ..."],"'I'm positive' çok güçlü eminlik; diğerleri şüphe bildirir."),
 U("I'm positive (that) ...","I'm positive that I turned off the oven. I checked it twice.",["I'm positive that I turned off the oven, but I might be wrong.","I'm positive that I turned off the oven, so I'm not sure."],"'I'm positive' kesinlik bildirir; 'might be wrong' ya da 'not sure' ile çelişir.")],
"There's no doubt that ...":[
 S("Your sister has won every school race for three years. A friend asks if she will win tomorrow's race.","There's no doubt that she will win. She's unbeatable.",["There's little chance that she will win. She's unbeatable.","I doubt that she will win. She's unbeatable."],"Hiç şüphe olmadığını 'There's no doubt that' ile söylersin; diğerleri düşük ihtimal bildirir."),
 M("... konusunda hiç şüphe yok","There's no doubt that ...",["There's little chance that ...","I doubt (that) ..."],"'There's no doubt that' kesinlik; diğerleri şüphe/az ihtimal."),
 U("There's no doubt that ...","There's no doubt that the bridge is safe. Engineers tested it for months.",["There's no doubt that the bridge is safe, so the engineers are very worried.","There's no doubt that the bridge is safe, but nobody has checked it."],"Hiç şüphe yoksa kanıt güçlü olmalı; diğerlerinde endişe ya da kontrolsüzlük çelişiyor.")],
"It's bound to ...":[
 S("Black clouds cover the sky and the forecast says storms all day. A friend asks if she needs a coat.","It's bound to rain. Look at those clouds.",["It's unlikely to rain. Look at those clouds.","I doubt it will rain. Look at those clouds."],"'It's bound to' mutlaka olacak anlamındadır; diğerleri yağmuru düşük ihtimal sayar."),
 M("Mutlaka ... olacak","It's bound to ...",["There's little chance that ...","It's highly unlikely that ..."],"'bound to' kaçınılmaz/mutlaka demektir; diğerleri düşük ihtimal."),
 U("It's bound to ...","You've trained for months, so you're bound to pass the test.",["You've never trained, so you're bound to pass the test.","You're bound to pass the test, but it is very unlikely."],"'bound to' makul bir nedenle mutlaka olacak şeyler için kullanılır.")],
"Without a doubt, ...":[
 S("Someone asks who the best player in your football team is. Everyone in the team agrees it is Leo.","Without a doubt, it's Leo.",["I very much doubt it's Leo.","There's hardly any chance it's Leo."],"'Without a doubt' şüphesiz demektir; diğerleri şüphe ya da çok düşük ihtimal bildirir."),
 M("Şüphesiz, ...","Without a doubt, ...",["I very much doubt that ...","There's hardly any chance that ..."],"'Without a doubt' kesinlik; diğerleri güçlü şüphe bildirir."),
 U("Without a doubt, ...","Without a doubt, this is the best soup I have ever tasted.",["Without a doubt, this soup might be good, or maybe not.","Without a doubt, I'm not sure whether I like this soup."],"'Without a doubt' kesinlik bildirir; diğerleri belirsizlik anlatıyor.")],
"It will probably ...":[
 S("You read the forecast: 80% chance of rain tomorrow. A friend asks about the weather.","It will probably rain tomorrow.",["I doubt it will rain tomorrow.","It's not very likely to rain tomorrow."],"Yüksek ihtimal için 'will probably' kullanılır; diğerleri düşük ihtimal bildirir."),
 M("Büyük ihtimalle ... olacak","It will probably ...",["I doubt (that) ...","There's little chance that ..."],"'will probably' büyük ihtimali; diğerleri düşük ihtimali anlatır."),
 U("It will probably ...","It will probably be sunny, so we'll go to the park.",["It will probably be sunny, so I'm sure it will rain.","It will probably be sunny, but that is impossible."],"'probably' olasılığı yüksek bir şey söyler; diğerlerinde çelişki var.")],
"I expect ...":[
 S("Your colleague arrives late every day. A friend asks if she will be on time today.","I expect she will be late. She always is.",["I doubt she will be late. She always is.","There's little chance she will be late. She always is."],"'I expect' olacağını tahmin etmek demektir; diğerleri tersini söyler."),
 M("Sanırım ... / ... olmasını bekliyorum","I expect ...",["I doubt (that) ...","There's no way that ..."],"'I expect' bir şeyi beklemek/tahmin etmek; diğerleri olmayacağını söyler."),
 U("I expect ...","I expect the train will be on time. It usually is.",["I expect the train will be on time, but that is very unlikely.","I expect the train will be late, so I'm sure it's on time."],"'I expect' makul bir beklentiyi bildirir; diğerlerinde çelişki var.")],
"I suppose ...":[
 S("Your sister asks if Dad will pick you up. Nobody has confirmed it, but he usually does.","I suppose he will. He usually does.",["I'm positive he won't. He usually does.","There's no way he will. He usually does."],"'I suppose' isteksiz/yumuşak bir tahmindir; diğerleri 'usually does' ile çelişir."),
 M("Herhalde ...","I suppose ...",["I very much doubt that ...","It's highly unlikely that ..."],"'I suppose' hafif bir tahmin; diğerleri güçlü şüphe bildirir."),
 U("I suppose ...","We can't afford a taxi, so I suppose we'll take the bus.",["I suppose the Earth goes around the sun. It's a scientific fact.","I suppose my name is Mark. My passport says so."],"'I suppose' belirsiz bir şeyde tahmin için kullanılır; kesin bilgilerde yersizdir.")],
"It's likely that ...":[
 S("Prices have risen every year for the last ten years. A friend asks about next year.","It's likely that they will rise again.",["It's unlikely that they will rise again.","There's hardly any chance they will rise again."],"Yüksek ihtimal 'It's likely that' ile; diğerleri düşük ihtimal."),
 M("... olması muhtemel","It's likely that ...",["It's unlikely that ...","It's not very likely that ..."],"'likely' muhtemel, 'unlikely' ise düşük ihtimaldir."),
 U("It's likely that ...","It's likely that the shop will be busy. It's a holiday.",["It's likely that the shop will be busy. It's closed today.","It's likely that the shop will be busy, so I doubt many people will come."],"Kalabalık olma ihtimali ancak tatil gibi bir gerekçeyle yüksektir.")],
"It's quite likely that ...":[
 S("The wind is getting stronger and the referee keeps looking at the sky. A friend asks if the match will go on.","It's quite likely that they will cancel it.",["I very much doubt that they will cancel it.","There's hardly any chance they will cancel it."],"'Quite likely' oldukça muhtemel demektir; diğerleri çok düşük ihtimal bildirir."),
 M("... olması oldukça muhtemel","It's quite likely that ...",["There's hardly any chance that ...","I doubt (that) ..."],"'quite likely' oldukça muhtemel; diğerleri düşük ihtimal."),
 U("It's quite likely that ...","It's quite likely that we will be late. The traffic is awful.",["It's quite likely that we will be late. The road is completely empty.","It's quite likely that we will be late, but that is impossible."],"Gecikme ihtimali trafikle açıklanır; diğerleri çelişir.")],
"There's a good chance that ...":[
 S("Ali studied for weeks and got high marks in all practice tests. A friend asks if he will pass.","There's a good chance that he will pass.",["There's little chance that he will pass.","There's no way that he will pass."],"İyi hazırlık, geçme ihtimalini yükseltir: 'a good chance'; diğerleri düşük ihtimal."),
 M("... olma ihtimali yüksek","There's a good chance that ...",["There's little chance that ...","It's unlikely that ..."],"'a good chance' yüksek ihtimal; diğerleri düşük."),
 U("There's a good chance that ...","There's a good chance that it will snow. The temperature is falling fast.",["There's a good chance that it will snow. It's thirty degrees and sunny.","There's a good chance that it will snow, so I'm sure it will stay dry."],"Kar ihtimali ancak soğuyan havayla uyumludur.")],
"I'd imagine ...":[
 S("A friend asks if the café near the station is expensive. You have never been there, but it is in a tourist area.","I'd imagine it's expensive. I've never been there.",["I'm positive it's expensive. I've never been there.","There's no doubt it's expensive. I've never been there."],"Hiç gitmedin; tahmin için 'I'd imagine' uygundur. Diğerleri kesinlik bildirir ve bilgisizlikle çelişir."),
 M("Tahminimce ... (hayal ediyorum ki)","I'd imagine ...",["There's no doubt that ...","I'm positive (that) ..."],"'I'd imagine' yumuşak tahmin; diğerleri kesinlik bildirir."),
 U("I'd imagine ...","I'd imagine she is tired after such a long flight.",["I'd imagine my phone number is 555 0142. I know it by heart.","I'd imagine two plus two is four."],"'I'd imagine' bilmediğin şeyi tahmin için; bildiğin bilgiler için yersizdir.")],
"The chances are that ...":[
 S("Tom has been offered a job with an excellent salary, and he has been unemployed for months.","The chances are that he will accept it.",["It's highly unlikely that he will accept it.","I very much doubt that he will accept it."],"'The chances are that' büyük ihtimali anlatır; diğerleri çok düşük ihtimal."),
 M("İhtimaller şu ki ...","The chances are that ...",["It's highly unlikely that ...","There's hardly any chance that ..."],"'The chances are that' yüksek ihtimal; diğerleri çok düşük ihtimal."),
 U("The chances are that ...","The chances are that she will say yes. She loves this kind of work.",["The chances are that she will say yes. She hates this kind of work.","The chances are that she will say yes, but she definitely won't."],"Evet deme ihtimali, işi sevmesiyle uyumludur.")],
"It's highly likely that ...":[
 S("All tests of the new bridge were passed, and the builders finished every stage early. A reporter asks if it will open on time.","It's highly likely that it will open on time.",["It's highly unlikely that it will open on time.","There's hardly any chance that it will open on time."],"Çok yüksek ihtimal: 'highly likely'; diğerleri çok düşük ihtimal."),
 M("... olması çok yüksek ihtimal","It's highly likely that ...",["It's highly unlikely that ...","There's little chance that ..."],"'highly likely' çok muhtemel; 'highly unlikely' çok düşük ihtimal."),
 U("It's highly likely that ...","It's highly likely that the flight will leave on time. The sky is clear.",["It's highly likely that the flight will leave on time. A storm has cancelled all flights.","It's highly likely that the flight will leave on time, but it's almost impossible."],"Yüksek ihtimal ancak olumlu koşullarla uyumlu olabilir.")],
"In all likelihood, ...":[
 S("You are a manager writing a formal email. Two key members are on holiday and the room is not booked, so the meeting probably won't happen on Monday.","In all likelihood, the meeting will be postponed.",["It's highly unlikely that the meeting will be postponed.","I very much doubt that the meeting will be postponed."],"'In all likelihood' resmî ve 'büyük olasılıkla' demektir; diğerleri ertelenmeyeceğini söyler."),
 M("Büyük olasılıkla, ... (resmî)","In all likelihood, ...",["It's highly unlikely that ...","I very much doubt that ..."],"'In all likelihood' büyük olasılıkla; diğerleri çok düşük ihtimal."),
 U("In all likelihood, ...","In all likelihood, the committee will approve the budget next week.",["In all likelihood, the committee will approve the budget, but that is quite impossible.","In all likelihood, hey buddy, I'll see you at the pub tonight, haha."],"Resmî bir kalıp; imkânsızlıkla ya da laubali bir üslupla birlikte kullanılmaz.")],
})
QX.update({
"Maybe ...":[
 S("A friend asks what you will do on Saturday. You haven't decided; a picnic is one idea.","Maybe we'll have a picnic.",["I'm positive we'll have a picnic.","There's no doubt we'll have a picnic."],"Karar vermediğin için 'Maybe' (belki) uygundur; diğerleri kesinlik bildirir."),
 M("Belki ... (günlük konuşma)","Maybe ...",["I'm sure (that) ...","It must be ..."],"'Maybe' belirsiz olasılıktır; diğerleri eminlik bildirir."),
 U("Maybe ...","Maybe I'll call him tonight. I haven't decided yet.",["Maybe the sun rises in the east. It is a fact.","Maybe I'm absolutely sure about it."],"'Maybe' belirsiz durumlar içindir; kesin bilgi ya da kesin eminlikle kullanılmaz.")],
"Perhaps ...":[
 S("Your friend hasn't answered your messages all day. You don't know why; one idea is a broken phone.","Perhaps her phone is broken.",["I'm positive her phone is broken.","There's no doubt her phone is broken."],"Nedenini bilmiyorsun; 'Perhaps' olasılık bildirir. Diğerleri kesinlik bildirir."),
 M("Belki ... (Maybe'den biraz daha resmî)","Perhaps ...",["I'm positive (that) ...","There's no doubt that ..."],"'Perhaps' olasılık bildirir; diğerleri kesinlik."),
 U("Perhaps ...","Perhaps we could meet on Friday, if you are free.",["Perhaps we could meet on Friday, but I'm certain we can't.","Perhaps the capital of France is Paris. Everybody knows it."],"'Perhaps' öneri ve belirsizlik için; kesin bilgiyle kullanılmaz.")],
"It might ...":[
 S("The sky is a little grey. A friend asks if she needs a coat. You aren't sure about rain.","It might rain later, so take a coat.",["I'm sure it will rain later, so take a coat.","There's no doubt it will rain later, so take a coat."],"Emin olmadığında 'might' zayıf olasılık bildirir; diğerleri kesinlik bildirir."),
 M("... olabilir (zayıf olasılık)","It might ...",["I'm sure (that) ...","There's no doubt that ..."],"'might' olabilir demektir; diğerleri kesinlik bildirir."),
 U("It might ...","It might be closed today. Let's call first.",["It might be closed today. I saw the sign, so I'm sure.","It might be closed today, so there's no doubt about it."],"'might' emin olmamayı anlatır; kesinlikle birlikte kullanılmaz.")],
"It could be ...":[
 S("You hear a strange noise from the kitchen. You don't know the cause; maybe the fridge.","It could be the fridge. I'm not sure.",["It must be the fridge. I'm not sure.","There's no doubt it's the fridge. I'm not sure."],"Emin değilsen 'could be' kullanılır; diğerleri kesinlik bildirir ve 'I'm not sure' ile çelişir."),
 M("... olabilir (bir ihtimal)","It could be ...",["There's no doubt that ...","I'm positive (that) ..."],"'could be' olasılık bildirir; diğerleri kesinlik."),
 U("It could be ...","It could be a virus, but the doctor needs to check.",["It could be a virus, and the doctor is one hundred percent sure.","It could be a virus, so there's no doubt about it."],"'could be' kesin olmayan olasılık bildirir.")],
"It may ...":[
 S("A friend asks if the meeting will move. Nobody has said anything yet, but it is possible.","It may move to Friday, but nobody knows.",["It's bound to move to Friday, but nobody knows.","There's no doubt it will move to Friday, but nobody knows."],"'may' olasılık bildirir; diğerleri kesinlik bildirir ve 'nobody knows' ile çelişir."),
 M("... olabilir (olasılık, 'may')","It may ...",["There's no doubt that ...","Without a doubt, ..."],"'may' olasılık; diğerleri kesinlik."),
 U("It may ...","It may take a few days. Nobody is sure.",["It may take exactly three days. It is certain.","It may be sure to happen, without any doubt."],"'may' kesin olmayan olasılıktır.")],
"It's possible that ...":[
 S("Your neighbour's lights are off and his car is gone. You don't know where he is; maybe on holiday.","It's possible that he's on holiday.",["There's no doubt that he's on holiday.","I'm positive that he's on holiday."],"Bilmiyorsun; 'It's possible that' mümkün demektir; diğerleri kesinlik bildirir."),
 M("... olması mümkün","It's possible that ...",["There's no doubt that ...","I'm positive (that) ..."],"'possible' mümkün; diğerleri kesin."),
 U("It's possible that ...","It's possible that he forgot, so let's remind him.",["It's possible that he forgot, so I'm completely certain.","It's possible that he forgot. He told me he did."],"'It's possible that' kesin olmayan ihtimal içindir.")],
"There's a chance that ...":[
 S("A friend asks if the picnic will happen. The forecast says mostly sun, with a small chance of showers.","There's a chance that it will rain, but we'll go.",["I'm positive that it will rain, but we'll go.","Without a doubt, it will rain, but we'll go."],"Küçük bir ihtimal 'There's a chance that' ile söylenir; diğerleri kesinlik bildirir."),
 M("... ihtimali var","There's a chance that ...",["I'm positive (that) ...","Without a doubt, ..."],"'a chance' küçük bir ihtimal; diğerleri kesin."),
 U("There's a chance that ...","There's a chance that I'll be late, so start without me.",["There's a chance that I'll be late, so I'm completely sure of it.","There's a chance that I'll be late. I'm certain I'll arrive early."],"'a chance' bir ihtimal bildirir; kesinlikle çelişmemeli.")],
"I wouldn't be surprised if ...":[
 S("Lisa has had great meetings and her boss likes her work. There is no news yet, but you think a promotion is likely.","I wouldn't be surprised if she got promoted.",["I'd be shocked if she got promoted.","I'm positive she got promoted yesterday."],"'I wouldn't be surprised if' olsa şaşırmam; 'I'd be shocked' tam tersi."),
 M("... olsa şaşırmam","I wouldn't be surprised if ...",["There's no doubt that ...","I'm positive (that) ..."],"Şaşırmam = olması olası; diğerleri kesinlik bildirir."),
 U("I wouldn't be surprised if ...","I wouldn't be surprised if it snowed tonight. It's freezing.",["I wouldn't be surprised if it snowed tonight. It's thirty degrees.","I wouldn't be surprised if it snowed tonight, so I'm shocked."],"Şaşırmamak, ihtimalin makul olduğunu gösterir.")],
"It's just possible that ...":[
 S("A colleague asks if you can finish before noon. A lot of work remains, but there is a very small chance.","It's just possible that we will, but don't count on it.",["There's no doubt that we will, but don't count on it.","Without a doubt, we will, but don't count on it."],"'It's just possible' çok küçük bir ihtimaldir; diğerleri kesinlik bildirir."),
 M("... olması pekâlâ mümkün (ama zor)","It's just possible that ...",["There's no doubt that ...","Without a doubt, ..."],"'just possible' zor ama mümkün; diğerleri kesin."),
 U("It's just possible that ...","It's just possible that she will come, but I'd be surprised.",["It's just possible that she will come, so I'm certain she will.","It's just possible that she will come. She has promised and never breaks promises."],"'just possible' zayıf ihtimaldir; kesinlikle ya da güçlü gerekçeyle çelişir.")],
"For all I know, ...":[
 S("A friend asks if Maria is still in the office. You haven't seen her for hours and have no information.","For all I know, she has gone home.",["I'm positive she has gone home.","There's no doubt she has gone home."],"Bilgin yok; 'For all I know' olabilir demektir. Diğerleri kesinlik bildirir."),
 M("Bildiğim kadarıyla, ... (bilmiyorum, olabilir)","For all I know, ...",["I'm positive (that) ...","There's no doubt that ..."],"'For all I know' kesin bilgisizliği gösterir."),
 U("For all I know, ...","For all I know, he is still waiting outside. I haven't checked.",["For all I know, he is waiting outside. I can see him from the window.","For all I know, he is waiting outside. I spoke to him a minute ago."],"'For all I know' bilgi eksikliğini gösterir; bilgi varsa kullanılmaz.")],
"It's conceivable that ...":[
 S("In a formal meeting, someone asks if the data could be wrong. You accept the possibility but have no proof.","It's conceivable that the data are wrong, but we need to check.",["There's no doubt that the data are wrong, but we need to check.","Without a doubt, the data are wrong, but we need to check."],"'Conceivable' akla yatkın, kanıtsız ihtimal demektir; diğerleri kesinlik bildirir."),
 M("... olması akla yatkın (resmî)","It's conceivable that ...",["There's no doubt that ...","Without a doubt, ..."],"'conceivable' makul bir ihtimaldir; diğerleri kesin."),
 U("It's conceivable that ...","It's conceivable that the delay was caused by weather, but we have no proof.",["It's conceivable that the delay was caused by weather, so we are completely certain.","It's conceivable that the delay was caused by weather. The report says it clearly."],"'conceivable' kanıtsız bir ihtimaldir; kesinlikle çelişmemeli.")],
"It's not very likely that ...":[
 S("Dan hates parties and said he would stay home tonight. A friend asks if he will come.","It's not very likely that he will come.",["It's quite likely that he will come.","There's no doubt that he will come."],"'not very likely' pek olası değil; diğerleri yüksek ihtimal ya da kesinlik."),
 M("... olması pek muhtemel değil","It's not very likely that ...",["It's quite likely that ...","There's no doubt that ..."],"'not very likely' düşük ihtimal; diğerleri yüksek."),
 U("It's not very likely that ...","It's not very likely that he will win. He has never played before.",["It's not very likely that he will win. He is the best player in the world.","It's not very likely that he will win, so I'm certain he will."],"Düşük ihtimal, deneyimsizlikle uyumludur.")],
"I doubt (that) ...":[
 S("Your friend says his dog will stop barking after one training lesson. You think one lesson isn't enough.","I doubt that one lesson will be enough.",["I'm sure that one lesson will be enough.","It's bound to be enough with one lesson."],"Şüphen var; 'I doubt that' kullanılır. Diğerleri eminlik bildirir."),
 M("... olduğundan şüpheliyim","I doubt (that) ...",["I'm sure (that) ...","I'm positive (that) ..."],"'I doubt' şüphe, diğerleri eminlik."),
 U("I doubt (that) ...","I doubt that the shop is open at this hour. It's midnight.",["I doubt that the shop is open at this hour. The sign says open 24 hours.","I doubt that the shop is open, so I'm sure it is."],"Şüphe ancak makul bir nedenle uyumludur.")],
"It's unlikely that ...":[
 S("The library is closed on Sundays. A friend wants to borrow a book there this Sunday.","It's unlikely that it will be open.",["It's bound to be open.","I'm sure it will be open."],"Pazar kapalı; 'It's unlikely that' düşük ihtimali anlatır."),
 M("... olması düşük ihtimal","It's unlikely that ...",["I'm sure (that) ...","It's bound to ..."],"'unlikely' düşük ihtimal; diğerleri kesinlik."),
 U("It's unlikely that ...","It's unlikely that we will see snow here in July.",["It's unlikely that we will see snow here. It falls every July.","It's unlikely that we will see snow here, so bring skis."],"'unlikely' ancak nadir olan bir durum için kullanılır.")],
"There's little chance that ...":[
 S("There is a huge traffic jam and your train leaves in five minutes. A friend asks if you will catch it.","There's little chance that we will catch it.",["I'm sure we will catch it.","There's no doubt we will catch it."],"Çok az ihtimal: 'little chance'; diğerleri kesinlik bildirir."),
 M("... ihtimali çok az","There's little chance that ...",["I'm positive (that) ...","There's no doubt that ..."],"'little chance' çok az ihtimal; diğerleri kesin."),
 U("There's little chance that ...","There's little chance that he will answer. His phone is off.",["There's little chance that he will answer. He is holding the phone.","There's little chance that he will answer, so he is bound to."],"Az ihtimal, kapalı telefonla uyumludur.")],
"There's no way that ...":[
 S("A friend claims she cooked dinner for forty people in ten minutes.","There's no way you cooked for forty people in ten minutes.",["I'm positive you cooked for forty people in ten minutes.","There's no doubt you cooked for forty people in ten minutes."],"İmkânsız bulunan şey için 'There's no way' denir; diğerleri doğru olduğunu söyler."),
 M("... olması imkânsız","There's no way that ...",["I'm positive (that) ...","Without a doubt, ..."],"'no way' imkânsız; diğerleri kesinlikle olur."),
 U("There's no way that ...","There's no way that I'll finish by noon. There are fifty pages left.",["There's no way that I'll finish by noon. There is only one page left.","There's no way that I'll finish by noon, so I'm sure I will."],"İmkânsızlık, kalan iş çokken mantıklıdır.")],
"It's highly unlikely that ...":[
 S("A friend says a man who never trains could win the city marathon.","It's highly unlikely that he will win.",["There's no doubt that he will win.","It's bound to be him who wins."],"Çok düşük ihtimal: 'highly unlikely'; diğerleri kesinlik bildirir."),
 M("... olması çok düşük ihtimal","It's highly unlikely that ...",["There's no doubt that ...","It's bound to ..."],"'highly unlikely' çok düşük ihtimal; diğerleri kesin."),
 U("It's highly unlikely that ...","It's highly unlikely that he will arrive on time. His flight hasn't taken off.",["It's highly unlikely that he will arrive on time. He is already waiting outside.","It's highly unlikely that he will arrive on time, so everyone is certain he will."],"Çok düşük ihtimal, uçağın kalkmamasıyla uyumludur.")],
"I very much doubt that ...":[
 S("There is a rumour that the cinema will give free tickets to everyone. You have never heard of such a thing.","I very much doubt that they will give free tickets.",["I'm positive that they will give free tickets.","There's no doubt that they will give free tickets."],"Güçlü şüphe: 'I very much doubt'; diğerleri eminlik bildirir."),
 M("... konusunda ciddi şüphelerim var","I very much doubt that ...",["I'm positive (that) ...","Without a doubt, ..."],"'very much doubt' güçlü şüphe; diğerleri kesinlik."),
 U("I very much doubt that ...","I very much doubt that he will apologise. He never does.",["I very much doubt that he will apologise. He always does.","I very much doubt that he will apologise, so I'm sure he will."],"Güçlü şüphe, 'never does' ile uyumludur.")],
"There's hardly any chance that ...":[
 S("A plan has many problems and the boss has already rejected it. A friend asks if it will work.","There's hardly any chance that it will work.",["There's a good chance that it will work.","There's no doubt that it will work."],"Neredeyse imkânsız: 'hardly any chance'; diğerleri yüksek ihtimal/kesinlik."),
 M("... ihtimali neredeyse yok","There's hardly any chance that ...",["There's a good chance that ...","There's no doubt that ..."],"'hardly any' neredeyse hiç; diğerleri yüksek ihtimal."),
 U("There's hardly any chance that ...","There's hardly any chance that it will rain. The sky is perfectly clear.",["There's hardly any chance that it will rain. Dark clouds cover the sky.","There's hardly any chance that it will rain, so take an umbrella."],"Yağmur ihtimali açık gökle uyumlu olarak çok düşüktür.")],
})
QX.update({
"It looks like ...":[
 S("You describe a photo: a small building with a sign saying 'Pizza' and a chef at the door.","It looks like a pizza shop.",["I doubt it's a pizza shop.","There's no way it's a pizza shop."],"Gördüğünden tahmin: 'It looks like'; diğerleri tersini söyler."),
 M("... gibi görünüyor (isimle)","It looks like ...",["I doubt (that) ...","There's no way that ..."],"'It looks like' görünüşe göre demektir; diğerleri şüphe/imkânsızlık."),
 U("It looks like ...","It looks like a cat in that tree.",["It looks like a cat, but I'm sure it's a dog.","It looks like my phone, so I'm certain it isn't."],"'looks like' benzerlik/görünüş bildirir; kesin olarak çelişmemeli.")],
"It looks as if ...":[
 S("A boy comes in from the garden with muddy shoes and dirty jeans.","It looks as if you've been playing in the mud.",["I doubt that you've been playing in the mud.","There's no way you've been playing in the mud."],"Görüntüden çıkarım: 'It looks as if'; diğerleri tersini söyler."),
 M("Sanki ... gibi görünüyor","It looks as if ...",["I doubt (that) ...","There's no way that ..."],"'looks as if' görünüşe göre; diğerleri olmadığını söyler."),
 U("It looks as if ...","It looks as if she is lost. She keeps checking her map.",["It looks as if she is lost. She walks confidently and knows every street.","It looks as if she is lost, so I'm sure she knows the way."],"Görünüş ile kanıt uyumlu olmalı.")],
"She seems to be ...":[
 S("You describe a photo: a girl is smiling widely and holding a gold medal.","She seems to be very happy.",["I doubt that she is very happy.","There's no way she is happy."],"Görüntüden izlenim: 'seems to be'; diğerleri tersini söyler."),
 M("... gibi görünüyor (kişi için)","She seems to be ...",["I doubt (that) ...","There's no way that ..."],"'seems to be' izlenimi; diğerleri olmadığını söyler."),
 U("She seems to be ...","He seems to be waiting for someone. He keeps checking his watch.",["He seems to be waiting for someone. He has just left the café for good.","He seems to be waiting for someone, so I'm sure he is walking home."],"İzlenim, gözlemle uyumlu olmalı.")],
"I'd guess that ...":[
 S("A friend shows you a photo of a man and asks how old he is. You have no information and want to give an estimate.","I'd guess that he's about sixty.",["I'm positive that he's exactly sixty.","There's no doubt that he's sixty."],"Tahmin: 'I'd guess'; fotoğraftan kesin yaş bilinemez, diğerleri kesinlik bildirir."),
 M("Tahminim ... / Sanırım ...","I'd guess that ...",["I'm positive (that) ...","There's no doubt that ..."],"'I'd guess' tahmin; diğerleri kesinlik."),
 U("I'd guess that ...","I'd guess that it costs about fifty euros, but check the price.",["I'd guess that it costs fifty euros. The tag says exactly fifty.","I'd guess that it costs fifty euros. I've just paid for it."],"'I'd guess' bilmediğin şey içindir; bilgi varsa tahmin gerekmez.")],
"My guess is that ...":[
 S("In a photo, people in red shirts are running onto a pitch with a ball.","My guess is that they are football players.",["I'm positive that they are football players.","There's no doubt that they are football players."],"Fotoğraftan tahmin: 'My guess is that'; diğerleri kesinlik."),
 M("Tahminim şu ki ...","My guess is that ...",["I'm positive (that) ...","There's no doubt that ..."],"'My guess is that' tahmin; diğerleri kesin."),
 U("My guess is that ...","My guess is that it's a bird, but I can't see it well.",["My guess is that it's a bird. I'm holding it, and it's definitely a bird.","My guess is that it's a bird, so I'm completely sure."],"Tahmin, emin olmamayı gerektirir.")],
"From what I can see, ...":[
 S("You are looking through a window at a classroom. The students are silent and bent over their papers.","From what I can see, they're taking a test.",["There's no way they're taking a test.","I very much doubt they're taking a test."],"Gördüğünden çıkarım: 'From what I can see'; diğerleri tersini söyler."),
 M("Gördüğüm kadarıyla, ...","From what I can see, ...",["There's no way that ...","I doubt (that) ..."],"'From what I can see' gözlem; diğerleri olmadığını söyler."),
 U("From what I can see, ...","From what I can see, the road is empty, so we can cross.",["From what I can see, which is nothing, the road is empty.","From what I can see, the road is empty, but I'm in a tunnel with my eyes closed."],"Bu kalıp gözleme dayanır; hiçbir şey göremeyen biri kullanmaz.")],
"Judging by ...":[
 S("A woman walks past with a tennis racket and a bag of tennis balls.","Judging by her bag, she's going to play tennis.",["Judging by her bag, she's going to the cinema.","Judging by her bag, she can't be going to play tennis."],"'Judging by' kanıttan sonuç çıkarır; diğerleri kanıtla uyuşmaz."),
 M("... bakılırsa, ...","Judging by ...",["I'm sure (that) ...","It's bound to ..."],"'Judging by' ... a bakılırsa demektir; diğerleri kesinlik/zorunlu."),
 U("Judging by ...","Judging by the empty plates, everyone enjoyed the dinner.",["Judging by the full plates left on the tables, everyone enjoyed the dinner.","Judging by the empty plates, nobody has eaten here today."],"Boş tabaklar yemeğin beğenildiğini gösterir; diğerleri kanıtla uyuşmaz.")],
"As far as I can tell, ...":[
 S("People at the bus stop look down the road and check their watches. A child asks why they are standing there.","As far as I can tell, they're waiting for a bus.",["There's hardly any chance they're waiting for a bus.","There's little chance they're waiting for a bus."],"'As far as I can tell' elindeki işaretlerden çıkarım yapar; diğerleri düşük ihtimal."),
 M("Anlayabildiğim kadarıyla, ...","As far as I can tell, ...",["There's hardly any chance that ...","There's little chance that ..."],"'As far as I can tell' bilgin ölçüsünde yargı; diğerleri düşük ihtimal."),
 U("As far as I can tell, ...","As far as I can tell, the machine works, but I'm no expert.",["As far as I can tell, the machine works. I am the engineer and I built it.","As far as I can tell, the machine is broken, and it works perfectly."],"Kalıp sınırlı bilgi ima eder; mühendis veya çelişki olmamalı.")],
"It gives the impression that ...":[
 S("A photo shows a restaurant with candles, white tablecloths and waiters in black.","It gives the impression that it's very expensive.",["There's hardly any chance that it's expensive.","It's highly unlikely that it's expensive."],"Görüntünün verdiği izlenim: 'gives the impression'; diğerleri düşük ihtimal."),
 M("... izlenimi veriyor","It gives the impression that ...",["There's hardly any chance that ...","I very much doubt that ..."],"'gives the impression' izlenim; diğerleri düşük ihtimal."),
 U("It gives the impression that ...","It gives the impression that he is shy. He rarely speaks.",["It gives the impression that he is shy. He talks loudly all the time.","It gives the impression that he is shy, so I know it for certain."],"İzlenim, gözlemle uyumlu olmalı.")],
"The picture suggests that ...":[
 S("A photo shows red and orange leaves covering the ground in a park.","The picture suggests that it's autumn.",["There's hardly any chance that it's autumn.","It's highly unlikely that it's autumn."],"Resimden çıkarım: 'suggests'; diğerleri düşük ihtimal."),
 M("Resim ... olduğunu düşündürüyor","The picture suggests that ...",["There's hardly any chance that ...","It's highly unlikely that ..."],"'suggests' düşündürüyor; diğerleri düşük ihtimal."),
 U("The picture suggests that ...","The graph suggests that sales are rising.",["The graph suggests that sales are rising, but the line goes straight down.","The graph suggests that sales are rising. I made it up in my head."],"'suggests' veriden çıkarımdır; veriyle çelişmemeli.")],
})
