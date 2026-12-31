---
layout: default
title: "الانحدار: ملخص للطباعة"
description: "الانحدار في ملخص قصير للطباعة: ست صيغ مع مثال واحد مدقَّق، والافتراضات وكيفية فحصها، وحدود مقاييس التشخيص، والأخطاء الشائعة."
permalink: /ar/modeling/summary/
lang: ar
sidebar: false
learning_resource: true
translation_pair: regression-summary
math: true
---
<style>
#esa-print-summary[hidden]{display:none}
.esa-rg-cards .card{min-width:0}
.esa-rg-table :is(th,td){text-align:center!important}
@media print{@page{size:A4;margin:8mm 12mm}.esa-lesson-toc,noscript{display:none!important}.hero-card{padding:6px 12px!important}main{font-size:9.5pt!important;line-height:1.35!important}.lead{font-size:10pt!important}.esa-rg-table :is(th,td){padding:2px 6px!important}main li{margin:0!important}.esa-rg-cards{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.esa-rg-cards .card{break-inside:avoid;padding:8px!important}.esa-rg-cards .esa-math-ltr{overflow:visible!important}mjx-container[display]{margin:.1em 0!important}.hero-card a[lang]{display:none!important}main h1{font-size:18pt!important;margin:0!important}main h2{font-size:13pt!important}main pre,main pre code{line-height:1.25!important}main section.section{margin:0 0 .25em!important}.lesson-nav,.badge-row{display:none!important}main p,main ul,main h2,main h3{margin-top:.35em!important;margin-bottom:.35em!important}main section{padding:0!important;margin:0 0 .6em!important}main .table-wrap,main pre{break-inside:avoid}main h2{break-after:avoid}main pre,main pre code{background:#fff!important;color:#111!important}main pre{border:1px solid #999!important;padding:6px!important;margin:.3em 0!important}}
</style>
<section class="hero hero-lesson">
  <div class="hero-card">
    <div class="badge-row"><span class="badge">النمذجة</span><span class="badge">الانحدار</span><span class="badge">ملخص</span></div>
    <h1>الانحدار: ملخص</h1>
    <p><a href="/modeling/summary/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">ست صيغ مع مثال واحد مدقَّق، والافتراضات، ومقاييس التشخيص، والأخطاء المعتادة. للمراجعة بعد الدروس أو للطباعة.</p>
    <div class="hero-actions">
      <button type="button" class="btn" id="esa-print-summary" hidden>اطبع هذا الملخص</button>
      <a class="btn btn-outline" href="/ar/modeling/">جميع وحدات النمذجة</a>
    </div>
    <noscript><p class="muted-mini">للطباعة استخدم أمر الطباعة في المتصفح.</p></noscript>
  </div>
</section>

<section class="section">
  <h2>قبل الملاءمة</h2>
<ol class="bullets">
  <li>حدّد الغرض: <a href="/ar/modeling/foundations/prediction-vs-explanation/">التنبؤ أم التفسير</a>.</li>
  <li>إذا كنت تدرس أثرًا فاختر متغيرات الضبط من معرفتك بالموضوع، لا من القيم الاحتمالية. انظر <a href="/ar/modeling/multiple-regression/confounding/">الإرباك</a>.</li>
  <li>ارسم متغير النتيجة مقابل كل متنبئ.</li>
  <li>دوّن وحدة قياس كل متغير ومدى البيانات.</li>
</ol>
</section>

<section class="section">
  <h2>ست صيغ لمتنبئ واحد</h2>
<p>المثال من <a href="/ar/software/simple-linear-regression/">دليل البرمجيات 4</a>: زمن 58 عملية توصيل (بالدقيقة) والمسافة (بالكيلومتر). <span dir="ltr" style="white-space:nowrap">S<sub>xx</sub> = Σ(x − x̄)² = 1647.17</span>، والقيمة <span dir="ltr" style="white-space:nowrap">t* = 2.003</span> هي نقطة 97.5% في توزيع t بدرجات حرية <span dir="ltr" style="white-space:nowrap">n − 2 = 56</span>.</p>
<div class="grid grid-2 esa-rg-cards">
  <div class="card">
    <h3><a href="/ar/modeling/simple-linear-regression/least-squares/">الخط الملائم</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ b_1=\frac{S_{xy}}{S_{xx}},\quad b_0=\bar y-b_1\bar x \]</div>
    <p><strong>الاستخدام:</strong> <span dir="ltr" style="white-space:nowrap">S<sub>xy</sub> = Σ(x − x̄)(y − ȳ)</span>. ويمثل b₁ تغير متوسط y مقابل زيادة x وحدة واحدة.</p>
    <p><strong>مثال:</strong> <span dir="ltr" style="white-space:nowrap">S<sub>xy</sub> = 4077.90</span>، إذن <span dir="ltr" style="white-space:nowrap">b₁ = 2.476</span> دقيقة لكل كيلومتر و<span dir="ltr" style="white-space:nowrap">b₀ = 13.15</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/modeling/simple-linear-regression/residuals/">التشتت حول الخط</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ s=\sqrt{\frac{\mathrm{SSE}}{n-2}} \]</div>
    <p><strong>الاستخدام:</strong> SSE مجموع مربعات البواقي. ومع p من المعاملات تكون القسمة على <span dir="ltr" style="white-space:nowrap">n − p</span>.</p>
    <p><strong>مثال:</strong> <span dir="ltr" style="white-space:nowrap">SSE = 1513.1</span>، إذن <span dir="ltr" style="white-space:nowrap">s = 5.198</span> دقيقة.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/modeling/simple-linear-regression/slope/">فترة الثقة للميل</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ b_1\pm t^*\frac{s}{\sqrt{S_{xx}}} \]</div>
    <p><strong>الاستخدام:</strong> كلما اتسع مدى x كبرت <span dir="ltr" style="white-space:nowrap">S<sub>xx</sub></span> وقصرت الفترة.</p>
    <p><strong>مثال:</strong> الخطأ المعياري 0.128، وفترة الثقة 95% من 2.22 إلى 2.73.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/modeling/model-fit-comparison/r-squared/">حصة التباين</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ R^2=1-\frac{\mathrm{SSE}}{\mathrm{SST}} \]</div>
    <p><strong>الاستخدام:</strong> <span dir="ltr" style="white-space:nowrap">SST = Σ(y − ȳ)²</span>. وهي تصف هذه البيانات ولا تُثبت أن النموذج صحيح.</p>
    <p><strong>مثال:</strong> <span dir="ltr" style="white-space:nowrap">SST = 11608.8</span>، إذن <span dir="ltr" style="white-space:nowrap">R² = 0.870</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/modeling/simple-linear-regression/prediction/">متوسط y عند x₀</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \hat y_0\pm t^*s\sqrt{h_0} \]</div>
    <p><strong>الاستخدام:</strong> <span dir="ltr" style="white-space:nowrap">h₀ = 1/n + (x₀ − x̄)²/S<sub>xx</sub></span>. وأقصر فترة تكون عند x̄.</p>
    <p><strong>مثال:</strong> عند 10 كم: 37.9 دقيقة، والفترة من 36.5 إلى 39.3.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/modeling/simple-linear-regression/prediction/">حالة جديدة واحدة عند x₀</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \hat y_0\pm t^*s\sqrt{1+h_0} \]</div>
    <p><strong>الاستخدام:</strong> لحالة مفردة. وزيادة البيانات لا تزيل العدد 1 من تحت الجذر.</p>
    <p><strong>مثال:</strong> عند 10 كم: من 27.4 إلى 48.4 دقيقة.</p>
  </div>
</div>
</section>

<section class="section">
  <h2>مع عدة متنبئات</h2>
<ul class="bullets">
  <li><strong>المعامل:</strong> الفرق في متوسط y مقابل زيادة هذا المتنبئ وحدة واحدة مع تثبيت المتنبئات الأخرى في النموذج.</li>
  <li><strong>الفئات:</strong> تحتاج k من الفئات إلى <span dir="ltr" style="white-space:nowrap">k − 1</span> من المتغيرات الصورية مع وجود حد ثابت. ويقارن كل منها فئة بالفئة المرجعية.</li>
  <li><strong>التفاعل:</strong> مع الحد <span dir="ltr" style="white-space:nowrap">β₃x₁x₂</span> يكون ميل x₁ هو <span dir="ltr" style="white-space:nowrap">β₁ + β₃x₂</span>، فيكون β₁ وحده هو الميل عند <span dir="ltr" style="white-space:nowrap">x₂ = 0</span>.</li>
  <li><strong>التعددية الخطية:</strong> <span dir="ltr" style="white-space:nowrap">VIF = 1/(1 − R²<sub>j</sub>)</span>، حيث تأتي <span dir="ltr" style="white-space:nowrap">R²<sub>j</sub></span> من انحدار المتنبئ j على بقية المتنبئات. و<span dir="ltr" style="white-space:nowrap">VIF = 4</span> يجعل الخطأ المعياري ضعف ما كان.</li>
  <li><strong>معامل التحديد المعدَّل:</strong> <span dir="ltr" style="white-space:nowrap">1 − (1 − R²)(n − 1)/(n − p)</span>. وهو في مثال التوصيل 0.867.</li>
  <li><strong>النماذج المتداخلة:</strong> <span dir="ltr">F = [(SSE<sub>small</sub> − SSE<sub>large</sub>)/q]/s²<sub>large</sub></span>، حيث q عدد المعاملات الإضافية، ويشير small إلى النموذج الأصغر وlarge إلى الأكبر. وإضافة مربع المسافة تعطي <span dir="ltr" style="white-space:nowrap">F = 2.23</span> بدرجتي حرية 1 و55، و<span dir="ltr" style="white-space:nowrap">p = 0.14</span>.</li>
</ul>
</section>

<section class="section">
  <h2>الافتراضات والفحوص</h2>
<p>تتعلق بأخطاء النموذج لا بمتغير النتيجة الخام:</p>
<div class="table-wrap"><table class="esa-rg-table" style="display:table;min-width:0;white-space:normal"><caption>الافتراضات وكيفية فحصها وما العمل عند مخالفتها</caption><thead><tr><th scope="col">الافتراض</th><th scope="col">الفحص</th><th scope="col">إذا لم يتحقق</th></tr></thead><tbody><tr><th scope="row"><a href="/ar/modeling/assumptions/linearity/">خطية المتوسط</a></th><td>البواقي مقابل القيم الملائَمة: منحنى</td><td>أضف حدًا أو حوّل متنبئًا</td></tr><tr><th scope="row"><a href="/ar/modeling/assumptions/independence/">استقلال الأخطاء</a></th><td>التصميم؛ والبواقي بترتيب الزمن</td><td>نموذج مختلط أو زمني، أو أخطاء عنقودية</td></tr><tr><th scope="row"><a href="/ar/modeling/assumptions/homoscedasticity/">ثبات التباين</a></th><td>رسم البواقي: شكل قِمع</td><td>أخطاء معيارية حصينة أو أوزان</td></tr><tr><th scope="row"><a href="/ar/modeling/assumptions/normality/">أخطاء طبيعية</a></th><td>مخطط <span dir="ltr" style="white-space:nowrap">Q–Q</span> للبواقي</td><td>أقل خطورة على المعاملات في العيّنات الكبيرة؛ ومهم دائمًا لفترات التنبؤ</td></tr></tbody></table></div>
</section>

<section class="section">
  <h2>تشخيص الحالات المفردة</h2>
<p>تدلك هذه الحدود على موضع النظر، وليست قواعد لحذف البيانات. n عدد الحالات وp عدد المعاملات.</p>
<div class="table-wrap"><table class="esa-rg-table" style="display:table;min-width:0;white-space:normal"><caption>مقاييس الحالات المنفردة ومتى ننظر عن كثب</caption><thead><tr><th scope="col">المقياس</th><th scope="col">انظر بدقة إذا</th><th scope="col">في المثال</th></tr></thead><tbody><tr><th scope="row"><a href="/ar/modeling/diagnostics/leverage/">الرفع h</a></th><td><span dir="ltr" style="white-space:nowrap">h &gt; 2p/n</span></td><td>الأكبر 0.078؛ والحد 0.069</td></tr><tr><th scope="row"><a href="/ar/modeling/diagnostics/residuals/">البقية المعيارية الخارجية t</a></th><td><span dir="ltr" style="white-space:nowrap">|t| &gt; 3</span></td><td>الأكبر 2.45</td></tr><tr><th scope="row"><a href="/ar/modeling/diagnostics/cooks-distance/">مسافة كوك D</a></th><td>تبرز D عن البقية</td><td>الأكبر 0.16</td></tr></tbody></table></div>
<p>تُستبعد الحالة نفسها هنا من تقدير التشتت عند حساب t (الدالة <code dir="ltr">rstudent()</code> في R). لائم النموذج مع الحالة المشكوك فيها ومن دونها، واذكر النتيجتين.</p>
</section>

<section class="section">
  <h2>نتائج نعم أو لا: الانحدار اللوجستي</h2>
<div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \log\frac{p}{1-p}=\beta_0+\beta_1x \]</div>
<p>تُضرب الأرجحية في <span dir="ltr" style="white-space:nowrap">e<sup>β₁</sup></span> مع كل وحدة إضافية من x. وفي <a href="/ar/modeling/extensions/logistic-regression/">الدرس ذي الطلاب العشرة</a> النموذج الملائم هو <span dir="ltr" style="white-space:nowrap">−3.722 + 0.677x</span>. فكل ساعة دراسة إضافية تضرب أرجحية النجاح في 1.97. وبعد 6 ساعات يكون لوغاريتم الأرجحية 0.34، والاحتمال <span dir="ltr" style="white-space:nowrap">1/(1 + e<sup>−0.34</sup>) = 0.58</span>. ونسبة أرجحية قدرها 1.97 لا تعني أن الاحتمال يعادل 1.97 مرة.</p>
</section>

<section class="section">
  <h2>أخطاء شائعة</h2>
<ul class="bullets">
  <li><strong>الاستقراء الخارجي:</strong> التنبؤ خارج مدى البيانات. ولا يعطي البرنامج أي تحذير.</li>
  <li><strong>صياغة سببية:</strong> عبارة «تزيد x قيمة y» تحتاج إلى تصميم أو حجج تدعمها.</li>
  <li><strong>الاختيار من البيانات نفسها:</strong> بعد البحث عن أفضل المتنبئات تكون القيم الاحتمالية والفترات المعتادة متفائلة أكثر مما ينبغي.</li>
  <li><strong>R² هدفًا:</strong> لا تنخفض أبدًا عند إضافة متنبئ، ولو كان عديم الفائدة.</li>
  <li><strong>قراءة «غير دال» على أنها «لا أثر»:</strong> انظر إلى الفترة.</li>
</ul>
</section>

<section class="section">
  <h2>في R</h2>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="شيفرة R">
<pre><code>fit &lt;- lm(y ~ x1 + x2, data = d)
summary(fit); confint(fit)
plot(fitted(fit), resid(fit)); qqnorm(resid(fit))
hatvalues(fit); rstudent(fit); cooks.distance(fit)
predict(fit, new, interval = "prediction")
glm(z ~ x1, family = binomial, data = d)</code></pre>
</div>
<p><code dir="ltr">y</code> متغير نتيجة عددي، و<code dir="ltr">z</code> متغير نتيجة قيمه 0 و1، و<code dir="ltr">new</code> إطار بيانات فيه الحالات الجديدة.</p>
</section>

<section class="section">
  <h2>كيف تكتب التقرير</h2>
<ul class="bullets">
  <li>اذكر n والنموذج، وكل معامل مهم مع وحدته وفترته، والانحراف المعياري للبواقي أو R²، والفحوص التي أجريتها.</li>
  <li>مثال: «ارتبط كل كيلومتر إضافي بزيادة قدرها 2.48 دقيقة (فترة الثقة 95% من 2.22 إلى 2.73؛ <span dir="ltr" style="white-space:nowrap">n = 58</span>؛ <span dir="ltr" style="white-space:nowrap">R² = 0.87</span>)».</li>
</ul>
</section>

<section class="section section-slim">
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/modeling/">→ جميع وحدات النمذجة</a>
    <a class="btn" href="/ar/modeling/case-study/">التالي: دراسة الحالة ←</a>
  </div>
</section>

<script>
(function(){"use strict";const b=document.getElementById("esa-print-summary");if(!b)return;b.hidden=false;b.addEventListener("click",()=>window.print());})();
</script>
