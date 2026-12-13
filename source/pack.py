from build import *
import csv,fitz,shutil,zipfile
h=cover('11–12','हिन्दी में कंप्यूटर विज्ञान','भाष के साथ कक्षा परीक्षण','एनसीईआरटी के विचारार्थ　 /　 प्रस्तावित अध्ययन<br>दो कक्षाएँ　 •　 २४ अध्याय　 •　 ५८ प्रोग्राम')
h+='''<div class="label">प्रस्ताव　 /　 अकादमिक समीक्षा</div>
<h1>एक छोटे कक्षा परीक्षण का अनुरोध</h1>
<p>आदरणीय पाठ्यपुस्तक विकास दल,</p>
<p>क्या हिन्दी में समस्या समझने वाले विद्यार्थी उसी भाषा में प्रोग्राम लिखकर अपना तर्क अधिक स्पष्ट रूप से समझा सकते हैं? इस प्रश्न की जाँच के लिए कक्षा ११ और १२ की कंप्यूटर विज्ञान पुस्तकों के अध्याय क्रम पर आधारित दो संक्षिप्त पुस्तिकाएँ प्रस्तुत हैं। उदाहरण देवनागरी में भाष (Bhash) से लिखे गए हैं।</p>
<p>हम आपसे विषय विशेषज्ञों द्वारा नमूनों की समीक्षा, उपयुक्त हिन्दी शब्दावली का मार्गदर्शन और सीमित कक्षा परीक्षण की संभावना पर सुझाव चाहते हैं। मूल सामग्री के अनुवाद, रूपांतरण और प्रस्तावित वितरण के लिए लागू अनुमति प्रक्रिया भी कृपया बताएं।</p>
<h2>पहले इन दो पाठों को देखें</h2>
<p><b>कक्षा ११ ・ <a href="https://github.com/bhashitva/bhash-for-cbse/blob/main/examples/11-06-02.bhash" style="text-decoration:underline">प्रयोग 11-06-02 का कोड देखें</a></b>　दो पूर्णांकों से गणक बनाएँ। ९ और २ पर भाग का परिणाम पहले लिखवाएँ। फिर भाजक शून्य करें। जाँचें कि विद्यार्थी गणना से पहले शर्त रखने का कारण समझा पाते हैं या नहीं।</p>
<p><b>कक्षा १२ ・ <a href="https://github.com/bhashitva/bhash-for-cbse/blob/main/examples/12-03-02.bhash" style="text-decoration:underline">प्रयोग 12-03-02 का कोड देखें</a></b>　दो कार्डों पर ८ और ३ लिखकर स्टैक बनाएँ। विद्यार्थी पहले निकले कार्ड को दायाँ संकार्य मानने का कारण बताएँ और फिर ८ ३ − का मान निकालें। जोड़ से इस गलती का पता क्यों नहीं चलता?</p>
<div class="call">समीक्षा के तीन प्रश्न　 क्या अवधारणा सही है? क्या भाषा विद्यार्थी को सहज लगती है? क्या विद्यालय के उपलब्ध उपकरणों पर अभ्यास संभव है?</div>
<p class="small">चर्चा के लिए दोनों पुस्तिकाएँ और स्रोत फ़ाइलें पर्याप्त हैं। मशीनी अनुवाद वाली कार्यप्रतियाँ केवल संपादकों के आंतरिक उपयोग के लिए रखें।</p>
<section><div class="label">तुलना　 /　 पाठ्यक्रम और प्रयोगशाला</div><h1>क्या बदला है और क्या बाकी है</h1>
<h2>कक्षा ११</h2>
<p>मूल अध्याय ५–७ में प्रोग्राम चलाने, प्रकार, शर्तों, लूप और फलनों के उदाहरणों की जगह संकलित भाष प्रोग्राम हैं। भाष में पाठ और पूर्णांक अलग हैं। पूर्णांक ६४ बिट का है। बहुत बड़ी संख्याओं के प्रयोग में सीमा की जाँच चाहिए। गतिशील प्रकार, इंटरैक्टिव शेल और मॉड्यूल के मूल अभ्यासों का एक-एक समकक्ष तैयार नहीं है।</p>
<p>अध्याय ८–१० में यूनिकोड, प्रकारयुक्त सूची, नामित अभिलेख और मानचित्र हैं। अभिलेख टपल के कुछ उपयोग दिखाता है। मनमाने टपल, स्लाइस, अनपैकिंग और मिश्रित प्रकार की सूची के सभी व्यवहार इससे नहीं मिलते।</p>
<h2>कक्षा १२</h2>
<p>अध्याय १–२ में प्रयास, पकड़ो, अंततः और UTF-8 फ़ाइलें हैं। बाइट उदाहरण में पाठ का कूटन है। यह pickle की वस्तु क्रमबद्धता नहीं करता। seek और tell, पूर्ण CSV पठन, अपवादों के सभी उपप्रकार और बड़े अभिलेखों का अद्यतन अभी अलग प्रयोग माँगते हैं।</p>
<p>अध्याय ३–६ में स्टैक, कतार, तीन क्रमबद्धता विधियाँ और तीन खोज विधियाँ हैं। अध्याय ९ के SQL कथन SQLite पर जाँचे हैं। MySQL पर सत्यापन तथा भाष प्रोग्राम को डेटाबेस से सीधे जोड़ना शेष है।</p>
<h2>बोर्ड मूल्यांकन</h2>
<p><a href="https://cbseacademic.nic.in/web_material/CurriculumMain27/SecPart2/Computer_Science_SecP2_2026-27.pdf">CBSE Computer Science 083, 2026–27</a> में Python प्रोग्राम और कक्षा १२ में Python–SQL संपर्क का स्पष्ट उल्लेख है। प्रस्तावित गतिविधियाँ पूरक हैं। वर्तमान परीक्षा की तैयारी में निर्धारित प्रयोग जारी रखें। पुस्तक के सभी अध्यायों का बोर्ड में समान भार मानना उचित नहीं होगा।</p></section>
<section><div class="label">परीक्षण　 /　 शिक्षकों के लिए</div><h1>दो सत्रों की रूपरेखा</h1>
<p>प्रत्येक कक्षा में एक समान कठिनाई के दो प्रश्न चुनें। पहले परिचित माध्यम और फिर भाष में हल कराएँ। दूसरे समूह में क्रम उलट दें। दोनों को समान समय, उपकरण और अवधारणा संकेत दें। भाष के लिए टाइपिंग और उपकरण परिचय का समय अलग दर्ज करें।</p>
<h2>सत्र १　 /　 ४० मिनट</h2><p>५ मिनट में लक्ष्य बताएँ। १० मिनट कागज़ पर मानों का क्रम लिखवाएँ। १५ मिनट प्रयोग चलाने और एक सीमा मान बदलने के लिए दें। १० मिनट में विद्यार्थी अपने शब्दों में कारण और कठिनाई लिखें।</p>
<h2>सत्र २　 /　 ४० मिनट</h2><p>एक नया प्रश्न दें। उदाहरण का कोड न दिखाएँ। पहले स्वतंत्र प्रयास और फिर एक समान संकेत के बाद का परिणाम दर्ज करें। विद्यार्थी से एक त्रुटि सुधारने और बदलाव समझाने को कहें।</p>
<h2>मूल्यांकन　 /　 कुल ८ अंक</h2>
<p>समस्या की समझ, सही कलनविधि, सीमा मान का परीक्षण और समाधान की व्याख्या के लिए अलग-अलग ० से २ अंक दें। ० अधूरा या गलत, १ संकेत के बाद सही, २ स्वतंत्र रूप से सही। टाइपिंग समय और संकलन के प्रयास अंक से अलग दर्ज करें।</p>
<p>व्यक्तिगत नाम के बजाय समूह स्तर पर निष्कर्ष साझा करें। हिन्दी टाइपिंग, अंग्रेज़ी तकनीकी शब्द और उपकरण संबंधी कठिनाइयाँ अलग लिखें। छोटे परीक्षण से पूरे देश के लिए निष्कर्ष न निकालें।</p>
<div class="call">अगला निर्णय　 विषय विशेषज्ञ की टिप्पणियाँ, छात्रों की कठिनाइयाँ और मूल पुस्तक के शेष अंशों का मिलान देखकर विस्तृत संस्करण का दायरा तय करें।</div></section>'''
save('NCERT-Proposal',h)
with open('page-audit.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['Class','Chapter','Book PDF page','Chapter PDF page','Source','Extracted segments','Bhash labs in chapter','Editorial status'])
 for g in (11,12):
  n=0
  for i in range(1,12 if g==11 else 14):
   k=('k' if g==11 else 'l')+f'ecs1{i:02}'
   for j,parts in enumerate(data[k],1):
    n+=1;w.writerow([g,i,n,j,k+'.pdf',len(parts),' '.join(x for x in labs if x.startswith(f'{g}-{i:02}-')),'Check omissions and wording' if parts else 'Editorial note: '+gaps[k,j]])
  assert n==(252 if g==11 else 248)
with open('examples.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['File','प्रयोग','निवेश (अलग पंक्तियाँ)','दर्ज परिणाम','Target'])
 for key,(title,note,inp,src) in sorted(labs.items()):
  assert P('examples/'+key+'.bhash').read_text()==src
  w.writerow([key+'.bhash',title,inp.replace(',','\n'),P('results/'+key+'.txt').read_text(),'Bhash 0.33.0 JVM'])
dest=P('downloads')
main=['NCERT-Proposal','Hindi-Bhash-11','Hindi-Bhash-12']
for x in main+['Review-11','Review-12']:
 shutil.copy(x+'.pdf',dest)
P('README.txt').write_text('''Hindi computer science pilot | Independent review draft
Start with NCERT-Proposal.pdf and Hindi-Bhash-11/12.pdf. HTML editions are editable.
Use examples.csv to locate programs and inputs. results/ contains captured standard output.
Install a full JDK 17+ and download the compiler from https://github.com/bhashitva/bhash/releases/tag/bhash-0.33.0
Compiler JAR SHA-256 b4e7a77b197131dfe12bd309d5315e535ba196d05f21a6dd383d4d55ceda5790
From an empty practice directory containing the examples folder and compiler, run
java -jar bhash-compiler-0.33.0.jar run examples/11-05-01.bhash --target jvm
Use a fresh folder for file labs. They replace kaksha.txt, suchi.txt or vidyarthi.bin.
library.sql was tested in an empty SQLite database. It does not implement MySQL connectivity.
The original chapter order is retained. The activities are adapted, combined or new, with no one-to-one claim.
The separate editorial archive contains partial machine translations. Do not use as student text.
''')
for name,files in [('Hindi-Bhash-Pilot',[x+y for x in main for y in ('.html','.pdf')]+['README.txt','examples.csv','library.sql']+list(P('examples').glob('*.bhash'))+list(P('results').glob('*.txt'))),('Editorial-review',['page-audit.csv','Parallel-11.html','Parallel-12.html','Review-11.pdf','Review-12.pdf'])]:
 with zipfile.ZipFile(dest/(name+'.zip'),'w',8) as z:
  for file in files:z.write(file)
 with zipfile.ZipFile(dest/(name+'.zip')) as z:assert not z.testzip()
print(len(labs),sum(not p for pages in data.values() for p in pages))
