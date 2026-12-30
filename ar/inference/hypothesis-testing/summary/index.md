---
layout: default
title: "اختبار الفرضيات: ملخص للطباعة"
description: "ثمانية اختبارات شائعة في ملخص قصير للطباعة: أي اختبار تختار، والصيغة والشروط ومثال مدقَّق، مع القيمة الاحتمالية والأخطاء والقوة وعبارات التقارير."
permalink: /ar/inference/hypothesis-testing/summary/
lang: ar
sidebar: false
learning_resource: true
translation_pair: hypothesis-testing-summary
math: true
---
<style>
#esa-print-summary[hidden]{display:none}
.esa-ht-cards .card{min-width:0}
.esa-ht-table :is(th,td){text-align:center!important}
@media print{@page{size:A4;margin:11mm 12mm}.esa-lesson-toc,noscript{display:none!important}.hero-card{padding:6px 12px!important}main{font-size:9.5pt!important;line-height:1.35!important}.lead{font-size:10pt!important}.esa-ht-table :is(th,td){padding:2px 6px!important}main li{margin:0!important}.esa-ht-cards{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.esa-ht-cards .card{break-inside:avoid;padding:8px!important}.esa-ht-cards .esa-math-ltr{overflow:visible!important}.lesson-nav,.badge-row{display:none!important}main p,main ul,main h2,main h3{margin-top:.35em!important;margin-bottom:.35em!important}main section{padding:0!important;margin:0 0 .6em!important}}
</style>
<section class="hero hero-lesson">
  <div class="hero-card">
    <div class="badge-row"><span class="badge">الاستدلال</span><span class="badge">الوحدة 3</span><span class="badge">ملخص</span></div>
    <h1>اختبار الفرضيات: ملخص</h1>
    <p><a href="/inference/hypothesis-testing/summary/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">ثمانية اختبارات مع صيغها وشروطها ومثال مدقَّق لكل منها. للمراجعة بعد الدروس أو للطباعة.</p>
    <div class="hero-actions">
      <button type="button" class="btn" id="esa-print-summary" hidden>اطبع هذا الملخص</button>
      <a class="btn btn-outline" href="/ar/inference/hypothesis-testing/">جميع دروس هذه الوحدة</a>
    </div>
    <noscript><p class="muted-mini">للطباعة استخدم أمر الطباعة في المتصفح.</p></noscript>
  </div>
</section>

<section class="section">
  <h2>الاختبار في خمس خطوات</h2>
<ol class="bullets">
  <li>صُغ <span dir="ltr" style="white-space:nowrap">H₀</span> و<span dir="ltr" style="white-space:nowrap">H₁</span> عن معلمة، قبل النظر في البيانات. انظر <a href="/ar/inference/hypothesis-testing/null-and-alternative/">الدرس</a>.</li>
  <li>اختر مستوى الدلالة α والاختبار. واستخدم اختبارًا ثنائي الطرف ما لم يكن الاتجاه المعاكس خارج الاهتمام.</li>
  <li>افحص الشروط، وأولها الاستقلال.</li>
  <li>احسب إحصائية الاختبار والقيمة الاحتمالية.</li>
  <li>قارن p مع α. واذكر أيضًا التقدير وفترة ثقته.</li>
</ol>
</section>

<section class="section">
  <h2>أي اختبار أختار؟</h2>
<p>جميع القيم الاحتمالية أدناه ثنائية الطرف، أو للطرف الأعلى في حالتي χ² وF.</p>
<div class="grid grid-2 esa-ht-cards">
  <div class="card">
    <h3><a href="/ar/inference/classical-tests/one-sample-z-test-for-mean/">متوسط واحد، σ معلوم</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ z = \frac{\bar x-\mu_0}{\sigma/\sqrt n} \]</div>
    <p><strong>الشروط:</strong> مشاهدات مستقلة؛ ومجتمع طبيعي أو عيّنة كبيرة. ونادرًا ما يكون σ معلومًا في التطبيق.</p>
    <p><strong>مثال:</strong> <span dir="ltr" style="white-space:nowrap">x̄ = 492</span>، <span dir="ltr" style="white-space:nowrap">μ₀ = 500</span>، <span dir="ltr" style="white-space:nowrap">σ = 20</span>، <span dir="ltr" style="white-space:nowrap">n = 100</span>: ‏<span dir="ltr" style="white-space:nowrap">z = −4.00</span>، <span dir="ltr" style="white-space:nowrap">p = 0.00006</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/classical-tests/one-sample-t-test-for-mean/">متوسط واحد، σ مجهول</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ t = \frac{\bar x-\mu_0}{s/\sqrt n},\quad df=n-1 \]</div>
    <p><strong>الشروط:</strong> الشروط نفسها. وتحتاج العيّنات الصغيرة إلى مجتمع قريب من الطبيعي.</p>
    <p><strong>مثال:</strong> <span dir="ltr" style="white-space:nowrap">x̄ = 18</span>، <span dir="ltr" style="white-space:nowrap">μ₀ = 20</span>، <span dir="ltr" style="white-space:nowrap">s = 4</span>، <span dir="ltr" style="white-space:nowrap">n = 25</span>: ‏<span dir="ltr" style="white-space:nowrap">t = −2.50</span>، <span dir="ltr" style="white-space:nowrap">df = 24</span>، <span dir="ltr" style="white-space:nowrap">p = 0.020</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/classical-tests/paired-t-test/">متوسط الفروق، بيانات مزدوجة</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ t = \frac{\bar d}{s_d/\sqrt n},\quad df=n-1 \]</div>
    <p><strong>الشروط:</strong> أزواج مستقلة؛ وفروق قريبة من الطبيعي، أو أزواج كثيرة. وn هو عدد الأزواج.</p>
    <p><strong>مثال:</strong> الفروق 5 و4 و5 و3 و4: المتوسط 4.2، <span dir="ltr" style="white-space:nowrap">t = 11.22</span>، <span dir="ltr" style="white-space:nowrap">df = 4</span>، <span dir="ltr" style="white-space:nowrap">p = 0.0004</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/classical-tests/two-sample-t-test-independent/">متوسطان، مجموعتان مستقلتان</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ t = \frac{\bar x_1-\bar x_2}{\sqrt{s_1^2/n_1+s_2^2/n_2}} \]</div>
    <p><strong>الشروط:</strong> مجموعتان مستقلتان ومشاهدات مستقلة؛ وكل مجموعة قريبة من الطبيعي أو كبيرة. هذا اختبار ويلش: لا يحتاج إلى تساوي التباينين، ويحسب البرنامج درجات حريته.</p>
    <p><strong>مثال:</strong> المتوسطان 82 و76، والانحرافان المعياريان 10 و12، و25 في كل مجموعة: ‏<span dir="ltr" style="white-space:nowrap">t = 1.92</span>، <span dir="ltr" style="white-space:nowrap">df = 46.5</span>، <span dir="ltr" style="white-space:nowrap">p = 0.061</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/classical-tests/one-proportion-z-test/">نسبة واحدة</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ z = \frac{\hat p-p_0}{\sqrt{p_0(1-p_0)/n}} \]</div>
    <p><strong>الشروط:</strong> مشاهدات مستقلة من نوع نعم/لا؛ وكل من <span dir="ltr" style="white-space:nowrap">n·p₀</span> و<span dir="ltr" style="white-space:nowrap">n·(1 − p₀)</span> لا يقل عن 10 كقاعدة عملية. ومع التكرارات الصغيرة استخدم اختبار ذي الحدين الدقيق.</p>
    <p><strong>مثال:</strong> 120 من 200، <span dir="ltr" style="white-space:nowrap">p₀ = 0.50</span>: ‏<span dir="ltr" style="white-space:nowrap">z = 2.83</span>، <span dir="ltr" style="white-space:nowrap">p = 0.0047</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/classical-tests/two-proportion-z-test/">نسبتان</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ z = \frac{\hat p_1-\hat p_2}{\sqrt{\hat p(1-\hat p)(1/n_1+1/n_2)}} \]</div>
    <p><strong>الشروط:</strong> مجموعتان مستقلتان؛ ونجاحات وإخفاقات كافية في كل مجموعة. وp̂ هي النسبة في المجموعتين معًا.</p>
    <p><strong>مثال:</strong> 120 من 200 و90 من 200: ‏<span dir="ltr" style="white-space:nowrap">z = 3.00</span>، <span dir="ltr" style="white-space:nowrap">p = 0.0027</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/classical-tests/chi-square-independence-test/">متغيران فئويان</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \chi^2=\sum\frac{(O-E)^2}{E},\quad df=(r-1)(c-1) \]</div>
    <p><strong>الشروط:</strong> مشاهدات مستقلة تُعد كل منها مرة واحدة؛ وتكرارات متوقعة لا تقل عن 5 كقاعدة عملية. وللجداول الصغيرة من نوع <span dir="ltr" style="white-space:nowrap">2 × 2</span> استخدم اختبار فيشر الدقيق.</p>
    <p><strong>مثال:</strong> الصفان 40 و60، ثم 70 و30: ‏<span dir="ltr" style="white-space:nowrap">χ² = 18.18</span>، <span dir="ltr" style="white-space:nowrap">df = 1</span>، <span dir="ltr" style="white-space:nowrap">p = 0.00002</span>.</p>
  </div>
  <div class="card">
    <h3><a href="/ar/inference/classical-tests/one-way-anova-f-test/">ثلاثة متوسطات أو أكثر</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ F=\frac{SS_B/(k-1)}{SS_W/(N-k)} \]</div>
    <p><strong>الشروط:</strong> مجموعات مستقلة ومشاهدات مستقلة؛ ومجموعات قريبة من الطبيعي بتباينات متساوية. ومع تباينات غير متساوية استخدم تحليل التباين لويلش.</p>
    <p><strong>مثال:</strong> <span dir="ltr" style="white-space:nowrap">{4, 5, 6}</span> و<span dir="ltr" style="white-space:nowrap">{5, 6, 7}</span> و<span dir="ltr" style="white-space:nowrap">{8, 9, 10}</span>: ‏<span dir="ltr" style="white-space:nowrap">F = 13.00</span>، <span dir="ltr" style="white-space:nowrap">df = 2</span> و6، <span dir="ltr" style="white-space:nowrap">p = 0.0066</span>.</p>
  </div>
