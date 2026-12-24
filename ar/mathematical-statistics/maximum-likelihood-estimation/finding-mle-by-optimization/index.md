---
layout: default
title: "إيجاد تقدير الإمكان الأعظم بالتعظيم"
description: "إيجاد تقدير الإمكان الأعظم بحل معادلة الإمكان، والتحقق من المشتقة الثانية والحد، ومعالجة النموذج المنتظم، وتتبّع طريقة نيوتن خطوة بخطوة."
permalink: /ar/mathematical-statistics/maximum-likelihood-estimation/finding-mle-by-optimization/
lang: ar
sidebar: false
learning_resource: true
translation_pair: finding-mle-by-optimization
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 3</span>
        <span class="badge">الدرس 2</span>
        <span class="badge">التعظيم</span>
        <span class="badge">معادلات الإمكان</span>
      </div>

      <h1>2. إيجاد تقدير الإمكان الأعظم بالتعظيم</h1>
      <p><a href="/mathematical-statistics/maximum-likelihood-estimation/finding-mle-by-optimization/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        في نماذج كثيرة يحل تقدير الإمكان الأعظم المعادلة «الدرجة = 0». يصح ذلك للقيم العظمى الداخلية، ويجب التحقق من كل حل.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/maximum-likelihood-estimation/">العودة إلى الوحدة 3</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        حُلَّ المعادلة ثم تحقق.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      إيجاد تقديرات الإمكان الأعظم بالمشتقات، والتحقق من أن الحل قيمة عظمى، ومعرفة متى لا تكفي المشتقات.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) معادلة الإمكان</h2>
  </div>

  <p>
    إذا كان <span dir="ltr" style="white-space:nowrap">ℓ</span> قابلًا للاشتقاق ووقعت قيمته العظمى في <strong>داخل</strong> <span dir="ltr" style="white-space:nowrap">Θ</span>، فإن تقدير الإمكان الأعظم يحل معادلة الإمكان
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \ell'(\theta)=0.
    \]</div>
  </div>
  <p>
    المشتقة <span dir="ltr" style="white-space:nowrap">ℓ′</span> هي <a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/score-function/">الدرجة</a>. والمعادلة شرط ضروري للقيمة العظمى الداخلية لكنها غير كافية: فالقيمة الصغرى أو النقطة المستوية تحلها أيضًا، والقيمة العظمى على الحد لا يلزم أن تحلها.
  </p>
  <div class="card">
    <strong>الخطوات.</strong> (1) اكتب <span dir="ltr" style="white-space:nowrap">ℓ(θ)</span>. (2) حُلَّ <span dir="ltr" style="white-space:nowrap">ℓ′(θ) = 0</span>. (3) تحقق من أن الحل هو القيمة العظمى المطلقة، مثلًا بأن تكون <span dir="ltr" style="white-space:nowrap">ℓ″(θ) &lt; 0</span> لكل <span dir="ltr" style="white-space:nowrap">θ</span> عندما يكون <span dir="ltr" style="white-space:nowrap">Θ</span> فترة. (4) قارن بحد <span dir="ltr" style="white-space:nowrap">Θ</span>.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) مثال: نموذج برنولي</h2>
  </div>

  <p>
    ليكن <span dir="ltr" style="white-space:nowrap">s</span> عدد النجاحات في <span dir="ltr" style="white-space:nowrap">n</span> محاولة، مع <span dir="ltr" style="white-space:nowrap">0 &lt; s &lt; n</span>.
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \ell'(p)=\frac{s}{p}-\frac{n-s}{1-p}=0
    \]</div>
  </div>
  <p>
    وهذا يعطي <span dir="ltr" style="white-space:nowrap">s(1 − p) = (n − s)p</span>، فالحل هو <span dir="ltr" style="white-space:nowrap">s/n</span>. والمشتقة الثانية هي
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \ell''(p)=-\frac{s}{p^2}-\frac{n-s}{(1-p)^2}<0,
    \]</div>
  </div>
  <p>
    إذن <span dir="ltr" style="white-space:nowrap">ℓ</span> مقعّر تمامًا و<span dir="ltr" style="white-space:nowrap">s/n</span> هي القيمة العظمى الوحيدة. وإذا كان <span dir="ltr" style="white-space:nowrap">s = 0</span> أو <span dir="ltr" style="white-space:nowrap">s = n</span> فليس لمعادلة الإمكان حل، وتقع القيمة العظمى عندئذ عند <span dir="ltr" style="white-space:nowrap">p = 0</span> أو <span dir="ltr" style="white-space:nowrap">p = 1</span> على الحد، ويبقى تقدير الإمكان الأعظم <span dir="ltr" style="white-space:nowrap">s/n</span> إذا كان <span dir="ltr" style="white-space:nowrap">Θ = [0, 1]</span>.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) مثال: متوسط التوزيع الطبيعي بتباين معلوم</h2>
  </div>

  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \ell'(\mu)=\frac{1}{\sigma^2}\sum_{i=1}^{n}(x_i-\mu)=0
    \]</div>
  </div>
  <p>
    وهذا يعطي متوسط العيّنة. والمشتقة الثانية هي <span dir="ltr" style="white-space:nowrap">−n/σ²</span>، وهي سالبة في كل مكان، فهذه هي القيمة العظمى.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) عندما لا تفيد المشتقة</h2>
  </div>

  <p>
    لبيانات من التوزيع المنتظم <span dir="ltr" style="white-space:nowrap">(0, θ)</span> يكون الإمكان
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    L(\theta)=\theta^{-n}\quad\text{for }\theta\ge x_{(n)},
    \]</div>
  </div>
  <p>
    ويساوي 0 لقيم <span dir="ltr" style="white-space:nowrap">θ</span> الأصغر، حيث <span dir="ltr" style="white-space:nowrap">x<sub>(n)</sub></span> أكبر مشاهدة. الدرجة هي <span dir="ltr" style="white-space:nowrap">−n/θ</span>، ولا تساوي 0 أبدًا. ينخفض الإمكان كلما كبرت <span dir="ltr" style="white-space:nowrap">θ</span>، فتقدير الإمكان الأعظم هو أصغر قيمة مسموح بها، أي <span dir="ltr" style="white-space:nowrap">x<sub>(n)</sub></span>. وللبيانات <span dir="ltr" style="white-space:nowrap">2, 5, 9</span> يكون التقدير 9.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) عدة معلمات</h2>
  </div>

  <p>
    عندما يكون <span dir="ltr" style="white-space:nowrap">θ = (θ₁, …, θ<sub>k</sub>)</span> تحل القيمة العظمى الداخلية <span dir="ltr" style="white-space:nowrap">k</span> من المعادلات معًا:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \nabla\ell(\theta)=0.
    \]</div>
  </div>
  <p>
    إذا كانت مصفوفة المشتقات الثانية سالبة التحديد عند الحل، فالحل قيمة عظمى <strong>محلية</strong>. أما القيمة العظمى المطلقة فتحتاج إلى شرط إضافي، مثل تقعّر <span dir="ltr" style="white-space:nowrap">ℓ</span>.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) الحل العددي</h2>
  </div>

  <p>
    كثيرًا ما لا توجد صيغة مغلقة. تحسّن طريقة نيوتن قيمة ابتدائية خطوة بعد خطوة:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \theta_{\text{new}}=\theta-\frac{\ell'(\theta)}{\ell''(\theta)}.
    \]</div>
  </div>
  <p>
    <strong>مثال.</strong> بيانات العدّ التي لا يمكن أن تكون 0، مثل عدد الأشخاص في سيارة، قد تتبع توزيع بواسون المبتور عند الصفر. إذا كان متوسط العيّنة 2 فمعادلة الإمكان هي
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \frac{\lambda}{1-e^{-\lambda}}=2,
    \]</div>
  </div>
  <p>
    وليس لها حل بسيط. طريقة نيوتن مع <span dir="ltr" style="white-space:nowrap">n = 5</span> بدءًا من <span dir="ltr" style="white-space:nowrap">λ = 2</span>:
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="تكرارات نيوتن لعيّنة من توزيع بواسون المبتور عند الصفر متوسطها اثنان">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">الخطوة</th><th scope="col">λ</th><th scope="col">الدرجة</th></tr></thead>
      <tbody>
        <tr><th scope="row">0</th><td>2.0000</td><td><span dir="ltr" style="white-space:nowrap">−0.7826</span></td></tr>
        <tr><th scope="row">1</th><td>1.5093</td><td>0.2065</td></tr>
        <tr><th scope="row">2</th><td>1.5897</td><td>0.0091</td></tr>
        <tr><th scope="row">3</th><td>1.5936</td><td>0.0000</td></tr>
      </tbody>
    </table>
  </div>
  <div class="card">
    <ul class="bullets">
      <li>إذا كان <span dir="ltr" style="white-space:nowrap">ℓ</span> مقعّرًا <strong>تمامًا</strong> فهناك قيمة عظمى واحدة على الأكثر. أما التقعّر وحده فيسمح بقمة مستوية فيها قيم معظِّمة كثيرة، ولا تضمن أي من الخاصيتين وجود قيمة عظمى.</li>
      <li>قد تبتعد طريقة نيوتن عن القيمة العظمى إذا بدأت بعيدًا عنها. وتتحقق البرامج الجيدة من ارتفاع <span dir="ltr" style="white-space:nowrap">ℓ</span> في كل خطوة.</li>
      <li>عند وجود عدة قيم عظمى محلية، كما في نماذج الخلائط، استخدم عدة قيم ابتدائية واحتفظ بالحل ذي الإمكان الأكبر.</li>
    </ul>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>حل معادلة إمكان</li>
        <li>التحقق من المشتقة الثانية ومن الحد</li>
        <li>إيجاد تقدير إمكان أعظم ليس صفرًا للدرجة</li>
        <li>تتبّع تكرارات نيوتن</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        ندرس الآن خاصية بنيوية مهمة لتقدير الإمكان الأعظم: الثبات تحت التحويلات.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/maximum-likelihood-estimation/invariance-property-of-mle/">
          تابع إلى الدرس 3 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/maximum-likelihood-estimation/definition-of-mle/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 1: تعريف التقدير بالإمكان الأعظم
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
