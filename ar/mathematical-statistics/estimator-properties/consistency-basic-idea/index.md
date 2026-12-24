---
layout: default
title: "الاتساق (الفكرة الأساسية)"
description: "تعريف اتساق المقدِّر بالتقارب في الاحتمال، والفرق بينه وبين عدم التحيز، وشرط كافٍ له، ومثال يبيّن أن هذا الشرط ليس لازمًا."
permalink: /ar/mathematical-statistics/estimator-properties/consistency-basic-idea/
lang: ar
sidebar: false
learning_resource: true
translation_pair: consistency-basic-idea
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 4</span>
        <span class="badge">الدرس 3</span>
        <span class="badge">الاتساق</span>
        <span class="badge">العيّنات الكبيرة</span>
      </div>

      <h1>3. الاتساق (الفكرة الأساسية)</h1>
      <p><a href="/mathematical-statistics/estimator-properties/consistency-basic-idea/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        يكون المقدِّر متسقًا إذا تقارب إلى القيمة الحقيقية للمعلمة مع زيادة حجم العيّنة.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/estimator-properties/">العودة إلى الوحدة 4</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        يتعلق الاتساق بالصواب على المدى البعيد.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      تعريف الاتساق بدقة وفهم معناه الحدسي من خلال سلوك العيّنات الكبيرة.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) تعريف غير رسمي</h2>
  </div>

  <div class="card">
    مع زيادة حجم العيّنة \(n\) ينبغي أن يقترب المقدِّر \(\hat{\theta}_n\) من القيمة الحقيقية للمعلمة \(\theta\).
  </div>

  <p class="muted-mini">
    المقصود بكلمة «يقترب» هو الاقتراب في الاحتمال. فقد تعطي عيّنة أكبر بعينها تقديرًا أسوأ.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) التعريف الدقيق (التقارب في الاحتمال)</h2>
  </div>

  <div class="card">
    يكون المقدِّر \(\hat{\theta}_n\) متسقًا إذا تحقق
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\theta}_n \xrightarrow{P} \theta.
    \]</div>
  </div>

  <div class="card">
    أي إن
    <div class="esa-math-ltr" dir="ltr">\[
    \forall \varepsilon > 0,
    \quad
    \Pr\left(|\hat{\theta}_n - \theta| > \varepsilon\right)
    \to 0
    \quad \text{as } n \to \infty.
    \]</div>
  </div>

  <p class="muted-mini">
    يتلاشى احتمال الخطأ الكبير كلما كبرت العيّنة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) مثال: متوسط العيّنة</h2>
  </div>

  <div class="card">
    بحسب قانون الأعداد الكبيرة،
    <div class="esa-math-ltr" dir="ltr">\[
    \bar{X} \xrightarrow{P} \mu.
    \]</div>
  </div>

  <p class="muted-mini">
    للبيانات المستقلة والمتماثلة التوزيع يكفي أن يكون المتوسط منتهيًا. أما بيانات كوشي فلا متوسط لها، ولذلك لا يتسق متوسط العيّنة فيها مع أي قيمة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) التحيز والاتساق خاصيتان مختلفتان</h2>
  </div>

  <div class="grid grid-2">
    <div class="card"><h3>غير متحيز لكنه غير متسق</h3><p style="margin:0;">استخدم المشاهدة الأولى وحدها لتقدير <span dir="ltr" style="white-space:nowrap">μ</span>. هذا المقدِّر غير متحيز، لكن تباينه <span dir="ltr" style="white-space:nowrap">σ²</span> لكل <span dir="ltr" style="white-space:nowrap">n</span>.</p></div>
    <div class="card"><h3>متحيز لكنه متسق</h3><p style="margin:0;">لمقدِّر التباين ذي المقام <span dir="ltr" style="white-space:nowrap">n</span> تحيز مقداره <span dir="ltr" style="white-space:nowrap">−σ²/n</span>، وهو يتلاشى مع زيادة <span dir="ltr" style="white-space:nowrap">n</span>.</p></div>
  </div>

  <p class="muted-mini">
    عدم التحيز عبارة عن قيمة واحدة ثابتة لحجم العيّنة <span dir="ltr" style="white-space:nowrap">n</span>. أما الاتساق فعبارة عن النهاية.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) شرط كافٍ</h2>
  </div>

  <div class="card">
    بتطبيق متباينة ماركوف على مربع الخطأ،
    <div class="esa-math-ltr" dir="ltr">\[
    \Pr(|\hat{\theta}_n-\theta|>\varepsilon)
    \le
    \frac{\text{MSE}(\hat{\theta}_n)}{\varepsilon^2}.
    \]</div>
  </div>

  <p>
    فإذا اقترب التحيز والتباين كلاهما من 0 كان المقدِّر متسقًا.
  </p>

  <p>
    مثال: بيانات طبيعية مع <span dir="ltr" style="white-space:nowrap">σ = 1</span> و<span dir="ltr" style="white-space:nowrap">n = 1,000</span> و<span dir="ltr" style="white-space:nowrap">ε = 0.1</span>. متوسط مربع خطأ متوسط العيّنة 0.001، فالحد الأعلى 0.1. والاحتمال الدقيق 0.0016. هذا الحد تقريبي جدًا، لكنه يقترب من 0.
  </p>

  <p class="muted-mini">
    تلاشي التحيز والتباين شرط كافٍ. ويبيّن القسم التالي أنه ليس شرطًا لازمًا.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) الشرط ليس لازمًا</h2>
  </div>

  <div class="card">
    افترض أن مقدِّرًا يساوي القيمة الحقيقية <span dir="ltr" style="white-space:nowrap">θ</span> باحتمال <span dir="ltr" style="white-space:nowrap">1 − 1/n</span>، ويساوي <span dir="ltr" style="white-space:nowrap">θ + n</span> باحتمال <span dir="ltr" style="white-space:nowrap">1/n</span>.
  </div>

  <div class="card">
    <ul class="bullets">
      <li>احتمال وقوع أي خطأ هو <span dir="ltr" style="white-space:nowrap">1/n</span>، وهو يقترب من 0. إذن المقدِّر <strong>متسق</strong>.</li>
      <li>تحيزه <span dir="ltr" style="white-space:nowrap">n · (1/n) = 1</span> لكل <span dir="ltr" style="white-space:nowrap">n</span>.</li>
      <li>تباينه <span dir="ltr" style="white-space:nowrap">n − 1</span>، وهو يتزايد بلا حد.</li>
    </ul>
  </div>

  <p>
    يقول الاتساق إن الأخطاء الكبيرة تصبح نادرة، ولا يقول إنها تصبح صغيرة. ويتأثر متوسط مربع الخطأ بالأخطاء الضخمة النادرة، ولا يتأثر الاتساق بها.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تعريف الاتساق بدقة</li>
        <li>فهم التقارب في الاحتمال</li>
        <li>التمييز بين عدم التحيز والاتساق</li>
        <li>الاستعداد لمقارنة الكفاءة</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        نقارن الآن المقدِّرات بالتباين ومتوسط مربع الخطأ، ونقدّم مفهوم الكفاءة.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/estimator-properties/efficiency-and-comparing-estimators/">
          تابع إلى الدرس 4 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/estimator-properties/unbiasedness-and-bias-correction/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 2: عدم التحيز وتصحيح التحيز
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
