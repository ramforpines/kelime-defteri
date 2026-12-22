# Elle yazılmış sorular: Telefon ve e-posta
def N(ctx):return ctx+' What does the speaker mean?'
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
QX={
"Could I speak to ...":[
 Q("You call a company and want to talk to Ms Carter in accounts. What could you say?","Good morning. Could I speak to Ms Carter, please?",["Good morning. I'll pass on the message to Ms Carter, please.","Good morning. Thank you for calling Ms Carter, please."],"Could I speak to ... = ... ile görüşebilir miyim? Diğerleri arayan kişinin sözü değildir."),
 Q("Which phrase means “... ile görüşebilir miyim?”?","Could I speak to ...",["Could you hold on ...","Can I take a message ...","I'm calling about ..."],"Could I speak to ... = görüşmek istemek."),
 Q(N('Hello, could I speak to Ms Demir, please?'),
   "I'd like to talk with her on the phone.",
   ["I'd like to know if I'm able to talk.", "I'd like to speak instead of her."],
   'Telefonda istenen kişiyle görüşme ricasıdır.'),
],
"I'm calling about ...":[
 Q("You see a job advert and call the company to ask about it. How do you explain why you're calling?","Hello, I'm calling about the job advert in the paper.",["Hello, I'm returning your call about the job advert in the paper.","Hello, I'm afraid he's not available about the job advert in the paper."],"I'm calling about ... = ... hakkında arıyorum (ilk arama). Diğerleri uymaz."),
 Q("Which phrase means “... hakkında arıyorum”?","I'm calling about ...",["I'm returning your call about ...","Thank you for calling ...","I am writing to ..."],"I'm calling about ... = arama nedenini söyler; returning your call = geri arama."),
 Q(N("Good morning. I'm calling about the flat in your advert."),
   'That is the reason for my phone call.',
   ["I'm shouting from somewhere near the flat.", "I'm calling someone who lives in the flat."],
   "'call about' arama sebebini söyler; bağırmak değil."),
],
"I'm returning your call about ...":[
 Q("A company left you a voicemail yesterday. Now you phone them back. How could you begin?","Hello, I'm returning your call about my order.",["Hello, I'm calling about your voicemail, so thank you for calling.","Hello, I'm afraid he's not available to take your call about my order."],"I'm returning your call = sizin aramanıza dönüyorum. Diğerleri uymaz."),
 Q("Which phrase means “... hakkındaki aramanıza geri dönüyorum”?","I'm returning your call about ...",["I'm calling about ...","Could you ask him to call me back ...","I'll pass on the message to ..."],"I'm returning your call about ... = geri dönüş araması."),
 Q(N("Hi, I'm returning your call about the order."),
   "You phoned me, so I'm phoning you back.",
   ["I'm giving back something you lent me.", 'I want to cancel the call you made to me.'],
   "'return a call' geri aramaktır; bir şeyi iade etmek değil."),
],
"Could you put me through to ...":[
 Q("The receptionist answers. You need the technical support department. What could you say?","Could you put me through to technical support, please?",["Could you hold on to technical support, please?","Could you take a message for technical support, please?"],"put me through to = beni ... a bağlamak. Diğerleri uymaz."),
 Q("Which phrase means “Beni ...'a bağlayabilir misiniz?”?","Could you put me through to ...",["Could you hold on ...","Could I speak to ...","Can I take a message ..."],"put through = telefonu bağlamak."),
 Q(N('Could you put me through to the accounts department?'),
   'Please connect my call to them.',
   ['Please help me to finish their work.', 'Please show me the way to their office.'],
   "'put through' telefonu bağlamaktır; zor bir şeyden geçirmek değil."),
],
"Could you hold on ...":[
 Q("A caller wants Mr Brown, but you have to find him. What could you say?","Could you hold on a moment? I'll get him.",["Could you put me through a moment? I'll get him.","Could you call me back a moment? I'll get him."],"hold on = hatta beklemek. Diğerleri uymaz."),
 Q("Which phrase means “... biraz bekler misiniz?”?","Could you hold on ...",["Could you put me through to ...","I'll pass on the message to ...","Could I speak to ..."],"Could you hold on ... = hatta bekle."),
 Q(N('Could you hold on a moment?'),
   "Please wait and don't hang up.",
   ['Please take this in your hand.', 'Please continue with your story.'],
   "'hold on' telefonda beklemektir; tutunmak ya da 'carry on' değil."),
],
"Can I take a message ...":[
 Q("Someone calls for your colleague, who is out. What could you say?","I'm afraid she's out. Can I take a message?",["I'm afraid she's out. Could I speak to her?","I'm afraid she's out. I'm calling about her message."],"Can I take a message? = mesaj alabilir miyim? Diğerleri uymaz."),
 Q("Which phrase means “Mesaj alabilir miyim?”?","Can I take a message ...",["Could you ask him to call me back ...","I'll pass on the message to ...","Could you hold on ..."],"Can I take a message? = karşı tarafın söyleyeceği mesajı not etmek."),
 Q(N("She's out at the moment. Can I take a message?"),
   'Shall I write down what you want to tell her?',
   ['May I pick up the letter you left for her?', 'Could you give me the text she sent you?'],
   "'take a message' not almaktır; bir şeyi alıp götürmek değil."),
],
"Could you ask him to call me back ...":[
 Q("You call Mr Green but he's not there. You want him to phone you. What could you say?","Could you ask him to call me back on 555 0123?",["Could you ask him to pass on the message to 555 0123?","Could you ask him to hold on 555 0123?"],"call me back = beni geri arasın. Diğerleri uymaz."),
 Q("Which phrase means “Beni geri aramasını söyler misiniz?”?","Could you ask him to call me back ...",["I'll pass on the message to ...","Can I take a message ...","I'm returning your call about ..."],"Could you ask him to call me back = geri arama isteği."),
 Q(N("I'm busy now. Could you ask him to call me back?"),
   'Please tell him to phone me later.',
   ['Please tell him to come back here.', 'Please ask him why he phoned me.'],
   "'call back' geri aramaktır; geri gelmeye çağırmak değil."),
],
"I'll pass on the message to ...":[
 Q("A caller leaves a message for Ms Reed. You promise to tell her. What could you say?","Certainly. I'll pass on the message to Ms Reed.",["Certainly. I'll put the message through to Ms Reed.","Certainly. I'll call the message back to Ms Reed."],"pass on the message = mesajı iletmek. Diğerleri uymaz."),
 Q("Which phrase means “Mesajı ...'e iletirim”?","I'll pass on the message to ...",["Could you put me through to ...","Could you hold on ...","Thank you for calling ..."],"pass on the message = mesaj iletme sözü."),
 Q(N("Don't worry, I'll pass on the message to Mr. Aksoy."),
   "I'll make sure he gets the information.",
   ["I'll decide not to tell him about it.", "I'll send him past your office later."],
   "'pass on' iletmektir; 'pass' (es geçmek) anlamı değil."),
],
"I'm afraid he's not available ...":[
 Q("A caller asks for your boss, who is in an important meeting. What could you say?","I'm afraid he's not available at the moment.",["I'm afraid he's not returning your call at the moment.","I'm afraid he's not holding on at the moment."],"I'm afraid he's not available = müsait değil (resmî). Diğerleri uymaz."),
 Q("Which phrase means “Maalesef kendisi şu an müsait değil.”?","I'm afraid he's not available ...",["I'll pass on the message to ...","Could you put me through to ...","Further to ..."],"not available = müsait değil."),
 Q(N("I'm afraid he's not available at the moment."),
   "Sorry, he can't talk to you right now.",
   ["I'm worried that he has gone missing.", 'Sorry, he no longer works at this office.'],
   "'not available' şu an müsait değil demektir; işten ayrılmış ya da kayıp değil."),
],
"Thank you for calling ...":[
 Q("You work at a pizza restaurant and you answer a call. How could you begin?","Thank you for calling Pizza Palace. How can I help?",["Thank you for calling back about Pizza Palace. How can I help?","Thank you for the call about the pizza. I am writing to you."],"Thank you for calling ... = arayanı karşılama/bitirme. Diğerleri uymaz."),
 Q("Which phrase means “Aradığınız için teşekkürler”?","Thank you for calling ...",["I'm calling about ...","I'm returning your call about ...","I'll pass on the message to ..."],"Thank you for calling = arayana teşekkür."),
 Q(N('Thank you for calling City Bank.'),
   "We're glad you phoned us.",
   ["We'd like you to phone us.", "We're grateful you visited us."],
   "Telefon açılışı/kapanışı teşekkürüdür; 'call' ziyaret değil."),
],
"I am writing to ...":[
 Q("You are starting a formal email to a university to ask about its courses. What could you write?","Dear Sir or Madam, I am writing to ask about your courses.",["Dear Sir or Madam, I am calling to ask about your courses.","Dear Sir or Madam, Further to ask about your courses."],"I am writing to + fiil = yazı amacını belirtir. Diğerleri uymaz."),
 Q("Which phrase means “... -mek için yazıyorum”?","I am writing to ...",["Please find attached ...","Further to ...","I look forward to hearing from you ..."],"I am writing to ... = e-postayı açar."),
 Q(N('I am writing to request a refund.'),
   'This is the purpose of my message.',
   ['This is what I am doing as a hobby.', 'This is a reply to your refund.'],
   "'I am writing to' yazının amacını resmî biçimde belirtir."),
],
"Please find attached ...":[
 Q("You are sending your CV by email and you added it to the message. What could you write?","Please find attached my CV and a cover letter.",["Please find hold my CV and a cover letter.","Please find calling my CV and a cover letter."],"Please find attached = ekte ... bulabilirsiniz. Diğerleri uymaz."),
 Q("Which phrase means “Ekte ... bulabilirsiniz”?","Please find attached ...",["I am writing to ...","Further to ...","I would be grateful if you could ..."],"Please find attached = ek dosya bildirmek."),
 Q(N('Please find attached my CV.'),
   "I've added the document to this email.",
   ['Please search for my document online.', "I'm fond of the document I've sent."],
   "'Please find attached' 'ekte' demektir; arama ya da bağlılık değil."),
],
"I would be grateful if you could ...":[
 Q("You are writing formally to a bank and want them to send you a statement. What could you write?","I would be grateful if you could send me a statement.",["I would be grateful if you could put me through to a statement.","I would be grateful if you could hold on a statement."],"I would be grateful if you could ... = resmî rica. Diğerleri uymaz."),
 Q("Which phrase means “... -ebilirseniz minnettar olurum”?","I would be grateful if you could ...",["Further to ...","I look forward to hearing from you ...","Please find attached ..."],"I would be grateful if you could = resmî rica."),
 Q(N('I would be grateful if you could send the invoice today.'),
   "I'm politely asking you to send it.",
   ["I'm thanking you for sending it.", "I'm offering to send it to you."],
   'Resmî bir ricadır; henüz gönderilmiş bir şeye teşekkür değil.'),
],
"Further to ...":[
 Q("You spoke to a client yesterday and now you write to confirm what you discussed. How could you begin?","Further to our conversation yesterday, I confirm the meeting.",["Please find attached our conversation yesterday, I confirm the meeting.","I am calling about our conversation yesterday, I confirm the meeting."],"Further to ... = ... ile ilgili olarak. Diğerleri e-posta açılışı değildir."),
 Q("Which phrase means “... ile ilgili olarak (devamında)”?","Further to ...",["Please find attached ...","I am writing to ...","I look forward to hearing from you ..."],"Further to = önceki görüşmeye atıf yapar."),
 Q(N('Further to our phone call, here are the details.'),
   'This follows on from our earlier talk.',
   ['This is about a place far from our office.', 'This adds another phone call to our plan.'],
   "'Further to' 'ilgili olarak/devamen' demektir; uzaklık anlatmaz."),
],
"I look forward to hearing from you ...":[
 Q("You are ending a job application email and want a reply soon. What could you write?","I look forward to hearing from you soon.",["I look forward to hold on you soon.","I look forward to calling you back soon."],"I look forward to hearing from you = haber bekliyorum. Diğerleri uymaz."),
 Q("Which phrase means “Sizden haber bekliyorum”?","I look forward to hearing from you ...",["I would be grateful if you could ...","Please find attached ...","Further to ..."],"I look forward to hearing from you = e-posta kapanışı."),
 Q(N('I look forward to hearing from you.'),
   "I hope you'll reply, and I'm waiting.",
   ['I expect to hear you speak at an event.', "I'm searching for news about you."],
   "Resmî kapanışta yanıt beklentisidir; 'look for' değil."),
],
}

