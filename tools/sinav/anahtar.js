// Sınav cevap anahtarını sunucu için üretir (lig puanı sunucuda hesaplanır: supabase-sinav-puan.sql).
// Yeni sınav eklenince ya da bir cevap değişince: node tools/sinav/anahtar.js > /tmp/anahtar.sql, çıktıyı Supabase'de çalıştır.
// Soru sırası uygulamadakiyle aynı olsun diye sxItems doğrudan index.html'den okunur.
const fs=require('fs'),path=require('path'),R=path.join(__dirname,'..','..');
global.window={};require(path.join(R,'sinav.js'));
const h=fs.readFileSync(path.join(R,'index.html'),'utf8'),a=h.indexOf('let SXG=0;'),b=h.indexOf('const petNorm=',a);
const sxItems=new Function('sxPara','sxAud','sxScTxt',h.slice(a,b)+';return sxItems')(p=>p==null?null:Array.isArray(p)?p:String(p).split('\n'),x=>x,()=>'');
const out=window.SINAV.exams.map(X=>{const o={id:X.id,v:X.v||0};
  for(const k of ['R','L']){o[k]=X.sec[k].parts.flatMap(p=>sxItems(p,X.id)).map(q=>{if(q.txt||!Number.isInteger(q.a)||q.a<0||q.a>=q.o.length)throw Error('şıklı değil / anahtar bozuk: '+X.id+' '+k);return q.a});
    if(o[k].length!==35)throw Error('35 soru değil: '+X.id+' '+k+' '+o[k].length)}
  return o});
console.log('insert into public.exam_keys(exam_id,v,r,l) values\n'+out.map(o=>`('${o.id}',${o.v},'{${o.R}}','{${o.L}}')`).join(',\n')+
 '\non conflict (exam_id,v) do update set r=excluded.r,l=excluded.l;');
