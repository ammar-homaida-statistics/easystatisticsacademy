---
layout: default
title: "التقارب الطبيعي لمقدِّر الإمكان الأعظم"
description: "التوزيع الطبيعي التقاربي لمقدِّر الإمكان الأعظم: اشتقاقه من الدرجة ومعلومات فيشر، واستخدامه في الاستدلال، ومثال يبيّن دقته لعيّنات صغيرة."
permalink: /ar/mathematical-statistics/asymptotic-theory/asymptotic-normality-of-mle/
lang: ar
sidebar: false
learning_resource: true
translation_pair: asymptotic-normality-of-mle
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 6</span> <span class="badge">الدرس 3</span> <span class="badge">الإمكان الأعظم</span> <span class="badge">التقريب الطبيعي</span>
      </div>

      <h1>3. التقارب الطبيعي لمقدِّر الإمكان الأعظم</h1>
      <p><a href="/mathematical-statistics/asymptotic-theory/asymptotic-normality-of-mle/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        بشروط الانتظام يصبح توزيع مقدِّر الإمكان الأعظم طبيعيًا تقريبًا كلما كبر حجم العيّنة.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/asymptotic-theory/">العودة إلى الوحدة 6</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        تتيح هذه النتيجة حساب الأخطاء المعيارية وفترات الثقة واختبارات فالد.
      </p>

    </div>
  </div>
</section>

<section class="section">
<div class="section-head">
<h2>الهدف التعليمي</h2>
<p>
فهم التوزيع التقاربي لمقدِّر الإمكان الأعظم، ولماذا يصبح طبيعيًا تقريبًا في العيّنات الكبيرة.
</p>
</div>
</section>

<section class="section">
<div class="section-head">
<h2>1) النتيجة التقاربية الأساسية</h2>
</div>

<div class="card">

بشروط الانتظام،

<div class="esa-math-ltr" dir="ltr">\[
\sqrt{n}(\hat{\theta}-\theta)
\xrightarrow{d}
\mathcal{N}(0,I_1(\theta)^{-1})
\]</div>

</div>

<p style="margin-top:.75rem;">
وبصيغة مكافئة،

<div class="esa-math-ltr" dir="ltr">\[
\hat{\theta}
\approx
\mathcal{N}
\left(
\theta,
\frac{1}{n I_1(\theta)}
\right)
\]</div>

لأحجام العيّنات الكبيرة.
</p>

<p class="muted-mini">
يعتمد التباين على معلومات فيشر.
</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) الفكرة وراء النتيجة</h2>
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
    الحدان كلاهما مهم. فالانحناء يحدد مقياس الخطأ، والميل العشوائي يبعد القمة عن القيمة الحقيقية. ومن دون حد الميل تقع قمة القطع المكافئ دائمًا عند θ₀ تمامًا، فلا يكون للمقدِّر أي خطأ.
  </p>

  <p class="muted-mini">
    الميل العشوائي مقسومًا على الانحناء يعطي خطأ التقدير.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) من الدرجة إلى النهاية الطبيعية</h2>
  </div>

  <div class="card">
    <strong>الخطوة 1.</strong> عند قيمة عظمى داخلية تساوي الدرجة صفرًا. ويعطي نشر تايلور حول القيمة الحقيقية
    <div class="esa-math-ltr" dir="ltr">\[
    0 = U(\hat{\theta})
    \approx
    U(\theta_0)
    +
    U'(\theta_0)(\hat{\theta}-\theta_0).
    \]</div>
  </div>

  <div class="card">
    <strong>الخطوة 2.</strong> نحل بالنسبة إلى الخطأ ونعيد القياس:
    <div class="esa-math-ltr" dir="ltr">\[
    \sqrt{n}(\hat{\theta}-\theta_0)
    \approx
    \frac{U(\theta_0)/\sqrt{n}}{-U'(\theta_0)/n}.
    \]</div>
  </div>

  <div class="card">
    <strong>الخطوة 3.</strong> البسط مجموع معاد القياس لحدود مستقلة متوسطها 0 وتباينها <span dir="ltr" style="white-space:nowrap">I₁(θ₀)</span>. وبحسب نظرية الحد المركزي
    <div class="esa-math-ltr" dir="ltr">\[
    U(\theta_0)/\sqrt{n}
    \xrightarrow{d}
    N(0, I_1(\theta_0)).
    \]</div>
  </div>

  <div class="card">
    <strong>الخطوة 4.</strong> المقام متوسط. وبحسب قانون الأعداد الكبيرة
    <div class="esa-math-ltr" dir="ltr">\[
    -U'(\theta_0)/n
    \xrightarrow{p}
    I_1(\theta_0).
    \]</div>
  </div>

  <p>
    <strong>الخطوة 5.</strong> تجمع نظرية سلوتسكي بين النتيجتين. فالنهاية طبيعية وتباينها <span dir="ltr" style="white-space:nowrap">I₁/I₁² = 1/I₁</span>. هذا مخطط للبرهان: ويجب في البرهان الكامل أن نبيّن أيضًا أن مقدِّر الإمكان الأعظم متسق وأن باقي النشر يتلاشى. وتلزم شروط الانتظام للنقطتين معًا. وهي مستخدمة أيضًا في الخطوات السابقة: فهي تعطي دالة الدرجة متوسطها 0 وتباينها I₁ في الخطوة 3، وتعطي النهاية I₁ لمتوسط الانحناء في الخطوة 4.
  </p>

  <p class="muted-mini">
    نعرض نص نظرية سلوتسكي في <a href="/ar/mathematical-statistics/asymptotic-theory/slutsky-theorem-and-continuous-mapping/">الدرس التالي</a>.
  </p>
</section>

<section class="section">
<div class="section-head">
<h2>4) التفسير العملي</h2>
</div>

