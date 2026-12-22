# Konuşma sınavı (30 puan): Speaking Exam Guide'ın yapısı. Model cevaplar özgündür.
P1_Q=["Can you introduce yourself?","Where are you from?","What do you do in your free time?","What are your hobbies?","Can you describe your daily routine?","What are your future plans?","What kind of music or films do you like?"]
P1_MODEL="Hello, my name is Deniz. I'm twenty years old, I come from Bursa and I live near my university, where I study engineering. I'd say I'm a curious and fairly organised person, although I can be quiet when I first meet people. In my free time I usually go cycling, because it helps me to switch off after long hours at a screen. I also enjoy cooking with my flatmates at weekends. I have a younger sister, and we talk almost every evening. My days are quite busy: I have lectures in the morning and I study in the library in the afternoon. In the future I'd like to work on renewable energy projects, so I'm trying to improve my English. Overall, I'm someone who likes learning practical things and meeting new people."
def two(i,t,a,alta,b,altb,model): return dict(id=i,t=t,img=[['sx/'+a+'.jpg',alta],['sx/'+b+'.jpg',altb]],model=model)
P2=[
two('p2a','Eating together','b1-cooking','People cooking in a kitchen','b1-restaurant','People in a restaurant',
"These pictures show two ways of enjoying a meal. In the first picture, three young people are cooking together. One is making a pizza and another is preparing a salad. They seem relaxed and they are probably good friends. In the second picture, two people are sitting at a table in a restaurant, and a waiter is standing next to them. The atmosphere looks calmer and more formal. Personally, I prefer the first situation. The main reason is that cooking together is a chance to learn and to talk. Another reason is that it is much cheaper. That's why I would choose the kitchen."),
two('p2b','Repair or buy new','b1-repair','Adults repairing a bicycle outdoors','b1-bikeshop','A customer in a bicycle shop',
"Both pictures are about bicycles, but the situations are different. In the first one, two adults are fixing a red bike outdoors while a little girl watches. They look patient and interested. In the second one, a shop assistant is helping a customer, and there is a row of new bikes behind them. If I had to choose, I would choose repairing. First of all, it saves money and produces less waste. In addition, you learn a useful skill. A new bike is exciting, but overall I find the first situation more rewarding."),
two('p2c','Ways of learning','b2-classroom','A teacher and students in a classroom','b2-online','A young man studying online at home',
"These pictures show two ways of learning. In the first picture, a teacher is writing on the board while three students are taking notes. They seem to be concentrating. In the second picture, a young man with headphones is following a lesson on his laptop at home. He looks comfortable. I would rather learn in a classroom. The main reason is that I can ask questions immediately. Moreover, there are fewer distractions than at home. Online lessons are flexible, but for these reasons I prefer the first picture."),
two('p2d','Places to work','b2-office','A woman working in a busy office','b2-farm','A farmer in a field',
"The pictures show two very different workplaces. In the first one, a young woman is working on a laptop in a busy office, and her colleagues are behind her. It is probably noisy. In the second one, a farmer is standing in a green field next to a tractor on a sunny day. It looks peaceful. Personally, I prefer the office. This is because I like working in a team and solving problems with other people. Another reason is that the work does not depend on the weather."),
two('p2e','Celebrations','b2-birthday','A family birthday at home','b2-fireworks','A crowd watching fireworks',
"Both pictures show people celebrating. In the first picture, a family is having a birthday party at home, with a cake, candles and balloons. Everybody seems happy. In the second picture, a large crowd is watching fireworks over a city at night. The atmosphere looks exciting but crowded. I would choose the family party, because I can really talk to people there. In addition, it is easier to organise. That's why I prefer the first picture."),
two('p2f','Learning from others','c1-phone','A boy showing his grandmother a smartphone','c1-mechanic','A mechanic teaching an apprentice',
"These pictures show one person teaching another. In the first picture, a teenage boy is showing his grandmother how to use a smartphone on the sofa. He seems patient. In the second picture, an experienced mechanic is showing a young apprentice how to repair a car. They look serious. I find the first situation more interesting, because it shows that young people can be teachers too. It also brings different generations closer. Overall, both are useful, but I would choose the first one."),
]
def op(i,t,q,model=''): return dict(id=i,t=t,q=q,model=model)
P3=[
op('p3a','Cinema or streaming','Some people still prefer to watch films at the cinema, while others prefer streaming films at home. What is your opinion?',
"In my opinion, the cinema is still worth it, although I stream films more often. First of all, the big screen and the sound make a film much more memorable. For example, I can still remember scenes from films I saw years ago. Secondly, I don't look at my phone in a cinema, so I concentrate on the story. Another reason is that going out with friends turns a film into an event. Tickets can be expensive, so I only go for special films. To sum up, streaming is convenient, but the cinema gives a better experience."),
op('p3b','Travelling alone or with friends','Some people prefer travelling with their friends, while others prefer travelling alone. What is your opinion?',
"Personally, I prefer travelling with friends. One of the main reasons is that we can share the cost of accommodation and transport. Secondly, it feels safer, especially in an unfamiliar place. If someone gets lost or ill, there is help. In addition, shared memories are more fun. For instance, my friends still laugh about the night we missed the last bus. On the other hand, travelling alone teaches independence. All in all, I would choose friends because it is cheaper, safer and more enjoyable."),
op('p3c','Slowing down','Do you think people today should try to live a slower life? Why or why not?'),
op('p3d','Young entrepreneurs','Should universities encourage students to start their own businesses? Why or why not?'),
op('p3e','Failure','Some people say that failure teaches us more than success. What is your opinion?'),
op('p3f','Health technology','Do smartwatches and health apps really make people healthier? What do you think?'),
op('p3g','Tourism','Should popular places limit the number of tourists? What is your opinion?'),
op('p3h','Helping others','Should young people spend some of their free time volunteering? Why or why not?'),
op('p3i','Street art','Is street art real art or vandalism? What is your opinion?'),
op('p3j','AI and learning','Should students be allowed to use AI tools for their homework? Why or why not?'),
op('p3k','Smart cities','Are you happy for a city to collect data about you if it makes life easier? Why or why not?'),
]
GUIDE={
'1':[('What to do','Answer in full sentences. Add a reason, an example or an extra detail. Sound natural, not memorised.'),
     ('Suggested time','Personal information 15–20 s\nPersonality 20 s\nHobbies and free time 25 s\nFamily and friends 20 s\nEducation and future plans 25–30 s\nConclusion 10–15 s'),
     ('Useful language',"I would describe myself as…\nIn my free time, I usually…\nI'm particularly interested in… because…\nIn the future, I would like to…\nOverall, I am someone who…")],
'2':[('What to do','Describe both pictures (people, place, actions, feelings, atmosphere), say which one you prefer and give at least two reasons.'),
     ('Suggested time','Introduction 10 s\nPicture 1 35 s\nPicture 2 35 s\nPreference 10 s\nReasons 30 s'),
     ('Useful language',"These pictures show two different situations.\nIn the first picture, I can see…\nThe people seem to be… / They might be…\nIn the background, I can see…\nHowever, the first picture…, whereas the second…\nPersonally, I prefer… because…\nIf I had to choose, I would choose…\nThat's why I prefer the first/second picture.")],
'3':[('What to do','State your opinion, then develop 2–3 different ideas: opinion → reason → explanation → example. Finish with a short conclusion.'),
     ('Useful language',"In my opinion,… / From my point of view,…\nFirst of all,… / One of the main reasons is that…\nThis is because… / For example,…\nSecondly,… / Moreover,… / In addition,…\nTo sum up,… / All in all,…\nLet me think for a moment.")]}
MISTAKES=["Very short answers","Memorised paragraphs","Speaking too fast","Repeating the same words","No reasons or examples","Translating sentence by sentence from Turkish","Long silences","Panicking after a grammar mistake: correct it and continue"]
SPEAKING=dict(parts=[
 dict(n=1,t='Introduce yourself',pts=6,prep=0,talk=120,guide=GUIDE['1'],tasks=[dict(id='p1a',t='Introduce yourself',q='Can you introduce yourself?',also=P1_Q[1:],model=P1_MODEL)]),
 dict(n=2,t='Describe two pictures and choose',pts=12,prep=60,talk=120,guide=GUIDE['2'],tasks=P2),
 dict(n=3,t='Give your opinion',pts=12,prep=60,talk=120,guide=GUIDE['3'],tasks=P3)],
 criteria=['Task achievement & fluency','Pronunciation','Vocabulary','Grammar'],mistakes=MISTAKES)
