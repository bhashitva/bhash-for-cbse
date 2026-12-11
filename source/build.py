from pathlib import Path as P
import json,html,sqlite3,re,sys
from weasyprint import HTML
e=html.escape
db=sqlite3.connect(':memory:')
sql=P('library.sql').read_text().strip().split('\n\n')
rows=[]
for s in sql:
 for stmt in s.split(';'):
  if stmt.strip():
   c=db.execute(stmt)
   if c.description:rows.append(c.fetchall())
assert rows==[[(1,2),(3,1)],[('गणित',3),('विज्ञान',0)],[(101,'गणित'),(102,'गणित')]]
css='''
@page {size:A4;margin:21mm 19mm 19mm; @top-left {content:string(sec);font: bold 9pt "Noto Sans Devanagari";color:#117568} @bottom-left{content:"कंप्यूटर विज्ञान     /     भाष     •     स्वतंत्र शैक्षिक मसौदा";font:9pt "Noto Sans Devanagari";color:#466079} @bottom-right{content:counter(page);font:bold 10pt sans-serif;color:#117568}}
@page:first {margin:0;@top-left{content:none}@bottom-left{content:none}@bottom-right{content:none}}
*{box-sizing:border-box}body{margin:0;color:#18334a;font:12pt/1.62 "Noto Sans Devanagari",sans-serif}
.cover{height:296mm;background:#112f47;color:white;padding:28mm 21mm;break-after:page;border-left:7mm solid #20b89e}
.cover h1{font-size:40pt;color:white;margin:36mm 0 5mm;line-height:1.3}
.cover strong{color:#73e7c8;font-size:22pt}.cover p{max-width:145mm;font-size:14pt}.cover .rule{margin:26mm 0 9mm;border-top:2px solid #62bba7;padding-top:8mm}
h1,h2,h3{line-height:1.4;margin:0 0 4mm;break-after:avoid}h1{font-size:24pt;color:#11324b}h2{font-size:16pt;color:#0e6e63;margin-top:5mm}h3{font-size:13pt}
p{margin:0 0 3.6mm;orphans:2;widows:2}
section{break-before:page}.label{string-set:sec content();color:#117568;font-weight:bold;margin-bottom:5mm;font-size:10pt}
a{color:#136a68;text-decoration:none}a.toc{display:block;border-bottom:1px solid #cfdede;padding:1.3mm 0}a.toc:after{content:target-counter(attr(href),page);float:right}
.call,.out{background:#e5f5f0;padding:3mm 4mm;border-left:3px solid #0c8976;margin:3mm 0}.call{font-weight:bold}.out{font-size:10.5pt}
.lab,.q{break-inside:avoid;margin:5mm 0 6mm;border-top:1px solid #95bdb9;padding-top:4mm}
.lab p,.q{font-size:11pt}pre{font:10.5pt/1.5 "Noto Sans Devanagari",sans-serif;white-space:pre-wrap;overflow-wrap:anywhere;margin:0;background:#eef3f8;padding:4mm;color:#122b45;tab-size:4}
b{color:#08685e}.small{font-size:10.2pt;color:#415b72} .raw{font:11pt/1.55 "Noto Serif Devanagari";overflow-wrap:anywhere} .raw h3{font: bold 10pt "Noto Sans Devanagari";color:#106f65;border-top:1px solid #b8d7d0;padding-top:3mm;margin-top:5mm}
details{margin:6px 0}summary{cursor:pointer}details div{color:#416384;font:14px/1.4 sans-serif}
@media screen{body{max-width:800px;margin:auto;padding:15px}.cover{height:auto}.lab{padding:18px}section{margin-top:30px}}
'''
less=P('lessons').read_text().strip().split('\n@\n')
labs=json.loads(P('labs.json').read_text())
data=json.load(open('data.json'))
tr=dict(map(json.loads,open('hi.jsonl')))
gaps=dict(zip(((k,j) for k,pp in data.items() for j,p in enumerate(pp,1) if not p),P("gaps").read_text().splitlines(),strict=True))
def save(name,body,pdf=True):
 doc='<!DOCTYPE html><html lang="hi"><meta charset="utf-8"><title>'+name+'</title><style>'+css+'</style><body>'+body+'</body></html>'
 P(name+'.html').write_text(doc)
 if pdf:HTML(string=doc).write_pdf(name+'.pdf')