</div>
<p>لست متأكدًا؟ استخدم <a href="/ar/inference/classical-tests/decision-framework-and-assumptions/">إطار اتخاذ القرار</a>.</p>
</section>

<section class="section">
  <h2>ماذا تقول القيمة الاحتمالية؟</h2>
<ul class="bullets">
  <li>صحيح: لو كانت <span dir="ltr" style="white-space:nowrap">H₀</span> والنموذج صحيحين، فإن p هي احتمال نتيجة لا تقل تطرفًا عن النتيجة المشاهدة.</li>
  <li>خطأ: «p هي احتمال أن تكون <span dir="ltr" style="white-space:nowrap">H₀</span> صحيحة».</li>
  <li>خطأ: «<span dir="ltr" style="white-space:nowrap">p &gt; 0.05</span> تبيّن أنه لا يوجد أثر». فقد تكون الدراسة أصغر من أن تكتشفه.</li>
  <li>خطأ: «كلما صغرت p كبر الأثر». فهي تعتمد أيضًا على حجم العيّنة.</li>
</ul>
<p>المزيد في <a href="/ar/inference/hypothesis-testing/p-value-meaning/">معنى القيمة الاحتمالية</a>.</p>
</section>

<section class="section">
  <h2>الأخطاء والقوة</h2>
