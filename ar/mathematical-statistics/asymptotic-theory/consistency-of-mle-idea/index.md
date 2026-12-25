---
layout: default
title: "اتساق مقدِّر الإمكان الأعظم (الفكرة)"
description: "لماذا يتقارب مقدِّر الإمكان الأعظم إلى المعلمة الحقيقية بشروط الانتظام، وما الشروط اللازمة، ومثال نيمان–سكوت الذي يفشل فيه الاتساق."
permalink: /ar/mathematical-statistics/asymptotic-theory/consistency-of-mle-idea/
lang: ar
sidebar: false
learning_resource: true
translation_pair: consistency-of-mle-idea
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 6</span> <span class="badge">الدرس 2</span> <span class="badge">الاتساق</span> <span class="badge">الإمكان الأعظم</span>
      </div>

      <h1>2. اتساق مقدِّر الإمكان الأعظم</h1>
      <p><a href="/mathematical-statistics/asymptotic-theory/consistency-of-mle-idea/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        يقترب المقدِّر المتسق من القيمة الحقيقية للمعلمة كلما كبر حجم العيّنة.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/asymptotic-theory/">العودة إلى الوحدة 6</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        بشروط الانتظام يكون مقدِّر الإمكان الأعظم متسقًا.
      </p>

    </div>
  </div>
</section>

<section class="section">
<div class="section-head">
<h2>الهدف التعليمي</h2>
<p>
فهم لماذا يميل تعظيم الإمكان إلى الوصول إلى المعلمة الحقيقية عندما يصبح حجم العيّنة كبيرًا.
</p>
</div>
</section>

<section class="section">
<div class="section-head">
<h2>1) تعريف الاتساق</h2>
</div>

<div class="card">

يكون المقدِّر \(\hat{\theta}_n\) متسقًا للمعلمة \(\theta\) إذا كان

<div class="esa-math-ltr" dir="ltr">\[
\hat{\theta}_n \xrightarrow{p} \theta.
\]</div>

</div>

<p style="margin-top:.75rem;">
أي إن المقدِّر يتقارب في الاحتمال إلى المعلمة الحقيقية.
</p>

<p class="muted-mini">
تؤدي العيّنات الكبيرة إلى تقديرات أدق فأدق.
</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) لماذا يحدد الإمكان المعلمة الحقيقية؟</h2>
  </div>

  <div class="card">
    لتكن θ₀ القيمة الحقيقية، ولنأخذ التوقعات عندها. إن لوغاريتم الإمكان المتوقع
    <div class="esa-math-ltr" dir="ltr">\[
    M(\theta) = E_{\theta_0}[\log f(X;\theta)]
    \]</div>
    يبلغ قيمته العظمى عند θ₀.
  </div>

  <div class="card">
    والسبب متباينة ينسن، لأن اللوغاريتم دالة مقعّرة:
    <div class="esa-math-ltr" dir="ltr">\[
    M(\theta)-M(\theta_0)
    \le
    \log E_{\theta_0}\!\left[\frac{f(X;\theta)}{f(X;\theta_0)}\right]
    \le 0.
    \]</div>
  </div>

  <p>
    ولا تتحقق المساواة إلا إذا أعطت قيمتا المعلمة التوزيع نفسه. ولذلك تكون θ₀ القيمة المعظِّمة <strong>الوحيدة</strong> عندما يكون النموذج <a href="/ar/mathematical-statistics/statistical-models/parameter-space-and-identifiability/">قابلًا للتحديد</a>.
  </p>

  <p class="muted-mini">
    والفرق <span dir="ltr" style="white-space:nowrap">M(θ₀) − M(θ)</span> هو تباعد كولباك–لايبلر.
  </p>
</section>

<section class="section">
<div class="section-head">
<h2>3) دور قانون الأعداد الكبيرة</h2>
</div>

<div class="card">

لوغاريتم الإمكان للعيّنة هو

<div class="esa-math-ltr" dir="ltr">\[
\ell_n(\theta)
=
\sum_{i=1}^{n} \log f(X_i;\theta).
\]</div>

</div>

<div class="card">

ولكل θ ثابتة يعطي قانون الأعداد الكبيرة

<div class="esa-math-ltr" dir="ltr">\[
\frac{1}{n}\ell_n(\theta)
\xrightarrow{p}
M(\theta).
\]</div>

</div>