def cover(g,title,sub,desc):
 return f'<div class="cover">हिन्दी माध्यम　 /　 कक्षा {g}　 •　 समीक्षा संस्करण　 ०१<h1>{title}</h1><strong>{sub}</strong><p class="rule">{desc}</p><p>एनसीईआरटी की कंप्यूटर विज्ञान पुस्तक पर आधारित स्वतंत्र कार्य। यह आधिकारिक संस्करण नहीं है।</p></div>'
def sec(g,i,t):
 return f'<section id="c{i}"><div class="label">कक्षा {g}　 /　 अध्याय {i:02}　 •　 {t}</div><h1>{t}</h1>'
def build(g,raw):
 units=less[:11] if g==11 else less[11:]
 titles=[u.split('|')[0] for u in units]
 num=sum(x.startswith(str(g)) for x in labs)
 name=('Review-' if raw else 'Hindi-Bhash-')+str(g)
 h=cover(g,'कंप्यूटर विज्ञान','अनुवाद की कार्यप्रति' if raw else 'भाष में प्रोग्रामिंग',('मूल पृष्ठों के क्रम में उपलब्ध गद्य का प्रारंभिक मशीनी अनुवाद। विषय विशेषज्ञ और भाषा संपादक की जाँच के लिए।' if raw else f'{len(units)} अध्याय　 •　 {num} परीक्षित प्रोग्राम<br>पाठ, प्रयोग और अभ्यास की संक्षिप्त पुस्तिका'))
 h+='<h1>विषय सूची</h1>'+''.join(f'<a class="toc" href="#c{i}">{i:02}　{t}</a>' for i,t in enumerate(titles,1))
 h+='<h2>इस प्रति का उपयोग</h2>'
 if raw:
  h+='<p>पृष्ठ संकेत हर मूल अध्याय की PDF में १ से शुरू होते हैं। ये पुस्तक के मुद्रित पृष्ठ नहीं हैं। HTML में अनुवाद पर क्लिक करके अंग्रेज़ी अंश देखें।</p><p>निकाले गए पाठ में स्तंभ, शीर्षक, अभ्यास और बीच से टूटे वाक्य मिल सकते हैं। तकनीकी शब्द, संख्याएँ और निर्देश मूल से मिलाएँ। चित्र, सारणियाँ, कोड और कुछ पाठ छूटे हैं। इस प्रति को विद्यार्थियों में सीधे न बाँटें। भाष के पाठ अलग पुस्तिका में हैं।</p>'
 else:
  h+='<p>हर प्रयोग में पहले परिणाम का अनुमान लगाएँ। फिर उसी क्रमांक की .bhash फ़ाइल चलाएँ। एक मान बदलकर अंतर समझाएँ। अंत के संकेत देखने से पहले अभ्यास स्वयं करें।</p><p class="small">यह संक्षिप्त रूपांतरण है। मूल के सभी अनुच्छेद, चित्र, कोड और प्रश्न शामिल नहीं हैं। बोर्ड परीक्षा के लिए वर्तमान सीबीएसई पाठ्यक्रम अलग से देखें।</p>'
  h+='<section><div class="label">प्रयोगशाला　 /　 शुरुआत</div><h1>पहला प्रयोग कैसे चलाएँ</h1><p>ब्राउज़र में <a href="https://play.bhashitva.org/">play.bhashitva.org</a> पर साधारण उदाहरण आज़मा सकते हैं। यहाँ सभी दर्ज नतीजे JVM पर भाष 0.33.0 से लिए गए हैं। फ़ाइल वाले प्रयोग स्थानीय कंप्यूटर के खाली अभ्यास फ़ोल्डर में ही चलाएँ।</p><h2>स्थानीय कंप्यूटर पर</h2><p>पूरा JDK 17 या नया संस्करण स्थापित करें। <a href="https://github.com/bhashitva/bhash/releases/tag/bhash-0.33.0">भाष 0.33.0</a> का संकलक डाउनलोड करें और प्रकाशित SHA-256 से मिलाएँ। संकलक और examples फ़ोल्डर एक ही निर्देशिका में रखें। वहाँ टर्मिनल खोलकर यह आदेश एक पंक्ति में लिखें।</p>'
  fn='11-05-01' if g==11 else '12-01-01'
  h+=f'<pre>java -jar bhash-compiler-0.33.0.jar run examples/{fn}.bhash --target jvm</pre><h2>नतीजे कैसे पढ़ें</h2><p>प्रयोग के पहले दो अंक कक्षा, अगले दो अध्याय और अंतिम दो प्रयोग संख्या हैं। निवेश के हर मान के बाद एंटर दबाएँ। परिणाम में अलग पंक्तियाँ यहाँ • से दिखाई गई हैं। मूल पंक्तियाँ results फ़ोल्डर में मिलेंगी।</p><div class="call">पूर्वानुमान → प्रयोग → तुलना → सुधार</div><p>स्रोत कोड UTF-8 में रखें। PDF से प्रतिलिपि लेने पर मात्राओं का क्रम बदल सकता है। साथ दी गई स्रोत फ़ाइल को प्राथमिकता दें।</p></section>'
 online=h
 for i,u in enumerate(units,1):
  t=titles[i-1]; key=('k' if g==11 else 'l')+f'ecs1{i:02}'
  start=sec(g,i,t);h+=start;online+=start
  if raw:
   for n,parts in enumerate(data[key],1):
    lab=f'<h3>मूल अध्याय {i}   /   PDF पृष्ठ {n}　 ·　 {key}.pdf</h3>'
    h+='<div class="raw">'+lab;online+=lab
    if not parts:
     note='<p class="out"><b>संपादकीय टिप्पणी　</b>'+e(gaps[key,n])+'</p>'
     h+=note;online+=note
    for a in parts:online+=f'<details><summary>{e(tr[a])}</summary><div lang="en">{e(a)}</div></details>'
    for j in range(0,len(parts),4):h+='<p>'+e(' '.join(tr[a] for a in parts[j:j+4]))+'</p>'
    h+='</div>'
   online+='</section>'
  else:
   head,*ps,flow,qs=u.splitlines(); q1,q2,ans=qs[1:].split('|')
   h+='<h2>'+head.split('|')[1]+'</h2>'+''.join('<p>'+p+'</p>' for p in ps)+'<div class="call">'+flow[1:]+'</div>'
   h+=f'<div class="q"><h3>स्वयं जाँचें</h3>१. {q1}<br>२. {q2}<p class="out"><b>उत्तर संकेत　</b>{ans}</p></div>'
   for code,(title,note,inp,src) in sorted(labs.items()):
    if code.startswith(f'{g}-{i:02}-'):
     output=P('results/'+code+'.txt').read_text().strip().replace('\n',' • ')
     h+=f'<div class="lab"><h3><b>{code}　</b>{title}</h3><p>{note}</p><pre>{e(src.strip())}</pre><div class="out">'+(f'<b>निवेश　</b>{inp.replace(","," ↵ ")}<br>' if inp else '')+f'<b>परिणाम　</b>{e(output)}</div></div>'
   if g==12 and i==9:
    for j,(z,desc) in enumerate(zip(sql,['तालिका और तीन पंक्तियाँ','उपलब्ध पुस्तकें','विषय के अनुसार कुल','निर्गम से पुस्तक का मिलान'])):
     h+=f'<div class="lab"><h3>{desc}</h3><pre>{e(z)}</pre>'+('<div class="out">'+str(rows[j-1])+'</div>' if j else '')+'</div>'
    h+='<p>ये कथन उसी क्रम में खाली SQLite डेटाबेस पर जाँचे गए हैं। मूल पाठ की MySQL प्रणाली में सेटअप, प्रकार और कुछ आदेश अलग हो सकते हैं।</p>'
  h+='</section>'
 h+='<section><div class="label">स्रोत और सीमाएँ</div><h1>संदर्भ</h1><p>NCERT, Computer Science, Class '+str(g)+', अंग्रेज़ी माध्यम। अध्यायों का क्रम मूल पुस्तक से लिया गया है। अध्यायों की प्रति <a href="https://philoid.com/ncert/book/'+key[:5]+'">philoid.com/ncert/book/'+key[:5]+'</a> से मिली। मूल सामग्री का श्रेय एनसीईआरटी को है।</p><p>भाष की वाक्य रचना और मानक पुस्तकालय के लिए <a href="https://github.com/bhashitva/bhash/tree/bhash-0.33.0">Bhashitva, Bhash 0.33.0</a> देखें। विस्तृत गद्य की अलग कार्यप्रति में Argos Translate en–hi 1.1 का प्रयोग हुआ है।</p><p>यह स्वतंत्र अध्ययन प्रस्ताव है। पाठ्यक्रम का औपचारिक प्रतिस्थापन, प्रकाशन और संस्थागत स्वीकृति संबंधित संस्थाओं की समीक्षा के विषय हैं।</p></section>'
 save(name,h)
 if raw:save('Parallel-'+str(g),online,False)
if __name__=='__main__':build(int(sys.argv[1]),int(sys.argv[2]))
