---
layout: default
title: "طريقة دلتا"
seo_title: "طريقة دلتا في الإحصاء الرياضي"
description: "تقريب توزيع تحويلات المقدِّرات بنشر تايلور: النتيجة وشروطها، ومثال لوغاريتم النسبة، وحالة المشتقة الصفرية، مع مستكشف تفاعلي للتباين."
permalink: /ar/mathematical-statistics/asymptotic-theory/delta-method/
lang: ar
sidebar: false
learning_resource: true
translation_pair: delta-method
math: true
---
<style>
  #esa-crlb-lab, #esa-delta-lab {max-width:100%;min-width:0;overflow-wrap:anywhere}
  @media (max-width:760px) {
    /* Keep long existing TeX formulas within independently scrollable sections,
       rather than allowing a wide formula to expand the entire document. */
    main.container > section.section,
    main.container > section.hero {max-width:100%;min-width:0;overflow-x:auto}
    main.container .content-narrow,
    main.container .hero-card,
    main.container .callout,
    main.container .card {max-width:100%;min-width:0;overflow-wrap:anywhere}
    main.container .card,
    main.container .esa-math-ltr {overflow-x:auto}
  }
</style>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 6</span> <span class="badge">الدرس 5</span> <span class="badge">طريقة دلتا</span> <span class="badge">التحويلات</span>
      </div>

      <h1>5. طريقة دلتا</h1>
      <p><a href="/mathematical-statistics/asymptotic-theory/delta-method/" lang="en" dir="ltr">English version</a></p>
{% include lab-noscript.html %}

      <p class="lead">
        تقرّب طريقة دلتا توزيع دوال المقدِّرات باستخدام نشر تايلور والتقارب الطبيعي.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/asymptotic-theory/">العودة إلى الوحدة 6</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        تُستخدم هذه الطريقة على نطاق واسع لإيجاد التباين التقريبي للمقدِّرات المحوَّلة.
      </p>

    </div>
  </div>
</section>

<section class="section">
<div class="section-head">
<h2>الهدف التعليمي</h2>
<p>
فهم كيف يمكن استخدام نشر تايلور لتقريب توزيع دوال المقدِّرات ذات التوزيع الطبيعي التقاربي.
</p>
</div>
</section>

<section class="section">
<div class="section-head">
<h2>1) الفكرة الأساسية</h2>
</div>

<div class="card">

لنفترض أن مقدِّرًا يحقق

<div class="esa-math-ltr" dir="ltr">\[
\sqrt{n}(\hat{\theta}-\theta)
\xrightarrow{d}
N(0,\sigma^2).
\]</div>

</div>

<p>
كثيرًا ما نريد توزيع مقدِّر محوَّل \(g(\hat{\theta})\).
</p>

<div class="card">

تقرّب طريقة دلتا هذا التوزيع بنشر تايلور من الرتبة الأولى.
</div>

</section>

<section class="section">
<div class="section-head">
<h2>2) تقريب تايلور من الرتبة الأولى</h2>
</div>

<div class="card">

لدالة قابلة للاشتقاق \(g(\theta)\)،

<div class="esa-math-ltr" dir="ltr">\[
g(\hat{\theta})
\approx
g(\theta)
+
g'(\theta)(\hat{\theta}-\theta).
\]</div>

</div>

<p>
يتيح هذا التقريب الخطي اشتقاق التوزيع التقاربي بسهولة.
</p>

</section>

<section class="section">
<div class="section-head">
<h2>3) نتيجة طريقة دلتا</h2>
</div>

<div class="card">

