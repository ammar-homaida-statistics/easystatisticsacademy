---
layout: default
title: "الإحصاء الوصفي: ملخص للطباعة"
description: "الإحصاء الوصفي في صفحات قليلة للطباعة: الأعداد والرسوم المناسبة لكل نوع من البيانات، وتسعة مقاييس بمثال واحد، والشكل، والأخطاء الشائعة، وشيفرة R."
permalink: /ar/descriptive/summary/
lang: ar
sidebar: false
learning_resource: true
translation_pair: descriptive-summary
---
<style>
#esa-print-summary[hidden]{display:none}
.esa-ds-table :is(th,td){text-align:center!important}
.esa-ds-table :is(.esa-ds-f,th){white-space:nowrap}
@media print{@page{size:A4;margin:8mm 12mm}.esa-lesson-toc,noscript{display:none!important}.hero-card{padding:6px 12px!important}main{font-size:9.5pt!important;line-height:1.35!important}.lead{font-size:10pt!important}.esa-ds-table :is(th,td){padding:2px 6px!important}main li{margin:0!important}.esa-ds-cards{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.esa-ds-cards .card{break-inside:avoid;padding:8px!important}.esa-ds-cards .esa-math-ltr{overflow:visible!important}mjx-container[display]{margin:.1em 0!important}.hero-card a[lang]{display:none!important}main h1{font-size:18pt!important;margin:0!important}main h2{font-size:13pt!important}main pre,main pre code{line-height:1.25!important}main section.section{margin:0 0 .25em!important}.lesson-nav,.badge-row{display:none!important}main p,main ul,main h2,main h3{margin-top:.35em!important;margin-bottom:.35em!important}main section{padding:0!important;margin:0 0 .6em!important}main .table-wrap,main pre{break-inside:avoid}main h2{break-after:avoid}main pre,main pre code{background:#fff!important;color:#111!important}main pre{border:1px solid #999!important;padding:6px!important;margin:.3em 0!important}}
</style>
<section class="hero hero-lesson">
  <div class="hero-card">
    <div class="badge-row"><span class="badge">الإحصاء الوصفي</span> <span class="badge">ملخص</span></div>
    <h1>الإحصاء الوصفي: ملخص</h1>
    <p><a href="/descriptive/summary/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">الأعداد والرسوم المناسبة لكل نوع من البيانات، وتسعة مقاييس بمثال واحد، والأخطاء المعتادة. للمراجعة بعد الدروس أو للطباعة.</p>
    <div class="hero-actions">
      <button type="button" class="btn" id="esa-print-summary" hidden>اطبع هذا الملخص</button>
      <a class="btn btn-outline" href="/ar/descriptive/">كل وحدات الإحصاء الوصفي</a>
    </div>
    <noscript><p class="muted-mini">للطباعة استخدم أمر الطباعة في متصفحك.</p></noscript>
  </div>
</section>

<section class="section">
  <h2>قبل أن تحسب</h2>
<ol class="bullets">
  <li>ماذا يمثل الصف الواحد؟ شخصًا أم زيارة أم آلة؟ راجع <a href="/ar/descriptive/data-variables/units-observations-and-variables/">الوحدات والمشاهدات</a>.</li>
  <li>ما <a href="/ar/descriptive/data-variables/measurement-scales/">مقياس</a> المتغير؟ قد تكون الأرقام مجرد تسميات.</li>
  <li>كم قيمة <a href="/ar/descriptive/tabular-summaries/handling-missing-values/">مفقودة</a>، ولماذا؟ اذكر n دائمًا.</li>
  <li>ارسم أولًا. فالرسم يُظهر المجموعتين والفجوات وأخطاء الإدخال التي يخفيها المتوسط.</li>
</ol>
</section>

<section class="section">
  <h2>اختر بحسب نوع البيانات</h2>
<div class="table-wrap"><table class="esa-ds-table" style="white-space:normal"><caption>الملخصات والرسوم لكل نوع من البيانات</caption><thead><tr><th scope="col">البيانات</th><th scope="col">الأعداد</th><th scope="col">الرسم</th></tr></thead><tbody><tr><th scope="row"><a href="/ar/descriptive/data-variables/nominal-vs-ordinal/">اسمية</a></th><td>تكرارات ونسب مئوية، ومنوال</td><td><a href="/ar/descriptive/visualization/bar-charts/">مخطط أعمدة</a></td></tr><tr><th scope="row"><a href="/ar/descriptive/center/center-for-ordinal-data/">رتبية</a></th><td>نسب مئوية مرتبة، وفئة الوسيط</td><td>مخطط أعمدة بترتيب الفئات</td></tr><tr><th scope="row">عددية متماثلة تقريبًا</th><td>المتوسط والانحراف المعياري</td><td><a href="/ar/descriptive/visualization/histograms/">مدرّج تكراري</a></td></tr><tr><th scope="row"><a href="/ar/descriptive/shape/skewness-and-center-choice/">عددية ملتوية</a></th><td>الوسيط والربيعان؛ والمتوسط إذا كان المجموع مهمًا</td><td>مدرّج تكراري أو <a href="/ar/descriptive/visualization/boxplots/">مخطط صندوقي</a></td></tr><tr><th scope="row">عددية في عدة مجموعات</th><td>الأعداد نفسها لكل مجموعة</td><td>مخططات صندوقية متجاورة</td></tr><tr><th scope="row">متغيران فئويان</th><td><a href="/ar/descriptive/tabular-summaries/choosing-the-right-percentage/">نسب مئوية داخل كل مجموعة</a></td><td>مخطط أعمدة مجمّع</td></tr><tr><th scope="row">متغيران عدديان</th><td>الارتباط، إذا كان النمط خطيًا فقط</td><td><a href="/ar/descriptive/visualization/scatterplots/">مخطط انتشار</a></td></tr></tbody></table></div>
</section>

<section class="section">
  <h2>المقاييس مع مثال واحد</h2>
<p>تسعة أزمنة توصيل بالدقائق: <span dir="ltr">2, 4, 4, 5, 6, 7, 8, 9, 27</span>. ويبيّن العمود الأخير ما يحدث إذا حُذفت القيمة 27.</p>
<div class="table-wrap"><table class="esa-ds-table" style="white-space:normal"><caption>مركز الأزمنة التسعة وتشتتها</caption><thead><tr><th scope="col">المقياس</th><th scope="col">الحساب</th><th scope="col">النتيجة</th><th scope="col">من دون 27</th></tr></thead><tbody><tr><th scope="row"><a href="/ar/descriptive/center/arithmetic-mean/">المتوسط</a></th><td><span dir="ltr" style="white-space:nowrap">Σx/n = 72/9</span></td><td>8</td><td>5.6</td></tr><tr><th scope="row"><a href="/ar/descriptive/center/median/">الوسيط</a></th><td>القيمة الوسطى بعد الترتيب</td><td>6</td><td>5.5</td></tr><tr><th scope="row"><a href="/ar/descriptive/center/mode/">المنوال</a></th><td>القيمة الأكثر تكرارًا</td><td>4</td><td>4</td></tr><tr><th scope="row"><a href="/ar/descriptive/center/trimmed-mean/">المتوسط المشذَّب</a></th><td>من دون أصغر قيمة وأكبر قيمة: <span dir="ltr" style="white-space:nowrap">43/7</span></td><td>6.1</td><td>5.7</td></tr><tr><th scope="row"><a href="/ar/descriptive/spread/range/">المدى</a></th><td><span dir="ltr" style="white-space:nowrap">27 − 2</span></td><td>25</td><td>7</td></tr><tr><th scope="row"><a href="/ar/descriptive/spread/interquartile-range/">المدى الربيعي</a></th><td><span dir="ltr" style="white-space:nowrap">Q3 − Q1 = 8.5 − 4</span></td><td>4.5</td><td>3.5</td></tr><tr><th scope="row"><a href="/ar/descriptive/spread/variance/">التباين</a></th><td><span dir="ltr">Σ(x − x̄)²/(n − 1) = 444/8</span></td><td>55.5</td><td>5.4</td></tr><tr><th scope="row"><a href="/ar/descriptive/spread/standard-deviation/">الانحراف المعياري</a></th><td><span dir="ltr" style="white-space:nowrap">√55.5</span></td><td>7.4</td><td>2.3</td></tr><tr><th scope="row"><a href="/ar/descriptive/spread/coefficient-of-variation/">معامل الاختلاف</a></th><td><span dir="ltr" style="white-space:nowrap">7.45/8</span></td><td><span dir="ltr" style="white-space:nowrap">93%</span></td><td><span dir="ltr" style="white-space:nowrap">41%</span></td></tr></tbody></table></div>
<p>قيمة واحدة من تسع تجعل الانحراف المعياري أكثر من ثلاثة أمثاله، في حين يتحرك الوسيط بمقدار 0.5. لا تحذف القيمة 27 لهذا السبب: ابحث عما حدث واذكره. والربيعان هنا هما وسيطا نصفي البيانات؛ وتعطي قواعد أخرى قيمًا مختلفة قليلًا.</p>
</section>

<section class="section">
  <h2>الشكل والقيم غير المعتادة</h2>
<ul class="bullets">
  <li><strong><a href="/ar/descriptive/shape/symmetry-and-skewness/">الالتواء</a>:</strong> الذيل الطويل هنا على اليمين، والمتوسط (8) أكبر من الوسيط (6). وهذا الفرق قرينة لا برهان.</li>
  <li><strong><a href="/ar/descriptive/visualization/boxplots/">قاعدة المخطط الصندوقي</a>:</strong> تُرسم القيم التي تزيد على <span dir="ltr" style="white-space:nowrap">Q3 + 1.5 × IQR</span>، أي <span dir="ltr" style="white-space:nowrap">8.5 + 6.75 = 15.25</span>، نقاطًا، فتظهر القيمة 27 نقطةً. والنقطة سؤال لا خطأ. وفي نحو نصف العيّنات الطبيعية ذات الحجم 100 توجد نقطة واحدة على الأقل.</li>
  <li><strong><a href="/ar/descriptive/shape/z-scores/">الدرجة المعيارية</a>:</strong> <span dir="ltr" style="white-space:nowrap">(27 − 8)/7.45 = 2.55</span>. وعندما <span dir="ltr" style="white-space:nowrap">n = 9</span> لا يمكن أن تتجاوز أي درجة معيارية <span dir="ltr" style="white-space:nowrap">(n − 1)/√n = 2.67</span>، ولذلك لا يمكن لقاعدة «أكبر من 3» أن تكشف هنا أي قيمة شاذة.</li>
  <li><strong><a href="/ar/descriptive/shape/empirical-rule/">قاعدة <span dir="ltr" style="white-space:nowrap">68–95–99.7</span></a>:</strong> للبيانات القريبة من التوزيع الطبيعي فقط.</li>
</ul>
</section>

<section class="section">
  <h2>أخطاء شائعة</h2>
<ul class="bullets">
  <li><strong>«المتوسط» دون تحديد:</strong> اكتب المتوسط الحسابي أو الوسيط، مع الوحدة ومقياس للتشتت وn.</li>
  <li><strong>«<span dir="ltr" style="white-space:nowrap">8 ± 7.4</span>»:</strong> لا يعرف القارئ هل 7.4 انحراف معياري أم خطأ معياري أم هامش خطأ. اكتب 8 (الانحراف المعياري 7.4).</li>
  <li><strong>نسب مئوية دون الأساس:</strong> 50% من 4 ليست مثل 50% من 400.</li>
  <li><strong>الاتجاه الخاطئ في الجدول:</strong> نسبة المدخنين بين المرضى ليست نسبة المرضى بين المدخنين.</li>
  <li><strong><a href="/ar/descriptive/visualization/misleading-graphs/">أعمدة لا تبدأ من الصفر</a>:</strong> عندئذ لا تعبّر أطوالها عن النسبة.</li>
  <li><strong><a href="/ar/descriptive/reporting/association-not-causation/">قراءة الفرق أثرًا</a>:</strong> الوصف يبيّن ما هو موجود، لا سببه.</li>
</ul>
</section>

<section class="section">
  <h2>في R</h2>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="شيفرة R">
<pre dir="ltr"><code>x &lt;- c(2, 4, 4, 5, 6, 7, 8, 9, 27)
mean(x)               # 8
median(x)             # 6
mean(x, trim = 0.12)  # 6.142857
sd(x)                 # 7.449832
IQR(x)                # 4
boxplot.stats(x)$out  # 27
hist(x)</code></pre>
</div>
<p>تستخدم R افتراضيًا قاعدة أخرى للربيعين، ولذلك يساوي المدى الربيعي فيها 4 لا 4.5. استخدم <code dir="ltr">na.rm = TRUE</code> إذا كانت هناك قيم مفقودة، واذكر عددها.</p>
</section>

<section class="section section-slim">
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/descriptive/">→ كل وحدات الإحصاء الوصفي</a>
    <a class="btn" href="/ar/probability/">التالي: الاحتمالات ←</a>
  </div>
</section>

<script>
(function(){"use strict";const b=document.getElementById("esa-print-summary");if(!b)return;b.hidden=false;b.addEventListener("click",()=>window.print());})();
</script>
