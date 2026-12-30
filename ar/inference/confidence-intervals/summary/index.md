---
layout: default
title: "فترات الثقة: ملخص للطباعة"
description: "ست فترات ثقة في ملخص قصير للطباعة: الصيغة والشروط ومثال مدقَّق ورابط الدرس لكل فترة، مع القيم الحرجة لتوزيعي z وt."
permalink: /ar/inference/confidence-intervals/summary/
lang: ar
sidebar: false
learning_resource: true
translation_pair: confidence-intervals-summary
math: true
---
<style>
#esa-print-summary[hidden]{display:none}
.esa-ci-cards .card{min-width:0}
.esa-cv :is(th,td){text-align:center!important}
@media print{@page{size:A4;margin:11mm 12mm}.esa-lesson-toc,noscript{display:none!important}.hero-card{padding:6px 12px!important}main{font-size:9.5pt!important;line-height:1.35!important}.lead{font-size:10pt!important}.esa-cv :is(th,td){padding:2px 6px!important}main li{margin:0!important}.esa-ci-cards{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.esa-ci-cards .card{break-inside:avoid;padding:8px!important}.esa-ci-cards .esa-math-ltr{overflow:visible!important}.lesson-nav,.badge-row{display:none!important}main p,main ul,main h2,main h3{margin-top:.35em!important;margin-bottom:.35em!important}main section{padding:0!important;margin:0 0 .6em!important}}
</style>
<section class="hero hero-lesson">
  <div class="hero-card">
    <div class="badge-row"><span class="badge">الاستدلال</span><span class="badge">الوحدة 2</span><span class="badge">ملخص</span></div>
    <h1>فترات الثقة: ملخص</h1>
    <p><a href="/inference/confidence-intervals/summary/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">ست فترات مع صيغها وشروطها ومثال مدقَّق لكل منها. للمراجعة بعد الدروس أو للطباعة.</p>
    <div class="hero-actions">
      <button type="button" class="btn" id="esa-print-summary" hidden>اطبع هذا الملخص</button>
      <a class="btn btn-outline" href="/ar/inference/confidence-intervals/">جميع دروس هذه الوحدة</a>
    </div>
    <noscript><p class="muted-mini">للطباعة استخدم أمر الطباعة في المتصفح.</p></noscript>
  </div>
</section>

<section class="section">
  <h2>الصيغة المشتركة</h2>
<div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \hat\theta \pm c \cdot \operatorname{SE}(\hat\theta) \]</div>
<p>التقدير، زائد أو ناقص القيمة الحرجة c مضروبة في الخطأ المعياري. وحاصل الضرب هو هامش الخطأ. انظر <a href="/ar/inference/confidence-intervals/interval-blueprint-estimate-plus-minus/">درس مخطط الفترة</a>.</p>
</section>

<section class="section">
  <h2>القيم الحرجة</h2>
<p>القيم ثنائية الطرف. استخدم z عندما يكون σ معلومًا وللنسب، واستخدم t عندما يُقدَّر الانحراف المعياري من البيانات.</p>
<div class="table-wrap"><table class="esa-cv" style="display:table;min-width:0;white-space:normal"><caption>القيم الحرجة لتوزيعَي z وt</caption><thead><tr><th scope="col">التوزيع</th><th scope="col">90%</th><th scope="col">95%</th><th scope="col">99%</th></tr></thead><tbody><tr><th scope="row"><span dir="ltr" style="white-space:nowrap">z</span></th><td>1.645</td><td>1.960</td><td>2.576</td></tr><tr><th scope="row"><span dir="ltr" style="white-space:nowrap">t, df = 10</span></th><td>1.812</td><td>2.228</td><td>3.169</td></tr><tr><th scope="row"><span dir="ltr" style="white-space:nowrap">t, df = 20</span></th><td>1.725</td><td>2.086</td><td>2.845</td></tr><tr><th scope="row"><span dir="ltr" style="white-space:nowrap">t, df = 30</span></th><td>1.697</td><td>2.042</td><td>2.750</td></tr><tr><th scope="row"><span dir="ltr" style="white-space:nowrap">t, df = 60</span></th><td>1.671</td><td>2.000</td><td>2.660</td></tr><tr><th scope="row"><span dir="ltr" style="white-space:nowrap">t, df = 120</span></th><td>1.658</td><td>1.980</td><td>2.617</td></tr></tbody></table></div>
<p>كلما زادت درجات الحرية اقترب t من z. انظر <a href="/ar/inference/confidence-intervals/critical-values-z-and-t/">القيم الحرجة</a>.</p>
</section>