إذا كانت \(g\) قابلة للاشتقاق عند \(\theta\) وكان \(g'(\theta)\neq 0\)، وكان

<div class="esa-math-ltr" dir="ltr">\[
\sqrt{n}(\hat{\theta}-\theta)
\xrightarrow{d}
N(0,\sigma^2)
\]</div>

فإن

<div class="esa-math-ltr" dir="ltr">\[
\sqrt{n}(g(\hat{\theta})-g(\theta))
\xrightarrow{d}
N(0,[g'(\theta)]^2\sigma^2).
\]</div>

</div>

<p class="muted-mini">
يُضرب تباين النهاية في مربع المشتقة.
</p>

</section>

<section class="section">
<div class="section-head">
<h2>4) التفسير</h2>
</div>

<div class="grid grid-2">

<div class="card">
<h3>أثر التحويل</h3>
<p style="margin:0;">
يغيّر التحويل تباين المقدِّر، حتى لو كان خطيًا: فتباين <span dir="ltr" style="white-space:nowrap">2θ̂</span> أربعة أمثال تباين <span dir="ltr" style="white-space:nowrap">θ̂</span>. وفي الدوال غير الخطية يتوقف العامل على θ.
</p>
</div>

<div class="card">
<h3>دور المشتقة</h3>
<p style="margin:0;">
تقيس المشتقة \(g'(\theta)\) الحساسية لتغير المعلمة.
</p>
</div>

<div class="card">
<h3>الاستدلال التقريبي</h3>
<p style="margin:0;">
تستخدم فترات الثقة للمعلمات المحوَّلة هذه النتيجة.
</p>
</div>

<div class="card">
<h3>شروط التطبيق</h3>
<p style="margin:0;">
تحتاج الطريقة إلى مقدِّر توزيعه طبيعي تقاربيًا، وإلى دالة قابلة للاشتقاق عند القيمة الحقيقية ومشتقتها غير صفرية.
</p>
</div>

</div>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) مثال: لوغاريتم النسبة</h2>
  </div>

  <div class="card">
    لنسبة العيّنة المحسوبة من n مشاهدة تتبع <span dir="ltr" style="white-space:nowrap">Bernoulli(p)</span> حيث <span dir="ltr" style="white-space:nowrap">0 &lt; p &lt; 1</span>،
    <div class="esa-math-ltr" dir="ltr">\[
    \sqrt{n}(\hat{p}-p) \xrightarrow{d} N(0,\,p(1-p)).
    \]</div>
    لنأخذ <span dir="ltr" style="white-space:nowrap">g(p) = log(p)</span>، فيكون <span dir="ltr" style="white-space:nowrap">g′(p) = 1/p</span>. وتعطي طريقة دلتا
    <div class="esa-math-ltr" dir="ltr">\[
    \sqrt{n}(\log\hat{p}-\log p) \xrightarrow{d} N\!\left(0,\,\frac{1-p}{p}\right).
    \]</div>
  </div>

  <p>
    وعندما يكون n كبيرًا يؤدي ذلك إلى الخطأ المعياري المعتاد
  </p>

  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \operatorname{SE}(\log\hat{p}) \approx \sqrt{\frac{1-p}{np}}.
    \]</div>
    عند <span dir="ltr" style="white-space:nowrap">p = 0.3</span> و<span dir="ltr" style="white-space:nowrap">n = 100</span> يساوي <span dir="ltr" style="white-space:nowrap">√(0.7/30) = 0.153</span>.
  </div>

  <div class="card">
    <strong>ليس هذا التباين الدقيق للمقدار <span dir="ltr" style="white-space:nowrap">log p̂</span>.</strong> فباحتمال <span dir="ltr" style="white-space:nowrap">(1 − p)ⁿ</span> تكون جميع المشاهدات 0، وعندئذ يساوي <span dir="ltr" style="white-space:nowrap">log p̂</span> سالب اللانهاية. ولذلك لا يوجد للمقدار <span dir="ltr" style="white-space:nowrap">log p̂</span> تباين منتهٍ لأي n. والصيغة هي تباين التوزيع الطبيعي النهائي مقسومًا على n. وعند <span dir="ltr" style="white-space:nowrap">p = 0.1</span> و<span dir="ltr" style="white-space:nowrap">n = 20</span> يبلغ احتمال <span dir="ltr" style="white-space:nowrap">p̂ = 0</span> نحو 12.2%، ولا ينبغي استخدام التقريب.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) عندما تكون المشتقة صفرًا</h2>
  </div>

  <div class="card">
    إذا كان <span dir="ltr" style="white-space:nowrap">g′(θ) = 0</span> اختفى حد الرتبة الأولى ولم يعد <span dir="ltr" style="white-space:nowrap">√n</span> المقياس الصحيح. وإذا كانت <span dir="ltr" style="white-space:nowrap">g″(θ)</span> موجودة وغير صفرية فإن
    <div class="esa-math-ltr" dir="ltr">\[
    n\,(g(\hat{\theta})-g(\theta)) \xrightarrow{d} \frac{\sigma^2 g''(\theta)}{2}\,\chi^2_1.
    \]</div>
  </div>

  <p>
    للدالة <span dir="ltr" style="white-space:nowrap">g(x) = x²</span> عند <span dir="ltr" style="white-space:nowrap">θ = 0</span> تكون النهاية <span dir="ltr" style="white-space:nowrap">σ²χ²₁</span>، وتباينها 2σ⁴. ويتفق هذا مع التباين الدقيق 2v² في المستكشف أدناه، لأن <span dir="ltr" style="white-space:nowrap">v = σ²/n</span>.
  </p>