# Düzeltmeler: gerçekçi ama bağlama uymayan çeldiriciler
QX["Could I speak to ..."][0]=Q("You call a company and want to talk to Ms Carter in accounts. What could you say?","Good morning. Could I speak to Ms Carter, please?",["Good morning. I'm afraid Ms Carter is not available, please.","Good morning. Thank you for calling Ms Carter, please."],"Could I speak to ... = arayan kişi görüşmek ister. Diğerleri karşıdaki kişinin sözleridir.")


QX["I'm calling about ..."][0]["w"]=["Hello, I'm returning your call about the job advert in the paper.","Hello, thank you for calling about the job advert in the paper."]


QX["I'm returning your call about ..."][0]["w"]=["Hello, I'm calling about the order for the first time.","Hello, thank you for calling about my order."]

QX["Could you put me through to ..."][0]["w"]=["Could you hold on to technical support, please?","Could you ask technical support to take a message, please?"]
QX["Could you put me through to ..."][0]["c"]="Could you put me through to technical support, please?"

QX["Could you hold on ..."][0]["w"]=["Could you put me through a moment? I'll get him.","Could you take a message a moment? I'll get him."]



QX["I'll pass on the message to ..."][0]["w"]=["Certainly. I'll put you through to Ms Reed.","Certainly. I'll ask Ms Reed to hold on."]

