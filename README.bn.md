**🌐 ভাষা:** [English](README.md) · [简体中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · **বাংলা** · [Português](README.pt.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md)

# all_license_na

**১৩টি NA-1.3 কাস্টম লাইসেন্স টেমপ্লেটের একটি রক্ষণাবেক্ষণ করা সংগ্রহ। যারা শুধু MIT-ধাঁচের একটি লাইসেন্সে সীমাবদ্ধ না থেকে NO ANTHROPIC / নির্দিষ্ট কাজের জন্য NO CLAUDE সীমা নির্ধারণ করতে চান, তাঁদের জন্য এই প্রকল্প।**

[রিপোজিটরির লাইসেন্স: GPL-3.0-only](LICENSE) · [উদাহরণ টেমপ্লেট: MITNA-1.3](MITna.md) · **সংস্করণ: 1.3.1** · [পরিবর্তনের ইতিহাস](CHANGELOG.md)

> এই রিপোজিটরিতে লাইসেন্সের লেখা ও তা গ্রহণের নির্দেশিকা রয়েছে; এটি কোনো রানটাইম টুল বা প্রযুক্তিগত প্রবেশাধিকার-নিয়ন্ত্রণ ব্যবস্থা নয়। NA টেমপ্লেটগুলো কাস্টম source-available শর্ত, OSI-অনুমোদিত মানক open-source লাইসেন্স নয়। গ্রহণের আগে নির্বাচিত সম্পূর্ণ লাইসেন্স এবং [আইনি সীমাবদ্ধতা](LEGAL.md) পড়ুন।

---

## 1. এই প্রকল্পটি কী?

all_license_na মূল [the-shop/mitnc](https://github.com/the-shop/mitnc) প্রকল্পের ধারণাকে একাধিক ভিত্তি-লাইসেন্সে সম্প্রসারিত করেছে। বর্তমান প্রতিটি ভিত্তি টেমপ্লেট সংশ্লিষ্ট মূল লাইসেন্সের সম্পূর্ণ লেখা অপরিবর্তিত রাখে এবং তার সঙ্গে একটি অভিন্ন NA-1.3 সংযোজন যোগ করে।

১৩টি টেমপ্লেট MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, GPL-2.0, GPL-3.0, AGPL-3.0, LGPL-2.1, MPL-2.0, EPL-2.0, BSL-1.0, CC0-1.0 ও Unlicense লাইসেন্স পরিবারকে অন্তর্ভুক্ত করে।

মূল নীতিটি **নির্দিষ্ট কাজভিত্তিক**: কেউ জেনেশুনে আচ্ছাদিত Work বা Protected Material Claude / Anthropic পণ্যে প্রক্রিয়াকরণের জন্য জমা দিলে, সেই ব্যক্তিকে ওই Work-এর ক্ষেত্রে বাদ দেওয়া হয়। সম্পর্কহীন কাজে Claude ব্যবহার করলেই কোনো ব্যক্তির ওপর স্থায়ী পরিচয়ভিত্তিক নিষেধাজ্ঞা তৈরি হয় না। সঠিক পরিধি, সংজ্ঞা, ব্যতিক্রম এবং পরবর্তী প্রাপকের কাছে শর্ত পৌঁছে দেওয়ার দায় নির্বাচিত সম্পূর্ণ লাইসেন্স ফাইলে নির্ধারিত।

### দ্রুত শুরু

1. অনুচ্ছেদ 2-এ এই প্রকল্প, upstream এবং নির্বাচিত community fork-এর পার্থক্য তুলনা করুন।
2. [লাইসেন্স ম্যাট্রিক্স](#3-লাইসেন্স-ম্যাট্রিক্স) থেকে ভিত্তি-লাইসেন্স বেছে নিন।
3. [ইনস্টলেশন নির্দেশিকা](INSTALLATION.md) অনুসরণ করুন, প্রয়োজনীয় copyright placeholder বদলান এবং সম্পূর্ণ লাইসেন্স লেখা অক্ষত রাখুন।
4. প্রকল্পের নথি ও package metadata-তে সম্পূর্ণ লাইসেন্সের নাম এবং কাস্টম LicenseRef পরিচয় উল্লেখ করুন।

---

## 2. upstream MITNC বা অন্য fork-এর বদলে all_license_na কেন বেছে নেবেন?

এই প্রকল্পের উদ্দেশ্য এই নয় যে সব derivative প্রকল্প খারাপ, বা একটিমাত্র নীতি সবার জন্য সঠিক। ব্যবহারিক পার্থক্য হলো **একাধিক ভিত্তি-লাইসেন্সের বিকল্প, কাজ-নির্দিষ্ট NA-1.3 নীতি এবং গ্রহণ ও যাচাইয়ের অভিন্ন পদ্ধতি**।

| তুলনার বিষয় | upstream the-shop/mitnc | নির্বাচিত community derivative | all_license_na |
|---|---|---|---|
| ভিত্তি-লাইসেন্স | প্রধানত MIT-ধাঁচের MITNC-1.0 | সাধারণত নির্দিষ্ট নীতি বা নথির পরিবর্তনে মনোযোগী | ১৩টি ভিত্তি-লাইসেন্স পরিবারের জন্য NA-1.3 টেমপ্লেট |
| বাদ দেওয়া সত্তা | Anthropic, নির্দিষ্ট affiliates, প্রতিনিধি এবং Anthropic-পরিচালিত সিস্টেম সংজ্ঞায়িত করে | কিছু fork আরও বিস্তৃত entity, usage বা output-delivery সীমা প্রস্তাব করে | NA-1.3-এ Anthropic Group, মালিকানা/নিয়ন্ত্রণ সম্পর্ক এবং নির্দিষ্ট targeted activity সংজ্ঞায়িত |
| Claude processing | MITNC-1.0 প্রধানত Anthropic ও তার সিস্টেমকে বাদ দেয়; স্বাধীন ব্যবহারকারীরা নিজেদের অ-Anthropic উদ্দেশ্যে পছন্দের tool ব্যবহার করতে পারেন | উদাহরণস্বরূপ, CipherLaw-এর MITNC-1.1 প্রস্তাব exclusion ও result-delivery ভাষা আরও বিস্তৃত করে | জেনেশুনে Work-কে Claude / Anthropic পণ্যে জমা দেওয়া সেই Work-এর জন্য সীমাবদ্ধ; সম্পর্কহীন কাজে Claude ব্যবহার স্থায়ী ব্যক্তিগত নিষেধাজ্ঞা তৈরি করে না |
| অতিরিক্ত source-sharing শর্ত | MITNC-1.0-এর কেন্দ্রীয় শর্ত নয় | কিছু প্রস্তাবে পৃথক opt-in বাধ্যবাধকতা পরীক্ষা করা হয়েছে | আলাদা নামে পুরোনো CS-1.0 variant রাখা হয়েছে; বর্তমান ১৩টি NA-1.3 টেমপ্লেটে নীরবে যোগ করা হয়নি |
| গ্রহণের উপকরণ | ইনস্টলেশন, package metadata ও badge নির্দেশনা | কিছু fork ঐচ্ছিক access log, badge বা adoption metric যোগ করে | অভিন্ন installation guide, metadata উদাহরণ, provenance নিয়ম, validator ও GitHub Actions |
| রক্ষণাবেক্ষণ ও অনুসরণযোগ্যতা | upstream প্রকল্প রক্ষণাবেক্ষণ করে | fork-ভেদে আলাদা | versioned template, contribution workflow, CI check এবং পৃথক upstream review নথি |

**পর্যালোচিত প্রতিনিধিত্বমূলক branch:** [CipherLaw / expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion), [try-works / add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking), [delip / add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge), [nagisanzenin / docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics), [Priestru / extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) এবং [welcome-to-the-sunny-side / only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude)। এগুলো প্রতিনিধিত্বমূলক উদাহরণ; upstream-এর প্রতিটি fork audit করা হয়েছে—এমন দাবি নয়। পর্যালোচনার পরিধি ও ফলাফল [UPSTREAM.en.md](UPSTREAM.en.md)-এ নথিবদ্ধ।

### কখন কোন বিকল্প বেছে নেবেন?

- **upstream MITNC বেছে নিন** যখন সাধারণ MIT-ধাঁচের লাইসেন্স যথেষ্ট এবং তার নীতিগত সীমা আপনার প্রয়োজনের সঙ্গে মেলে।
- **all_license_na বেছে নিন** যখন MIT ছাড়া অন্য ভিত্তি-লাইসেন্স রাখতে চান, নির্দিষ্ট Work-এর জন্য NA-1.3 processing restriction দরকার, অথবা অভিন্ন installation, metadata ও validation উপকরণ চান।
- **tool-level access control-ও ব্যবহার করুন** যদি কোনো local program বা agent-কে ফাইল পড়া থেকে আটকানো আপনার লক্ষ্য হয়। লাইসেন্স প্রযুক্তিগত বাধা নয়; এটি একা download, scraping বা model processing বন্ধ করতে পারে না।

স্বাধীন প্রকল্প [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) ২২টি license profile এবং compatibility analysis দেয়। [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) adoption FAQ, metadata উদাহরণ ও automation দেয়। এগুলোর পরিধি ও নকশাগত trade-off আলাদা; এই প্রকল্প সবচেয়ে বড় catalog—এমন দাবি করে না।

---

## 3. লাইসেন্স ম্যাট্রিক্স

বর্তমান ১৩টি ভিত্তি টেমপ্লেটই NA-1.3 ব্যবহার করে। নিচের custom identifier-গুলো LicenseRef দিয়ে শুরু, কারণ এগুলো কাস্টম লাইসেন্সের লেখা, SPDX-এর standard license identifier নয়।

| ফাইল | মূল লাইসেন্স | মূল SPDX ID | কাস্টম identifier |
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

### পৃথক legacy উপকরণ

[MITna-cs.md](MITna-cs.md) এবং [NA-CS-1.0-addendum.md](NA-CS-1.0-addendum.md) পুরোনো NA-1.2 + CS-1.0 উপকরণ। এগুলো বর্তমান ১৩টি NA-1.3 ভিত্তি টেমপ্লেটের অংশ নয়। পুরোনো addendum বর্তমান NA-1.3 টেমপ্লেটে যুক্ত করবেন না।

---

## 4. ইনস্টল ও গ্রহণ

[ইনস্টলেশন ও migration guide](INSTALLATION.md) দিয়ে শুরু করুন। এতে রয়েছে:

- লাইসেন্স ফাইল নির্বাচন ও download;
- মূল লাইসেন্সের সম্পূর্ণ লেখা এবং সম্পূর্ণ NA addendum সংরক্ষণ;
- copyright placeholder পরিবর্তন;
- বিদ্যমান LICENSE নীরবে overwrite না করে নিরাপদ ইনস্টলেশন;
- npm, Rust, Python এবং Maven package metadata;
- badge ও পুনরুৎপাদনযোগ্য source reference।

দ্রুত পরীক্ষা করতে বর্তমান main branch থেকে raw ফাইল download করা যায়। main পরিবর্তনশীল, pinned release নয়। v1.3.0 tag ঐতিহাসিক এবং আগের NA-1.2 generation নির্দেশ করে; বর্তমান NA-1.3 template-এর স্থির reference হিসেবে এটি ব্যবহার করবেন না। পুনরুৎপাদনযোগ্য adoption-এর জন্য নির্দিষ্ট commit পর্যালোচনা করে সম্পূর্ণ commit SHA pin করুন।

---

## 5. যাচাই, রক্ষণাবেক্ষণ ও অবদান

এই repository-তে validation script এবং GitHub Actions workflow রয়েছে। এগুলো license marker, মূল পাঠের অখণ্ডতা এবং আবশ্যক attribution পরীক্ষা করে। অবদান রাখার নিয়ম [CONTRIBUTING.md](CONTRIBUTING.md)-এ দেখুন।

- repository fork করে নিজের branch-এ কাজ করুন;
- মূল license text অক্ষরে অক্ষরে অক্ষত রাখুন এবং provenance ও custom LicenseRef identifier বজায় রাখুন;
- নতুন template যোগ করলে README এবং validator mapping—দুটিই আপডেট করুন;
- Pull Request খোলার আগে validation script চালান;
- main branch হলো repository-র maintained baseline; সরাসরি পরিবর্তন author review করেন।

এই repository নিজে standard **GPL-3.0-only**-এর অধীনে। custom GPL-3.0NA template আলাদাভাবে লাইসেন্স করা অন্য Work-এর জন্য স্বতন্ত্র বিকল্প; এটি একই repository copy-র ওপর দ্বিতীয় cumulative শর্ত নয়। বিস্তারিত [LEGAL.md](LEGAL.md)-এ।

---

## 6. নথি ও গবেষণা

| নথি | বিষয়বস্তু |
|---|---|
| [INSTALLATION.md](INSTALLATION.md) | ইনস্টলেশন, migration, placeholder, metadata, badge ও version pinning |
| [ADOPTION.md](ADOPTION.md) | TDM opt-out notice, self-hosted control, ঐচ্ছিক verification record ও watermark-এর সীমা |
| [LEGAL.md](LEGAL.md) | source-available অবস্থা, GPL-3.0 / GPL-3.0NA পৃথকীকরণ, NA-1.3 পরিধি এবং legacy CS-1.0 সীমা |
| [UPSTREAM.en.md](UPSTREAM.en.md) | upstream issue ও PR, নির্বাচিত fork তুলনা, শক্তি ও অবশিষ্ট ঘাটতি |
| [CONTRIBUTING.md](CONTRIBUTING.md) | অবদানের নিয়ম, provenance ও validation |
| [CHANGELOG.md](CHANGELOG.md) | প্রকল্পের version history |

---

## 7. গুরুত্বপূর্ণ সীমা

- NA-1.3 একটি custom source-available license text, OSI-approved open-source license নয়। NA template-কে শুধু MIT, GPL, Apache বা অন্য মূল SPDX ID দিয়ে চিহ্নিত করবেন না।
- কেবল সেই Work-এ template প্রয়োগ করুন যার অধিকার আপনার আছে বা যেটি পুনরায় লাইসেন্স করার অনুমতি পেয়েছেন। তৃতীয় পক্ষের dependency notice মুছবেন না।
- root LICENSE হলো standard GPL-3.0-only। GPL-3.0NA আলাদা custom LicenseRef template। একই Work-এর জন্য এগুলোকে conflict-free cumulative dual license হিসেবে বর্ণনা করবেন না।
- বর্তমান ১৩টি template NA-1.3। legacy CS-1.0 উপকরণ NA-1.2-এর ওপর ভিত্তি করে তৈরি এবং আলাদা রাখতে হবে।
- লাইসেন্সের শর্ত প্রযুক্তিগতভাবে access, crawling, download বা training আটকায় না। প্রযুক্তিগত বাধা দরকার হলে repository permission, authentication এবং deployment access control ব্যবহার করুন।
- enforceability, proportionality ও compatibility বিচারব্যবস্থাভেদে ভিন্ন হতে পারে। এটি আইনি পরামর্শ নয়; গুরুত্বপূর্ণ ব্যবহারের আগে যোগ্য আইনজীবীর পর্যালোচনা নিন।

**লেখক:** Qxw। মূল লাইসেন্সের লেখার copyright নিজ নিজ অধিকারধারীদের কাছেই থাকে।
