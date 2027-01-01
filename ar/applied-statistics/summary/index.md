---
layout: default
title: "الإحصاء التطبيقي: ملخص للطباعة"
description: "الإحصاء التطبيقي في صفحات قليلة للطباعة: اختيار الطريقة، وما تصلحه العيّنة الأكبر، ومثال واحد من البيانات إلى القرار، والصياغة الآمنة، والأخطاء الشائعة، وشيفرة R."
permalink: /ar/applied-statistics/summary/
lang: ar
sidebar: false
learning_resource: true
translation_pair: applied-statistics-summary
---
<style>
#esa-print-summary[hidden]{display:none}
.esa-ds-table :is(th,td){text-align:center!important}
.esa-ds-table :is(.esa-ds-f,th){white-space:nowrap}
@media print{@page{size:A4;margin:8mm 12mm}.esa-lesson-toc,noscript{display:none!important}.hero-card{padding:6px 12px!important}main{font-size:9.5pt!important;line-height:1.35!important}.lead{font-size:10pt!important}.esa-ds-table :is(th,td){padding:2px 6px!important}main li{margin:0!important}.esa-ds-cards{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.esa-ds-cards .card{break-inside:avoid;padding:8px!important}.esa-ds-cards .esa-math-ltr{overflow:visible!important}mjx-container[display]{margin:.1em 0!important}.hero-card a[lang]{display:none!important}main h1{font-size:18pt!important;margin:0!important}main h2{font-size:13pt!important}main pre,main pre code{line-height:1.25!important}main section.section{margin:0 0 .25em!important}.lesson-nav,.badge-row{display:none!important}main p,main ul,main h2,main h3{margin-top:.35em!important;margin-bottom:.35em!important}main section{padding:0!important;margin:0 0 .6em!important}main .table-wrap,main pre{break-inside:avoid}main h2{break-after:avoid}main pre,main pre code{background:#fff!important;color:#111!important}main pre{border:1px solid #999!important;padding:6px!important;margin:.3em 0!important}}
</style>
<section class="hero hero-lesson">
  <div class="hero-card">
    <div class="badge-row"><span class="badge">الإحصاء التطبيقي</span> <span class="badge">ملخص</span></div>
    <h1>الإحصاء التطبيقي: ملخص</h1>
    <p><a href="/applied-statistics/summary/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">من السؤال إلى التقرير: أي طريقة تناسب، وما الذي قد يختل، ومثال واحد، وصياغة لا تقول أكثر مما تقوله البيانات. للمراجعة بعد الدروس أو للطباعة.</p>
    <div class="hero-actions">
      <button type="button" class="btn" id="esa-print-summary" hidden>اطبع هذا الملخص</button>
      <a class="btn btn-outline" href="/ar/applied-statistics/">كل وحدات الإحصاء التطبيقي</a>
    </div>
    <noscript><p class="muted-mini">للطباعة استخدم أمر الطباعة في متصفحك.</p></noscript>
  </div>
</section>

<section class="section">
  <h2>قبل التحليل</h2>
<ol class="bullets">
  <li>ما <a href="/ar/applied-statistics/method-selection/research-questions/">السؤال</a>، وأي قرار يعتمد على الإجابة؟</li>
  <li>ما الوحدة: شخص أم صف أم عيادة؟ فالصفوف التي تأتي من الوحدة نفسها ليست مستقلة.</li>
  <li>كيف <a href="/ar/applied-statistics/study-design/sampling-representativeness/">اختير</a> الأشخاص، وكيف وُزعوا على المجموعات؟</li>
  <li>ما أصغر فرق مهم؟ اكتبه قبل أن ترى النتائج.</li>
  <li>كم مقارنة خُطط لها، وأيها <a href="/ar/applied-statistics/common-mistakes/multiple-comparisons-problem/">الرئيسة</a>؟</li>
</ol>
</section>

<section class="section">
  <h2>اختر بحسب النتيجة والتصميم</h2>
<div class="table-wrap"><table class="esa-ds-table" style="white-space:normal"><caption>الخيار الأول للطريقة</caption><thead><tr><th scope="col">الموقف</th><th scope="col">الطريقة</th></tr></thead><tbody><tr><th scope="row" style="white-space:normal">متوسط مجموعتين مستقلتين</th><td><a href="/ar/inference/classical-tests/two-sample-t-test-independent/">اختبار t لويلش</a></td></tr><tr><th scope="row" style="white-space:normal">الأشخاص أنفسهم يُقاسون مرتين</th><td><a href="/ar/inference/classical-tests/paired-t-test/">اختبار t المزدوج</a></td></tr><tr><th scope="row" style="white-space:normal">قبل وبعد مع مجموعة ضابطة</th><td><a href="/ar/software/before-after-control/">تحليل التغاير</a></td></tr><tr><th scope="row" style="white-space:normal">متوسطات ثلاث مجموعات أو أكثر</th><td><a href="/ar/inference/classical-tests/one-way-anova-f-test/">تحليل التباين، أو نسخة ويلش</a></td></tr><tr><th scope="row" style="white-space:normal">متغيران فئويان</th><td><a href="/ar/inference/classical-tests/chi-square-independence-test/">اختبار كاي تربيع؛ واختبار فيشر للأعداد الصغيرة</a></td></tr><tr><th scope="row" style="white-space:normal">نتيجة عددية وعدة متنبئات</th><td><a href="/ar/modeling/multiple-regression/why-multiple/">الانحدار المتعدد</a></td></tr><tr><th scope="row" style="white-space:normal">نتيجة بنعم أو لا وعدة متنبئات</th><td><a href="/ar/modeling/extensions/logistic-regression/">الانحدار اللوجستي</a></td></tr><tr><th scope="row" style="white-space:normal">مجموعات كاملة موزعة، أو عناقيد</th><td>نموذج مختلط، أو ملخص واحد لكل عنقود</td></tr></tbody></table></div>
<p>المسار الكامل في <a href="/ar/applied-statistics/method-selection/decision-framework/">إطار القرار</a>.</p>
</section>

<section class="section">
  <h2>هل تفيد العيّنة الأكبر؟</h2>
<div class="table-wrap"><table class="esa-ds-table" style="white-space:normal"><caption>التغطية الفعلية لفترة 95%</caption><thead><tr><th scope="col">المشكلة</th><th scope="col"><span dir="ltr" style="white-space:nowrap">n = 25</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">n = 400</span></th><th scope="col">العلاج</th></tr></thead><tbody><tr><th scope="row" style="white-space:normal">بيانات ملتوية</th><td>92%</td><td>95%</td><td>بيانات أكثر</td></tr><tr><th scope="row" style="white-space:normal">تباينات غير متساوية، t المشترك</th><td>81%</td><td>82%</td><td>ويلش</td></tr><tr><th scope="row" style="white-space:normal">إهمال العناقيد</th><td>70%</td><td>71%</td><td>أدخل العناقيد في النموذج</td></tr><tr><th scope="row" style="white-space:normal">عيّنة انتقائية</th><td>84%</td><td>2%</td><td>اختيار أفضل</td></tr></tbody></table></div>
<p>الإعدادات في درس <a href="/ar/applied-statistics/assumptions/violations/">مخالفة الافتراضات</a>. افحص الطبيعية والتشتت والشكل بالبواقي بعد الملاءمة. أما الاستقلال فيأتي من التصميم.</p>
</section>

<section class="section">
  <h2>مثال واحد من البيانات إلى القرار</h2>
<p>دراسة مبتكرة: 100 طالب وُزعوا عشوائيًا على طريقة تدريس جديدة أو على الطريقة المعتادة. غاب اثنان عن الامتحان. المتوسطان: 74.2 (الانحراف المعياري 9.8، <span dir="ltr" style="white-space:nowrap">n = 50</span>) و69.1 (الانحراف المعياري 10.6، <span dir="ltr" style="white-space:nowrap">n = 48</span>). والناجحون: 41 من 50 و30 من 48.</p>
<div class="table-wrap"><table class="esa-ds-table" style="white-space:normal"><caption>نتائج دراسة التدريس</caption><thead><tr><th scope="col">الكمية</th><th scope="col">القيمة</th><th scope="col">كيف تُقرأ</th></tr></thead><tbody><tr><th scope="row" style="white-space:normal">فرق المتوسطين</th><td>5.1 نقاط (فترة الثقة 95% من 1.0 إلى 9.2)</td><td>الأثر بالوحدة الأصلية، مع دقته</td></tr><tr><th scope="row" style="white-space:normal">اختبار ويلش</th><td><span dir="ltr" style="white-space:nowrap">t(94.7) = 2.47, p = 0.015</span></td><td>دليل ضد «عدم وجود فرق»، لا مقداره</td></tr><tr><th scope="row" style="white-space:normal">d لكوهين</th><td>0.50</td><td>لمقارنة دراسات بمقاييس مختلفة فقط</td></tr><tr><th scope="row" style="white-space:normal">نسبتا النجاح</th><td>82% و62.5%</td><td>اذكرهما معًا دائمًا</td></tr><tr><th scope="row" style="white-space:normal">الفرق</th><td>19.5 نقطة مئوية (من 1.8 إلى 35.9)</td><td>الأثر المطلق بالنقاط المئوية</td></tr><tr><th scope="row" style="white-space:normal">نسبة الخطر ونسبة الأرجحية</th><td>1.31 و2.73</td><td>نسبة الأرجحية ليست «احتمالًا أكبر 2.73 مرة»</td></tr><tr><th scope="row" style="white-space:normal">أثر التعادل</th><td>3 نقاط</td><td>الكلفة 30 لكل طالب، وقيمة النقطة 10</td></tr></tbody></table></div>
<p>أفضل تقدير أكبر من 3، لكن الفترة تحتوي أيضًا على مكاسب أصغر. لذلك قد تعتمد المدرسة الطريقة سنة واحدة ثم تفحص من جديد. ويحتاج القرار إلى كلف وقيم <a href="/ar/applied-statistics/practice/from-results-to-decisions/">ليست في البيانات</a>.</p>
</section>

<section class="section">
  <h2>ما الذي يجوز أن تقوله الجملة</h2>
<div class="table-wrap"><table class="esa-ds-table" style="white-space:normal"><caption>الصياغة لكل تصميم ونتيجة</caption><thead><tr><th scope="col">لديك</th><th scope="col">اكتب</th><th scope="col">لا تكتب</th></tr></thead><tbody><tr><th scope="row" style="white-space:normal">توزيع عشوائي منفّذ جيدًا</th><td>«رفعت المتوسط بمقدار …»</td><td>«تفيد الجميع»</td></tr><tr><th scope="row" style="white-space:normal">دراسة رصدية</th><td>«يرتبط بـ»</td><td>«يسبب»، «يقلل»</td></tr><tr><th scope="row" style="white-space:normal">قيمة p أكبر من 0.05</th><td>«تتوافق البيانات مع … إلى …»</td><td>«لا يوجد أثر»</td></tr><tr><th scope="row" style="white-space:normal">فترة 90% داخل <span dir="ltr" style="white-space:nowrap">±M</span></th><td>«أصغر من أن يهم»</td><td>«متساويان تمامًا»</td></tr><tr><th scope="row" style="white-space:normal">اكتُشف أثناء الاستكشاف</th><td>«يحتاج إلى تأكيد ببيانات جديدة»</td><td>«أكدنا»</td></tr></tbody></table></div>
</section>

<section class="section">
  <h2>الأخطاء الشائعة</h2>
<ul class="bullets">
  <li><a href="/ar/applied-statistics/common-mistakes/misinterpreting-p-values/">إعادة الاختبار بعد إضافة بيانات</a>: نظرتان عند 5% تعطيان نحو 8% نتائج إيجابية كاذبة، و10 نظرات نحو 20%.</li>
  <li><a href="/ar/applied-statistics/common-mistakes/misinterpreting-non-significant-results/">«A دالّ وB غير دالّ، إذن A أفضل»</a>: اختبر الفرق بينهما.</li>
  <li><a href="/ar/applied-statistics/common-mistakes/overinterpretation-of-results/">قبل/بعد من دون مجموعة ضابطة</a>: القيم المتطرفة تعود نحو المتوسط من تلقاء نفسها.</li>
  <li><a href="/ar/applied-statistics/effect-sizes/common-interpretation-mistakes/">الثقة بمقدار أثر دالّ من دراسة صغيرة</a>: هو عادةً أكبر من الحقيقة.</li>
  <li><a href="/ar/applied-statistics/reporting/transparency-and-reproducibility/">إخفاء ما جُرّب</a>: اذكر جميع النتائج المخطط لها والأشخاص المفقودين وتغييرات الخطة.</li>
</ul>
</section>

<section class="section">
  <h2>في R</h2>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="شيفرة R">
<pre dir="ltr"><code>m &lt;- c(74.2, 69.1); s &lt;- c(9.8, 10.6); n &lt;- c(50, 48)
d &lt;- m[1] - m[2]; v &lt;- s^2 / n
se &lt;- sqrt(sum(v))                      # 2.064372
df &lt;- sum(v)^2 / sum(v^2 / (n - 1))     # 94.65
d + c(-1, 1) * qt(0.975, df) * se       # 1.002 to 9.198
2 * pt(-d / se, df)                     # 0.0153</code></pre>
</div>
<p>مع البيانات الأصلية استخدم <code dir="ltr">t.test(score ~ method, data = d)</code>. وهو اختبار ويلش افتراضيًا.</p>
</section>

<section class="section section-slim">
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/applied-statistics/">→ كل وحدات الإحصاء التطبيقي</a>
    <a class="btn" href="/ar/applied-statistics/case-study/">دراسة حالة: جميع الخطوات على بيانات حقيقية ←</a>
  </div>
</section>

<script>
(function(){"use strict";const b=document.getElementById("esa-print-summary");if(!b)return;b.hidden=false;b.addEventListener("click",()=>window.print());})();
</script>
