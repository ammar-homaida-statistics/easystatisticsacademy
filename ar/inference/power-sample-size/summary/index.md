---
layout: default
title: "القوة وحجم العيّنة: ملخص للطباعة"
description: "ست صيغ لحجم العيّنة في ملخص قصير للطباعة: الدقة والقوة للمتوسطات والنسب، مع مثال مدقَّق لكل صيغة، والتعديلات التي يغفل عنها كثيرون."
permalink: /ar/inference/power-sample-size/summary/
lang: ar
sidebar: false
learning_resource: true
translation_pair: power-summary
math: true
---
<style>
#esa-print-summary[hidden]{display:none}
.esa-pw-cards .card{min-width:0}
.esa-pw-table :is(th,td){text-align:center!important}
@media print{@page{size:A4;margin:11mm 12mm}.esa-lesson-toc,noscript{display:none!important}.hero-card{padding:6px 12px!important}main{font-size:9.5pt!important;line-height:1.35!important}.lead{font-size:10pt!important}.esa-pw-table :is(th,td){padding:2px 6px!important}main li{margin:0!important}.esa-pw-cards{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.esa-pw-cards .card{break-inside:avoid;padding:8px!important}.esa-pw-cards .esa-math-ltr{overflow:visible!important}.lesson-nav,.badge-row{display:none!important}main p,main ul,main h2,main h3{margin-top:.35em!important;margin-bottom:.35em!important}main section{padding:0!important;margin:0 0 .6em!important}main .table-wrap,main pre{break-inside:avoid}main h2{break-after:avoid}main pre,main pre code{background:#fff!important;color:#111!important}main pre{border:1px solid #999!important;padding:6px!important;margin:.3em 0!important}}
</style>
<section class="hero hero-lesson">
  <div class="hero-card">
    <div class="badge-row"><span class="badge">الاستدلال</span><span class="badge">الوحدة 5</span><span class="badge">ملخص</span></div>
    <h1>القوة وحجم العيّنة: ملخص</h1>
    <p><a href="/inference/power-sample-size/summary/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">ست صيغ للتخطيط مع مثال مدقَّق لكل منها، وما ينبغي إضافته للانسحاب والعناقيد. للمراجعة بعد الدروس أو للطباعة.</p>
    <div class="hero-actions">
      <button type="button" class="btn" id="esa-print-summary" hidden>اطبع هذا الملخص</button>
      <a class="btn btn-outline" href="/ar/inference/power-sample-size/">جميع دروس هذه الوحدة</a>
    </div>
    <noscript><p class="muted-mini">للطباعة استخدم أمر الطباعة في المتصفح.</p></noscript>
  </div>
</section>

<section class="section">
  <h2>قبل الحساب</h2>
<ol class="bullets">
  <li>حدّد الهدف: تقدير دقيق، أم اختبار قادر على كشف أثر. انظر <a href="/ar/inference/power-sample-size/precision-vs-detectability/">الدقة مقابل قابلية الكشف</a>.</li>
  <li>حدّد أصغر أثر مهم عمليًا. ولا تستخدم الأثر الذي تأمله.</li>
  <li>اختر α (غالبًا 0.05، ثنائي الطرف) والقوة (غالبًا 0.80 أو 0.90).</li>
  <li>ابحث عن قيمة للانحراف المعياري أو للنسبة: من دراسات سابقة، أو من دراسة استطلاعية مع مراعاة عدم اليقين فيها.</li>
  <li>احسب، ثم قرّب إلى أعلى، ثم أضف ما يلزم للانسحاب والعناقيد.</li>
</ol>
</section>

<section class="section">
  <h2>ست صيغ</h2>
<p>n هو عدد المشاهدات، أو العدد <strong>في كل مجموعة</strong> عند وجود مجموعتين متساويتين في الحجم. لمستوى ثقة 95% أو <span dir="ltr" style="white-space:nowrap">α = 0.05</span> ثنائي الطرف: <span dir="ltr" style="white-space:nowrap">z<sub>α/2</sub> = 1.960</span>. وللقوة 0.80: <span dir="ltr" style="white-space:nowrap">z<sub>β</sub> = 0.842</span>، وللقوة 0.90: <span dir="ltr" style="white-space:nowrap">z<sub>β</sub> = 1.282</span>.</p>
<div class="grid grid-2 esa-pw-cards">
  <div class="card">
    <h3><a href="/ar/inference/power-sample-size/sample-size-for-mean/">تقدير متوسط</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ n=\left(\frac{z_{\alpha/2}\,\sigma}{E}\right)^2 \]</div>
    <p><strong>الاستخدام:</strong> σ قيمة مفترضة للتخطيط، وE هامش الخطأ.</p>
    <p><strong>مثال:</strong> <span dir="ltr" style="white-space:nowrap">σ = 20</span>، <span dir="ltr" style="white-space:nowrap">E = 4</span>: الناتج 96.04، إذن <span dir="ltr" style="white-space:nowrap">n = 97</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/power-sample-size/sample-size-for-proportion/">تقدير نسبة</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ n=\frac{z_{\alpha/2}^2\,p(1-p)}{E^2} \]</div>
    <p><strong>الاستخدام:</strong> تعطي <span dir="ltr" style="white-space:nowrap">p = 0.5</span> أكبر n عندما لا نعرف شيئًا عن النسبة.</p>
    <p><strong>مثال:</strong> <span dir="ltr" style="white-space:nowrap">E = 0.03</span>، <span dir="ltr" style="white-space:nowrap">p = 0.5</span>: الناتج 1067.1، إذن <span dir="ltr" style="white-space:nowrap">n = 1068</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/power-sample-size/what-is-statistical-power/">اختبار متوسط واحد</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ n=\left(\frac{z_{\alpha/2}+z_\beta}{d}\right)^2 \]</div>
    <p><strong>الاستخدام:</strong> <span dir="ltr" style="white-space:nowrap">d = (μ − μ₀)/σ</span> هو الأثر المعياري.</p>
    <p><strong>مثال:</strong> <span dir="ltr" style="white-space:nowrap">d = 0.3</span>، القوة 0.80: الناتج 87.2، إذن <span dir="ltr" style="white-space:nowrap">n = 88</span>. ويحتاج اختبار t إلى 90.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/classical-tests/paired-t-test/">اختبار متوسط الفروق، أزواج</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ n=\left(\frac{(z_{\alpha/2}+z_\beta)\,\sigma_D}{\Delta}\right)^2 \]</div>
    <p><strong>الاستخدام:</strong> <span dir="ltr" style="white-space:nowrap">σ<sub>D</sub></span> هو الانحراف المعياري للفروق، وn هو عدد الأزواج.</p>
    <p><strong>مثال:</strong> <span dir="ltr" style="white-space:nowrap">Δ = 4</span>، <span dir="ltr" style="white-space:nowrap">σ<sub>D</sub> = 7.75</span>، القوة 0.80: الناتج 29.5، إذن <span dir="ltr" style="white-space:nowrap">n = 30</span>. ويحتاج اختبار t إلى 32 زوجًا.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/power-sample-size/effect-size-and-practical-importance/">مقارنة متوسطين</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ n=2\left(\frac{z_{\alpha/2}+z_\beta}{d}\right)^2 \]</div>
    <p><strong>الاستخدام:</strong> <span dir="ltr" style="white-space:nowrap">d = (μ₁ − μ₂)/σ</span>، مع تباينين متساويين ومجموعتين متساويتين.</p>
    <p><strong>مثال:</strong> <span dir="ltr" style="white-space:nowrap">d = 0.5</span>، القوة 0.80: الناتج 62.8، إذن <span dir="ltr" style="white-space:nowrap">n = 63</span> في كل مجموعة. ويحتاج اختبار t إلى 64.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/power-sample-size/sample-size-for-proportion/">مقارنة نسبتين</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ n=\frac{\left(z_{\alpha/2}A+z_\beta B\right)^2}{(p_1-p_2)^2} \]</div>
    <p><strong>الاستخدام:</strong> <span dir="ltr" style="white-space:nowrap">A² = 2p̄(1 − p̄)</span> حيث <span dir="ltr" style="white-space:nowrap">p̄ = (p₁ + p₂)/2</span>، و<span dir="ltr" style="white-space:nowrap">B² = p₁(1 − p₁) + p₂(1 − p₂)</span>.</p>
    <p><strong>مثال:</strong> 50% و60%، القوة 0.80: الناتج 387.3، إذن <span dir="ltr" style="white-space:nowrap">n = 388</span> في كل مجموعة.</p>
  </div>
</div>
<p>الصيغ التي تستخدم z تقريبية. وعندما يُقدَّر الانحراف المعياري من العيّنة يحتاج اختبار t إلى عدد أكبر قليلًا، وتعطي البرامج العدد الدقيق.</p>
</section>

<section class="section">
  <h2>العدد في كل مجموعة لاختبار t لعيّنتين</h2>
<p><span dir="ltr" style="white-space:nowrap">α = 0.05</span> ثنائي الطرف، ومجموعتان متساويتان:</p>
<div class="table-wrap"><table class="esa-pw-table" style="display:table;min-width:0;white-space:normal"><caption>حجم كل مجموعة حسب حجم الأثر والقوة</caption><thead><tr><th scope="col">الأثر d</th><th scope="col">القوة 0.80</th><th scope="col">القوة 0.90</th></tr></thead><tbody><tr><th scope="row">0.2</th><td>394</td><td>527</td></tr><tr><th scope="row">0.5</th><td>64</td><td>86</td></tr><tr><th scope="row">0.8</th><td>26</td><td>34</td></tr></tbody></table></div>
<p>يحتاج نصف الأثر إلى نحو أربعة أمثال العيّنة. ومع 50 في كل مجموعة تُبلغ القوة 0.80 عند <span dir="ltr" style="white-space:nowrap">d = 0.57</span>، لا عند آثار أصغر.</p>
</section>

<section class="section">
  <h2>ما الذي لا تشمله الصيغ؟</h2>
<ul class="bullets">
  <li><strong>الانسحاب:</strong> اقسم على نسبة الباقين. إذا كان المطلوب 64 وكان الانسحاب 15%: <span dir="ltr" style="white-space:nowrap">64/0.85 = 75.3</span>، إذن اختر 76 في كل مجموعة.</li>
  <li><strong>العناقيد:</strong> اضرب في <span dir="ltr" style="white-space:nowrap">1 + (m − 1) × ICC</span>. مع 20 شخصًا في كل عنقود و<span dir="ltr" style="white-space:nowrap">ICC = 0.05</span> يكون العامل 1.95، ويصبح العدد 64 مساويًا 125 في كل مجموعة.</li>
  <li><strong>اختبارات متعددة:</strong> يحتاج α أصغر لكل اختبار إلى عيّنة أكبر.</li>
  <li><strong>مجموعات غير متساوية:</strong> عند ثبات الحجم الكلي تعطي المجموعات المتساوية أكبر قوة إذا تساوى التباينان.</li>
  <li><strong>التحيز:</strong> لا يُصلح أي حجم للعيّنة عيّنة متحيزة أو قياسًا ضعيفًا.</li>
</ul>
</section>

<section class="section">
  <h2>ماذا تفعل القوة المنخفضة؟</h2>
<p>إذا ذُكرت النتائج الدالّة وحدها، كانت تقديراتها أكبر مما ينبغي في المتوسط:</p>
<div class="table-wrap"><table class="esa-pw-table" style="display:table;min-width:0;white-space:normal"><caption>القوة ومتوسط التقدير الدالّ</caption><thead><tr><th scope="col">القوة</th><th scope="col">متوسط التقدير الدالّ</th></tr></thead><tbody><tr><th scope="row">0.20</th><td>2.3 مرة قدر الأثر الحقيقي</td></tr><tr><th scope="row">0.50</th><td>1.4 مرة</td></tr><tr><th scope="row">0.80</th><td>1.1 مرة</td></tr></tbody></table></div>
<p>تصح هذه القيم لتقدير يتبع التوزيع الطبيعي وخطؤه المعياري معلوم. انظر <a href="/ar/inference/power-sample-size/underpowered-studies/">الدراسات منخفضة القوة</a>.</p>
</section>

<section class="section">
  <h2>في R</h2>
<p>يعطي R العددين 63.77 و387.34 في كل مجموعة. قرّبهما إلى أعلى:</p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="شيفرة R">
<pre dir="ltr"><code>power.t.test(delta = 0.5, sd = 1, power = 0.80)
power.prop.test(p1 = 0.50, p2 = 0.60, power = 0.80)</code></pre>
</div>
<p>انظر <a href="/ar/inference/power-sample-size/software-and-power-analysis/">البرمجيات وتحليل القوة</a>.</p>
</section>

<section class="section">
  <h2>كيف تكتب خطة حجم العيّنة؟</h2>
<ul class="bullets">
  <li>اذكر الأثر ومصدره والانحراف المعياري وα والقوة والاختبار والإضافات.</li>
  <li>مثال: «مع 64 طالبًا في كل مجموعة تبلغ قوة اختبار t ثنائي الطرف عند <span dir="ltr" style="white-space:nowrap">α = 0.05</span> القيمة 0.80 لفرق مقداره 5 نقاط (الانحراف المعياري 10). ونختار 76 في كل مجموعة تحسبًا لانسحاب 15%.»</li>
  <li>لا تحسب القوة من الأثر المشاهد بعد الدراسة، بل اذكر فترة الثقة.</li>
</ul>
</section>

<section class="section section-slim">
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/inference/power-sample-size/">→ جميع دروس هذه الوحدة</a>
    <a class="btn" href="/ar/inference/interpretation-reporting/">الوحدة التالية: التفسير وإعداد التقارير ←</a>
  </div>
</section>

<script>
(function(){"use strict";const b=document.getElementById("esa-print-summary");if(!b)return;b.hidden=false;b.addEventListener("click",()=>window.print());})();
</script>
