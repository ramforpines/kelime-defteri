#!/usr/bin/env python3
"""Gerçekçi fotoğraf planı (Gemini ile üretilecek). Çıktı: plan.json
Her kayıt: id (dosya adı, uzantısız), dir (img/ altı klasör), w (jpg genişliği), prompt, day (1..5), done.
Fiyat (£) ve analog saat görselleri doğruluk riski yüzünden vektör kalır (plana alınmadı)."""
import json
S="realistic photograph, natural light, landscape 3:2, no text, no logos, no watermark"
P=[]  # (id,dir,w,prompt)
def add(i,d,w,t):P.append(dict(id=i,dir=d,w=w,prompt='Create an image: '+t+', '+S))
# --- Speaking Part 3 panoları (gün 1)
for i,t in [('s3-b1x-art','two teenagers painting pictures next to an easel in a school art room'),('s3-b1x-sport','young people playing football on a pitch with a goal and a ball'),('s3-b1x-film','three friends sitting in armchairs watching a film on a big screen with popcorn'),('s3-b1x-park','two teenagers picking up litter in a park and putting it in a green bag'),('s3-b1x-music','a teenager singing into a microphone on a small stage, a table for judges next to the stage'),
 ('s3-b1x2-skate','a teenager jumping on a skateboard in a skate park with ramps'),('s3-b1x2-wifi','two young people sitting on a bench with a phone and a laptop in a town square, free wifi concept without any text'),('s3-b1x2-cinema','young people sitting on the grass at night watching a film on a big outdoor screen'),('s3-b1x2-green','two teenagers sitting on a bench among trees and flowers in a green city park'),('s3-b1x2-stage','two musicians playing on an open-air stage while young people cheer in front of it')]:add(i,'pet',520,t)
# --- B2/C1 Part 2 fotoğrafları (gün 2-3)
for i,t in [('b2-classroom','a teacher explaining a lesson at the board in a classroom while students take notes'),('b2-online','a teenager at home wearing headphones watching an online lesson on a laptop'),('b2-birthday','a big family birthday party at home with a cake, grandparents, parents and children'),('b2-fireworks','a big New Year celebration in a city square at night with fireworks and a crowd'),('b2-office','a young woman working on a laptop in a busy open-plan office, two colleagues talking behind her'),('b2-farm','a farmer in a cap standing in a green field next to a red tractor'),
 ('c1-doctor','a doctor talking to a patient in a hospital consultation room'),('c1-fire','firefighters fighting a fire at a building at night'),('c1-globe','a young person holding a globe, a world map on the wall behind'),('c1-mechanic','a mechanic repairing a car engine in a garage'),('c1-phone','a person looking at a smartphone on a busy city street'),('c1-rescue','rescue workers helping people after a flood, a boat and a helicopter')]:add(i,'sx',640,t)
# --- Dinleme P1 şıkları (gün 3-5), 640 px
L=[('l1b-scarf','a folded red striped wool scarf on a wooden table'),('l1b-book','a closed hardback book with a green cover on a wooden table, no title text'),('l1b-flowers','a bunch of colourful fresh flowers in a vase on a table'),
 ('l1d-sunny','a sunny beach holiday with blue sky and calm sea'),('l1d-rainy','a rainy day on a holiday street, people with umbrellas'),('l1d-windy','a very windy day at the coast, trees and clothes blowing, a person holding their hat'),
 ('l1e-cafe','people meeting outside a small cafe with tables on the pavement'),('l1e-station','a railway station entrance with people waiting, no readable signs'),('l1e-park','a green city park with a bench and trees, two friends meeting'),
 ('l1f-write','a teenager writing a school project text on a laptop at a desk'),('l1f-photos','a teenager looking at printed photos spread on a desk for a school project'),('l1f-print','a printer printing pages for a school project on a desk'),
 ('l1g-guitar','an acoustic guitar leaning against a wall in a living room'),('l1g-piano','an upright piano in a living room'),('l1g-violin','a violin and bow lying on a table'),
 ('x2-l1b-kitchen','a smartphone lying on a kitchen counter'),('x2-l1b-chair','a smartphone lying on a wooden chair'),('x2-l1b-coat','a smartphone sticking out of a coat pocket'),
 ('x2-l1d-heating','a radiator heater in a flat, a person touching it, it looks cold inside'),('x2-l1d-leak','water leaking from a ceiling in a flat, a bucket on the floor'),('x2-l1d-landlord','a landlord talking to a tenant at the door of a flat'),
 ('x2-l1e-rainy','a rainy afternoon in a city park, wet paths and grey clouds'),('x2-l1e-windy','a windy afternoon in a park, trees bending, leaves flying'),('x2-l1e-sunny','a sunny afternoon in a city park, people on the grass'),
 ('x2-l1f-fish','a plate of grilled fish with lemon and vegetables'),('x2-l1f-pasta','a plate of spaghetti with tomato sauce and basil'),('x2-l1f-curry','a bowl of chicken curry with rice')]
for i,t in L:add(i,'pet',420,t)
# gün atama: 10 görsel/gün
for k,e in enumerate(P):e['day']=k//10+1;e['done']=False
json.dump(P,open(__file__.replace('plan.py','plan.json'),'w'),ensure_ascii=False,indent=1)
print(len(P),'görsel,',max(e['day'] for e in P),'gün')