</section>

<section class="section" aria-labelledby="esa-delta-title">
<div class="content-narrow">
<div class="concept-box" id="esa-delta-lab" data-locale="ar" style="max-width:100%;min-width:0;overflow-x:clip;overflow-wrap:anywhere">
<h2 id="esa-delta-title">مستكشف تفاعلي لطريقة دلتا: قيم مرجعية دقيقة من التوزيع الطبيعي</h2>
<p>لنفترض قياسات مستقلة تحقق \(X_i\sim N(\theta,\sigma^2)\) حيث \(\sigma\) معلوم وموجب. لمتوسط العيّنة التوزيع <strong>الدقيق</strong> \(\bar X\sim N(\theta,v)\) حيث \(v=\sigma^2/n\). اختر تحويلًا \(g\)، ثم قارن تقريب دلتا من الرتبة الأولى \([g'(\theta)]^2v\) مع <strong>التباين الدقيق لعيّنة محدودة</strong> للمقدار \(g(\bar X)\). هذه النتائج مشتقة جبريًا وليست مقدَّرة بالمحاكاة.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:1rem;align-items:end">
<label for="esa-delta-theta">متوسط التوزيع الطبيعي θ (من <span dir="ltr" style="white-space:nowrap">−2</span> إلى 2)
<input id="esa-delta-theta" type="number" dir="ltr" value="0" min="-2" max="2" step="0.1" inputmode="decimal" style="display:block;width:100%;min-width:0"></label>
<label for="esa-delta-sigma">الانحراف المعياري للتوزيع الطبيعي σ (من 0.1 إلى 2)
<input id="esa-delta-sigma" type="number" dir="ltr" value="1" min="0.1" max="2" step="0.1" inputmode="decimal" style="display:block;width:100%;min-width:0"></label>
<label for="esa-delta-n">حجم العيّنة n <span dir="ltr" style="white-space:nowrap">(2–500)</span>
<input id="esa-delta-n" type="number" dir="ltr" value="20" min="2" max="500" step="1" inputmode="numeric" style="display:block;width:100%;min-width:0"></label>
<label for="esa-delta-transform">التحويل <span dir="ltr" style="white-space:nowrap">g(x)</span>
<select id="esa-delta-transform" style="display:block;width:100%;min-width:0">
<option value="identity">المطابقة: g(x) = x</option>
<option value="square" selected>التربيع: g(x) = x²</option>
<option value="exponential">الأسية: g(x) = exp(x)</option>
</select></label>
</div>
<div style="display:flex;gap:.6rem;flex-wrap:wrap;margin:1rem 0">
<button class="btn" id="esa-delta-run" type="button">قارن التباينين</button>
<button class="btn btn-outline" id="esa-delta-reset" type="button">إعادة المثال</button>
</div>
<p id="esa-delta-status" role="status" aria-live="polite"></p>
<dl style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,175px),1fr));gap:.7rem">
<div><dt><span dir="ltr">Var(X̄) = σ²/n</span></dt><dd dir="ltr" style="text-align:right" id="esa-delta-variance-input">—</dd></div>
<div><dt>المشتقة <span dir="ltr" style="white-space:nowrap">g′(θ)</span></dt><dd dir="ltr" style="text-align:right" id="esa-delta-derivative">—</dd></div>
<div><dt>تباين طريقة دلتا</dt><dd dir="ltr" style="text-align:right" id="esa-delta-approx">—</dd></div>
<div><dt>التباين الدقيق لعيّنة محدودة</dt><dd dir="ltr" style="text-align:right" id="esa-delta-exact">—</dd></div>
<div><dt>الدقيق ناقص التقريبي</dt><dd dir="ltr" style="text-align:right" id="esa-delta-difference">—</dd></div>
<div><dt>التقريبي ÷ الدقيق</dt><dd dir="ltr" style="text-align:right" id="esa-delta-relative">—</dd></div>
</dl>
<h3>مرجع رياضي دقيق</h3>
<div class="esa-math-ltr" dir="ltr" role="region" aria-label="التباينات الدقيقة لتحويلات المتغير الطبيعي" tabindex="0" style="max-width:100%;overflow-x:auto">
\[
v=\frac{\sigma^2}{n},\quad
\operatorname{Var}(\bar X)=v,\quad
\operatorname{Var}(\bar X^{2})=4\theta^2v+2v^2.
\]
\[
\operatorname{Var}(e^{\bar X})=
e^{2\theta+v}(e^v-1).
\]
\[
\operatorname{Var}_{\text{delta}}[g(\bar X)]=[g'(\theta)]^2v.
\]
</div>
<p><strong>حالة حدية مهمة:</strong> للدالة \(g(x)=x^2\) عند \(\theta=0\) يكون \(g'(\theta)=0\). ويعطي تقريب الرتبة الأولى صفرًا، لكن التباين الدقيق \(2v^2>0\). ولا تناقض في ذلك: فحد الرتبة الأولى يختفي، ونحتاج إلى حجة من الرتبة الثانية.</p>
<p><strong>مثال مرجعي مستقل:</strong> عند \(\theta=0\) و\(\sigma=1\) و\(n=20\) يكون \(v=0.05\). للدالة \(g(x)=x^2\) يساوي تباين الرتبة الأولى \(0\) ويساوي التباين الدقيق \(0.005\). وللدالة \(g(x)=e^x\) يساوي تقريب الرتبة الأولى \(0.05\)، بينما يساوي التباين الدقيق نحو \(0.0538998217\).</p>
<p><strong>النطاق:</strong> تعتمد هذه القيم المرجعية الدقيقة على نموذج طبيعي لمشاهدات مستقلة ومتماثلة التوزيع مع \(\theta,\sigma\) ثابتين. وهي توضح التقريب، ولا تثبت مقدار دقة طريقة دلتا لتوزيعات أو تحويلات أخرى أو لعيّنات صغيرة.</p>
</div></div></section>

<section class="section section-slim">

<div class="callout">
<div class="callout-copy">

<h2>حصيلة هذا الدرس</h2>

<ul class="bullets">
<li>فهم الغرض من طريقة دلتا</li>
<li>استخدام نشر تايلور في التقريب</li>
<li>حساب التباين التقريبي للمقدِّرات المحوَّلة</li>
<li>الاستعداد للاستدلال على المعلمات غير الخطية</li>
</ul>

</div>
</div>

</section>

<section class="section section-slim">

<div class="callout">

<div class="callout-copy">

<h2>الوحدة التالية</h2>

<p style="margin:0;">
ننتقل الآن إلى ما بعد الإمكان الأعظم، وندرس استراتيجيات تقدير بديلة تُستخدم في النمذجة الإحصائية.
</p>

<div class="pill-row" style="margin-top:1rem;">
<a class="btn" href="/ar/mathematical-statistics/alternative-estimation-methods/">
          تابع إلى الوحدة 7: طرق تقدير بديلة ←
        </a>
</div>

</div>

<div class="callout-side">

<div class="mini" style="border-left:4px solid #1a73e8;padding-left:12px;">

<div class="mini-title" style="color:#1a73e8;">
الدرس السابق
</div>

<div class="mini-body">
<a href="/ar/mathematical-statistics/asymptotic-theory/slutsky-theorem-and-continuous-mapping/" style="color:#1a73e8;text-decoration:underline;">
            الدرس 4: نظرية سلوتسكي والدالة المستمرة
          </a>
</div>

</div>

</div>

</div>

</section>
<script src="/js/delta-method-normal-explorer.js" defer></script>
