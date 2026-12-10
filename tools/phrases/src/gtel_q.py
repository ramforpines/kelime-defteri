# Elle yazılmış sorular: Telefon ve e-posta
def Q(q,c,w,e):return {'q':q,'c':c,'w':w,'e':e}
QX={
"Could I speak to ...":[
 Q("You call a company and want to talk to Ms Carter in accounts. What could you say?","Good morning. Could I speak to Ms Carter, please?",["Good morning. I'll pass on the message to Ms Carter, please.","Good morning. Thank you for calling Ms Carter, please."],"Could I speak to ... = ... ile görüşebilir miyim? Diğerleri arayan kişinin sözü değildir."),
 Q("Which phrase means “... ile görüşebilir miyim?”?","Could I speak to ...",["Could you hold on ...","Can I take a message ...","I'm calling about ..."],"Could I speak to ... = görüşmek istemek."),
 Q("Which sentence uses “Could I speak to” correctly?","Hello, could I speak to the head of sales, please?",["Hello, could I speak to you about my message, I'm Mr Smith's secretary, please?","Hello, could I speak to the head of sales, he's on the other line, please?"],"Arayan kişi görüşmek ister; diğerleri karşıdaki kişinin söyleyeceği sözleri içerir."),
],
"I'm calling about ...":[
 Q("You see a job advert and call the company to ask about it. How do you explain why you're calling?","Hello, I'm calling about the job advert in the paper.",["Hello, I'm returning your call about the job advert in the paper.","Hello, I'm afraid he's not available about the job advert in the paper."],"I'm calling about ... = ... hakkında arıyorum (ilk arama). Diğerleri uymaz."),
 Q("Which phrase means “... hakkında arıyorum”?","I'm calling about ...",["I'm returning your call about ...","Thank you for calling ...","I am writing to ..."],"I'm calling about ... = arama nedenini söyler; returning your call = geri arama."),
 Q("Which sentence uses “I'm calling about” correctly?","Good afternoon, I'm calling about my broken washing machine.",["Good afternoon, I'm calling about you can leave a message.","Good afternoon, I'm calling about for your information please."],"Arama nedeni olarak bir konu belirtir; diğerlerinde konu yok."),
],
"I'm returning your call about ...":[
 Q("A company left you a voicemail yesterday. Now you phone them back. How could you begin?","Hello, I'm returning your call about my order.",["Hello, I'm calling about your voicemail, so thank you for calling.","Hello, I'm afraid he's not available to take your call about my order."],"I'm returning your call = sizin aramanıza dönüyorum. Diğerleri uymaz."),
 Q("Which phrase means “... hakkındaki aramanıza geri dönüyorum”?","I'm returning your call about ...",["I'm calling about ...","Could you ask him to call me back ...","I'll pass on the message to ..."],"I'm returning your call about ... = geri dönüş araması."),
 Q("Which sentence uses “I'm returning your call about” correctly?","Hello, Mr Lee? I'm returning your call about the repair.",["Hello, Mr Lee? I'm returning your call, and this is my first call to you.","Hello, Mr Lee? I'm returning your call, but I've never called you."],"Karşı taraf önce aramış olmalı; diğerleri çelişir."),
],
"Could you put me through to ...":[
 Q("The receptionist answers. You need the technical support department. What could you say?","Could you put me through to technical support, please?",["Could you hold on to technical support, please?","Could you take a message for technical support, please?"],"put me through to = beni ... a bağlamak. Diğerleri uymaz."),
 Q("Which phrase means “Beni ...'a bağlayabilir misiniz?”?","Could you put me through to ...",["Could you hold on ...","Could I speak to ...","Can I take a message ..."],"put through = telefonu bağlamak."),
 Q("Which sentence uses “Could you put me through to” correctly?","Could you put me through to Mr Day in finance?",["Could you put me through to a message in finance?","Could you put me through to your own address?"],"Telefonu kişiye bağlamayı ister; diğerleri anlamsız."),
],
"Could you hold on ...":[
 Q("A caller wants Mr Brown, but you have to find him. What could you say?","Could you hold on a moment? I'll get him.",["Could you put me through a moment? I'll get him.","Could you call me back a moment? I'll get him."],"hold on = hatta beklemek. Diğerleri uymaz."),
 Q("Which phrase means “... biraz bekler misiniz?”?","Could you hold on ...",["Could you put me through to ...","I'll pass on the message to ...","Could I speak to ..."],"Could you hold on ... = hatta bekle."),
 Q("Which sentence uses “Could you hold on” correctly?","Could you hold on a second? I need to check the file.",["Could you hold on the file? I need to check a second.","Could you hold on a second? I'll end the call now."],"Hatta beklemesini ister; diğerlerinde bağlam yanlış."),
],
"Can I take a message ...":[
 Q("Someone calls for your colleague, who is out. What could you say?","I'm afraid she's out. Can I take a message?",["I'm afraid she's out. Could I speak to her?","I'm afraid she's out. I'm calling about her message."],"Can I take a message? = mesaj alabilir miyim? Diğerleri uymaz."),
 Q("Which phrase means “Mesaj alabilir miyim?”?","Can I take a message ...",["Could you ask him to call me back ...","I'll pass on the message to ...","Could you hold on ..."],"Can I take a message? = karşı tarafın söyleyeceği mesajı not etmek."),
 Q("Which sentence uses “Can I take a message” correctly?","Mr Black is in a meeting. Can I take a message?",["I'm calling for Mr Black. Can I take a message?","Hello, this is Anna. Can I take a message from him?"],"Mesajı alan kişi söyler; diğerlerinde arayan kişi söylüyor."),
],
"Could you ask him to call me back ...":[
 Q("You call Mr Green but he's not there. You want him to phone you. What could you say?","Could you ask him to call me back on 555 0123?",["Could you ask him to pass on the message to 555 0123?","Could you ask him to hold on 555 0123?"],"call me back = beni geri arasın. Diğerleri uymaz."),
 Q("Which phrase means “Beni geri aramasını söyler misiniz?”?","Could you ask him to call me back ...",["I'll pass on the message to ...","Can I take a message ...","I'm returning your call about ..."],"Could you ask him to call me back = geri arama isteği."),
 Q("Which sentence uses “Could you ask him to call me back” correctly?","Mr Chen is out. Could you ask him to call me back this evening?",["Mr Chen is out. Could you ask him to call me back, I'm Mr Chen?","Mr Chen is out. Could you ask him to call me back, thank you for calling?"],"Arayan kişi söyler; diğerlerinde karışıklık var."),
],
"I'll pass on the message to ...":[
 Q("A caller leaves a message for Ms Reed. You promise to tell her. What could you say?","Certainly. I'll pass on the message to Ms Reed.",["Certainly. I'll put the message through to Ms Reed.","Certainly. I'll call the message back to Ms Reed."],"pass on the message = mesajı iletmek. Diğerleri uymaz."),
 Q("Which phrase means “Mesajı ...'e iletirim”?","I'll pass on the message to ...",["Could you put me through to ...","Could you hold on ...","Thank you for calling ..."],"pass on the message = mesaj iletme sözü."),
 Q("Which sentence uses “I'll pass on the message to” correctly?","I'll pass on the message to the manager as soon as he returns.",["I'll pass on the message to the manager, he's hanging up now.","I'll pass on the message to the manager, who is you."],"Mesajı iletme sözü; diğerleri anlamsız."),
],
"I'm afraid he's not available ...":[
 Q("A caller asks for your boss, who is in an important meeting. What could you say?","I'm afraid he's not available at the moment.",["I'm afraid he's not returning your call at the moment.","I'm afraid he's not holding on at the moment."],"I'm afraid he's not available = müsait değil (resmî). Diğerleri uymaz."),
 Q("Which phrase means “Maalesef kendisi şu an müsait değil.”?","I'm afraid he's not available ...",["I'll pass on the message to ...","Could you put me through to ...","Further to ..."],"not available = müsait değil."),
 Q("Which sentence uses “I'm afraid he's not available” correctly?","I'm afraid he's not available this afternoon. Can I take a message?",["I'm afraid he's not available, so I'll put you through to him.","I'm afraid he's not available, and he's speaking to you now."],"Müsait olmama durumunu bildirir; diğerleri çelişir."),
],
"Thank you for calling ...":[
 Q("You work at a pizza restaurant and you answer a call. How could you begin?","Thank you for calling Pizza Palace. How can I help?",["Thank you for calling back about Pizza Palace. How can I help?","Thank you for the call about the pizza. I am writing to you."],"Thank you for calling ... = arayanı karşılama/bitirme. Diğerleri uymaz."),
 Q("Which phrase means “Aradığınız için teşekkürler”?","Thank you for calling ...",["I'm calling about ...","I'm returning your call about ...","I'll pass on the message to ..."],"Thank you for calling = arayana teşekkür."),
 Q("Which sentence uses “Thank you for calling” correctly?","Thank you for calling the bank. Goodbye.",["Thank you for calling the bank. I'm calling about my account.","Thank you for calling the bank. Could I speak to the manager?"],"Çağrıyı alan kişi söyler; diğerleri arayanın sözleridir."),
],
"I am writing to ...":[
 Q("You are starting a formal email to a university to ask about its courses. What could you write?","Dear Sir or Madam, I am writing to ask about your courses.",["Dear Sir or Madam, I am calling to ask about your courses.","Dear Sir or Madam, Further to ask about your courses."],"I am writing to + fiil = yazı amacını belirtir. Diğerleri uymaz."),
 Q("Which phrase means “... -mek için yazıyorum”?","I am writing to ...",["Please find attached ...","Further to ...","I look forward to hearing from you ..."],"I am writing to ... = e-postayı açar."),
 Q("Which sentence uses “I am writing to” correctly?","I am writing to complain about the late delivery.",["I am writing to speak to you about the late delivery.","I am writing to put you through to the late delivery."],"E-postada kullanılır; diğerleri telefon ifadeleri."),
],
"Please find attached ...":[
 Q("You are sending your CV by email and you added it to the message. What could you write?","Please find attached my CV and a cover letter.",["Please find hold my CV and a cover letter.","Please find calling my CV and a cover letter."],"Please find attached = ekte ... bulabilirsiniz. Diğerleri uymaz."),
 Q("Which phrase means “Ekte ... bulabilirsiniz”?","Please find attached ...",["I am writing to ...","Further to ...","I would be grateful if you could ..."],"Please find attached = ek dosya bildirmek."),
 Q("Which sentence uses “Please find attached” correctly?","Please find attached the report for last quarter.",["Please find attached to speak with you on the phone.","Please find attached, thank you for calling."],"Ek dosya içeren e-postada kullanılır; diğerleri telefon bağlamı."),
],
"I would be grateful if you could ...":[
 Q("You are writing formally to a bank and want them to send you a statement. What could you write?","I would be grateful if you could send me a statement.",["I would be grateful if you could put me through to a statement.","I would be grateful if you could hold on a statement."],"I would be grateful if you could ... = resmî rica. Diğerleri uymaz."),
 Q("Which phrase means “... -ebilirseniz minnettar olurum”?","I would be grateful if you could ...",["Further to ...","I look forward to hearing from you ...","Please find attached ..."],"I would be grateful if you could = resmî rica."),
 Q("Which sentence uses “I would be grateful if you could” correctly?","I would be grateful if you could reply by Friday.",["I would be grateful if you could not be answering me.","I would be grateful if you could attached by Friday."],"Resmî rica için kullanılır; diğerleri anlamsız."),
],
"Further to ...":[
 Q("You spoke to a client yesterday and now you write to confirm what you discussed. How could you begin?","Further to our conversation yesterday, I confirm the meeting.",["Please find attached our conversation yesterday, I confirm the meeting.","I am calling about our conversation yesterday, I confirm the meeting."],"Further to ... = ... ile ilgili olarak. Diğerleri e-posta açılışı değildir."),
 Q("Which phrase means “... ile ilgili olarak (devamında)”?","Further to ...",["Please find attached ...","I am writing to ...","I look forward to hearing from you ..."],"Further to = önceki görüşmeye atıf yapar."),
 Q("Which sentence uses “Further to” correctly?","Further to your email of 3 May, I'm sending the price list.",["Further to your email, I am afraid he's not available now.","Further to your email, thank you for calling us."],"Önceki yazışmaya atıf yapar; diğerleri telefon ifadeleri."),
],
"I look forward to hearing from you ...":[
 Q("You are ending a job application email and want a reply soon. What could you write?","I look forward to hearing from you soon.",["I look forward to hold on you soon.","I look forward to calling you back soon."],"I look forward to hearing from you = haber bekliyorum. Diğerleri uymaz."),
 Q("Which phrase means “Sizden haber bekliyorum”?","I look forward to hearing from you ...",["I would be grateful if you could ...","Please find attached ...","Further to ..."],"I look forward to hearing from you = e-posta kapanışı."),
 Q("Which sentence uses “I look forward to hearing from you” correctly?","Thank you for your time. I look forward to hearing from you.",["Hello, this is Anna. I look forward to hearing from you.","Please find attached my CV. I look forward to hearing from you, I'm sorry."],"E-postanın sonunda kullanılır; diğerleri uyumsuz."),
],
}