<div class="table-wrap"><table class="esa-ht-table" style="display:table;min-width:0;white-space:normal"><caption>القرارات والأخطاء والقوة</caption><thead><tr><th scope="col">القرار</th><th scope="col"><span dir="ltr" style="white-space:nowrap">H₀</span> صحيحة</th><th scope="col"><span dir="ltr" style="white-space:nowrap">H₀</span> خاطئة</th></tr></thead><tbody><tr><th scope="row">رفض <span dir="ltr" style="white-space:nowrap">H₀</span></th><td>خطأ من النوع الأول، احتماله α</td><td>قرار صحيح، احتماله <span dir="ltr" style="white-space:nowrap">1 − β</span> (القوة)</td></tr><tr><th scope="row">عدم رفض <span dir="ltr" style="white-space:nowrap">H₀</span></th><td>قرار صحيح، احتماله <span dir="ltr" style="white-space:nowrap">1 − α</span></td><td>خطأ من النوع الثاني، احتماله β</td></tr></tbody></table></div>
<ul class="bullets">
  <li>تزداد القوة مع أثر حقيقي أكبر وعيّنة أكبر وتشتت أقل وα أكبر.</li>
  <li>تخص القوة أثرًا مفترضًا. احسبها قبل الدراسة، لا من الأثر المشاهد.</li>
  <li>اختبارات كثيرة: تزداد فرصة النتيجة الإيجابية الكاذبة. فمع 20 اختبارًا مستقلًا لفرضيات صفرية صحيحة عند <span dir="ltr" style="white-space:nowrap">α = 0.05</span> تبلغ 64%.</li>
