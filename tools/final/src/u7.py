from common import *
TEXT="""
Walk through almost any city in the world today and you will find its walls covered in colour. Some of it is little more than a scribbled name; some of it is a breathtaking mural that stops people in their tracks. This explosion of public painting has sparked one of the liveliest arguments in the modern art world. Is street art a genuine, exciting form of creativity that belongs to everyone — or is it simply vandalism, the illegal damaging of property that happens to look attractive? For every person who sees a masterpiece, another sees a crime, and the debate shows no sign of ending soon.
For the artists themselves, the answer is obvious. Leo, a street artist who has painted walls across Europe, argues that his work brings life to grey, forgotten places. "I don't paint people's houses or damage anything valuable," he explains. "I look for abandoned buildings and empty walls that nobody cares about, and I transform them into something beautiful. Street art is the most honest kind of art there is, because it's free and everybody can see it. You don't need a ticket or an expensive gallery — the city becomes the museum." For Leo, painting in public is also a way to express ideas about society that might otherwise never be heard.
City officials, however, often see things very differently. Cleaning unwanted graffiti costs local governments enormous sums of money every year, and many residents complain that it makes their neighbourhoods look neglected and unsafe. "There is a clear difference between a commissioned mural and illegal graffiti," one official points out. "If an artist asks for permission and works with the community, that can be wonderful. But painting on someone's property without asking is not creativity — it is vandalism, and somebody else has to pay to remove it." The key issue, for critics, is permission: art made with agreement is welcome, while art forced onto private walls is not.
Interestingly, public attitudes have shifted dramatically in recent years, partly because a few highly talented artists now sell their controversial work for enormous prices. Pieces once painted illegally in the middle of the night are today protected behind glass and photographed by thousands of tourists. Some struggling neighbourhoods have even been transformed into popular destinations thanks to their colourful walls. Elena, who runs a café in a formerly run-down district, has watched the change first-hand. "Five years ago, hardly anyone came here," she says. "Now people travel across the city to photograph our murals, and my café is always full. Street art saved this street." The same act, it seems, can be a crime in one place and a treasure in another.
So where is the line between vandalism and a masterpiece? Perhaps there is no single answer. Most people would agree that spraying your name across a historic monument is destructive, while a thoughtful mural that brightens a dull wall and makes people smile adds something valuable to a city. In the end, the difference may depend less on the paint itself and more on respect — respect for other people's property, for the community, and for the space we all share. Street art, at its best, reminds us that beauty does not only belong in galleries. At its worst, it reminds us that freedom always comes with responsibility.
"""
LIS=SC("""
F: The Big Screen or the Small Screen? That's our discussion today: what is the best way to watch films? Marcus loves the cinema, while Zara prefers streaming. Marcus?
M: For me, watching a film should be a special event that gets our full attention. The cinema gives you something streaming can't: a shared experience on a huge screen, with a whole audience laughing together.
F2: That's lovely, but streaming is so convenient. Everything is available on demand, whenever I want it. I can binge-watch a whole series in one weekend.
M: Sometimes there's too much. Having so many choices can actually make it difficult to decide what to watch.
F2: Not for me. The app recommends films based on what I've enjoyed, so it helps me discover new ones. I've become a much more adventurous viewer. I watch things I would never have chosen before.
F: Marcus, are cinemas dying?
M: I am worried about their future, I admit, but I'm still hopeful. I don't think it has to be a battle. Cinemas and streaming services can support each other rather than compete.
F2: I agree. They're good for different things. There's room for both.
""")
UNIT=dict(id='u7',t='Unit 7 · Arts',
vocab=rows("""
mural|duvar resmi|A colourful mural covered the whole building.
graffiti|duvar yazısı, grafiti|The station was covered in graffiti.
vandalism|kasıtlı tahrip, vandalizm|Some call it art; others call it vandalism.
controversial|tartışmalı|Street art is a controversial subject.
permission|izin|He painted the wall without permission.
transform|dönüştürmek|Art can transform a grey street.
talented|yetenekli|She is an extremely talented artist.
express|ifade etmek|Artists express their opinions through their work.
reputation|itibar, ün|The painting's reputation changed overnight.
abandoned|terk edilmiş|He painted an abandoned factory.
masterpiece|başyapıt|Some see the wall as a masterpiece.
public space|kamusal alan|Street art belongs in public spaces.
streaming|internetten yayın izleme|Streaming has changed how we watch films.
binge-watch|art arda bölüm izlemek|We binge-watched the whole season.
subscription|abonelik|One subscription gives thousands of films.
cinema|sinema|We went to the cinema on Friday.
release|yayınlamak, vizyona sokmak|The film was released last month.
convenient|kullanışlı, rahat|Streaming is cheap and convenient.
audience|izleyici kitlesi|The whole audience laughed at the joke.
genre|tür|Horror is my favourite genre.
immersive|içine çeken|The sound made the film immersive.
on demand|istek üzerine, istediğin an|Thousands of films are available on demand.
recommend|önermek, tavsiye etmek|The app recommends films you might like.
experience|deneyim|A cinema trip's a special experience.
"""),
lang=[('Proje önerisi (mural)',["We chose this location because…","Our main goal with this mural is to…","To make this area more attractive, we want to…","The artwork will feature…","A key symbol in our design is…","We encourage people to see…","This proposal will benefit the community because…","If we transform this space, local life will be…","What do you think about this design?"]),
('Öneri ve uzlaşma',["How about we…?","What if we…?","Why don't we…?","I see your point, but…","I agree with you, but…","That sounds good, but…","Could we compromise and…?","Let's agree to…","Maybe we can… instead.","That works for me.","I can accept that.","I'm happy with that."])],
parts=[
GAPBOX('u7-gap','mural · graffiti · vandalism · controversial · permission · transform · talented · express · reputation · abandoned',"""
The artist got ___ from the owner before painting.|permission|get permission = izin almak
A beautiful ___ now covers the side of the school.|mural|büyük duvar resmi
Damaging someone's property is ___, not art.|vandalism|mülke zarar = vandalizm
Street art is a ___ topic that divides opinion.|controversial|fikirleri bölen = tartışmalı
Only a very ___ painter could create something like this.|talented|yetenekli
Colourful walls can ___ a dull neighbourhood.|transform|dönüştürmek
They painted an old, ___ warehouse near the river.|abandoned|terk edilmiş depo
Artists use their work to ___ ideas about society.|express|express ideas = fikir ifade etmek
Ugly ___ made the underground station look neglected.|graffiti|çirkin duvar yazıları
The mural gave the whole street a new ___.|reputation|yeni bir ün
"""),
MC('u7-read','Okuma: Vandalism or Masterpiece?',[
("The text mainly discusses…",["how street artists develop their painting techniques","the debate over whether street art is creativity or vandalism","the changing role of museums in modern society","why many cities invest in public art projects"],'B',"Metnin sorusu: sanat mı vandalizm mi?",'gist'),
("What can we infer about Leo's choice of walls?",["He paints on valuable historic buildings.","He looks for areas near popular art galleries.","He works in places recommended by local artists.","He deliberately chooses neglected places."],'D',"Terk edilmiş, kimsenin umursamadığı duvarlar.",'inference'),
('When Leo says "the city becomes the museum", he means that…',["street art makes art free and open to everyone","artists can decorate public places more easily","museums need to display more public artwork","artists should create exhibitions in every city"],'A',"Bilet ve galeri gerekmiyor.",'inference'),
("What is the city official's main point?",["All forms of street art should be strictly banned.","The key difference is whether the artist had permission.","Graffiti is always attractive in every neighbourhood.","Cities should never spend money cleaning public walls."],'B',"İzinli mural ≠ izinsiz grafiti."),
("What is the writer's main message at the end of the text?",["Street art should always be accepted as modern art.","Public walls should be used only for approved paintings.","Street art should respect both people and public spaces.","Artists should display work inside galleries instead."],'C',"Belirleyici olan saygı.",'gist')],TEXT),
TF('u7-tf',[
("Leo says he paints on people's private houses.",'F',"'I don't paint people's houses'"),
("Cleaning unwanted graffiti costs governments a lot of money.",'T',"'enormous sums of money'"),
("Some neighbourhoods have become tourist destinations because of street art.",'T',"Renkli duvarlar sayesinde popüler oldular."),
("Leo has sold one of his paintings for a very high price.",'NG',"Leo'nun satışından söz edilmiyor.")],TEXT),
MATCH('u7-who','Kim söylüyor?',['Leo','Elena','City Official'],[
("There is a clear difference between a commissioned mural and illegal graffiti.",'City Official',"Yetkilinin sözü."),
("The city can serve as a museum that is open to everyone.",'Leo',"'the city becomes the museum'"),
("Street art helped save this street from being forgotten.",'Elena',"'Street art saved this street.'"),
("I search for forgotten walls and turn them into something beautiful.",'Leo',"Leo'nun yöntemi.")],TEXT),
WM('u7-wm',['streaming','binge-watch','subscription','convenient','audience','genre','immersive','on demand','recommend','release'],[
("a regular payment to use a service",'subscription'),("easy to use and suitable for your needs",'convenient'),("the people watching a film or show",'audience'),("watching video over the internet",'streaming'),("a type or style of film or music",'genre'),("to watch many episodes one after another",'binge-watch'),("available whenever you want it",'on demand'),("making you feel completely involved",'immersive'),("to suggest something is good",'recommend'),("to make a film available to the public",'release')]),
MC('u7-lis','Dinleme: The Big Screen or the Small Screen?',[
("What is the discussion mainly about?",["how films are produced for modern audiences","the best way to watch films: cinema or streaming","which films received major awards recently","how modern cinemas attract more visitors"],'B',"Sinema mı streaming mi?",'gist'),
("What does Marcus say the cinema gives you that streaming cannot?",["lower prices for regular visitors","a wider selection of new releases","a shared experience on a large screen","complete control over the viewing time"],'C',"'a shared experience on a huge screen'"),
("How does Marcus feel about the future of cinemas?",["He is worried but remains hopeful.","He is certain they will soon disappear.","He has no opinion on the issue.","He thinks streaming should be banned."],'A',"'worried… but still hopeful'",'attitude'),
("Why does Zara prefer streaming?",["It is more convenient and available on demand.","The picture quality is much better.","The sound system feels more realistic.","She rarely enjoys watching films."],'A',"Kullanışlı ve istediği an erişilebilir."),
('When Zara says streaming has made her "a more adventurous viewer", she means that…',["she now watches fewer types of films","she discovers films she wouldn't usually choose","she mostly watches action films now","she no longer uses streaming apps"],'B',"Normalde seçmeyeceği şeyleri izliyor.",'inference'),
("What do Marcus and Zara finally agree about?",["Cinemas are likely to close very soon.","People should avoid streaming services.","Streaming is the better choice for everyone.","Cinema and streaming can coexist for different purposes."],'D',"İkisine de yer var.",'gist')],k='L',sc=LIS),
MATCH('u7-lm','Dinleme: Kim söyledi?',['Marcus','Zara'],[
("Having too many choices can actually make it difficult to decide what to watch.",'Marcus',"Marcus'un eleştirisi."),
("I can binge-watch a whole series in one weekend with streaming.",'Zara',"Zara."),
("Watching a film should be a special event that gets our full attention.",'Marcus',"Sinema savunucusu."),
("Streaming apps recommend films based on what I have enjoyed, helping me discover new ones.",'Zara',"Zara."),
("Cinemas and streaming services can support each other rather than compete with each other.",'Marcus',"Marcus'un son sözü.")],sc=LIS,k='L'),
])
UNIT['parts'][-1]['au']='u7-lis'