<section class="section">
  <h2>أي فترة أختار؟</h2>
<div class="grid grid-2 esa-ci-cards">
  <div class="card">
    <h3><a href="/ar/inference/confidence-intervals/ci-for-mean-sigma-known-z/">متوسط واحد، σ معلوم</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \bar x \pm z^{*}\,\frac{\sigma}{\sqrt n} \]</div>
    <p><strong>الشروط:</strong> مشاهدات مستقلة؛ ومجتمع طبيعي، أو عيّنة كبيرة بما يكفي ليكون توزيع متوسط العيّنة قريبًا من الطبيعي. ونادرًا ما يكون σ معلومًا في التطبيق.</p>
    <p><strong>مثال (95%):</strong> <span dir="ltr" style="white-space:nowrap">x̄ = 50</span>، <span dir="ltr" style="white-space:nowrap">σ = 12</span>، <span dir="ltr" style="white-space:nowrap">n = 36</span>: ‏<span dir="ltr" style="white-space:nowrap">50 ± 3.92</span>، من 46.08 إلى 53.92.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/confidence-intervals/ci-for-mean-sigma-unknown-t/">متوسط واحد، σ مجهول</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \bar x \pm t^{*}\,\frac{s}{\sqrt n} \]</div>
    <p><strong>الشروط:</strong> الشروط نفسها، مع درجات حرية <span dir="ltr" style="white-space:nowrap">n − 1</span>. وتحتاج العيّنات الصغيرة إلى مجتمع قريب من الطبيعي.</p>
    <p><strong>مثال (95%):</strong> <span dir="ltr" style="white-space:nowrap">x̄ = 80</span>، <span dir="ltr" style="white-space:nowrap">s = 15</span>، <span dir="ltr" style="white-space:nowrap">n = 25</span>، <span dir="ltr" style="white-space:nowrap">t* = 2.064</span>: ‏<span dir="ltr" style="white-space:nowrap">80 ± 6.19</span>، من 73.81 إلى 86.19.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/confidence-intervals/ci-for-paired-mean-difference/">متوسط الفروق، بيانات مزدوجة</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \bar d \pm t^{*}\,\frac{s_d}{\sqrt n} \]</div>
    <p><strong>الشروط:</strong> أزواج مستقلة؛ وينبغي أن تكون الفروق، لا المتغيران الأصليان، قريبة من الطبيعي، أو أن يكون n كبيرًا. وعدد الأزواج n ودرجات الحرية <span dir="ltr" style="white-space:nowrap">n − 1</span>.</p>
    <p><strong>مثال (95%):</strong> <span dir="ltr" style="white-space:nowrap">d̄ = −4.5</span>، والانحراف المعياري للفروق 8، <span dir="ltr" style="white-space:nowrap">n = 36</span>، <span dir="ltr" style="white-space:nowrap">t* = 2.030</span>: ‏<span dir="ltr" style="white-space:nowrap">−4.5 ± 2.71</span>، من <span dir="ltr" style="white-space:nowrap">−7.21</span> إلى <span dir="ltr" style="white-space:nowrap">−1.79</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/confidence-intervals/ci-for-difference-of-means-independent/">الفرق بين متوسطين، مجموعتان مستقلتان</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ (\bar x_1-\bar x_2) \pm t^{*}\sqrt{\frac{s_1^2}{n_1}+\frac{s_2^2}{n_2}} \]</div>
    <p><strong>الشروط:</strong> مجموعتان مستقلتان ومشاهدات مستقلة داخل كل منهما. هذه فترة ويلش: لا تحتاج إلى تساوي التباينين، ويحسب البرنامج درجات حريتها.</p>
    <p><strong>مثال (95%):</strong> 82 و76، والانحرافان المعياريان 10 و12، والحجمان 40 و35، <span dir="ltr" style="white-space:nowrap">df = 66.5</span>، <span dir="ltr" style="white-space:nowrap">t* = 1.996</span>: ‏<span dir="ltr" style="white-space:nowrap">6 ± 5.13</span>، من 0.87 إلى 11.13.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/confidence-intervals/ci-for-proportion/">نسبة واحدة</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \hat p \pm z^{*}\sqrt{\frac{\hat p(1-\hat p)}{n}} \]</div>
    <p><strong>الشروط:</strong> مشاهدات مستقلة من نوع نعم/لا؛ و10 نجاحات و10 إخفاقات على الأقل كقاعدة عملية. هذه فترة فالد، وفترة ويلسون أكثر موثوقية.</p>
    <p><strong>مثال (95%):</strong> 310 من 500: ‏<span dir="ltr" style="white-space:nowrap">0.620 ± 0.043</span>، من 0.577 إلى 0.663. ويلسون: من 0.577 إلى 0.661.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/confidence-intervals/ci-for-difference-of-proportions/">الفرق بين نسبتين</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ (\hat p_1-\hat p_2) \pm z^{*}\sqrt{\frac{\hat p_1(1-\hat p_1)}{n_1}+\frac{\hat p_2(1-\hat p_2)}{n_2}} \]</div>
    <p><strong>الشروط:</strong> مجموعتان مستقلتان؛ و10 نجاحات و10 إخفاقات على الأقل في كل مجموعة. وفترة نيوكومب أكثر موثوقية في العيّنات الصغيرة.</p>
    <p><strong>مثال (95%):</strong> 240 من 600 و180 من 600: ‏<span dir="ltr" style="white-space:nowrap">0.100 ± 0.054</span>، من 0.046 إلى 0.154. نيوكومب: من 0.046 إلى 0.153.</p>
  </div>
