---
layout: default
title: "نظرية سلوتسكي ونظرية الدالة المستمرة"
description: "كيف تُجمع النتائج التقاربية وتُحوَّل بنظرية سلوتسكي ونظرية الدالة المستمرة، مع مثال مربع الخطأ وتوزيع إحصاءة t في العيّنات الكبيرة."
permalink: /ar/mathematical-statistics/asymptotic-theory/slutsky-theorem-and-continuous-mapping/
lang: ar
sidebar: false
learning_resource: true
translation_pair: slutsky-theorem-and-continuous-mapping
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 6</span> <span class="badge">الدرس 4</span> <span class="badge">سلوتسكي</span> <span class="badge">الدالة المستمرة</span>
      </div>

      <h1>4. نظرية سلوتسكي ونظرية الدالة المستمرة</h1>
      <p><a href="/mathematical-statistics/asymptotic-theory/slutsky-theorem-and-continuous-mapping/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        تتيح نظرية سلوتسكي ونظرية الدالة المستمرة (Continuous mapping theorem) جمع النتائج التقاربية وتحويلها.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/asymptotic-theory/">العودة إلى الوحدة 6</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        هاتان الأداتان أساسيتان في اشتقاق التوزيعات التقاربية.
      </p>

    </div>
  </div>
</section>

<section class="section">
<div class="section-head">
<h2>الهدف التعليمي</h2>
<p>
فهم سلوك النهايات عندما تُجمع المتغيرات العشوائية أو تُحوَّل.
</p>
</div>
</section>

<section class="section">
<div class="section-head">
<h2>1) نظرية سلوتسكي</h2>
</div>

<div class="card">

لنفترض أن

<div class="esa-math-ltr" dir="ltr">\[
X_n \xrightarrow{d} X
\]</div>

وأن

<div class="esa-math-ltr" dir="ltr">\[
Y_n \xrightarrow{p} c
\]</div>

حيث \(c\) ثابت.

</div>

<div class="card">

عندئذ

<div class="esa-math-ltr" dir="ltr">\[
X_n + Y_n \xrightarrow{d} X + c
\]</div>

</div>

<div class="card">

وكذلك

<div class="esa-math-ltr" dir="ltr">\[
X_n Y_n \xrightarrow{d} cX
\]</div>

</div>

<div class="card">

وإذا كان \(c\neq 0\)

<div class="esa-math-ltr" dir="ltr">\[
\frac{X_n}{Y_n} \xrightarrow{d} \frac{X}{c}
\]</div>

</div>

<p>
يجب أن تكون نهاية \(Y_n\) ثابتًا. فإذا تقارب \(Y_n\) في التوزيع إلى متغير عشوائي، لم تكفِ معرفة النهايتين كلًا على حدة. لنأخذ مثلًا \(X_n = Z\) حيث يتبع Z التوزيع الطبيعي المعياري. إذا كان \(Y_n = -Z\) كان المجموع 0 دائمًا. وإذا كان \(Y_n\) متغيرًا طبيعيًا معياريًا مستقلًا كان توزيع المجموع <span dir="ltr" style="white-space:nowrap">N(0, 2)</span>. وفي الحالتين للمتغيرين \(X_n\) و\(Y_n\) النهايتان المنفصلتان نفسهما.
</p>

<p class="muted-mini">
المقادير العشوائية التي تتقارب إلى ثوابت تسلك تقاربيًا سلوك الثوابت.
</p>

</section>

<section class="section">
<div class="section-head">
<h2>2) لماذا تهم نظرية سلوتسكي؟</h2>
</div>

<div class="grid grid-2">

<div class="card">
<h3>الأخطاء المعيارية</h3>
<p style="margin:0;">
يمكن أن يحل تقدير التباين محل التباين الحقيقي المجهول.
</p>
</div>

<div class="card">
<h3>الإحصاءات المقسومة على خطئها المعياري المقدَّر</h3>
<p style="margin:0;">
تعتمد إحصاءات t في العيّنات الكبيرة على نظرية سلوتسكي.
</p>
</div>

<div class="card">
<h3>التقديرات التعويضية</h3>
<p style="margin:0;">
يمكن وضع تقديرات متسقة مكان المعلمات المجهولة.
</p>
</div>

<div class="card">
<h3>الاستدلال التقاربي</h3>
<p style="margin:0;">
تعتمد فترات الثقة على مبدأ التعويض هذا.
</p>
</div>

</div>

</section>

<section class="section">
<div class="section-head">
<h2>3) نظرية الدالة المستمرة</h2>
</div>

<div class="card">

إذا كان

<div class="esa-math-ltr" dir="ltr">\[
X_n \xrightarrow{d} X
\]</div>

وكانت \(g(\cdot)\) متصلة (ويكفي أن يساوي احتمال وقوع X على نقطة انفصال للدالة g القيمة 0)، فإن

<div class="esa-math-ltr" dir="ltr">\[
g(X_n) \xrightarrow{d} g(X).
\]</div>

</div>

<p>
تحافظ التحويلات المتصلة على التقارب في التوزيع.
</p>