# Düzeltmeler: gerçekçi ama bağlama uymayan çeldiriciler
QX["Could I speak to ..."][0]=Q("You call a company and want to talk to Ms Carter in accounts. What could you say?","Good morning. Could I speak to Ms Carter, please?",["Good morning. I'm afraid Ms Carter is not available, please.","Good morning. Thank you for calling Ms Carter, please."],"Could I speak to ... = arayan kişi görüşmek ister. Diğerleri karşıdaki kişinin sözleridir.")
QX["Could I speak to ..."][2]=Q("Which sentence uses “Could I speak to” correctly?","Hello, could I speak to the head of sales, please?",["Hello, could I speak to you about the message, as you are Mr Smith's secretary? I'm the manager and I'm busy.","Hello, could I speak to you about our company's opening hours? You are calling me."],"Arayan kişi görüşme ister; diğerlerinde roller karışmış.")
QX["Could I speak to ..."][2]["w"]=["Hello, could I speak to the caller, who is holding on the line for you?","Hello, could I speak to you, since I answered your call and I'm the receptionist?"]
QX["I'm calling about ..."][0]["w"]=["Hello, I'm returning your call about the job advert in the paper.","Hello, thank you for calling about the job advert in the paper."]
QX["I'm calling about ..."][2]=Q("Which sentence uses “I'm calling about” correctly?","Good afternoon, I'm calling about my broken washing machine.",["Good afternoon, I'm calling about the message you left, as I'm returning your earlier call.","Good afternoon, I'm calling about your phone call to me from yesterday."],"İlk arama nedenini belirtir; diğerleri geri arama veya yanlış rol.")
QX["I'm calling about ..."][2]["w"]=["Good afternoon, I'm calling about your message to me yesterday, which you left.","Good afternoon, I'm calling about the voicemail that you left on my phone."]
QX["I'm returning your call about ..."][0]["w"]=["Hello, I'm calling about the order for the first time.","Hello, thank you for calling about my order."]
QX["I'm returning your call about ..."][2]["w"]=["Hello, Mr Lee? I'm returning your call about the repair, but I never called you before.","Hello, Mr Lee? I'm returning your call about the repair, although you never called me."]
QX["Could you put me through to ..."][0]["w"]=["Could you hold on to technical support, please?","Could you ask technical support to take a message, please?"]
QX["Could you put me through to ..."][0]["c"]="Could you put me through to technical support, please?"
QX["Could you put me through to ..."][2]["w"]=["Could you put me through to a long message in finance?","Could you put me through to my own bank account number?"]
QX["Could you hold on ..."][0]["w"]=["Could you put me through a moment? I'll get him.","Could you take a message a moment? I'll get him."]
QX["Could you hold on ..."][2]=Q("Which sentence uses “Could you hold on” correctly?","Could you hold on a second? I need to check the file.",["Could you hold on a second? I'm ending the call now.","Could you hold on a second? I'll pass on the message to you."],"Hatta beklemesini ister; diğerleri çelişir.")
QX["Can I take a message ..."][2]["w"]=["I'm calling for Mr Black. Can I take a message for him? I want to speak to him.","Hello, this is Anna. Can I take a message from you for myself?"]
QX["Could you ask him to call me back ..."][2]["w"]=["Mr Chen is out. Could you ask him to call me back? I am Mr Chen and I'm calling.","Mr Chen is out. Could you ask him to call me back, thank you for calling?"]
QX["I'll pass on the message to ..."][0]["w"]=["Certainly. I'll put you through to Ms Reed.","Certainly. I'll ask Ms Reed to hold on."]
QX["I'll pass on the message to ..."][2]["w"]=["I'll pass on the message to the manager and put it through to me.","I'll pass on the message to the manager, who is you."]
QX["I'm afraid he's not available ..."][0]["w"]=["I'm afraid he's not returning your call at the moment.","I'm afraid he's not putting you through at the moment."]
QX["Thank you for calling ..."][0]["w"]=["Thank you for calling back about Pizza Palace. How can I help?","Thank you for calling. I'm calling about Pizza Palace. How can I help?"]
QX["I am writing to ..."][0]["w"]=["Dear Sir or Madam, I am calling to ask about your courses.","Dear Sir or Madam, I'm afraid he's not available to ask about your courses."]
QX["I am writing to ..."][2]["w"]=["I am writing to speak to you on the phone about the late delivery.","I am writing to put you through to the late delivery."]
QX["Please find attached ..."][0]["w"]=["Please find the phone hold my CV and a cover letter.","Please find thank you for calling my CV and a cover letter."]
QX["Please find attached ..."][0]=Q("You are sending your CV by email, and you attached it to the message. What could you write?","Please find attached my CV and a cover letter.",["I am calling about my CV and a cover letter.","I would be afraid of my CV and a cover letter."],"Please find attached = ekte ... bulabilirsiniz. Diğerleri uymaz.")
QX["Please find attached ..."][2]["w"]=["Please find attached, we spoke on the phone this morning and I called you back.","Please find attached, thank you for calling our office today."]
QX["I would be grateful if you could ..."][0]["w"]=["I am returning your call if you could send me a statement.","Further to this if you could send me a statement."]
QX["I would be grateful if you could ..."][0]=Q("You are writing formally to a bank and want them to send you a statement. What could you write?","I would be grateful if you could send me a statement.",["I look forward to hearing from you a statement.","Please find attached your request for a statement."],"I would be grateful if you could ... = resmî rica. Diğerleri bu bağlamda uymaz.")
QX["I would be grateful if you could ..."][2]=Q("Which sentence uses “I would be grateful if you could” correctly?","I would be grateful if you could reply by Friday.",["I would be grateful if you could not reply, I am calling you.","I would be grateful if you could thank you for calling."],"Rica ifadesidir; diğerleri anlamsız.")
QX["Further to ..."][0]=Q("You spoke to a client yesterday and now you write to confirm what you discussed. How could you begin?","Further to our conversation yesterday, I confirm the meeting.",["I'm calling about our conversation yesterday, I confirm the meeting.","Thank you for calling our conversation yesterday, I confirm the meeting."],"Further to ... = ... ile ilgili olarak, e-posta açılışı. Diğerleri telefon ifadeleri.")
QX["Further to ..."][2]["w"]=["Further to your email, I'm afraid he's not available now.","Further to your email, thank you for calling us."]
QX["I look forward to hearing from you ..."][0]["w"]=["I would be grateful to call you back soon.","Please find attached hearing from you soon."]
QX["I look forward to hearing from you ..."][0]=Q("You are ending a job application email and want a reply soon. What could you write?","I look forward to hearing from you soon.",["I am writing to hear about your decision soon.","Further to your decision, I am calling soon."],"I look forward to hearing from you = yanıt bekliyorum; e-posta kapanışıdır. Diğerleri kapanış değildir.")
QX["I look forward to hearing from you ..."][2]["w"]=["Hello, this is Anna. I look forward to hearing from you, please hold on.","Hello, can I take a message? I look forward to hearing from you."]
QX["Could you hold on ..."][0]["w"]=["I'm afraid he's not available. I'll get him.","Thank you for calling. I'll get him."]
QX["Could you put me through to ..."][0]["w"]=["I'm afraid technical support is not available, please.","Thank you for calling technical support, please."]
QX["Can I take a message ..."][2]["w"]=["Hello, I'm calling for Mr Black. Can I take a message?","Hello, it's Anna. I'd like to leave a message. Can I take a message?"]
QX["I'll pass on the message to ..."][2]["w"]=["I'll pass on the message to the caller, who left it for me.","I'll pass on the message to the manager, who is you."]
