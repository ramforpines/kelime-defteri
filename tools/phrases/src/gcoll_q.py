# Elle yazılmış sorular: Kolokasyonlar (iş, ekonomi, hukuk)
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
QX={
"fierce competition":[
 Q("Five phone companies are all trying to win the same customers with lower and lower prices. How could a journalist describe the market?","The market is full of fierce competition.",["The market is full of customer loyalty.","The market is full of heavy taxation."],"fierce competition = sert rekabet. Diğerleri fiyat savaşını anlatmaz."),
 Q("Which phrase means “sert, çetin rekabet”?","fierce competition",["customer loyalty","a growing market","heavy taxation"],"fierce competition = sert rekabet; customer loyalty = müşteri sadakati."),
 Q("Which sentence uses “fierce competition” correctly?","Small shops face fierce competition from online stores.",["Small shops face fierce competition from their favourite sofa.","Small shops face fierce competition from the court's decision."],"Rekabet rakip firmalar arasındadır; diğerleri rakip değil."),
],
"launch a product":[
 Q("A company has designed a new phone and will make it available in shops next week. What is it doing?","It is going to launch a product next week.",["It is going to meet a deadline next week.","It is going to hold a trial next week."],"launch a product = ürünü piyasaya sürmek. Diğerleri uymaz."),
 Q("Which phrase means “bir ürünü piyasaya sürmek”?","launch a product",["meet a deadline","curb inflation","commit a crime"],"launch a product = piyasaya sürmek."),
 Q("Which sentence uses “launch a product” correctly?","The firm will launch a product at the technology fair.",["The firm will launch a product in the prison next month.","The firm will launch a product to curb the national inflation."],"launch a product şirket işidir; diğerleri hukuk/ekonomi politikasına ait."),
],
"meet a deadline":[
 Q("A designer must send the files by Friday at noon and has been working all night. What is she trying to do?","She is trying to meet a deadline.",["She is trying to launch a product.","She is trying to hold a trial."],"meet a deadline = son tarihe yetişmek. Diğerleri uymaz."),
 Q("Which phrase means “son teslim tarihine yetişmek”?","meet a deadline",["serve a sentence","balance the budget","launch a product"],"meet a deadline = süreye yetişmek."),
 Q("Which sentence uses “meet a deadline” correctly?","We must work faster to meet the deadline on Friday.",["We must work faster to meet the deadline of the prison cell.","We must work faster to meet the deadline of inflation."],"Teslim süresi bir işe aittir; diğerleri yanlış bağlam."),
],
"a growing market":[
 Q("More people buy vegan food every year, and sales are rising. How could an analyst describe vegan food?","Vegan food is a growing market.",["Vegan food is a fierce competition.","Vegan food is a fair trial."],"a growing market = büyüyen pazar. Diğerleri uymaz."),
 Q("Which phrase means “büyüyen pazar”?","a growing market",["rising unemployment","heavy taxation","an economic slowdown"],"a growing market = büyüyen pazar; diğerleri olumsuz ekonomik durumlar."),
 Q("Which sentence uses “a growing market” correctly?","Online education is a growing market for young businesses.",["Online education is a growing market for criminals in prison.","Online education is a growing market that is getting smaller."],"Pazar büyüme anlamı taşır; diğerleri çelişir."),
],
"customer loyalty":[
 Q("A coffee shop gives free coffee after ten visits, so people keep coming back. What is it trying to build?","It is trying to build customer loyalty.",["It is trying to build fierce competition.","It is trying to build a rising crime rate."],"customer loyalty = müşteri sadakati. Diğerleri uymaz."),
 Q("Which phrase means “müşteri sadakati”?","customer loyalty",["a growing market","fierce competition","a fair trial"],"customer loyalty = müşterinin markaya bağlılığı."),
 Q("Which sentence uses “customer loyalty” correctly?","Good service and fair prices create customer loyalty.",["Good service and fair prices create customer loyalty to the court.","Good service and fair prices create customer loyalty tax."],"Sadakat müşteri-marka ilişkisidir; diğerleri alakasız."),
],
"curb inflation":[
 Q("Prices rose by 40% this year. What is the central bank trying to do?","It is trying to curb inflation.",["It is trying to launch inflation.","It is trying to hold inflation."],"curb inflation = enflasyonu dizginlemek. Diğerleri bu bağlamda kullanılmaz."),
 Q("Which phrase means “enflasyonu dizginlemek”?","curb inflation",["balance the budget","launch a product","hold a trial"],"curb inflation = enflasyonu düşürmek."),
 Q("Which sentence uses “curb inflation” correctly?","The government raised interest rates to curb inflation.",["The government raised prices to curb inflation.","The government printed more money to curb inflation."],"Faiz artırmak enflasyonu dizginlemeye yarar; diğerleri enflasyonu artırır."),
],
"an economic slowdown":[
 Q("Factories are producing less and fewer new jobs are being created. How could a reporter describe this?","The country is facing an economic slowdown.",["The country is facing a fair trial.","The country is facing customer loyalty."],"an economic slowdown = ekonomik yavaşlama. Diğerleri uymaz."),
 Q("Which phrase means “ekonomik yavaşlama”?","an economic slowdown",["a growing market","heavy taxation","a rising crime rate"],"an economic slowdown = ekonomik yavaşlama."),
 Q("Which sentence uses “an economic slowdown” correctly?","An economic slowdown has led to fewer new jobs.",["An economic slowdown has led to a record number of new jobs.","An economic slowdown has led to a very fair trial."],"Yavaşlama iş kaybına yol açar; diğeri çelişir."),
],
"rising unemployment":[
 Q("Every month, more people lose their jobs and fewer companies are hiring. What problem is this?","This is a problem of rising unemployment.",["This is a problem of customer loyalty.","This is a problem of a fair trial."],"rising unemployment = artan işsizlik. Diğerleri uymaz."),
 Q("Which phrase means “artan işsizlik”?","rising unemployment",["a growing market","a rising crime rate","heavy taxation"],"rising unemployment = işsizliğin artması."),
 Q("Which sentence uses “rising unemployment” correctly?","Rising unemployment makes many families worried about money.",["Rising unemployment makes many shops sell new products.","Rising unemployment makes judges hold trials."],"İşsizlik artışı aileleri endişelendirir; diğerleri alakasız."),
],
"heavy taxation":[
 Q("A shop owner says almost half of his income goes to the government in taxes. What is his complaint?","His complaint is about heavy taxation.",["His complaint is about customer loyalty.","His complaint is about a fair trial."],"heavy taxation = ağır vergilendirme. Diğerleri uymaz."),
 Q("Which phrase means “ağır vergilendirme”?","heavy taxation",["curb inflation","fierce competition","balance the budget"],"heavy taxation = yüksek vergi yükü."),
 Q("Which sentence uses “heavy taxation” correctly?","Heavy taxation makes it hard for small firms to grow.",["Heavy taxation makes it easy for small firms to grow.","Heavy taxation makes the sky heavy for firms."],"Ağır vergi büyümeyi zorlaştırır; diğerleri çelişir."),
],
"balance the budget":[
 Q("A government spends more than it earns this year. What does the finance minister want to do?","She wants to balance the budget.",["She wants to meet a deadline.","She wants to hold a trial."],"balance the budget = bütçeyi dengelemek. Diğerleri uymaz."),
 Q("Which phrase means “bütçeyi dengelemek”?","balance the budget",["curb inflation","launch a product","serve a sentence"],"balance the budget = gelir-gideri eşitlemek."),
 Q("Which sentence uses “balance the budget” correctly?","The city cut spending to balance the budget.",["The city cut a trial to balance the budget.","The city cut the crime to balance the budget."],"Bütçe harcamayı kısmakla dengelenir; diğerleri anlamsız."),
],
"commit a crime":[
 Q("A police officer says a man broke into a house and stole jewellery. What did he do?","He committed a crime last night.",["He launched a crime last night.","He served a crime last night."],"commit a crime = suç işlemek. Diğerleri uymaz."),
 Q("Which phrase means “suç işlemek”?","commit a crime",["serve a sentence","hold a trial","a fair trial"],"commit a crime = suç işlemek."),
 Q("Which sentence uses “commit a crime” correctly?","He didn't commit the crime, so the police released him.",["He didn't commit the crime, so he went to prison for it.","He didn't commit the crime, so the court gave him a sentence."],"Suçu işlemediyse serbest bırakılır; diğerleri çelişir."),
],
"a fair trial":[
 Q("A lawyer says every accused person has the right to defend themselves in court with equal rules. What is this right?","It is the right to a fair trial.",["It is the right to customer loyalty.","It is the right to heavy taxation."],"a fair trial = adil yargılama. Diğerleri uymaz."),
 Q("Which phrase means “adil yargılama”?","a fair trial",["a rising crime rate","hold a trial","serve a sentence"],"a fair trial = adil yargılanma hakkı."),
 Q("Which sentence uses “a fair trial” correctly?","The accused man says he didn't get a fair trial.",["The accused man says he got a fair trial from his boss.","The accused man says he didn't get a fair trial of milk."],"Adil yargılama mahkeme süreciyle ilgilidir; diğerleri anlamsız."),
],
"serve a sentence":[
 Q("A judge sent a thief to prison for three years. What must the thief do now?","He has to serve a sentence in prison.",["He has to launch a sentence in prison.","He has to hold a sentence in prison."],"serve a sentence = cezasını çekmek. Diğerleri uymaz."),
 Q("Which phrase means “cezasını çekmek”?","serve a sentence",["commit a crime","hold a trial","a fair trial"],"serve a sentence = hapis cezasını çekmek."),
 Q("Which sentence uses “serve a sentence” correctly?","She served a sentence of two years for fraud.",["She served a sentence of two years in a restaurant.","She served a sentence of two years on a shelf."],"serve a sentence hapis cezasıdır; diğerleri anlamsız."),
],
"a rising crime rate":[
 Q("Police records show more burglaries and thefts than last year. How could the mayor describe this?","The city has a rising crime rate.",["The city has a growing market.","The city has customer loyalty."],"a rising crime rate = artan suç oranı. Diğerleri uymaz."),
 Q("Which phrase means “artan suç oranı”?","a rising crime rate",["rising unemployment","an economic slowdown","heavy taxation"],"a rising crime rate = suçun artması."),
 Q("Which sentence uses “a rising crime rate” correctly?","A rising crime rate means people feel unsafe at night.",["A rising crime rate means fewer crimes every year.","A rising crime rate means more customers in the shop."],"Suç oranı artınca insanlar kendini güvensiz hisseder; diğerleri çelişir."),
],
"hold a trial":[
 Q("A court has decided to hear the case of a man accused of stealing. What will the court do?","The court will hold a trial next month.",["The court will curb a trial next month.","The court will serve a trial next month."],"hold a trial = yargılama yapmak. Diğerleri uymaz."),
 Q("Which phrase means “yargılama yapmak, dava görmek”?","hold a trial",["commit a crime","serve a sentence","launch a product"],"hold a trial = mahkemenin dava görmesi."),
 Q("Which sentence uses “hold a trial” correctly?","The judge decided to hold a trial in the main court.",["The judge decided to hold a trial in the football match.","The judge decided to hold a trial for a new phone."],"Yargılama mahkemede yapılır; diğerleri alakasız."),
],
}

