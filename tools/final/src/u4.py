from common import *
TEXT="""
A few years ago, a watch could only tell you the time. Today, many watches can do much more. Modern wearable devices can monitor your heart rate, count your steps, check your sleep, and even measure the oxygen in your blood. For millions of people, health information is now available right on their wrist. People use these devices for different reasons. Some want to become more active, while others simply enjoy having information about their daily habits. As the technology becomes more common, wearable technology is becoming a familiar part of everyday life.
These devices use tiny sensors to collect data about the body. Some can detect problems that the wearer cannot feel. Take David, a 45-year-old teacher. One evening, his smartwatch warned him that his heart rhythm was unusual. At first, he ignored it, but the warning continued. When he finally visited a hospital, doctors discovered a serious heart condition. "That little device probably saved my life," he says. The experience changed the way David thought about the information on his wrist. He had never expected a small device to provide information that could be useful in such an important situation.
Doctors are becoming more interested in this technology too. Dr Silva, a heart specialist, explains that wearables allow patients to be monitored at home instead of in hospital. "We can now collect information over weeks, not just during a short visit," she says. "This helps us diagnose problems earlier and choose better treatment." For doctors, having access to information collected during normal daily life can provide a different picture from what they see during a single appointment. This may be especially useful when symptoms do not appear every day.
However, experts also warn that the technology is not perfect. The results are not always accurate, and a watch is not a replacement for a real doctor. Some people worry about privacy, because these devices collect huge amounts of personal data. "Wearables are a useful tool," one researcher notes, "but they should support medical care, not replace it." Users also need to understand that different devices may collect and present information in different ways. Learning how to use the technology correctly is therefore becoming an important part of using wearables responsibly.
Scientists believe this is only the beginning. In the future, wearable devices may be able to detect illnesses even earlier and help prevent them. This kind of breakthrough could change medicine forever. Researchers are also exploring new ways to make these devices smaller, more comfortable, and easier to use. As the technology develops, the amount of information collected from the human body may continue to grow. The dream is simple: to keep people healthy before they ever become sick.
"""
LIS=SC("""
F: Welcome to our radio panel, Powering the Future. The big question today: can we replace fossil fuels with renewable energy? I'm joined by Dr Osei, an energy scientist, and Paul, an engineer. Dr Osei, are you hopeful?
F2: Very. Solar power has become one of the cheapest energy sources in the world. Ten years ago nobody expected that.
M: I'm not against it, but my main concern is the cost of making the change. Building all the new equipment costs a great deal of money. And on a cloudy, calm day, we still need backup power.
F2: Batteries are improving all the time. And not changing will be even more expensive in the end, because pollution and floods cost us too.
F: So what should happen next?
F2: We need to invest, which means putting money in now in order to gain something later.
M: If governments invest properly, I accept that change could happen much faster.
F: So do you agree on anything?
M: Yes. Renewable energy is going to play an important role in our future, whatever happens.
F2: We certainly agree on that.
""")
UNIT=dict(id='u4',t='Unit 4 · Science',
vocab=rows("""
device|cihaz|A smartwatch is a clever device.
monitor|izlemek, takip etmek|The app monitors your heart rate.
sensor|sensör, algılayıcı|Sensors measure the oxygen in your blood.
data|veri|The watch collects data about your sleep.
detect|tespit etmek|The device can detect an unusual heartbeat.
accurate|doğru, hassas|The results are not always accurate.
diagnose|teşhis etmek|Doctors diagnosed the problem early.
treatment|tedavi|Early diagnosis leads to better treatment.
prevent|önlemek|Wearables may help prevent illness.
reliable|güvenilir|We need reliable technology in medicine.
breakthrough|büyük buluş, atılım|This could be a huge breakthrough.
wearable|giyilebilir (teknoloji)|Wearables are becoming popular.
renewable|yenilenebilir|Solar and wind are renewable.
fossil fuels|fosil yakıtlar|Burning fossil fuels harms the planet.
emissions|salım, emisyon|Cars produce a lot of emissions.
sustainable|sürdürülebilir|We need a sustainable way to make power.
solar power|güneş enerjisi|Solar power is now very cheap.
efficient|verimli|New panels are far more efficient.
resource|kaynak|The wind is a free natural resource.
reduce|azaltmak|We must reduce our energy waste.
pollution|kirlilik|Cleaner energy means less pollution.
alternative|alternatif, seçenek|We need alternatives to oil and coal.
invest|yatırım yapmak|Governments should invest in clean energy.
carbon footprint|karbon ayak izi|Cycling reduces your carbon footprint.
"""),
lang=[('Güven / şüphe',["I'd probably… because…","I wouldn't rely on it because…","I'd check the information first because…","That seems reliable enough to me because…","I'm not sure I'd trust it when…","I'd trust a smartwatch to…, but I wouldn't rely on it to…"]),
('Yatırım tartışması',["I think we should invest in…","The biggest advantage is…","The problem with this option is…","We could overcome this problem by…","I agree, but we also need to consider…","Compared with…, this option is…","In the long term, I think…","We recommend investing in… because…"]),
('Resim anlatma',["In this picture I can see… / It shows… / They are… / I think they feel…"])],
parts=[
GAPBOX('u4-gap','device · monitor · sensor · data · detect · accurate · diagnose · treatment · prevent · breakthrough',"""
A new medical ___ could change how we treat illness.|breakthrough|tıbbi atılım
My watch can ___ my heart rate 24 hours a day.|monitor|sürekli takip etmek
The app collects a lot of personal ___.|data|kişisel veri
A tiny ___ inside the watch measures movement.|sensor|hareketi ölçen parça
Doctors could not ___ the illness until it was serious.|diagnose|hastalığı teşhis etmek
Good technology should be exact and ___.|accurate|exact ≈ accurate
This tool can ___ problems you cannot feel.|detect|hissedilmeyeni tespit etmek
Early care means better ___ for patients.|treatment|daha iyi tedavi
Healthy habits can ___ many diseases.|prevent|hastalığı önlemek
A smartphone is the most common ___ in the world.|device|en yaygın cihaz
"""),
MC('u4-read','Okuma: Health at Your Wrist',[
("What is the article mainly about?",["The most affordable ways to purchase wearable technology","The ways in which wearable devices can contribute to healthcare and treatment","The reasons why doctors may no longer be necessary","The historical development of clocks"],'B',"Giyilebilir cihazların sağlığa katkısı.",'gist'),
('In the context of the article, "monitor" is closest in meaning to:',["to offer something for sale","to keep something out of sight","to damage something so it no longer works","to observe and check something regularly over time"],'D',"monitor = düzenli izlemek.",'vocab'),
("What did David's smartwatch do?",["It only kept track of the number of steps he took.","It detected an unusual heart rhythm and alerted him to a possible problem.","It automatically contacted a doctor on his behalf.","It suddenly stopped functioning while he was wearing it."],'B',"Olağandışı kalp ritmi uyarısı."),
("Why are doctors like Dr Silva interested in wearables?",["They believe wearables could eliminate the need to see patients.","They consider smartwatches fashionable.","Wearables provide data over long periods, helping doctors find problems earlier.","They believe wearables could keep patients in hospital longer."],'C',"Haftalarca veri → erken teşhis."),
("What warning do experts give?",["The information provided by wearables is completely unreliable.","The results are not always accurate and shouldn't replace a doctor.","People should avoid using wearables for health purposes.","Wearables are too cheap to provide trustworthy information."],'B',"'not always accurate', doktorun yerini tutmaz.")],TEXT),
MATCH('u4-who','Kim ne diyor?',['David','Dr Silva','Experts / Researcher'],[
("This kind of device probably saved my life.",'David',"David'in sözü."),
("Wearables should support medical care, not replace it.",'Experts / Researcher',"Bir araştırmacı söylüyor."),
("We can now collect data over weeks, not just one visit.",'Dr Silva',"Kalp uzmanı."),
("At first, I ignored the warning.",'David',"'At first, he ignored it'"),
("People should be careful about their personal data.",'Experts / Researcher',"Gizlilik uyarısı uzmanlardan.")],TEXT),
WM('u4-wm',['renewable','fossil fuels','emissions','sustainable','efficient','resource','reduce','pollution','alternative','invest'],[
("coal, oil and gas from underground",'fossil fuels'),("harmful substances in air, water or land",'pollution'),("that will not run out",'renewable'),("to put money into something for later gain",'invest'),("gases released into the air",'emissions'),("a different choice used instead",'alternative'),("able to continue without harming nature",'sustainable'),("working well without wasting energy",'efficient'),("to make something smaller or less",'reduce'),("a supply of something useful",'resource')]),
MC('u4-lis','Dinleme: Powering the Future',[
("What is the main question of the discussion?",["How to build a modern smartphone","Replacing fossil fuels with renewable energy","Ways to save money while travelling","Which country is the biggest"],'B',"Fosil yakıtların yerine yenilenebilir enerji.",'gist'),
("What does Dr Osei say about solar power today?",["It is now one of the cheapest energy sources.","It is still too expensive for most people.","It is not reliable enough to use widely.","It is banned in most countries."],'A',"'one of the cheapest energy sources'"),
("What is Paul's main concern?",["That clean energy systems are unattractive","The high cost of making the change","That solar panels may be dangerous","That people are not interested in clean energy"],'B',"'my main concern is the cost'"),
('"Invest" means:',["to spend money without a clear purpose","to put money in now to gain something later","to take money from someone illegally","to keep money somewhere for a long time"],'B',"invest = ileride kazanmak için şimdi para koymak.",'vocab'),
("What do both guests finally agree on?",["Renewable energy will play an important role in the future.","Fossil fuels are still the better choice.","There is no practical solution to the problem.","There is little people can do to make a difference."],'A',"İkisi de yenilenebilirin önemli olacağında hemfikir.",'gist')],k='L',sc=LIS),
MATCH('u4-lm','Dinleme: Kim söyledi?',['Dr Osei','Paul'],[
("Solar power has become one of the cheapest energy sources.",'Dr Osei',"Bilim insanı Dr Osei."),
("On a cloudy, calm day, we still need backup power.",'Paul',"Paul'ün çekincesi."),
("Not changing will be even more expensive in the end.",'Dr Osei',"Dr Osei'nin cevabı."),
("Building all the new equipment costs a great deal of money.",'Paul',"Maliyet kaygısı."),
("Governments investing properly could make change happen faster.",'Dr Osei',"Dr Osei: with proper investment we can move faster.")],sc=LIS,k='L'),
])
UNIT['parts'][-1]['au']='u4-lis'
