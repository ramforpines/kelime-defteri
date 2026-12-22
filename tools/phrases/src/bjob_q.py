# Elle yazılmış kalıp soruları. f1: durum->kalıp, f2: Türkçe->kalıp, f4: doğru kullanım.
def S(q,c,w,e):return {'q':q+' What could you say?','c':c,'w':w,'e':e}
def M(tr,c,w,e):return {'q':'Which phrase means “%s”?'%tr,'c':c,'w':w,'e':e}
def U(k,c,w,e):return {'q':'Which sentence uses “%s” correctly?'%k.replace(' ...','').replace('...','').strip(),'c':c,'w':w,'e':e}
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
def N(ctx):return ctx+' What does the speaker mean?'
QX={}
QX.update({
"I am writing to apply for the position of ...":[
 S("You saw a job advert for a cashier. You start the first line of your formal letter.","I am writing to apply for the position of cashier.",["I am writing to accept the position of cashier.","I am writing to resign from the position of cashier."],"Başvuru mektubunun açılışı 'apply for' ile yapılır; 'accept' teklifi kabul, 'resign' istifa anlamına gelir."),
 M("... pozisyonuna başvurmak için yazıyorum","I am writing to apply for the position of ...",["I would be grateful for the opportunity to ...","I look forward to hearing from you."],"'apply for the position' başvuru anlamındadır; diğerleri başka işlevler (fırsat isteme, yanıt bekleme)."),
 Q(N('“Dear Ms Gray, I am writing to apply for the position of chef.”'),
   'I would like to be considered for that job.',
   ['I would like to know where your chef works.', 'I am sending you my opinion about your chef.', 'I am offering you a job as a chef with us.'],
   "'apply for the position' işe başvurmaktır; 'position' burada konum ya da görüş değildir.")],
"I have experience in ...":[
 S("An interviewer asks if you have worked with customers. You worked in a shop for two years.","I have experience in customer service. I worked in a shop.",["I'd like to know more about customer service. I worked in a shop.","I look forward to hearing from you about customer service."],"Deneyimini 'I have experience in' ile söylersin; diğerleri bilgi isteme ya da mektup kapanışı."),
 M("... konusunda deneyimim var","I have experience in ...",["I'd like to know more about ...","I have always been interested in ..."],"'experience' deneyim demektir; diğerleri bilgi isteme ve ilgi duyma."),
 Q(N('“I have experience in looking after young children.”'),
   'I have done this kind of work before.',
   ['I have done an experiment with children.', 'I would like to learn how to do this work.', 'I once had an unusual event with a child.'],
   "'experience in' iş deneyimidir; 'experiment' (deney) ya da başından geçen tek bir olay değildir.")],
"I would be grateful for the opportunity to ...":[
 S("You are ending a formal application letter. You want to ask them to give you a chance to be interviewed.","I would be grateful for the opportunity to attend an interview.",["I would be grateful to inform you that I no longer want an interview.","I'd rather not have the opportunity to meet you for an interview."],"Mülakat fırsatı rica etmek için 'I would be grateful for the opportunity to' kullanılır; diğerleri istemediğini söyler."),
 M("... fırsatı için minnettar olurum","I would be grateful for the opportunity to ...",["I am writing to apply for the position of ...","I look forward to hearing from you."],"Bu kalıp resmî bir fırsat rica eder; diğerleri başvuru açılışı ve yanıt bekleme."),
 Q(N('“I would be grateful for the opportunity to show you my designs.”'),
   'I would very much like a chance to do this.',
   ['I was very thankful when you let me do this.', 'I will agree to do this if you pay me well.', 'I am sure you will be grateful to see them.'],
   "'would be grateful for the opportunity' kibar bir istektir; geçmiş bir teşekkür ya da şart değildir.")],
"I enclose my CV.":[
 S("You are the applicant. You are finishing a formal email, and you have attached your CV and two references.","I enclose my CV and two references.",["I received your CV and two references.","Could you send me your CV and two references?"],"Ekli belgeleri 'I enclose' ile bildirirsin; diğerleri yanlış kişi/yönü anlatır."),
 M("Özgeçmişimi ekte sunuyorum.","I enclose my CV.",["I look forward to hearing from you.","I'm good at working in a team."],"'enclose' ekte sunmak demektir; diğerleri yanıt bekleme ve yetenek belirtme."),
 Q(N('“I enclose my CV and two references.”'),
   'I am sending these papers with this letter.',
   ['I will send these papers if you ask for them.', 'I am closing my file of papers for this year.', 'I would like you to send these papers to me.'],
   "'I enclose' 'ekte gönderiyorum' demektir; kapatmak (close) ya da sonra göndermek değildir.")],
"I look forward to hearing from you.":[
 S("You are ending a formal job email. You are waiting for their reply.","Thank you for your time. I look forward to hearing from you.",["Thank you for your time. I'm used to working under pressure.","Thank you for your time. What are the working hours?"],"Mektup kapanışında yanıt beklediğini 'I look forward to hearing from you' ile söylersin."),
 M("Yanıtınızı bekliyorum.","I look forward to hearing from you.",["I enclose my CV.","I'm good at working in a team."],"Bu kalıp resmî kapanıştır; diğerleri ek belge ve yetenek bildirir."),
 Q(N('“I look forward to hearing from you about my application.”'),
   'I hope to get your answer and am waiting for it.',
   ['I am looking ahead while I listen to your voice.', 'I expect you to answer today without any delay.', 'I was glad when I heard from you some time ago.'],
   "'look forward to' 'dört gözle beklemek' demektir; ileriye bakmak ya da emir değildir.")],
"I'm good at working in a team.":[
 S("An interviewer asks how you work with others. You want to show you are a good teammate.","I'm good at working in a team. I always help my colleagues.",["I'm bad at working in a team, so I help my colleagues.","My greatest weakness is working in a team."],"Güçlü yönünü 'I'm good at' ile söylersin; diğerleri olumsuz yön bildirir."),
 M("Takım çalışmasında iyiyim.","I'm good at working in a team.",["I'm used to working under pressure.","My greatest weakness is ..."],"'good at' bir konuda iyi olmak; diğerleri baskıya alışkınlık ve zayıf yön."),
 Q(N("“I'm good at working in a team, so group projects suit me.”"),
   'I do well when I work with other people.',
   ['I like to play sports in a team at weekends.', 'I am a kind person to the people I work with.', 'I am the best one in any team that I join.'],
   "'good at' 'bir şeyde iyi/becerikli' demektir; 'good to' (iyi davranan) ya da 'en iyi' değildir.")],
"My greatest weakness is ...":[
 S("An interviewer asks about your weaknesses. You honestly say you get nervous when you speak in public.","My greatest weakness is speaking in public, but I'm practising.",["My main strength is speaking in public, but I'm practising.","I'm good at speaking in public, but I'm practising."],"Zayıf yönünü 'greatest weakness' ile söylersin; diğerleri güçlü yön bildirir ve 'but' ile çelişir."),
 M("En büyük zayıf noktam ...","My greatest weakness is ...",["My main strength is ...","I'm good at working in a team."],"'weakness' zayıf yön; 'strength' güçlü yöndür."),
 Q(N('“My greatest weakness is that I find it hard to say no.”'),
   'This is the point I most need to improve.',
   ['This is the thing that makes me feel tired.', 'This is what I like more than anything.', 'This is the reason why I left my last job.'],
   "Mülakatta 'weakness' zayıf yöndür; bedensel halsizlik ya da 'düşkünlük' değildir.")],
"I'm used to working under pressure.":[
 S("The interviewer says the office is very busy before deadlines. You have worked in a busy café before.","That's fine. I'm used to working under pressure.",["That's fine. I'm not used to working under pressure.","That's fine. My greatest weakness is working under pressure."],"Alışkın olduğunu 'I'm used to' ile söylersin; diğerleri 'That's fine' ile çelişir."),
 M("Baskı altında çalışmaya alışkınım.","I'm used to working under pressure.",["I'm good at working in a team.","I have experience in ..."],"'used to + -ing' alışkın olmak; diğerleri takım çalışması ve deneyim."),
 Q(N("“Night shifts are fine. I'm used to working under pressure.”"),
   'Doing a stressful job is normal for me.',
   ['In the past I had a stressful job, but not now.', 'I am being used by people who push me at work.', 'I like to work in a room below ground level.'],
   "'be used to -ing' alışkın olmaktır; 'used to do' (eskiden yapardım) değildir.")],
"Where do you see yourself in five years?":[
 S("You are the interviewer. You want to ask the candidate about his future plans.","Where do you see yourself in five years?",["Where did you see yourself five years ago?","Where can I see you in five minutes?"],"Gelecek planı sormak için 'in five years' kullanılır; diğerleri geçmiş veya alakasız."),
 M("Beş yıl sonra kendini nerede görüyorsun?","Where do you see yourself in five years?",["Could you tell me about the salary?","When will I hear from you?"],"Bu, adayın geleceğe bakışını soran mülakat sorusudur."),
 Q(N("A: You've told us about your past. Where do you see yourself in five years?"),
   'What do you hope to be doing by then?',
   ['Which city can you see from where you are?', 'How do you think you look to other people?', 'What were you doing five years before now?'],
   "Mülakat sorusu gelecek hedeflerini sorar; 'see' gözle görmek değildir.")],
"My main strength is ...":[
 S("An interviewer asks about your best quality. You are very organised.","My main strength is that I'm very organised.",["My main weakness is that I'm very organised.","I'd like to know more about being organised."],"Güçlü yönünü 'main strength' ile söylersin; 'weakness' zayıf yön, diğeri bilgi isteme."),
 M("En büyük gücüm ...","My main strength is ...",["My greatest weakness is ...","I have always been interested in ..."],"'strength' güçlü yön; 'weakness' zayıf yön."),
 Q(N('“My main strength is solving problems calmly.”'),
   'This is what I am best at.',
   ['This is how I became strong.', 'This is the hardest thing for me.', 'This is the only thing that I can do.'],
   "'main strength' en güçlü yöndür; kas gücü ya da tek beceri değildir.")],
"I have always been interested in ...":[
 S("An interviewer at an art museum asks why you applied. You have loved painting since childhood.","I have always been interested in art. I paint every weekend.",["I have never been interested in art. I paint every weekend.","I'm afraid I'm not interested in art. I paint every weekend."],"Süregelen ilgi 'have always been interested in' ile; diğerleri ilgisizlik bildirir."),
 M("Her zaman ... ile ilgilendim","I have always been interested in ...",["I have experience in ...","I'm used to working under pressure."],"'interested in' ilgi duymak; diğerleri deneyim ve güçlü yön."),
 Q(N('“I have always been interested in how buildings are designed.”'),
   'This subject has attracted me for a long time.',
   ['I have always earned interest from building.', 'I was interested in this once, when I was young.', 'I have always worked as a designer of buildings.'],
   "'have been interested in' süren bir ilgidir; faiz (interest) ya da meslek değildir.")],
"That's a good question.":[
 S("The interviewer asks you something unexpected: 'Why do you want to work here and not at another company?' You need a moment to think.","That's a good question. Let me think for a moment.",["That's a good answer. Let me think for a moment.","That's a bad question, so I won't think about it."],"Soruyu takdir edip zaman kazanmak için 'That's a good question'; 'answer' yanlış kişide, diğeri kaba."),
 M("Bu güzel bir soru.","That's a good question.",["I enclose my CV.","I look forward to hearing from you."],"Soruyu takdir etmek içindir; diğerleri yazılı mektup kalıplarıdır."),
 Q(N("A: Why should we choose you? B: That's a good question."),
   'I need a moment before I give my answer.',
   ["I don't think that you should have asked.", 'I am going to ask you the same thing now.', 'I refuse to answer a question like that.'],
   'Bu kalıp düşünmek için zaman kazandırır; soruyu eleştirmek ya da reddetmek değildir.')],
"What are the working hours?":[
 S("You have been offered a job in a shop. You want to know when you start and finish each day.","What are the working hours?",["Is there any training?","Could you tell me about the salary?"],"Çalışma saatlerini 'working hours' ile sorarsın; diğerleri eğitim ve maaş sorar."),
 M("Çalışma saatleri nedir?","What are the working hours?",["Is there any training?","Could you tell me about the salary?"],"'working hours' çalışma saatleridir; diğerleri eğitim ve maaş."),
 Q(N('“Before I decide, what are the working hours?”'),
   'When would I start and finish each day?',
   ['How long would it take me to get to work?', 'How much would I earn for each hour there?', 'Which hours is the machine working properly?'],
   "'working hours' mesai saatleridir; saat ücreti ya da yol süresi değildir.")],
"Could you tell me about the salary?":[
 S("The interview is ending. You want to know how much you will earn.","Could you tell me about the salary and benefits?",["What are the working hours and the holidays?","Is there any training and extra support?"],"Maaş sormak için 'salary'; diğerleri saatler ve eğitim sorar."),
 M("Maaş hakkında bilgi verebilir misiniz?","Could you tell me about the salary?",["What are the working hours?","When will I hear from you?"],"'salary' maaş; diğerleri saat ve karar zamanı."),
 Q(N('“The job sounds great. Could you tell me about the salary?”'),
   'I would like to know how much it pays.',
   ['I would like to know when it will start.', 'Please tell me who I would be working for.', 'Please tell me about the food that you serve.'],
   "'salary' maaştır; 'celery' (kereviz) ile karıştırmayın.")],
"When will I hear from you?":[
 S("The interview is over. You want to know when they will contact you about their decision.","Thank you. When will I hear from you?",["Thank you. What are the working hours?","Thank you. Is there any training?"],"Karar zamanını 'When will I hear from you?' ile sorarsın; diğerleri saat ve eğitim."),
 M("Ne zaman haber alacağım?","When will I hear from you?",["What are the working hours?","Is there any training?"],"'hear from you' haber almak; diğerleri saat ve eğitim."),
 Q(N('“Thank you for seeing me. When will I hear from you?”'),
   'By what time can I expect your decision?',
   ['When will I be able to hear you more clearly?', 'What time should I telephone you this evening?', 'When did you first hear about me and my work?'],
   "'hear from' birinden haber almaktır; işitme ile ilgisi yoktur.")],
"I'd like to know more about ...":[
 S("The interviewer asks if you have questions about the company. You are curious about your future manager.","Yes. I'd like to know more about the manager.",["Yes. My greatest weakness is the manager.","Yes. I look forward to hearing from the manager."],"Merakını 'I'd like to know more about' ile söylersin; diğerleri alakasız kalıplardır."),
 M("... hakkında daha fazla bilgi almak isterim","I'd like to know more about ...",["I have always been interested in ...","I have experience in ..."],"'know more about' daha fazla bilgi istemek; diğerleri ilgi ve deneyim."),
 Q(N("“I'd like to know more about the evening shifts.”"),
   'Could you give me further details on this?',
   ['I already know more than enough about this.', 'I would like to work more of these shifts.', 'I want to tell you more about what I know.'],
   "'I'd like to know more about' bilgi isteme kalıbıdır; daha çok çalışma isteği değildir.")],
"Is there any training?":[
 S("You got the job, but you have never used their software. You want to learn it before you start.","Is there any training for new staff?",["What are the working hours for new staff?","Could you tell me about the salary for new staff?"],"Eğitim sormak için 'training'; diğerleri saat ve maaş sorar."),
 M("Eğitim veriliyor mu?","Is there any training?",["What are the working hours?","Could you tell me about the salary?"],"'training' eğitimdir; diğerleri saat ve maaş."),
 Q(N("“I've never worked in a shop. Is there any training?”"),
   'Will someone teach me how to do the job?',
   ['Is there a train that goes near the shop?', 'Do I need to have done this job before?', 'Is there a gym where the staff can exercise?'],
   "'training' iş eğitimidir; tren (train) ya da spor antrenmanı değildir.")],
})