</ul>
<p>انظر <a href="/ar/inference/hypothesis-testing/type1-type2-errors/">أخطاء النوع الأول والنوع الثاني</a> و<a href="/ar/inference/hypothesis-testing/power-and-effect-size/">قوة الاختبار وحجم الأثر</a>.</p>
</section>

<section class="section">
  <h2>كيف تكتب نتيجة الاختبار؟</h2>
<ul class="bullets">
  <li>اذكر التقدير والفترة والإحصائية ودرجات حريتها والقيمة الاحتمالية الدقيقة.</li>
  <li>مثال: «كان متوسط الفرق 6.0 نقاط (فترة ثقة 95% من <span dir="ltr" style="white-space:nowrap">−0.3</span> إلى 12.3؛ اختبار ويلش: <span dir="ltr" style="white-space:nowrap">t = 1.92</span>، <span dir="ltr" style="white-space:nowrap">df = 46.5</span>، <span dir="ltr" style="white-space:nowrap">p = 0.061</span>)».</li>
  <li>اكتب «لا تُظهر البيانات فرقًا واضحًا»، لا «لا يوجد فرق».</li>
  <li>بيّن هل للأثر أهمية عملية. فالقيمة الاحتمالية الصغيرة لا تبيّن ذلك.</li>
</ul>
<p>انظر <a href="/ar/inference/hypothesis-testing/practical-significance/">الأهمية العملية</a>.</p>
</section>

<section class="section">
  <h2>متى لا تكفي هذه الاختبارات؟</h2>
<ul class="bullets">
  <li>مشاهدات غير مستقلة (عناقيد أو قياسات متكررة أو سلاسل زمنية): تكون القيمة الاحتمالية خاطئة، وأصغر مما ينبغي في الغالب.</li>
  <li>عيّنة متحيزة: لا يصححها أي اختبار.</li>
  <li>فرضيات اختيرت بعد النظر في البيانات: تفقد القيمة الاحتمالية معناها.</li>
</ul>
</section>

<section class="section section-slim">
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/inference/hypothesis-testing/">→ جميع دروس هذه الوحدة</a>
    <a class="btn" href="/ar/inference/classical-tests/">الوحدة التالية: الاختبارات الكلاسيكية ←</a>
  </div>
</section>

<script>
(function(){"use strict";const b=document.getElementById("esa-print-summary");if(!b)return;b.hidden=false;b.addEventListener("click",()=>window.print());})();
</script>