QX["I'm afraid he's not available ..."][0]["w"]=["I'm afraid he's not returning your call at the moment.","I'm afraid he's not putting you through at the moment."]
QX["Thank you for calling ..."][0]["w"]=["Thank you for calling back about Pizza Palace. How can I help?","Thank you for calling. I'm calling about Pizza Palace. How can I help?"]
QX["I am writing to ..."][0]["w"]=["Dear Sir or Madam, I am calling to ask about your courses.","Dear Sir or Madam, I'm afraid he's not available to ask about your courses."]

QX["Please find attached ..."][0]["w"]=["Please find the phone hold my CV and a cover letter.","Please find thank you for calling my CV and a cover letter."]
QX["Please find attached ..."][0]=Q("You are sending your CV by email, and you attached it to the message. What could you write?","Please find attached my CV and a cover letter.",["I am calling about my CV and a cover letter.","I would be afraid of my CV and a cover letter."],"Please find attached = ekte ... bulabilirsiniz. Diğerleri uymaz.")

QX["I would be grateful if you could ..."][0]["w"]=["I am returning your call if you could send me a statement.","Further to this if you could send me a statement."]
QX["I would be grateful if you could ..."][0]=Q("You are writing formally to a bank and want them to send you a statement. What could you write?","I would be grateful if you could send me a statement.",["I look forward to hearing from you a statement.","Please find attached your request for a statement."],"I would be grateful if you could ... = resmî rica. Diğerleri bu bağlamda uymaz.")

QX["Further to ..."][0]=Q("You spoke to a client yesterday and now you write to confirm what you discussed. How could you begin?","Further to our conversation yesterday, I confirm the meeting.",["I'm calling about our conversation yesterday, I confirm the meeting.","Thank you for calling our conversation yesterday, I confirm the meeting."],"Further to ... = ... ile ilgili olarak, e-posta açılışı. Diğerleri telefon ifadeleri.")

QX["I look forward to hearing from you ..."][0]["w"]=["I would be grateful to call you back soon.","Please find attached hearing from you soon."]
QX["I look forward to hearing from you ..."][0]=Q("You are ending a job application email and want a reply soon. What could you write?","I look forward to hearing from you soon.",["I am writing to hear about your decision soon.","Further to your decision, I am calling soon."],"I look forward to hearing from you = yanıt bekliyorum; e-posta kapanışıdır. Diğerleri kapanış değildir.")

QX["Could you hold on ..."][0]["w"]=["I'm afraid he's not available. I'll get him.","Thank you for calling. I'll get him."]
QX["Could you put me through to ..."][0]["w"]=["I'm afraid technical support is not available, please.","Thank you for calling technical support, please."]
