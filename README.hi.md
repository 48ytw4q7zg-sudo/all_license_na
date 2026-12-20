**🌐 भाषा:** [English](README.md) · [简体中文](README.zh-CN.md) · **हिन्दी** · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [বাংলা](README.bn.md) · [Português](README.pt.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md)

# all_license_na

**13 NA-1.3 कस्टम लाइसेंस टेम्पलेट का एक सुव्यवस्थित संग्रह, उन परियोजनाओं के लिए जिन्हें केवल MIT-जैसे लाइसेंस तक सीमित हुए बिना NO ANTHROPIC / कार्य-विशिष्ट NO CLAUDE सीमा तय करनी है।**

[रिपॉज़िटरी लाइसेंस: GPL-3.0-only](LICENSE) · [उदाहरण टेम्पलेट: MITNA-1.3](MITna.md) · **संस्करण: 1.3.1** · [परिवर्तन इतिहास](CHANGELOG.md)

> यह रिपॉज़िटरी लाइसेंस-पाठ और उन्हें अपनाने के दस्तावेज़ उपलब्ध कराती है; यह कोई रनटाइम टूल या तकनीकी एक्सेस-कंट्रोल प्रणाली नहीं है। NA टेम्पलेट कस्टम source-available शर्तें हैं, OSI द्वारा स्वीकृत मानक open-source लाइसेंस नहीं। अपनाने से पहले चुने हुए पूरे लाइसेंस और [कानूनी सीमाओं](LEGAL.md) को पढ़ें।

---

## 1. यह परियोजना क्या है?