<p class="muted-mini">
يقترب لوغاريتم الإمكان المحسوب من العيّنة من قيمته المتوقعة.
</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) لماذا يتقارب مقدِّر الإمكان الأعظم، وماذا يلزم أيضًا؟</h2>
  </div>

  <p>
    يقترب منحنى العيّنة من M، وتقع قمة M عند القيمة الحقيقية. ومن المغري أن نستنتج أن قمة منحنى العيّنة لا بد أن تقترب من θ₀. لكن التقارب عند كل θ على حدة لا يكفي لذلك: فقد تبقى للمنحنى قمة عالية في موضع آخر يتحرك مع n.
  </p>

  <div class="grid grid-2">
    <div class="card"><h3>قابلية التحديد</h3><p style="margin:0;">تعطي قيم المعلمة المختلفة توزيعات مختلفة.</p></div>
    <div class="card"><h3>التقارب المنتظم</h3><p style="margin:0;">تؤول أكبر فجوة بين منحنى العيّنة وM على جميع قيم θ إلى الصفر. ويكفي لذلك فضاء معلمات متراص، ولوغاريتم كثافة متصل، وحد قابل للتكامل عليه.</p></div>
    <div class="card"><h3>قيمة عظمى منفصلة</h3><p style="margin:0;">بعيدًا عن θ₀ تبقى M أدنى من قيمتها العظمى بفارق واضح.</p></div>
    <div class="card"><h3>عدد ثابت من المعلمات</h3><p style="margin:0;">لا يزداد عدد المجاهيل مع حجم العيّنة.</p></div>
  </div>

  <p>
    بهذه الشروط يتقارب مقدِّر الإمكان الأعظم في الاحتمال إلى θ₀. وقد برهن فالد <span dir="ltr" style="white-space:nowrap">(1949)</span> الاتساق بشروط أضعف.
  </p>

  <p class="muted-mini">
    <span dir="ltr">Reference: Wald, A. (1949). Note on the consistency of the maximum likelihood estimate. <em>Annals of Mathematical Statistics</em>, 20, 595–601.</span>
  </p>
</section>

<section class="section">
<div class="section-head">
<h2>5) مثال: متوسط التوزيع الطبيعي</h2>
</div>

<div class="card">

إذا كان \(X_i \sim N(\mu,\sigma^2)\) فإن

<div class="esa-math-ltr" dir="ltr">\[
\hat{\mu} = \bar{X}.
\]</div>

</div>

<p>
وبحسب قانون الأعداد الكبيرة،

<div class="esa-math-ltr" dir="ltr">\[
\bar{X} \xrightarrow{p} \mu.
\]</div>

</p>

<p class="muted-mini">
إذن مقدِّر الإمكان الأعظم للمتوسط متسق.
</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) متى لا يكون مقدِّر الإمكان الأعظم متسقًا؟</h2>
  </div>

  <div class="card">
    لنقِس كل شخص من m شخصًا مرتين. للشخص i متوسط خاص به μᵢ، وتشترك جميع القياسات في التباين σ². مقدِّر الإمكان الأعظم للتباين هو
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\sigma}^2
    =
    \frac{1}{4m}\sum_{i=1}^{m}(X_{i1}-X_{i2})^2.
    \]</div>
  </div>

  <div class="card">
    القيمة المتوقعة لكل فرق مربع هي 2σ²، ولذلك
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\sigma}^2 \xrightarrow{p} \frac{\sigma^2}{2}.
    \]</div>
  </div>

  <p>
    لا تفيد زيادة عدد الأشخاص، لأن كل شخص جديد يضيف متوسطًا مجهولًا جديدًا. ويبقى المقدِّر عند نصف التباين الحقيقي. وهنا تصلحه القسمة على 2m بدل 4m.
  </p>

  <p class="muted-mini">
    <span dir="ltr">Reference: Neyman, J., &amp; Scott, E. L. (1948). Consistent estimates based on partially consistent observations. <em>Econometrica</em>, 16(1), 1–32.</span>
  </p>
</section>

<section class="section section-slim">

<div class="callout">
<div class="callout-copy">

<h2>حصيلة هذا الدرس</h2>

<ul class="bullets">
<li>تعريف اتساق المقدِّر</li>
<li>فهم لماذا يكون مقدِّر الإمكان الأعظم متسقًا</li>
<li>معرفة دور قانون الأعداد الكبيرة</li>
<li>الربط بين تعظيم الإمكان والوصول إلى القيمة الحقيقية</li>
</ul>

</div>
</div>

</section>

<!-- Navigation -->

<section class="section section-slim">

<div class="callout">

<div class="callout-copy">

<h2>الدرس التالي</h2>

<p style="margin:0;">
نشتق الآن النتيجة التقاربية المركزية: توزيع مقدِّر الإمكان الأعظم طبيعي تقاربيًا.
</p>

<div class="pill-row" style="margin-top:1rem;">
<a class="btn" href="/ar/mathematical-statistics/asymptotic-theory/asymptotic-normality-of-mle/">
          تابع إلى الدرس 3: التقارب الطبيعي لمقدِّر الإمكان الأعظم ←
        </a>
</div>

</div>

<div class="callout-side">

<div class="mini" style="border-left:4px solid #1a73e8;padding-left:12px;">

<div class="mini-title" style="color:#1a73e8;">
الدرس السابق
</div>

<div class="mini-body">
<a href="/ar/mathematical-statistics/asymptotic-theory/modes-of-convergence-review/" style="color:#1a73e8;text-decoration:underline;">
            الدرس 1: أنماط التقارب
          </a>
</div>

</div>

</div>

</div>

</section>