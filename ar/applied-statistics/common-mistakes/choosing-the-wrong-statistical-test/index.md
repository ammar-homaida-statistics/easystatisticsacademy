---
layout: default
title: "اختيار الاختبار الإحصائي الخاطئ"
description: "أربعة قرارات في اختيار الاختبار تغيّر الاستنتاج: البيانات المزدوجة، والتباينات غير المتساوية، والبيانات العنقودية، والتكرارات الصغيرة، مع أعداد محسوبة."
permalink: /ar/applied-statistics/common-mistakes/choosing-the-wrong-statistical-test/
lang: ar
sidebar: false
learning_resource: true
translation_pair: mistakes-wrong-test
---
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الإحصاء التطبيقي</span>
      <span class="badge">الوحدة 5</span>
      <span class="badge">الأخطاء</span>
      <span class="badge">الاختبارات</span>
    </div>

    <h1>اختيار الاختبار الإحصائي الخاطئ</h1>
    <p><a href="/applied-statistics/common-mistakes/choosing-the-wrong-statistical-test/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">قد يخفي الاختبار الخاطئ أثرًا واضحًا، أو يعلن أثرًا لا وجود له.</p>
    <p class="lead">تبيّن أربعة أمثلة ما الخلل الذي يحدث، وكيف يدلّ تصميم الدراسة على الاختبار الصحيح.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/applied-statistics/common-mistakes/">→ العودة إلى الوحدة 5</a>
      <a class="btn btn-outline" href="/ar/applied-statistics/common-mistakes/misinterpreting-p-values/">التالي: سوء تفسير القيم الاحتمالية ←</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>الاختبار يتبع التصميم</h2>
