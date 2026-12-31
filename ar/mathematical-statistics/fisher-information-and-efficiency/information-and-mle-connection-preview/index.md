---
layout: default
title: "المعلومات ومقدِّر الإمكان الأعظم (تمهيد)"
description: "تمهيد يبيّن كيف تحدد معلومات فيشر التباين التقاربي لمقدِّر الإمكان الأعظم، وصلته بحد كرامر–راو، مع مثال المتوسط الطبيعي."
permalink: /ar/mathematical-statistics/fisher-information-and-efficiency/information-and-mle-connection-preview/
lang: ar
sidebar: false
learning_resource: true
translation_pair: information-and-mle-connection-preview
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 5</span>
        <span class="badge">الدرس 5</span>
        <span class="badge">الإمكان الأعظم</span>
        <span class="badge">النظرية التقاربية</span>
      </div>

      <h1>5. المعلومات ومقدِّر الإمكان الأعظم (تمهيد)</h1>
      <p><a href="/mathematical-statistics/fisher-information-and-efficiency/information-and-mle-connection-preview/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        بشروط الانتظام يكون توزيع مقدِّر الإمكان الأعظم طبيعيًا تقريبًا، وتحدد معلومات فيشر تباينه.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/fisher-information-and-efficiency/">العودة إلى الوحدة 5</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        المعلومات تحدد الدقة التقاربية.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      فهم كيف تحكم معلومات فيشر توزيع مقدِّر الإمكان الأعظم وتباينه في العيّنات الكبيرة.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) النتيجة التقاربية الأساسية (صياغة غير رسمية)</h2>
  </div>

  <div class="card">
    بشروط الانتظام ومع بيانات مستقلة ومتماثلة التوزيع،
    <div class="esa-math-ltr" dir="ltr">\[
    \sqrt{n}(\hat{\theta}_{MLE}-\theta)
    \xrightarrow{d}
    \mathcal{N}\left(0,\frac{1}{I_1(\theta)}\right).
    \]</div>
  </div>

  <div class="card">
    وبصيغة مكافئة،
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\theta}_{MLE}
    \approx
    \mathcal{N}\left(
    \theta,
    \frac{1}{n I_1(\theta)}
    \right)
    \quad \text{for large } n.
    \]</div>
  </div>

  <p class="muted-mini">
    التباين التقاربي يساوي مقلوب المعلومات الكلية.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) لماذا تظهر المعلومات؟</h2>
  </div>

  <div class="card">
    لتكن <span dir="ltr" style="white-space:nowrap">δ = θ − θ₀</span> المسافة عن القيمة الحقيقية. يعطي نشر لوغاريتم الإمكان حتى الدرجة الثانية
    <div class="esa-math-ltr" dir="ltr">\[
    \ell(\theta_0+\delta)
    \approx
    \ell(\theta_0)
    +
    U(\theta_0)\,\delta
    -
    \frac{n I_1(\theta_0)}{2}\,\delta^2.
    \]</div>
  </div>

  <div class="card">
    الميل عند القيمة الحقيقية هو الدرجة <span dir="ltr" style="white-space:nowrap">U(θ₀)</span>. وهو عشوائي، متوسطه 0 وتباينه <span dir="ltr" style="white-space:nowrap">n I₁(θ₀)</span>. وتقع قمة القطع المكافئ عند
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\theta}-\theta_0
    \approx
    \frac{U(\theta_0)}{n I_1(\theta_0)}.
    \]</div>
  </div>

  <p>
    القسمة على المعلومات تحوّل تباين الدرجة <span dir="ltr" style="white-space:nowrap">n I₁</span> إلى تباين المقدِّر <span dir="ltr" style="white-space:nowrap">1/(n I₁)</span>.
  </p>

  <p class="muted-mini">
    القمة الأكثر حدة تعني تباينًا أصغر. والميل العشوائي هو ما يجعل التقدير يتغير من عيّنة إلى أخرى.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) الصلة بحد كرامر–راو</h2>
  </div>

  <div class="card">
    تذكّر حد كرامر–راو للمقدِّرات غير المتحيزة:
    <div class="esa-math-ltr" dir="ltr">\[
    \text{Var}(\hat{\theta})
    \ge
    \frac{1}{n I_1(\theta)}.
    \]</div>
  </div>

  <p>
    تباين التوزيع الطبيعي التقاربي يساوي هذا الحد الأدنى. أما في العيّنة المحدودة فقد يكون مقدِّر الإمكان الأعظم متحيزًا، وعندئذٍ لا تنطبق عليه هذه الصيغة من الحد.
  </p>

  <p class="muted-mini">
    مقدِّر الإمكان الأعظم كفء تقاربيًا.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) التفسير</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>العيّنة المحدودة</h3>
      <p style="margin:0;">
        قد لا يبلغ مقدِّر الإمكان الأعظم حد كرامر–راو تمامًا.
      </p>
    </div>

    <div class="card">
      <h3>العيّنة الكبيرة</h3>
      <p style="margin:0;">
        تباين التوزيع التقاربي هو التباين الذي يعطيه الحد.
      </p>
    </div>

    <div class="card">
      <h3>المعلومات تتحكم في الدقة</h3>
      <p style="margin:0;">
        معلومات أكثر تعني توزيعًا نهائيًا أضيق. ولا يجعل ذلك التقريب الطبيعي أدق. ففي 100 محاولة برنولي تكون المعلومات لكل محاولة عند <span dir="ltr" style="white-space:nowrap">p = 0.01</span> أكثر بكثير منها عند <span dir="ltr" style="white-space:nowrap">p = 0.5</span> ‏(101 مقابل 4). ومع ذلك تشمل الفترة <span dir="ltr" style="white-space:nowrap">p̂ ± 1.96 SE</span> قيمة p في 63.3% فقط من العيّنات، مقابل 94.3% عند <span dir="ltr" style="white-space:nowrap">p = 0.5</span>.
      </p>
    </div>

    <div class="card">
      <h3>شروط الانتظام مهمة</h3>
      <p style="margin:0;">
        دون الشروط قد لا يتقارب التوزيع إلى التوزيع الطبيعي.
      </p>
    </div>

  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) مثال: متوسط التوزيع الطبيعي (التباين معلوم)</h2>
  </div>

  <div class="card">
    إذا كان \(X_i \sim \mathcal{N}(\mu,\sigma^2)\) فإن مقدِّر الإمكان الأعظم هو
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\mu} = \bar{X}.
    \]</div>
  </div>

  <div class="card">
    معلومات فيشر:
    <div class="esa-math-ltr" dir="ltr">\[
    I_1(\mu) = \frac{1}{\sigma^2}.
    \]</div>
  </div>

  <div class="card">
    التباين التقاربي:
    <div class="esa-math-ltr" dir="ltr">\[
    \frac{1}{n I_1(\mu)}
    =
    \frac{\sigma^2}{n}.
    \]</div>
  </div>

  <p class="muted-mini">
    في هذا النموذج تكون النتيجة دقيقة تمامًا، لا تقاربية فقط.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>رؤية التقارب الطبيعي لمقدِّر الإمكان الأعظم (بصورة غير رسمية)</li>
        <li>فهم أن التباين يساوي تقريبًا <span dir="ltr" style="white-space:nowrap">1/(nI₁)</span></li>
        <li>ربط معلومات فيشر بالدقة</li>
        <li>الاستعداد للنظرية التقاربية الدقيقة</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الوحدة التالية</h2>
      <p style="margin:0;">
        نصوغ الآن نظرية العيّنات الكبيرة صياغة دقيقة: مفاهيم التقارب، والاتساق، والتقارب الطبيعي.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/asymptotic-theory/">
          تابع إلى الوحدة 6 — النظرية التقاربية ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/fisher-information-and-efficiency/information-additivity-and-iid/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 4: جمعية المعلومات
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
