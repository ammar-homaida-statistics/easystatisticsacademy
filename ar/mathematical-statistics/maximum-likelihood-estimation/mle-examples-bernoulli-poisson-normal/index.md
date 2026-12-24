---
layout: default
title: "أمثلة على تقدير الإمكان الأعظم"
description: "مقدِّرات الإمكان الأعظم في نماذج برنولي وبواسون والطبيعي والأسي، مع الاشتقاق والأعداد والتحيز والعيّنات التي لا يوجد فيها تقدير."
permalink: /ar/mathematical-statistics/maximum-likelihood-estimation/mle-examples-bernoulli-poisson-normal/
lang: ar
sidebar: false
learning_resource: true
translation_pair: mle-examples-bernoulli-poisson-normal
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 3</span>
        <span class="badge">الدرس 5</span>
        <span class="badge">أمثلة</span>
        <span class="badge">نماذج أساسية</span>
      </div>

      <h1>5. أمثلة على تقدير الإمكان الأعظم: برنولي وبواسون والطبيعي</h1>
      <p><a href="/mathematical-statistics/maximum-likelihood-estimation/mle-examples-bernoulli-poisson-normal/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        نشتق تقدير الإمكان الأعظم في نماذج برنولي وبواسون والطبيعي والأسي، وننظر في العيّنات التي لا يوجد فيها.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/maximum-likelihood-estimation/">العودة إلى الوحدة 3</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        يظهر متوسط العيّنة كثيرًا، لكن ليس دائمًا.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      اشتقاق تقدير الإمكان الأعظم في أربعة نماذج معروفة، والتحقق من حالات الحد، ومعرفة ما تشترك فيه النتائج.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) نموذج برنولي</h2>
  </div>

  <p>
    مع <span dir="ltr" style="white-space:nowrap">s</span> نجاحًا في <span dir="ltr" style="white-space:nowrap">n</span> محاولة، <span dir="ltr">ℓ(p) = s log p + (n − s) log(1 − p)</span>. وعندما يكون <span dir="ltr" style="white-space:nowrap">0 &lt; s &lt; n</span> تعطي معادلة الإمكان
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{p}=\frac{s}{n}=\bar{x}.
    \]</div>
  </div>
  <p>
    لـ 7 نجاحات في 10 محاولات يكون التقدير 0.7. وإذا أعطت كل المحاولات النتيجة نفسها كان التقدير 0 أو 1، ولا يوجد إلا إذا احتوى <span dir="ltr" style="white-space:nowrap">Θ</span> على ذلك الطرف.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) نموذج بواسون</h2>
  </div>

  <p>
    لبيانات عدّ مستقلة <span dir="ltr" style="white-space:nowrap">x₁, …, x<sub>n</sub></span>، وبغض النظر عن ثابت،
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \ell(\lambda)=-n\lambda+\Big(\sum_i x_i\Big)\log\lambda.
    \]</div>
  </div>
  <p>
    المعادلة <span dir="ltr" style="white-space:nowrap">−n + (Σx)/λ = 0</span> تعطي
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\lambda}=\bar{x},
    \]</div>
  </div>
  <p>
    والمشتقة الثانية <span dir="ltr" style="white-space:nowrap">−(Σx)/λ²</span> سالبة، فهذه هي القيمة العظمى. ولبيانات العدّ <span dir="ltr" style="white-space:nowrap">2, 0, 3, 1, 4</span> يكون التقدير 2.
  </p>
  <div class="card">
    <strong>كل القيم أصفار.</strong> عندئذ <span dir="ltr" style="white-space:nowrap">ℓ(λ) = −nλ</span>، وهي ترتفع كلما اقتربت <span dir="ltr" style="white-space:nowrap">λ</span> من 0. ومع <span dir="ltr" style="white-space:nowrap">Θ = (0, ∞)</span> لا يوجد تقدير إمكان أعظم. وليس هذا نادرًا عندما تكون <span dir="ltr" style="white-space:nowrap">λ</span> صغيرة: فمع <span dir="ltr" style="white-space:nowrap">λ = 0.1</span> و<span dir="ltr" style="white-space:nowrap">n = 10</span> يحدث في 36.8% من العيّنات.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) النموذج الطبيعي بمتوسط وتباين مجهولين</h2>
  </div>

  <p>
    بغض النظر عن ثابت،
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \ell(\mu,\sigma^2)=-\frac{n}{2}\log\sigma^2-\frac{\sum_i(x_i-\mu)^2}{2\sigma^2}.
    \]</div>
  </div>
  <p>
    لكل <span dir="ltr" style="white-space:nowrap">σ²</span> تكون أفضل قيمة للمعلمة <span dir="ltr" style="white-space:nowrap">μ</span> هي متوسط العيّنة. نعوّض بها في <span dir="ltr" style="white-space:nowrap">ℓ</span> ثم نعظّم على <span dir="ltr" style="white-space:nowrap">σ²</span>:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\mu}=\bar{x},\quad \hat{\sigma}^2=\frac{1}{n}\sum_i(x_i-\bar{x})^2.
    \]</div>
  </div>
  <p>
    للبيانات <span dir="ltr" style="white-space:nowrap">4, 6, 8, 10, 12</span> المتوسط 8 ومجموع مربعات الانحرافات 40. تقدير الإمكان الأعظم للتباين هو <span dir="ltr" style="white-space:nowrap">40/5 = 8</span>، بينما تباين العيّنة المعتاد <span dir="ltr" style="white-space:nowrap">40/4 = 10</span>.
  </p>
  <div class="card">
    <ul class="bullets">
      <li>المقسوم عليه هو <span dir="ltr" style="white-space:nowrap">n</span>، فالمقدِّر متحيز: قيمته المتوقعة <span dir="ltr" style="white-space:nowrap">(n − 1)σ²/n</span>. ويتلاشى التحيز كلما كبر <span dir="ltr" style="white-space:nowrap">n</span>.</li>
      <li>إذا تساوت كل المشاهدات كان مجموع المربعات 0 وتزايد الإمكان بلا حد عندما تقترب <span dir="ltr" style="white-space:nowrap">σ²</span> من 0. فلا يوجد تقدير إمكان أعظم.</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) النموذج الأسي</h2>
  </div>

  <p>
    بمعدل <span dir="ltr" style="white-space:nowrap">λ</span> وبيانات موجبة، <span dir="ltr" style="white-space:nowrap">ℓ(λ) = n log λ − λΣx</span>. وتعطي معادلة الإمكان
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\lambda}=\frac{1}{\bar{x}}.
    \]</div>
  </div>
  <p>
    لأزمنة الانتظار <span dir="ltr" style="white-space:nowrap">1, 2, 3, 6</span> المتوسط 3، فتقدير الإمكان الأعظم للمعدل هو 0.333 لكل وحدة زمن. وبخاصية <a href="/ar/mathematical-statistics/maximum-likelihood-estimation/invariance-property-of-mle/">الثبات</a> يكون تقدير الإمكان الأعظم للمتوسط <span dir="ltr" style="white-space:nowrap">1/λ</span> هو 3.
  </p>
  <p>
    مقدِّر المعدل متحيز إلى أعلى: فعندما يكون <span dir="ltr" style="white-space:nowrap">n &gt; 1</span> تكون قيمته المتوقعة <span dir="ltr" style="white-space:nowrap">nλ/(n − 1)</span>. أما مقدِّر الإمكان الأعظم للمتوسط فغير متحيز.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) ملخص</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="مقدِّرات الإمكان الأعظم في أربعة نماذج معروفة">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">النموذج</th><th scope="col">المقدِّر</th><th scope="col">غير متحيز؟</th><th scope="col">لا يوجد عندما</th></tr></thead>
      <tbody>
        <tr><th scope="row">برنولي <span dir="ltr" style="white-space:nowrap">(p)</span>، <span dir="ltr" style="white-space:nowrap">0 &lt; p &lt; 1</span></th><td><span dir="ltr" style="white-space:nowrap">x̄</span></td><td>نعم</td><td>كلها 0 أو كلها 1</td></tr>
        <tr><th scope="row">بواسون <span dir="ltr" style="white-space:nowrap">(λ)</span>، <span dir="ltr" style="white-space:nowrap">λ &gt; 0</span></th><td><span dir="ltr" style="white-space:nowrap">x̄</span></td><td>نعم</td><td>كل القيم 0</td></tr>
        <tr><th scope="row">الطبيعي <span dir="ltr" style="white-space:nowrap">(μ, σ²)</span></th><td><span dir="ltr" style="white-space:nowrap">x̄</span> و<span dir="ltr" style="white-space:nowrap">Σ(x − x̄)²/n</span></td><td>المتوسط نعم، التباين لا</td><td>كل القيم متساوية</td></tr>
        <tr><th scope="row">الأسي <span dir="ltr" style="white-space:nowrap">(λ)</span></th><td><span dir="ltr" style="white-space:nowrap">1/x̄</span></td><td>لا</td><td>أبدًا</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    تشير عبارة «غير متحيز» إلى الصيغة الواردة في الجدول عند استخدامها لكل عيّنة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) ما تشترك فيه الأمثلة</h2>
  </div>

  <p>
    النماذج الأربعة كلها <a href="/ar/mathematical-statistics/statistical-models/examples-of-parametric-models/">عائلات أسية</a>. وفيها يطابق تقدير الإمكان الأعظم الداخلي بين المتوسط المشاهد لإحصاءة وقيمتها المتوقعة: متوسط <span dir="ltr" style="white-space:nowrap">x</span>، وفي النموذج الطبيعي متوسط <span dir="ltr" style="white-space:nowrap">x²</span> أيضًا. ولهذا يظهر متوسط العيّنة كثيرًا.
  </p>
  <p>
    هذا النمط ليس قانونًا عامًا. فللتوزيع المنتظم <span dir="ltr" style="white-space:nowrap">(0, θ)</span> يكون التقدير أكبر مشاهدة، ولمركز توزيع لابلاس يكون الوسيط.
  </p>
  <p>
    تبلغ مقدِّرات <span dir="ltr" style="white-space:nowrap">p</span> و<span dir="ltr" style="white-space:nowrap">λ</span> في بواسون و<span dir="ltr" style="white-space:nowrap">μ</span> <a href="/ar/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/">حد كرامر–راو الأدنى</a> لكل <span dir="ltr" style="white-space:nowrap">n</span>. أما مقدِّر التباين فمتحيز، ولذلك لا ينطبق عليه مباشرة الحد الخاص بالمقدِّرات غير المتحيزة.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>اشتقاق تقدير الإمكان الأعظم في أربعة نماذج</li>
        <li>تسمية العيّنات التي لا يوجد فيها تقدير إمكان أعظم</li>
        <li>شرح سبب تحيز مقدِّر الإمكان الأعظم للتباين</li>
        <li>معرفة سبب ظهور متوسط العيّنة كثيرًا</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الوحدة التالية</h2>
      <p style="margin:0;">
        نقيّم الآن المقدِّرات من حيث التحيز والتباين والاتساق والكفاءة.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/estimator-properties/" hreflang="en" lang="en" dir="ltr">
          Block 4 — Estimator Properties (English) →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/maximum-likelihood-estimation/existence-and-uniqueness/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 4: وجود تقدير الإمكان الأعظم ووحدانيته
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
