# भाष से कंप्यूटर विज्ञान · Bhash for CBSE

**कक्षा ११ और १२ के लिए हिन्दी में कंप्यूटर विज्ञान सीखने का एक प्रयोग।** इन पुस्तिकाओं में विद्यार्थी देवनागरी में प्रोग्राम लिखते हैं, परिणाम का अनुमान लगाते हैं और फिर अपना तर्क जाँचते हैं।

[कक्षा ११](books/Hindi-Bhash-11.pdf) · [कक्षा १२](books/Hindi-Bhash-12.pdf) · [एनसीईआरटी के लिए प्रस्ताव](proposal/NCERT-Proposal.pdf) · [सभी उदाहरण](examples.csv) · [English overview](#english-overview)

> यह स्वतंत्र शैक्षिक मसौदा है। एनसीईआरटी या सीबीएसई की औपचारिक स्वीकृति प्राप्त नहीं हुई है। बोर्ड परीक्षा के लिए [वर्तमान पाठ्यक्रम](https://cbseacademic.nic.in/web_material/CurriculumMain27/SecPart2/Computer_Science_SecP2_2026-27.pdf) के अनुसार Python और SQL का अभ्यास जारी रखें।

## कहाँ से शुरू करें

| सामग्री | विषय | प्रयोग |
| --- | --- | ---: |
| [कक्षा ११ · ११ अध्याय](books/Hindi-Bhash-11.pdf) | कंप्यूटर प्रणाली, संख्या पद्धति, समस्या समाधान, नियंत्रण प्रवाह, फलन, यूनिकोड, सूचियाँ और मानचित्र | ३८ |
| [कक्षा १२ · १३ अध्याय](books/Hindi-Bhash-12.pdf) | अपवाद, फ़ाइलें, स्टैक, कतार, क्रमबद्धता, खोज, डेटाबेस, नेटवर्क और परियोजना | २० |

**शिक्षकों के लिए** [कक्षा परीक्षण का प्रस्ताव](proposal/NCERT-Proposal.pdf) पढ़ें। [ऑफ़लाइन पैकेज](downloads/Hindi-Bhash-Pilot.zip) में दोनों पुस्तिकाएँ, प्रस्ताव, संपादन योग्य HTML, स्रोत फ़ाइलें, परिणाम और SQL अभ्यास हैं। GitHub पर ZIP खोलकर **Download raw file** चुनें।

## पहला प्रयोग

[भाष प्लेग्राउंड](https://play.bhashitva.org/) में नीचे का [प्रोग्राम](examples/11-05-01.bhash) चलाएँ। पहले अनुमान लगाएँ कि दूसरी बार दिन का मान क्या होगा।

```text
फलन मुख्य() -> शून्य {
    लिखो("नमस्ते, विद्यालय!");
    मान दिन = १;
    लिखो("दिन", दिन);
    दिन = दिन + १;
    लिखो("दिन", दिन);
}
```

[दर्ज परिणाम देखें](results/11-05-01.txt)। अब प्रारंभिक मान १ से बदलकर ७ करें। क्या दोनों पंक्तियाँ बदलीं?

किसी प्रयोग की फ़ाइल में पहले दो अंक कक्षा, अगले दो अध्याय और अंतिम दो प्रयोग संख्या हैं। [प्रयोग सूची](examples.csv) में हर प्रोग्राम का निवेश और परिणाम है। निवेश का हर मान अलग पंक्ति में लिखें।

## English overview

This independent pilot asks whether Hindi-speaking students can explain computing concepts more clearly when they can also write programs in Devanagari. It follows the chapter order of the NCERT Computer Science textbooks. The two student booklets are condensed adaptations with 58 runnable [Bhash](https://github.com/bhashitva/bhash) programs.

For a short demonstration, try the [calculator](examples/11-06-02.bhash) with 9, 2 and / on separate lines. Change the divisor to zero. For Class 12, use the [postfix expression](examples/12-03-02.bhash) to explain why operand order matters when subtracting.

### Run locally

Install a full JDK 17 or newer. Download the [Bhash 0.33.0 compiler and checksum](https://github.com/bhashitva/bhash/releases/tag/bhash-0.33.0) and verify the JAR. From the repository root, with the JAR in that directory, run these commands.

```sh
java -jar bhash-compiler-0.33.0.jar run examples/11-05-01.bhash --target jvm
java -jar bhash-compiler-0.33.0.jar run examples/12-03-02.bhash --target jvm
```

Use an empty working directory for file exercises and supply absolute paths to the JAR and source. These exercises can overwrite `kaksha.txt`, `suchi.txt` and `vidyarthi.bin`. Use a fresh SQLite database for [library.sql](library.sql).

### Review materials

| Resource | Intended use |
| --- | --- |
| [Proposal](proposal/NCERT-Proposal.pdf) and [editable HTML](proposal/NCERT-Proposal.html) | Two classroom sessions, assessment criteria and curriculum gaps |
| [Class 11 HTML](books/Hindi-Bhash-11.html) and [Class 12 HTML](books/Hindi-Bhash-12.html) | Edit or print student material offline |
| [Class 11 draft](editorial/Review-11.pdf) and [Class 12 draft](editorial/Review-12.pdf) | Partial machine translations for language and subject review only |
| [Bilingual review package](downloads/Editorial-review.zip) | Download, extract and open Parallel-11.html or Parallel-12.html locally. Select a translated segment to reveal the source text. |
| [Page audit](editorial/page-audit.csv) | Track all 500 source pages, including pages with editorial notes in place of extracted prose |
| [English Class 11](reference/Class-11.pdf) and [English Class 12](reference/Class-12.pdf) | Reference copies assembled from NCERT chapters via [Philoid 11](https://philoid.com/ncert/book/kecs1) and [Philoid 12](https://philoid.com/ncert/book/lecs1) |

The drafts need human review of wording, diagrams, tables and exercises. Named records cover selected tuple use cases. UTF-8 encoding illustrates byte storage but does not implement Python pickle serialization. MySQL connectivity, cursor-based file operations and some Python-specific exercises remain open. The [CBSE 2026–27 syllabus for subject 083](https://cbseacademic.nic.in/web_material/CurriculumMain27/SecPart2/Computer_Science_SecP2_2026-27.pdf) still specifies Python.

### Rebuild and contribute

Use Python 3.12, WeasyPrint 70.0 with its native dependencies, Noto Sans Devanagari and Noto Serif Devanagari. Put the JDK on PATH. The following check runs the examples in a temporary directory, compares their outputs, checks SQL and builds the documents and archives.

```sh
python -m pip install weasyprint==70.0
python rebuild.py bhash-compiler-0.33.0.jar
```

Edit [lessons](source/lessons), [lab definitions](source/labs) or [editorial notes](source/gaps) before regenerating. The review text uses cached Argos Translate en–hi 1.1 segments. Use `--write` to replace generated files after reviewing edits. Inspect the Git diff and rendered PDFs before committing changes.

For corrections, include the class, chapter, page or example ID, the proposed wording and any input that reproduces the problem. Use fictional student data.

### Attribution and distribution

Original textbook material is credited to NCERT. Keep reference copies and unreviewed drafts within the review group pending a permissions check. No blanket redistribution license is granted for third-party material. The Bhash compiler is maintained separately by Bhashitva.