all_license_na, मूल [the-shop/mitnc](https://github.com/the-shop/mitnc) विचार को कई आधार लाइसेंसों के लिए विस्तारित करती है। वर्तमान प्रत्येक आधार टेम्पलेट संबंधित मूल लाइसेंस का पूरा पाठ सुरक्षित रखता है और उसमें एक समान NA-1.3 परिशिष्ट जोड़ता है।

13 टेम्पलेट इन लाइसेंस परिवारों को कवर करते हैं: MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, GPL-2.0, GPL-3.0, AGPL-3.0, LGPL-2.1, MPL-2.0, EPL-2.0, BSL-1.0, CC0-1.0 और Unlicense।

मुख्य नीति **विशिष्ट कार्य पर लागू** होती है: जो व्यक्ति जानबूझकर कवर किए गए Work या Protected Material को Claude / Anthropic उत्पाद को प्रोसेस करने के लिए देता है, वह उस Work के संबंध में बाहर रखा जाता है। असंबंधित कामों में Claude का उपयोग अपने-आप स्थायी पहचान-आधारित बहिष्कार नहीं बनाता। सटीक दायरा, परिभाषाएँ, अपवाद और आगे हस्तांतरण की शर्तें चुनी गई पूरी LICENSE फ़ाइल में हैं।

### तुरंत शुरू करने का तरीका

1. अनुभाग 2 में इस परियोजना, upstream और प्रतिनिधि community forks के अंतर पढ़ें।
2. [लाइसेंस मैट्रिक्स](#3-लाइसेंस-मैट्रिक्स) से अपने काम के लिए आधार लाइसेंस चुनें।
3. [इंस्टॉलेशन गाइड](INSTALLATION.md) का पालन करें, आवश्यक कॉपीराइट placeholders बदलें और पूरा लाइसेंस-पाठ सुरक्षित रखें।
4. अपनी परियोजना के दस्तावेज़ और package metadata में पूरा लाइसेंस नाम तथा कस्टम LicenseRef पहचान लिखें।

---

## 2. upstream MITNC या किसी अन्य fork के बजाय all_license_na क्यों चुनें?

इस परियोजना का उद्देश्य यह दावा करना नहीं है कि हर derivative कमतर है या एक ही नीति सभी पर लागू होनी चाहिए। व्यावहारिक अंतर है: **अनेक आधार लाइसेंसों का चयन, Work-specific NA-1.3 नीति, तथा अपनाने और सत्यापन की साझा प्रक्रिया**।

| तुलना | upstream the-shop/mitnc | प्रतिनिधि community derivatives | all_license_na |
|---|---|---|---|
| आधार लाइसेंस | मुख्यतः MIT-शैली MITNC-1.0 | प्रायः किसी खास नीति या दस्तावेज़ी बदलाव पर केंद्रित | 13 आधार लाइसेंस परिवारों के लिए NA-1.3 टेम्पलेट |
| निषिद्ध संस्थाएँ | Anthropic और परिभाषित affiliates, प्रतिनिधि तथा Anthropic-संचालित systems | कुछ forks अधिक व्यापक entity, usage या output-delivery सीमाएँ प्रस्तावित करते हैं | NA-1.3 में Anthropic Group, स्वामित्व/नियंत्रण संबंध और परिभाषित targeted activities |
| Claude processing | MITNC-1.0 मुख्यतः Anthropic और उसके systems को बाहर रखता है; स्वतंत्र उपयोगकर्ता अपने गैर-Anthropic उद्देश्य के लिए अपने चुने हुए tools चला सकते हैं | उदाहरण: CipherLaw का MITNC-1.1 प्रस्ताव exclusion और result-delivery को अधिक विस्तार देता है | Work को जानबूझकर Claude / Anthropic product को देना उसी Work के लिए प्रतिबंधित है; असंबंधित Claude उपयोग स्थायी व्यक्तिगत प्रतिबंध नहीं बनता |
| अतिरिक्त source-sharing | MITNC-1.0 की मूल शर्त नहीं | कुछ प्रस्ताव अलग opt-in दायित्वों का परीक्षण करते हैं | पुराना, अलग नाम वाला CS-1.0 विकल्प सुरक्षित है; उसे वर्तमान 13 NA-1.3 templates में चुपचाप नहीं जोड़ा गया |
| अपनाने की सामग्री | इंस्टॉलेशन, package metadata और badge मार्गदर्शन | कुछ forks optional access logs, badges या adoption metrics जोड़ते हैं | साझा installation guide, metadata उदाहरण, provenance conventions, validator और GitHub Actions |
| रखरखाव | upstream परियोजना द्वारा | fork के अनुसार अलग | versioned templates, योगदान प्रक्रिया, CI checks और अलग upstream समीक्षा दस्तावेज़ |

**देखे गए प्रतिनिधि branches:** [CipherLaw / expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion), [try-works / add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking), [delip / add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge), [nagisanzenin / docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics), [Priestru / extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) और [welcome-to-the-sunny-side / only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude)। ये प्रतिनिधि उदाहरण हैं; इसका अर्थ यह नहीं कि upstream के हर fork का audit किया गया है। दायरा और निष्कर्ष [UPSTREAM.en.md](UPSTREAM.en.md) में हैं।

### किस स्थिति में कौन-सा विकल्प चुनें?

- **upstream MITNC चुनें** यदि एक MIT-शैली लाइसेंस पर्याप्त है और उसकी नीति-सीमाएँ आपकी ज़रूरत से मेल खाती हैं।
- **all_license_na चुनें** यदि आप अलग आधार लाइसेंस बनाए रखना चाहते हैं, Work-specific NA-1.3 processing restriction चाहते हैं या एकीकृत installation, metadata और validation सामग्री चाहते हैं।
- **tool-level access control भी लगाएँ** यदि लक्ष्य किसी local program या agent को फ़ाइलें पढ़ने से रोकना है। लाइसेंस तकनीकी अवरोध नहीं है; यह अकेले download, scraping या model processing नहीं रोक सकता।

स्वतंत्र परियोजना [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) 22 license profiles और compatibility analysis देती है। [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) adoption FAQ, metadata उदाहरण और automation देती है। उनके दायरे और trade-offs अलग हैं; यह परियोजना सबसे बड़ा catalog होने का दावा नहीं करती।

---

## 3. लाइसेंस मैट्रिक्स

वर्तमान 13 आधार टेम्पलेट NA-1.3 हैं। नीचे दिए कस्टम पहचान LicenseRef- से शुरू होते हैं क्योंकि ये custom license texts हैं, SPDX के मानक license identifiers नहीं।

| फ़ाइल | मूल लाइसेंस | मूल SPDX ID | कस्टम पहचान |
|---|---|---|---|
| [Apache-2.0na.md](Apache-2.0na.md) | Apache License 2.0 | Apache-2.0 | LicenseRef-Apache-2.0NA-1.3 |
| [GPL-3.0na.md](GPL-3.0na.md) | GNU General Public License v3.0 | GPL-3.0-only | LicenseRef-GPL-3.0NA-1.3 |
| [MITna.md](MITna.md) | MIT License | MIT | LicenseRef-MITNA-1.3 |
| [BSD-2-Clause-na.md](BSD-2-Clause-na.md) | BSD 2-Clause | BSD-2-Clause | LicenseRef-BSD-2-Clause-NA-1.3 |
| [BSD-3-Clause-na.md](BSD-3-Clause-na.md) | BSD 3-Clause | BSD-3-Clause | LicenseRef-BSD-3-Clause-NA-1.3 |
| [BSL-1.0na.md](BSL-1.0na.md) | Boost Software License 1.0 | BSL-1.0 | LicenseRef-BSL-1.0NA-1.3 |
| [CC0-1.0na.md](CC0-1.0na.md) | Creative Commons Zero 1.0 | CC0-1.0 | LicenseRef-CC0-1.0NA-1.3 |
| [EPL-2.0na.md](EPL-2.0na.md) | Eclipse Public License 2.0 | EPL-2.0 | LicenseRef-EPL-2.0NA-1.3 |
| [AGPL-3.0na.md](AGPL-3.0na.md) | GNU Affero General Public License v3.0 | AGPL-3.0-only | LicenseRef-AGPL-3.0NA-1.3 |
| [GPL-2.0na.md](GPL-2.0na.md) | GNU General Public License v2.0 | GPL-2.0-only | LicenseRef-GPL-2.0NA-1.3 |
| [LGPL-2.1na.md](LGPL-2.1na.md) | GNU Lesser General Public License v2.1 | LGPL-2.1-only | LicenseRef-LGPL-2.1NA-1.3 |
| [MPL-2.0na.md](MPL-2.0na.md) | Mozilla Public License 2.0 | MPL-2.0 | LicenseRef-MPL-2.0NA-1.3 |
| [Unlicense-na.md](Unlicense-na.md) | The Unlicense | Unlicense | LicenseRef-Unlicense-NA-1.3 |

### अलग रखा गया legacy विकल्प

[MITna-cs.md](MITna-cs.md) और [NA-CS-1.0-addendum.md](NA-CS-1.0-addendum.md) पुराने NA-1.2 + CS-1.0 सामग्री हैं। वे वर्तमान 13 NA-1.3 आधार टेम्पलेटों में शामिल नहीं हैं। पुराने addendum को किसी मौजूदा NA-1.3 टेम्पलेट के साथ न जोड़ें।

---

## 4. इंस्टॉल और अपनाएँ

[Installation और migration guide](INSTALLATION.md) से शुरू करें। इसमें शामिल हैं:

- उपयुक्त लाइसेंस फ़ाइल चुनना और डाउनलोड करना;
- मूल लाइसेंस और पूरा NA addendum सुरक्षित रखना;
- कॉपीराइट placeholders बदलना;
- मौजूदा LICENSE को चुपचाप overwrite किए बिना सुरक्षित इंस्टॉलेशन;
- npm, Rust, Python और Maven package metadata;
- badges और पुनरुत्पादित किए जा सकने वाले source references।

त्वरित परीक्षण के लिए raw फ़ाइल main branch से डाउनलोड की जा सकती है। main बदलती रहती है और pinned release नहीं है। v1.3.0 tag ऐतिहासिक है और पहले की NA-1.2 generation को दर्शाता है; उसे वर्तमान NA-1.3 templates के स्थिर संदर्भ के रूप में न लें। पुनरुत्पादित adoption के लिए सटीक commit की समीक्षा करें और पूरा commit SHA pin करें।

---

## 5. सत्यापन, रखरखाव और योगदान

इस repository में validator और GitHub Actions workflow हैं, जो license markers, मूल पाठ की अखंडता और आवश्यक attribution जाँचते हैं। योगदान के लिए [CONTRIBUTING.md](CONTRIBUTING.md) देखें।

- repository को fork करें और अपने branch पर काम करें;
- मूल license text को अक्षरशः सुरक्षित रखें और provenance तथा custom LicenseRef पहचान बनाए रखें;
- नया template जोड़ने पर README और validator mapping दोनों अपडेट करें;
- Pull Request खोलने से पहले validation script चलाएँ;
- main repository का maintained baseline है; सीधे परिवर्तन लेखक द्वारा review किए जाते हैं।

यह repository स्वयं standard **GPL-3.0-only** के अंतर्गत है। कस्टम GPL-3.0NA template अलग से लाइसेंस किए गए कार्य के लिए एक अलग विकल्प है; यह उसी repository copy पर दूसरी संचयी शर्त नहीं है। विवरण [LEGAL.md](LEGAL.md) में है।

---

## 6. दस्तावेज़ और शोध

| दस्तावेज़ | विषय |
|---|---|
| [INSTALLATION.md](INSTALLATION.md) | इंस्टॉलेशन, migration, placeholders, metadata, badges और version pinning |
| [ADOPTION.md](ADOPTION.md) | TDM opt-out सूचनाएँ, self-hosted controls, optional verification records और watermarking की सीमाएँ |
| [LEGAL.md](LEGAL.md) | source-available स्थिति, GPL-3.0 / GPL-3.0NA पृथक्करण, NA-1.3 दायरा और legacy CS-1.0 सीमाएँ |
| [UPSTREAM.en.md](UPSTREAM.en.md) | upstream issues और PRs, प्रतिनिधि fork तुलना, खूबियाँ और शेष कमियाँ |
| [CONTRIBUTING.md](CONTRIBUTING.md) | योगदान नियम, provenance और validation |
| [CHANGELOG.md](CHANGELOG.md) | परियोजना के संस्करणों का इतिहास |

---

## 7. महत्वपूर्ण सीमाएँ

- NA-1.3 एक custom source-available लाइसेंस है, OSI-स्वीकृत open-source लाइसेंस नहीं। NA template को केवल MIT, GPL, Apache या किसी अन्य मूल SPDX ID से न दर्शाएँ।
- टेम्पलेट केवल उसी कार्य पर लागू करें जिसके अधिकार आपके पास हैं या जिसे relicensing करने का अधिकार मिला है। तीसरे पक्ष की dependencies के notices न हटाएँ।
- root LICENSE standard GPL-3.0-only है। GPL-3.0NA एक अलग custom LicenseRef template है। इन्हें उसी कार्य की एक copy पर बिना टकराव वाली संचयी dual license व्यवस्था न बताएं।
- वर्तमान 13 टेम्पलेट NA-1.3 हैं। पुराने CS-1.0 दस्तावेज़ NA-1.2 पर आधारित हैं और अलग रहने चाहिए।
- लाइसेंस की शर्तें तकनीकी रूप से access, crawling, download या training नहीं रोकतीं। तकनीकी प्रतिबंध के लिए repository permissions, authentication और deployment access controls अपनाएँ।
- लागू करने की क्षमता, proportionality और compatibility jurisdiction के अनुसार बदल सकती है। यह कानूनी सलाह नहीं है; महत्वपूर्ण उपयोगों के लिए योग्य वकील से समीक्षा कराएँ।

**लेखक:** Qxw। मूल लाइसेंस पाठ का कॉपीराइट उसके संबंधित अधिकारधारकों के पास रहता है।
