**🌐 زبان:** [English](README.md) · [简体中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [বাংলা](README.bn.md) · [Português](README.pt.md) · [Bahasa Indonesia](README.id.md) · **اردو**

# all_license_na

**13 حسب ضرورت NA-1.3 لائسنس ٹیمپلیٹس کا ایک برقرار رکھا جانے والا مجموعہ۔ یہ اُن منصوبوں کے لیے ہے جو صرف MIT طرز کے ایک لائسنس تک محدود ہوئے بغیر NO ANTHROPIC / کام سے مخصوص NO CLAUDE حد مقرر کرنا چاہتے ہیں۔**

[ریپوزٹری لائسنس: GPL-3.0-only](LICENSE) · [مثالی ٹیمپلیٹ: MITNA-1.3](MITna.md) · **ورژن: 1.3.1** · [تبدیلیوں کی تاریخ](CHANGELOG.md)

> اس ریپوزٹری میں لائسنس کے متون اور انہیں اپنانے کی دستاویزات ہیں؛ یہ کوئی runtime ٹول یا تکنیکی access-control نظام نہیں۔ NA ٹیمپلیٹس حسب ضرورت source-available شرائط ہیں، OSI سے منظور شدہ معیاری open-source لائسنس نہیں۔ اپنانے سے پہلے منتخب کردہ مکمل لائسنس اور [قانونی حدود](LEGAL.md) پڑھیں۔

---

## 1. یہ منصوبہ کیا ہے؟

all_license_na اصل [the-shop/mitnc](https://github.com/the-shop/mitnc) منصوبے کے خیال کو کئی بنیادی لائسنسوں تک وسعت دیتا ہے۔ ہر موجودہ بنیادی ٹیمپلیٹ متعلقہ اصل لائسنس کا مکمل متن برقرار رکھتا ہے اور اس کے ساتھ ایک مشترک NA-1.3 ضمیمہ شامل کرتا ہے۔

یہ 13 ٹیمپلیٹس MIT، Apache-2.0، BSD-2-Clause، BSD-3-Clause، GPL-2.0، GPL-3.0، AGPL-3.0، LGPL-2.1، MPL-2.0، EPL-2.0، BSL-1.0، CC0-1.0 اور Unlicense لائسنس خاندانوں کا احاطہ کرتے ہیں۔

بنیادی پالیسی **مخصوص کام پر لاگو** ہوتی ہے: جو شخص جان بوجھ کر شامل کردہ Work یا Protected Material کو Claude / Anthropic کی کسی پروڈکٹ کے ذریعے پراسیس کروانے کے لیے بھیجتا ہے، اسے اسی Work کے حوالے سے خارج کیا جاتا ہے۔ غیر متعلقہ کام میں Claude کا استعمال بذاتِ خود کسی شخص پر مستقل شناختی پابندی نہیں لگاتا۔ درست دائرہ، تعریفیں، استثنا اور اگلے وصول کنندگان تک شرائط پہنچانے کی ذمہ داریاں منتخب کردہ مکمل لائسنس فائل میں درج ہیں۔

### فوری آغاز

1. سیکشن 2 میں اس منصوبے، upstream اور نمائندہ community forks کے فرق کا موازنہ کریں۔
2. [لائسنس میٹرکس](#3-لائسنس-میٹرکس) سے بنیادی لائسنس منتخب کریں۔
3. [انسٹالیشن گائیڈ](INSTALLATION.md) پر عمل کریں، متعلقہ copyright placeholders تبدیل کریں اور لائسنس کا مکمل متن محفوظ رکھیں۔
4. اپنے منصوبے کی دستاویزات اور package metadata میں لائسنس کا پورا نام اور حسب ضرورت LicenseRef شناخت درج کریں۔

---

## 2. upstream MITNC یا کسی دوسرے fork کے بجائے all_license_na کیوں منتخب کریں؟

مقصد یہ دعویٰ کرنا نہیں کہ ہر derivative منصوبہ کمتر ہے یا ایک ہی پالیسی سب کے لیے درست ہے۔ عملی فرق ان چیزوں کا مجموعہ ہے: **متعدد بنیادی لائسنسوں کا انتخاب، کام سے مخصوص NA-1.3 پالیسی، اور اپنانے و توثیق کا مشترک طریقہ**۔

| پہلو | upstream the-shop/mitnc | نمائندہ community derivatives | all_license_na |
|---|---|---|---|
| بنیادی لائسنس کا انتخاب | مرکزی راستہ MIT طرز کا MITNC-1.0 ہے | عموماً کسی خاص پالیسی یا دستاویزی تبدیلی پر توجہ | 13 بنیادی لائسنس خاندانوں کے لیے NA-1.3 ٹیمپلیٹس |
| خارج کردہ ادارے | Anthropic، متعین affiliates، نمائندوں اور Anthropic کے زیرِ انتظام systems کی تعریف | بعض forks زیادہ وسیع entity، usage یا output-delivery پابندیاں تجویز کرتے ہیں | NA-1.3 میں Anthropic Group، ملکیت/کنٹرول کے تعلقات اور متعین targeted activities کی تعریف |
| Claude processing | MITNC-1.0 بنیادی طور پر Anthropic اور اس کے systems کو خارج کرتا ہے؛ آزاد صارفین اپنے غیر Anthropic مقاصد کے لیے اپنی پسند کے tools استعمال کر سکتے ہیں | مثال کے طور پر CipherLaw کی MITNC-1.1 تجویز exclusion اور result-delivery کی زبان کو مزید واضح کرتی ہے | Work کو جان بوجھ کر Claude / Anthropic پروڈکٹ کو دینا اسی Work کے لیے ممنوع ہے؛ غیر متعلقہ کام میں Claude کا استعمال مستقل ذاتی پابندی نہیں بناتا |
| اضافی source-sharing شرائط | MITNC-1.0 کی بنیادی شرط نہیں | کچھ تجاویز الگ opt-in ذمہ داریوں پر غور کرتی ہیں | پرانا CS-1.0 الگ نام کے تحت محفوظ ہے؛ اسے موجودہ 13 NA-1.3 ٹیمپلیٹس میں خاموشی سے شامل نہیں کیا گیا |
| اپنانے کا مواد | انسٹالیشن، package metadata اور badges کی ہدایات | بعض forks اختیاری access logs، badges یا adoption metrics شامل کرتے ہیں | مشترک installation guide، metadata مثالیں، provenance conventions، validator اور GitHub Actions |
| دیکھ بھال اور سراغ رسانی | upstream منصوبہ برقرار رکھتا ہے | fork کے مطابق مختلف | versioned ٹیمپلیٹس، contribution workflow، CI checks اور الگ upstream review ریکارڈ |

**دیکھے گئے نمائندہ branches:** [CipherLaw / expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion)، [try-works / add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking)، [delip / add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge)، [nagisanzenin / docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics)، [Priestru / extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) اور [welcome-to-the-sunny-side / only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude)۔ یہ نمائندہ مثالیں ہیں؛ اس کا مطلب یہ نہیں کہ upstream کے تمام forks کا audit کیا گیا ہے۔ جائزے کا دائرہ اور نتائج [UPSTREAM.en.md](UPSTREAM.en.md) میں درج ہیں۔

### کس موقع پر کون سا متبادل منتخب کریں؟

- **upstream MITNC منتخب کریں** اگر سادہ MIT طرز کا لائسنس کافی ہو اور اس کی پالیسی حدود آپ کی ضرورت سے مطابقت رکھتی ہوں۔
- **all_license_na منتخب کریں** اگر آپ کوئی دوسری بنیادی لائسنس فیملی برقرار رکھنا چاہتے ہیں، کسی مخصوص Work کے لیے NA-1.3 processing restriction درکار ہے، یا مشترک installation، metadata اور validation مواد چاہتے ہیں۔
- **tool-level access control بھی استعمال کریں** اگر مقصد کسی local program یا agent کو فائلیں پڑھنے سے روکنا ہے۔ لائسنس تکنیکی رکاوٹ نہیں؛ یہ اکیلا download، scraping یا model processing نہیں روک سکتا۔

آزاد منصوبہ [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) 22 license profiles اور compatibility analysis فراہم کرتا ہے۔ [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) adoption FAQ، metadata مثالیں اور automation فراہم کرتا ہے۔ ان کے دائرے اور ڈیزائن کے سمجھوتے مختلف ہیں؛ یہ منصوبہ سب سے بڑا catalog ہونے کا دعویٰ نہیں کرتا۔

---

## 3. لائسنس میٹرکس

موجودہ 13 بنیادی ٹیمپلیٹس NA-1.3 استعمال کرتے ہیں۔ ذیل کے حسب ضرورت identifiers کی ابتدا LicenseRef سے ہوتی ہے کیونکہ یہ custom license texts ہیں، SPDX کے معیاری لائسنس identifiers نہیں۔

| فائل | اصل لائسنس | اصل SPDX ID | حسب ضرورت identifier |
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

### الگ رکھا گیا legacy مواد

[MITna-cs.md](MITna-cs.md) اور [NA-CS-1.0-addendum.md](NA-CS-1.0-addendum.md) پرانا NA-1.2 + CS-1.0 مواد ہیں۔ یہ موجودہ 13 بنیادی NA-1.3 ٹیمپلیٹس کا حصہ نہیں۔ پرانے addendum کو کسی موجودہ NA-1.3 ٹیمپلیٹ کے ساتھ شامل نہ کریں۔

---

## 4. انسٹال اور اپنائیں

[انسٹالیشن اور migration guide](INSTALLATION.md) سے آغاز کریں۔ اس میں شامل ہے:

- مناسب license file کا انتخاب اور download؛
- اصل لائسنس کا مکمل متن اور پورا NA addendum محفوظ رکھنا؛
- copyright placeholders تبدیل کرنا؛
- موجودہ LICENSE کو خاموشی سے overwrite کیے بغیر محفوظ انسٹالیشن؛
- npm، Rust، Python اور Maven package metadata؛
- badges اور دوبارہ تیار کیے جا سکنے والے source references۔

فوری ٹیسٹ کے لیے موجودہ main branch سے raw فائل ڈاؤن لوڈ کی جا سکتی ہے۔ main تبدیل ہو سکتی ہے اور pinned release نہیں۔ v1.3.0 tag تاریخی ہے اور پہلے کی NA-1.2 generation کی طرف اشارہ کرتا ہے؛ اسے موجودہ NA-1.3 ٹیمپلیٹس کے مستقل حوالے کے طور پر استعمال نہ کریں۔ قابلِ اعادہ adoption کے لیے درست commit کا جائزہ لیں اور مکمل commit SHA pin کریں۔

---

## 5. توثیق، دیکھ بھال اور تعاون

اس repository میں validation script اور GitHub Actions workflow شامل ہیں، جو license markers، اصل متن کی سالمیت اور لازمی attribution چیک کرتے ہیں۔ تعاون کے لیے [CONTRIBUTING.md](CONTRIBUTING.md) دیکھیں۔

- repository کو fork کریں اور اپنی branch پر کام کریں؛
- اصل license text کو لفظ بہ لفظ محفوظ رکھیں اور provenance و custom LicenseRef identifier برقرار رکھیں؛
- نیا template شامل کرتے وقت README اور validator mapping دونوں اپ ڈیٹ کریں؛
- Pull Request کھولنے سے پہلے validation script چلائیں؛
- main repository کی maintained baseline branch ہے؛ براہ راست تبدیلیاں مصنف کے جائزے سے گزرتی ہیں۔

یہ repository خود standard **GPL-3.0-only** کے تحت ہے۔ custom GPL-3.0NA template الگ سے لائسنس کیے گئے Work کے لیے ایک جداگانہ اختیار ہے؛ یہ اسی repository copy پر دوسری cumulative شرط نہیں۔ تفصیل [LEGAL.md](LEGAL.md) میں ہے۔

---

## 6. دستاویزات اور تحقیق

| دستاویز | موضوع |
|---|---|
| [INSTALLATION.md](INSTALLATION.md) | انسٹالیشن، migration، placeholders، metadata، badges اور version pinning |
| [ADOPTION.md](ADOPTION.md) | TDM opt-out notices، self-hosted controls، اختیاری verification records اور watermarking کی حدود |
| [LEGAL.md](LEGAL.md) | source-available حیثیت، GPL-3.0 / GPL-3.0NA کی علیحدگی، NA-1.3 کا دائرہ اور legacy CS-1.0 کی حدود |
| [UPSTREAM.en.md](UPSTREAM.en.md) | upstream issues اور PRs، نمائندہ fork comparison، خوبیاں اور باقی خامیاں |
| [CONTRIBUTING.md](CONTRIBUTING.md) | تعاون کے قواعد، provenance اور validation |
| [CHANGELOG.md](CHANGELOG.md) | منصوبے کی version history |

---

## 7. اہم حدود

- NA-1.3 ایک custom source-available license text ہے، OSI سے منظور شدہ open-source لائسنس نہیں۔ NA ٹیمپلیٹ کو صرف MIT، GPL، Apache یا کسی دوسرے اصل SPDX ID کے نام سے ظاہر نہ کریں۔
- ٹیمپلیٹ صرف اس Work کے لیے استعمال کریں جس کے حقوق آپ کے پاس ہوں یا جسے دوبارہ لائسنس کرنے کی اجازت آپ کو حاصل ہو۔ تیسرے فریق کی dependencies کے notices نہ ہٹائیں۔
- root LICENSE standard GPL-3.0-only ہے۔ GPL-3.0NA الگ custom LicenseRef template ہے۔ ایک ہی Work کے لیے انہیں بلا تعارض cumulative dual license کے طور پر بیان نہ کریں۔
- موجودہ 13 ٹیمپلیٹس NA-1.3 ہیں۔ legacy CS-1.0 مواد NA-1.2 پر مبنی ہے اور الگ رہنا چاہیے۔
- لائسنس کی شرائط تکنیکی طور پر access، crawling، download یا training نہیں روکتیں۔ تکنیکی پابندی کے لیے repository permissions، authentication اور deployment access controls استعمال کریں۔
- enforceability، proportionality اور compatibility مختلف jurisdictions میں مختلف ہو سکتے ہیں۔ یہ قانونی مشورہ نہیں؛ اہم استعمال سے پہلے اہل وکیل سے جائزہ لیں۔

**مصنف:** Qxw۔ اصل لائسنس کے متن کے copyrights متعلقہ حقوق رکھنے والوں کے پاس رہتے ہیں۔