# Düzeltmeler
QX["curb inflation"][0]=Q("Prices rose by 40% this year. What is the central bank trying to do?","It is trying to curb inflation.",["It is trying to launch inflation.","It is trying to serve inflation."],"curb inflation = enflasyonu dizginlemek. Diğer fiiller bu isimle kolokasyon oluşturmaz.")
QX["curb inflation"][2]=Q("Which sentence uses “curb inflation” correctly?","The government raised interest rates to curb inflation.",["The government raised interest rates to curb unemployment, so more people lost jobs.","The government raised interest rates to curb a crime, so the court met."],"Faiz artırımı enflasyonu dizginlemek içindir; diğerleri ilgisiz hedefler.")
QX["fierce competition"][2]=Q("Which sentence uses “fierce competition” correctly?","Small shops face fierce competition from big online stores.",["Small shops face fierce competition from the judge in the court.","Small shops face fierce competition from the criminal in prison."],"Rekabet rakip şirketler arasındadır; yargıç/mahkum rakip değildir.")
QX["meet a deadline"][2]=Q("Which sentence uses “meet a deadline” correctly?","We must work faster to meet the deadline on Friday.",["We must work faster to meet the sentence on Friday.","We must work faster to meet the inflation on Friday."],"meet a deadline = süreye yetişmek; diğer isimlerle kolokasyon yok.")
QX["customer loyalty"][2]=Q("Which sentence uses “customer loyalty” correctly?","Good service and fair prices create customer loyalty.",["Good service and fair prices create customer unemployment.","Good service and fair prices create customer inflation."],"Sadakat (loyalty) müşteriyle birlikte kullanılır; diğerleri kolokasyon dışı.")
QX["heavy taxation"][2]=Q("Which sentence uses “heavy taxation” correctly?","Heavy taxation makes it hard for small firms to grow.",["Heavy taxation makes it easy for small firms to grow because they keep everything.","Heavy taxation means companies pay no tax at all."],"Ağır vergi yük getirir; diğerleri çelişir.")
QX["balance the budget"][2]=Q("Which sentence uses “balance the budget” correctly?","The city cut spending to balance the budget.",["The city spent twice as much to balance the budget.","The city borrowed more every month to balance the budget."],"Bütçeyi dengelemek için harcamayı azaltmak gerekir; diğerleri açığı büyütür.")
QX["a growing market"][2]=Q("Which sentence uses “a growing market” correctly?","Online education is a growing market for new businesses.",["Online education is a growing market, so sales are falling every year.","Online education is a growing market, so fewer people buy it each year."],"Büyüyen pazarda satışlar artar; diğerleri çelişir.")
QX["rising unemployment"][2]=Q("Which sentence uses “rising unemployment” correctly?","Rising unemployment makes many families worried about money.",["Rising unemployment means more companies are hiring every day.","Rising unemployment means everyone has found a job."],"İşsizlik artışı olumsuzdur; diğerleri çelişir.")
QX["an economic slowdown"][2]=Q("Which sentence uses “an economic slowdown” correctly?","An economic slowdown has led to fewer new jobs.",["An economic slowdown has led to record growth and new jobs.","An economic slowdown has led to factories working faster."],"Yavaşlama iş kaybına yol açar; diğerleri çelişir.")
QX["a fair trial"][2]=Q("Which sentence uses “a fair trial” correctly?","The accused man says he didn't get a fair trial.",["The accused man says he didn't get a fair salary.","The accused man says he didn't get a fair market."],"a fair trial = adil yargılama; diğerleri farklı kolokasyonlar.")
QX["commit a crime"][2]=Q("Which sentence uses “commit a crime” correctly?","He didn't commit the crime, so the police released him.",["He didn't commit the crime, so he went to prison for it.","He didn't commit the crime, so the court gave him a sentence."],"Suçu işlemediyse serbest bırakılır; diğerleri çelişir.")
QX["serve a sentence"][2]=Q("Which sentence uses “serve a sentence” correctly?","She served a sentence of two years for fraud.",["She served a sentence of two years in a shop for customers.","She served a sentence of two years in a growing market."],"serve a sentence = hapis cezası çekmek; diğerleri anlamsız.")
QX["hold a trial"][2]=Q("Which sentence uses “hold a trial” correctly?","The judge decided to hold a trial in the main court.",["The judge decided to hold a trial of a new phone.","The judge decided to hold a trial for the football match."],"Yargılama mahkemede yapılır; diğerleri alakasız.")