</div>
</section>

<section class="section">
  <h2>ما الذي يغيّر العرض؟</h2>
<ul class="bullets">
  <li>أربعة أضعاف عدد المشاهدات: نحو نصف العرض.</li>
  <li>مستوى ثقة أعلى: فترة أعرض. فمن 95% إلى 99% يزداد عرض فترة z بنسبة 31%.</li>
  <li>انحراف معياري أكبر: فترة أعرض بالنسبة نفسها.</li>
  <li>في حالة النسبة تكون فترة فالد أعرض ما يمكن عند <span dir="ltr" style="white-space:nowrap">p̂ = 0.5</span>.</li>
</ul>
</section>

<section class="section">
  <h2>كيف تُقرأ الفترة؟</h2>
<ul class="bullets">
  <li>صحيح: يعطي الإجراء فترات تحتوي المعلمة في نحو 95% من العيّنات المتكررة.</li>
  <li>خطأ: «تقع المعلمة في هذه الفترة باحتمال 95%». فالمعلمة ثابتة، وهذه الفترة إما أن تحتويها وإما ألا تحتويها.</li>
  <li>خطأ: «تقع 95% من المشاهدات في الفترة». فالفترة تخص معلمة لا قيمًا مفردة.</li>
  <li>إذا لم تحتوِ فترة 95% للفرق القيمة 0، قابل ذلك <span dir="ltr" style="white-space:nowrap">p &lt; 0.05</span> في الاختبار ثنائي الطرف المناظر.</li>
</ul>
<p>المزيد في <a href="/ar/inference/confidence-intervals/common-mistakes-and-interpretation/">أخطاء شائعة</a>.</p>
</section>

<section class="section">
  <h2>متى لا تكفي هذه الصيغ؟</h2>
<ul class="bullets">
  <li>مشاهدات غير مستقلة (عناقيد أو سلاسل زمنية): يكون الخطأ المعياري خاطئًا، وأصغر مما ينبغي في الغالب. انظر <a href="/ar/inference/confidence-intervals/conditions-normality-clt-independence/">الشروط</a>.</li>
  <li>عيّنة متحيزة: لا تصححها أي صيغة، والعيّنة الأكبر لا تفعل إلا تضييق الفترة حول القيمة الخاطئة.</li>
  <li>نجاحات أو إخفاقات قليلة: استخدم فترة ويلسون، مثلًا في <a href="/ar/inference/confidence-intervals/ci-for-proportion/">مختبر النسبة الواحدة</a>.</li>
</ul>
</section>

<section class="section section-slim">
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/inference/confidence-intervals/">→ جميع دروس هذه الوحدة</a>
    <a class="btn" href="/ar/inference/hypothesis-testing/">الوحدة التالية: اختبار الفرضيات ←</a>
  </div>
</section>

<script>
(function(){"use strict";const b=document.getElementById("esa-print-summary");if(!b)return;b.hidden=false;b.addEventListener("click",()=>window.print());})();
</script>