<p class="muted-mini">
تتيح هذه النظرية تحويل التوزيعات التقاربية.
</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) مثال: مربع الخطأ</h2>
  </div>

  <div class="card">
    لنفترض أن
    <div class="esa-math-ltr" dir="ltr">\[
    \sqrt{n}(\hat{\theta}-\theta)
    \xrightarrow{d}
    N(0,\sigma^2).
    \]</div>
  </div>

  <div class="card">
    الدالة <span dir="ltr" style="white-space:nowrap">g(x) = x²</span> متصلة، ولذلك
    <div class="esa-math-ltr" dir="ltr">\[
    n(\hat{\theta}-\theta)^2
    \xrightarrow{d}
    \sigma^2 Z^2,
    \]</div>
    حيث يتبع Z التوزيع الطبيعي المعياري. وللمتغير Z² توزيع كاي تربيع بدرجة حرية واحدة (1).
  </div>

  <p>
    العامل n ضروري. فمن دونه يؤول مربع الخطأ إلى الصفر:
    <div class="esa-math-ltr" dir="ltr">\[
    (\hat{\theta}-\theta)^2
    \xrightarrow{p} 0.
    \]</div>
  </p>

  <div class="table-wrap" tabindex="0" role="region" aria-label="متوسط مربع خطأ متوسط العيّنة مع العامل n ومن دونه">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>متوسط العيّنة، <span dir="ltr" style="white-space:nowrap">σ² = 1</span></caption>
      <thead><tr><th scope="col">n</th><th scope="col">E(X̄ − μ)²</th><th scope="col">n · E(X̄ − μ)²</th></tr></thead>
      <tbody>
        <tr><td><span dir="ltr">10</span></td><td><span dir="ltr">0.1</span></td><td><span dir="ltr">1</span></td></tr>
        <tr><td><span dir="ltr">100</span></td><td><span dir="ltr">0.01</span></td><td><span dir="ltr">1</span></td></tr>
        <tr><td><span dir="ltr">1,000</span></td><td><span dir="ltr">0.001</span></td><td><span dir="ltr">1</span></td></tr>
      </tbody>
    </table>
  </div>

  <p class="muted-mini">
    تصف التوزيعات التقاربية الأخطاء بعد إعادة قياسها. أما الخطأ الخام للمقدِّر المتسق فيتلاشى.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) الاستخدام المشترك: إحصاءة t</h2>
  </div>

  <div class="card">
    بحسب نظرية الحد المركزي،
    <div class="esa-math-ltr" dir="ltr">\[
    \frac{\sqrt{n}(\bar{X}-\mu)}{\sigma}
    \xrightarrow{d} N(0,1).
    \]</div>
  </div>

  <div class="card">
    الانحراف المعياري للعيّنة S متسق: يتقارب S² في الاحتمال إلى σ² بحسب قانون الأعداد الكبيرة، ودالة الجذر التربيعي متصلة. إذن يتقارب <span dir="ltr" style="white-space:nowrap">σ/S</span> في الاحتمال إلى 1، وبحسب نظرية سلوتسكي
    <div class="esa-math-ltr" dir="ltr">\[
    \frac{\sqrt{n}(\bar{X}-\mu)}{S}
    =
    \frac{\sqrt{n}(\bar{X}-\mu)}{\sigma}
    \cdot
    \frac{\sigma}{S}
    \xrightarrow{d} N(0,1).
    \]</div>
  </div>

  <p>
    لا يحتاج هذا إلا إلى مشاهدات مستقلة ومتماثلة التوزيع تباينها منتهٍ وموجب. ولا يلزم أن تكون البيانات طبيعية، لكن النتيجة تخص العيّنات الكبيرة.
  </p>

  <p class="muted-mini">
    تعتمد طريقة دلتا في الدرس التالي على الأدوات نفسها.
  </p>
</section>

<section class="section section-slim">

<div class="callout">
<div class="callout-copy">

<h2>حصيلة هذا الدرس</h2>

<ul class="bullets">
<li>فهم نظرية سلوتسكي</li>
<li>فهم نظرية الدالة المستمرة</li>
<li>معرفة كيف تُجمع النتائج التقاربية</li>
<li>الاستعداد لطريقة دلتا</li>
</ul>

</div>
</div>

</section>

<section class="section section-slim">

<div class="callout">

<div class="callout-copy">

<h2>الدرس التالي</h2>

<p style="margin:0;">
نقدّم الآن طريقة دلتا، وهي تستخدم نشر تايلور لتقريب توزيعات التحويلات.
</p>

<div class="pill-row" style="margin-top:1rem;">
<a class="btn" href="/ar/mathematical-statistics/asymptotic-theory/delta-method/">
          تابع إلى الدرس 5: طريقة دلتا ←
        </a>
</div>

</div>

<div class="callout-side">

<div class="mini" style="border-left:4px solid #1a73e8;padding-left:12px;">

<div class="mini-title" style="color:#1a73e8;">
الدرس السابق
</div>

<div class="mini-body">
<a href="/ar/mathematical-statistics/asymptotic-theory/asymptotic-normality-of-mle/" style="color:#1a73e8;text-decoration:underline;">
            الدرس 3: التقارب الطبيعي لمقدِّر الإمكان الأعظم
          </a>
</div>

</div>

</div>

</div>

</section>