<div class="grid grid-2">

<div class="card">
<h3>العيّنات الكبيرة</h3>
<p style="margin:0;">
يسلك مقدِّر الإمكان الأعظم سلوكًا طبيعيًا تقريبًا.
</p>
</div>

<div class="card">
<h3>تقدير التباين</h3>
<p style="margin:0;">
في التطبيق نضع التقدير مكان θ، أو نستخدم المعلومات المشاهدة.
</p>
</div>

<div class="card">
<h3>فترات الثقة</h3>
<p style="margin:0;">
يتيح التقريب الطبيعي بناء الفترات.
</p>
</div>

<div class="card">
<h3>اختبارات الفرضيات</h3>
<p style="margin:0;">
تعتمد إحصاءات فالد على هذه النتيجة.
</p>
</div>

</div>

</section>

<section class="section">
<div class="section-head">
<h2>5) مثال: متوسط التوزيع الطبيعي</h2>
</div>

<div class="card">

إذا كان \(X_i \sim N(\mu,\sigma^2)\) فإن

<div class="esa-math-ltr" dir="ltr">\[
\hat{\mu} = \bar{X}
\]</div>

</div>

<div class="card">

<div class="esa-math-ltr" dir="ltr">\[
\sqrt{n}(\bar{X}-\mu)
\xrightarrow{d}
N(0,\sigma^2)
\]</div>

</div>

<p class="muted-mini">
هذه النتيجة دقيقة تمامًا في النموذج الطبيعي.
</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) مثال: كم يجب أن يبلغ n؟</h2>
  </div>

  <div class="card">
    لبيانات أسية معدلها λ يكون مقدِّر الإمكان الأعظم
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\lambda} = 1/\bar{X},
    \qquad
    I_1(\lambda)=1/\lambda^2.
    \]</div>
    إذن تقول النظرية إن حاصل ضرب n في التباين قريب من λ² عندما يكون n كبيرًا.
  </div>

  <p>
    والقيم الدقيقة هنا معلومة: متوسط المقدِّر <span dir="ltr" style="white-space:nowrap">nλ/(n − 1)</span>، وتباينه <span dir="ltr">n²λ²/((n − 1)²(n − 2))</span> عندما يزيد n على 2.
  </p>

  <div class="table-wrap" tabindex="0" role="region" aria-label="المتوسط الدقيق والتباين المعاد قياسه لمقدِّر المعدل الأسي">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>مقدِّر الإمكان الأعظم للمعدل الأسي</caption>
      <thead><tr><th scope="col">n</th><th scope="col">المتوسط ÷ λ</th><th scope="col">n × التباين ÷ λ²</th></tr></thead>
      <tbody>
        <tr><td><span dir="ltr">10</span></td><td><span dir="ltr">1.111</span></td><td><span dir="ltr">1.543</span></td></tr>
        <tr><td><span dir="ltr">50</span></td><td><span dir="ltr">1.020</span></td><td><span dir="ltr">1.085</span></td></tr>
        <tr><td><span dir="ltr">200</span></td><td><span dir="ltr">1.005</span></td><td><span dir="ltr">1.020</span></td></tr>
      </tbody>
    </table>
  </div>

  <p>
    عند <span dir="ltr" style="white-space:nowrap">n = 10</span> يزيد التباين الحقيقي على القيمة التقاربية بنسبة 54%، ويكون المقدِّر أكبر مما ينبغي بنسبة 11% في المتوسط. وعند <span dir="ltr" style="white-space:nowrap">n = 200</span> لا يزيد أي من الفرقين على 2%.
  </p>

  <p class="muted-mini">
    النظرية نتيجة عن النهاية. وهي لا تخبرنا بحجم العيّنة الكافي.
  </p>

</section>

<section class="section section-slim">

<div class="callout">
<div class="callout-copy">

<h2>حصيلة هذا الدرس</h2>

<ul class="bullets">
<li>فهم التقارب الطبيعي لمقدِّر الإمكان الأعظم</li>
<li>رؤية الصلة بين معلومات فيشر والتباين</li>
<li>فهم دور نشر تايلور ونظرية الحد المركزي</li>
<li>الاستعداد لأدوات التحويل مثل نظرية سلوتسكي وطريقة دلتا</li>
</ul>

</div>
</div>

</section>

<section class="section section-slim">

<div class="callout">

<div class="callout-copy">

<h2>الدرس التالي</h2>

<p style="margin:0;">
نقدّم الآن نظرية سلوتسكي ونظرية الدالة المستمرة، وهما تتيحان جمع النتائج التقاربية وتحويلها.
</p>

<div class="pill-row" style="margin-top:1rem;">
<a class="btn" href="/ar/mathematical-statistics/asymptotic-theory/slutsky-theorem-and-continuous-mapping/">
          تابع إلى الدرس 4: نظرية سلوتسكي والدالة المستمرة ←
        </a>
</div>

</div>

<div class="callout-side">

<div class="mini" style="border-left:4px solid #1a73e8;padding-left:12px;">

<div class="mini-title" style="color:#1a73e8;">
الدرس السابق
</div>

<div class="mini-body">
<a href="/ar/mathematical-statistics/asymptotic-theory/consistency-of-mle-idea/" style="color:#1a73e8;text-decoration:underline;">
            الدرس 2: اتساق مقدِّر الإمكان الأعظم
          </a>
</div>

</div>

</div>

</div>

</section>