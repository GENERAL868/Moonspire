<div dir="rtl">

<p align="center">
  <img src="assets/icon.png" width="104" height="104" alt="أيقونة Moonspire: لهب داخل هلال">
</p>

<h1 align="center">Moonspire</h1>

<p align="center">
  <strong>ثمانية تصاميم ودجت بطابع قوطي فيكتوري لأندرويد.</strong><br>
  ساعات وطقس وتقويم وموسيقى لشاشتك الرئيسية،<br>
  برسوم أصلية وموسيقى أصلية.<br>
  بدون إعلانات، وبدون حساب، ومجانًا بالكامل.<br>
  <sub>الإصدار 2.0 يحمل اسم «آخر قنديل».</sub>
</p>

<p align="center">
  <a href="https://github.com/GENERAL868/Moonspire/releases/download/v2.0/Last-Lantern-2.0.apk"><img src="assets/download-android-ar.svg" height="48" alt="تنزيل لأندرويد"></a>
</p>

<p align="center">
  <sub>أندرويد 8 وما بعده · <a href="#التثبيت">طريقة التثبيت</a> · <a href="docs/GALLERY.ar.md">كل التصاميم (8)</a> · <a href="https://general868.github.io/Moonspire/ar/">الموقع</a></sub>
</p>

<p align="center">
  <a href="https://github.com/GENERAL868/Moonspire/releases/latest"><img src="https://img.shields.io/github/v/release/GENERAL868/Moonspire?label=release&color=F2B65C&cacheSeconds=600" alt="آخر إصدار"></a>
  <a href="https://github.com/GENERAL868/Moonspire/actions/workflows/ci.yml"><img src="https://github.com/GENERAL868/Moonspire/actions/workflows/ci.yml/badge.svg" alt="حالة الفحص"></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/GENERAL868/Moonspire"><img src="https://api.scorecard.dev/projects/github.com/GENERAL868/Moonspire/badge" alt="OpenSSF Scorecard"></a>
  <img src="https://img.shields.io/badge/Android-8.0%2B-blue" alt="Android 8.0+">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="رخصة MIT"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>العربية</b>
</p>

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/still.webp">
    <img src="docs/screenshots/demo.webp" width="900" alt="الودجت على الشاشة الرئيسية: لهب وأجراس وغربان تتحرك">
  </picture>
</p>

## المزايا

### تصميم واحد لكل الأحجام

كبّر الودجت فيعرض أكثر: الوقت أولًا، ثم الساعات القادمة، ثم الأيام. وتُرسم كل صورة بمقاسها في شاشتك، فتبقى حادة دائمًا.

### موسيقى تعيش على الشاشة الرئيسية

خمس مقطوعات أصلية، أو ملف من عندك. في «برج الأجراس» لكل جرس مقطوعة، وعلى الأسلاك تطير الغربان مع تقدم اللحن، و«عجلة الليل» تخلط المطر والريح والنار والأجراس. وتستمر والشاشة مطفأة.

### على ذوقك

أربعة ألوان لليل، وأربعة خطوط عربية، وثلاثة أشكال للأرقام، وسيليزي أو فهرنهايت، وحركة بقدر ما تحب.

### طقس مدينتك

مباشر من [Open-Meteo](https://open-meteo.com)، ويتجدد كل ربع ساعة تقريبًا.

## التثبيت

1. نزّل [`Last-Lantern-2.0.apk`](https://github.com/GENERAL868/Moonspire/releases/download/v2.0/Last-Lantern-2.0.apk) في جوالك وافتحه.
2. يسألك أندرويد مرة واحدة هل تسمح للمتصفح بتثبيت التطبيقات. اسمح له، ثم ارجع وثبّت.
3. افتح التطبيق واختر مدينتك، ثم أضف تصميمًا إلى الشاشة الرئيسية.

تُثبَّت الإصدارات الجديدة فوق القديمة. ويمكن لتطبيق [Obtainium](https://github.com/ImranR98/Obtainium) أن يجلبها لك: أعطه الرابط `https://github.com/GENERAL868/Moonspire`.

## معلومات مفيدة

<details>
<summary><b>الساعة أو الطقس يتأخر</b></summary>
<br>
بعض الجوالات، ومنها سامسونج، توقف التطبيقات الهادئة. أضف التطبيق إلى قائمة التطبيقات التي لا تنام أبدًا في إعدادات البطارية.
</details>

<details>
<summary><b>كيف أتأكد أن الملف أصلي؟</b></summary>
<br>
تُبنى كل الملفات على GitHub من هذا المستودع، ومعها إثبات موقّع. تحقق من ملفك باستخدام <a href="https://cli.github.com">GitHub CLI</a>:<br>
<code dir="ltr">gh attestation verify Last-Lantern-2.0.apk --repo GENERAL868/Moonspire</code>
</details>

<details>
<summary><b>ما مدى دقة الطقس؟</b></summary>
<br>
يأتي من نماذج توقعات لمنطقتك، وليس من مقياس في شارعك، ويتجدد كل ربع ساعة تقريبًا والجوال يعمل.
</details>

## بُني باستخدام

- **منصة أندرويد نفسها** بلغة Java، بدون مكتبات وبدون أدوات تتبّع
- **محرك رسم واحد** للودجت والتطبيق وصور هذه الصفحة. ويعمل الكود نفسه على الكمبيوتر، فيُفحص كل تصميم بمئات المقاسات قبل كل إصدار
- **الطقس:** [Open-Meteo](https://open-meteo.com) برخصة CC BY 4.0

## المساهمة

نرحب بالإبلاغ عن الأخطاء وبالترجمات والتصاميم وطلبات الدمج.

- [دليل المساهمة](CONTRIBUTING.md) و[قواعد السلوك](CODE_OF_CONDUCT.md)
- [البناء من المصدر وترتيب الكود](docs/DEVELOPMENT.md)
- [سياسة الأمان](SECURITY.md) و[سياسة الخصوصية](PRIVACY.md)
- [سجل التغييرات](CHANGELOG.ar.md)

## الرخصة

الكود برخصة [MIT](LICENSE)، والرسوم والموسيقى والأصوات برخصة [CC BY 4.0](LICENSE-ART.md)، وتبقى الخطوط على رخصة SIL Open Font License. [التفاصيل](THIRD_PARTY_NOTICES.md).

</div>