<p>تنشأ معظم الاختبارات الخاطئة من تجاهل طريقة جمع البيانات. فأجب عن أربعة أسئلة قبل الاختيار:</p>
<ul class="bullets">
<li>ما النتيجة المقيسة: قياس عددي، أم فئة مرتبة، أم إجابة بنعم أو لا؟</li>
<li>هل تتكون المجموعات من أشخاص مختلفين، أم قيس الأشخاص أنفسهم مرتين؟</li>
<li>هل يمثل كل سطر في الجدول وحدة مستقلة، أم تنتمي السطور إلى عناقيد مثل الصفوف الدراسية أو العيادات؟</li>
<li>هل العيّنة كبيرة بما يكفي للتقريب الذي يقوم عليه الاختبار؟</li>
</ul>
<h2>الخطأ 1: معاملة البيانات المزدوجة كأنها مستقلة</h2>
<p>قيس ضغط الدم لدى 10 مرضى قبل العلاج وبعده:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>الضغط الانقباضي (مم زئبق)</caption>
<thead><tr><th scope="col">المريض</th><th scope="col">قبل</th><th scope="col">بعد</th><th scope="col">الفرق</th></tr></thead>
<tbody>
<tr><td>1</td><td>142</td><td>136</td><td>6</td></tr>
<tr><td>2</td><td>150</td><td>147</td><td>3</td></tr>
<tr><td>3</td><td>138</td><td>135</td><td>3</td></tr>
<tr><td>4</td><td>160</td><td>152</td><td>8</td></tr>
<tr><td>5</td><td>155</td><td>151</td><td>4</td></tr>
<tr><td>6</td><td>147</td><td>143</td><td>4</td></tr>
<tr><td>7</td><td>135</td><td>133</td><td>2</td></tr>
<tr><td>8</td><td>158</td><td>150</td><td>8</td></tr>
<tr><td>9</td><td>149</td><td>146</td><td>3</td></tr>
<tr><td>10</td><td>144</td><td>139</td><td>5</td></tr>
</tbody>
</table>
</div>
<p>متوسط الانخفاض 4.6. ويختلف الاختباران اختلافًا تامًا:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">الاختبار</th><th scope="col"><span dir="ltr">t</span></th><th scope="col">القيمة الاحتمالية</th></tr></thead>
<tbody>
<tr><td>عيّنتان مستقلتان (خاطئ)</td><td>1.34</td><td>0.20</td></tr>
<tr><td>مزدوج (صحيح)</td><td>6.87</td><td><span dir="ltr" style="white-space:nowrap">&lt; 0.001</span></td></tr>
</tbody>
</table>
</div>
<p>يختلف المرضى فيما بينهم كثيرًا (الانحرافان المعياريان 8.3 و7.1). أما التغيرات داخل المرضى فقليلة الاختلاف (انحراف معياري 2.1). يقارن الاختبار المزدوج كل مريض بنفسه، فتسقط الفروق بين المرضى من الحساب. وفترة الثقة 95% لمتوسط الانخفاض هي من 3.1 إلى 6.1.</p>
<p>ومن دون مجموعة ضابطة يُظهر هذا حدوث تغير، ولا يُظهر أن العلاج هو سببه.</p>
<h2>الخطأ 2: افتراض تساوي التباينين</h2>
<p>يدمج اختبار t الكلاسيكي التباينين في تباين مشترك. ويكون ذلك ضارًا عندما يختلف التباينان وحجما المجموعتين معًا. للمجموعتين هنا المتوسط الحقيقي نفسه، ولذلك فكل نتيجة دالّة هي نتيجة إيجابية كاذبة. والمستوى الاسمي 5%.</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>معدل النتائج الإيجابية الكاذبة (400,000 دراسة محاكاة)</caption>
<thead><tr><th scope="col">المجموعتان</th><th scope="col">t بتباين مشترك</th><th scope="col">t لويلش</th></tr></thead>
<tbody>
<tr><td><span dir="ltr" style="white-space:nowrap">n = 10, SD 20</span><br><span dir="ltr" style="white-space:nowrap">n = 40, SD 10</span></td><td>18.2%</td><td>5.1%</td></tr>
<tr><td><span dir="ltr" style="white-space:nowrap">n = 40, SD 20</span><br><span dir="ltr" style="white-space:nowrap">n = 10, SD 10</span></td><td>0.5%</td><td>5.0%</td></tr>
</tbody>
</table>
</div>
<p>إذا كان التباين الكبير في المجموعة الصغيرة، يجد الاختبار ذو التباين المشترك آثارًا أكثر بكثير مما ينبغي. وفي الحالة المعاكسة يجد أقل مما ينبغي. أما اختبار ويلش فيبقى قريبًا من 5% في الحالتين.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> استخدم اختبار t لويلش خيارًا أساسيًا لمتوسطين مستقلين. ولا تختبر التباينين أولًا ثم تقرر.</p>
</div>
<h2>الخطأ 3: تجاهل العناقيد</h2>
<p>تُستخدم طريقة تدريس في 5 صفوف دراسية، وتُتخذ 5 صفوف أخرى مجموعة ضابطة. وفي كل صف 20 طالبًا. وُزعت الطريقة على الصفوف لا على الطلاب، وطلاب الصف الواحد متشابهون (معامل الارتباط داخل العنقود 0.1).</p>
<p>يتجاهل اختبار t على الطلاب الـ 200 جميعًا هذا الأمر. فعندما لا يكون للطريقة أي أثر يعطي مع ذلك <span dir="ltr" style="white-space:nowrap">p &lt; 0.05</span> في نحو 25% من الدراسات. أما مقارنة متوسطات الصفوف الـ 10 فتعطي النسبة الصحيحة 5%.</p>
<div class="example-box">
<p><strong>الأفضل:</strong> حلّل الوحدة التي جرى توزيعها، أو استخدم نموذجًا مختلطًا يتضمن العناقيد.</p>
</div>
<h2>الخطأ 4: اختبارات العيّنات الكبيرة مع التكرارات الصغيرة</h2>
<p>في تجربة صغيرة يتعافى 7 من 10 مرضى عولجوا و2 من 10 في المجموعة الضابطة. يعطي اختبار كاي تربيع من دون تصحيح <span dir="ltr" style="white-space:nowrap">p = 0.025</span>. ويعطي اختبار فيشر الدقيق <span dir="ltr" style="white-space:nowrap">p = 0.070</span>. واثنان من التكرارات المتوقعة يساويان 4.5، ولذلك فإن تقريب كاي تربيع مشكوك فيه هنا.</p>
<p>اختبار فيشر متحفظ: فمعدل نتائجه الإيجابية الكاذبة الحقيقي لا يتجاوز 5%، وكثيرًا ما يكون أقل. اختر الاختبار قبل النظر إلى النتائج، لا بمقارنة القيم الاحتمالية.</p>
<h2>هل اختبار التوزيع الطبيعي هو الحل؟</h2>
<p>تقول أدلة كثيرة: اختبر التوزيع الطبيعي أولًا، ثم اختر بين اختبار t واختبار الرتب. وهذه قاعدة ضعيفة. فمع مشاهدات قليلة نادرًا ما يكتشف اختبار التوزيع الطبيعي مشكلة، ومع مشاهدات كثيرة يكتشف انحرافات لا تهم عند دراسة المتوسط. انظر إلى الرسم، وفكّر في النتيجة المقيسة وحجم العيّنة، وقرّر مسبقًا.</p>
<p>كما أن اختبار الرتب يجيب عن سؤال مختلف. فهو لا يقارن المتوسطات ولا الوسيطات عمومًا.</p>
<h2>دليل مختصر</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">الحالة</th><th scope="col">الخيار الأول</th></tr></thead>
<tbody>
<tr><td>متوسطان مستقلان</td><td>اختبار t لويلش</td></tr>
<tr><td>قياسان لكل شخص</td><td>اختبار t المزدوج</td></tr>
<tr><td>ثلاثة متوسطات مستقلة أو أكثر</td><td>تحليل التباين، أو تحليل التباين لويلش</td></tr>
<tr><td>نسبتان مع تكرارات صغيرة</td><td>اختبار فيشر الدقيق</td></tr>
<tr><td>عناقيد أو قياسات متكررة كثيرة</td><td>نموذج مختلط أو ملخصات للعناقيد</td></tr>
</tbody>
</table>
</div>
<p>المسار الكامل في درس <a href="/ar/applied-statistics/method-selection/decision-framework/">إطار اتخاذ القرار</a>. ويمكنك تجربة الأعداد في <a href="/ar/inference/classical-tests/paired-t-test/">اختبار t المزدوج</a> و<a href="/ar/inference/classical-tests/two-sample-t-test-independent/">اختبار t لعيّنتين مستقلتين</a>.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>التصميم هو الذي يحدد الاختبار، لا قائمة البرنامج</li>
<li>البيانات المزدوجة تحتاج إلى تحليل مزدوج</li>
<li>اختبار ويلش هو الخيار الأساسي الأكثر أمانًا لمتوسطين مستقلين</li>
<li>تجاهل العناقيد ينتج نتائج إيجابية كاذبة كثيرة</li>
<li>اختر الاختبار قبل رؤية النتائج</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/applied-statistics/common-mistakes/">→ العودة إلى الوحدة 5</a>
<a class="btn" href="/ar/applied-statistics/common-mistakes/misinterpreting-p-values/">التالي: سوء تفسير القيم الاحتمالية ←</a>
</div>

</div>

</section>
