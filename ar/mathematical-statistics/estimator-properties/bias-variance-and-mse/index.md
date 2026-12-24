---
layout: default
title: "التحيز والتباين ومتوسط مربع الخطأ"
description: "تعريف تحيز المقدِّر وتباينه ومتوسط مربع خطئه، واشتقاق العلاقة بينها، مع مثال محسوب لمقدِّرَي التباين وطريقة قراءة النتيجة."
permalink: /ar/mathematical-statistics/estimator-properties/bias-variance-and-mse/
lang: ar
sidebar: false
learning_resource: true
translation_pair: bias-variance-and-mse
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 4</span>
        <span class="badge">الدرس 1</span>
        <span class="badge">التحيز</span>
        <span class="badge">التباين</span>
      </div>

      <h1>1. التحيز والتباين ومتوسط مربع الخطأ</h1>
      <p><a href="/mathematical-statistics/estimator-properties/bias-variance-and-mse/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        تُقاس جودة المقدِّر ببعده عن القيمة الحقيقية للمعلمة، بصورة منهجية وبصورة عشوائية.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/estimator-properties/">العودة إلى الوحدة 4</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        للخطأ مركّبتان: التحيز والتشتت.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      تعريف التحيز والتباين ومتوسط مربع الخطأ (MSE)، واشتقاق تفكيكه إلى تباين ومربع تحيز.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) التحيز</h2>
  </div>

  <div class="card">
    ليكن \(\hat{\theta}\) مقدِّرًا للمعلمة \(\theta\).
  </div>

  <div class="card">
    يُعرَّف التحيز بالصيغة
    <div class="esa-math-ltr" dir="ltr">\[
    \text{Bias}(\hat{\theta})
    =
    \mathbb{E}[\hat{\theta}] - \theta.
    \]</div>
  </div>

  <p class="muted-mini">
    يقيس التحيز الانحراف المنهجي عن القيمة الحقيقية للمعلمة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) التباين</h2>
  </div>

  <div class="card">
    تباين المقدِّر هو
    <div class="esa-math-ltr" dir="ltr">\[
    \text{Var}(\hat{\theta})
    =
    \mathbb{E}\left[(\hat{\theta} - \mathbb{E}[\hat{\theta}])^2\right].
    \]</div>
  </div>

  <p class="muted-mini">
    يقيس التباين التقلب العشوائي الناتج عن تباين المعاينة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) متوسط مربع الخطأ (MSE)</h2>
  </div>

  <div class="card">
    يُعرَّف متوسط مربع الخطأ بالصيغة
    <div class="esa-math-ltr" dir="ltr">\[
    \text{MSE}(\hat{\theta})
    =
    \mathbb{E}\left[(\hat{\theta} - \theta)^2\right].
    \]</div>
  </div>

  <p style="margin-top:.75rem;">
    يقيس متوسط مربع الخطأ خطأ التقدير الكلي.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) تفكيك متوسط مربع الخطأ</h2>
  </div>

  <div class="card">
    نكتب الخطأ على صورة مجموع:
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\theta} - \theta
    =
    (\hat{\theta} - \mathbb{E}[\hat{\theta}])
    +
    (\mathbb{E}[\hat{\theta}] - \theta).
    \]</div>
  </div>

  <div class="card">
    نربّع الطرفين ونأخذ التوقع. الحد المختلط يساوي صفرًا، لأن القوس الثاني ثابت وتوقع القوس الأول 0. فيبقى:
    <div class="esa-math-ltr" dir="ltr">\[
    \text{MSE}(\hat{\theta})
    =
    \text{Var}(\hat{\theta})
    +
    \text{Bias}(\hat{\theta})^2.
    \]</div>
  </div>

  <p class="muted-mini">
    الخطأ الكلي يساوي التباين زائد مربع التحيز.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) مثال: مقدِّر تباين التوزيع الطبيعي</h2>
  </div>

  <div class="card">
    تقدير الإمكان الأعظم للتباين هو
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\sigma}^2_{\text{MLE}}
    =
    \frac{1}{n}\sum (X_i-\bar{X})^2.
    \]</div>
  </div>

  <div class="card">
    وهو متحيز:
    <div class="esa-math-ltr" dir="ltr">\[
    \mathbb{E}[\hat{\sigma}^2_{\text{MLE}}]
    =
    \frac{n-1}{n}\sigma^2.
    \]</div>
    القسمة على <span dir="ltr" style="white-space:nowrap">n − 1</span> بدلًا من <span dir="ltr" style="white-space:nowrap">n</span> تزيل التحيز وتعطي <span dir="ltr" style="white-space:nowrap">S²</span>.
  </div>

  <p>
    لإزالة التحيز ثمن. لبيانات طبيعية مع <span dir="ltr" style="white-space:nowrap">n = 10</span> (كل القيم بوحدات <span dir="ltr" style="white-space:nowrap">σ²</span> و<span dir="ltr" style="white-space:nowrap">σ⁴</span>):
  </p>

  <div class="table-wrap" tabindex="0" role="region" aria-label="تحيز مقدِّرين للتباين وتباينهما ومتوسط مربع خطئهما عند n = 10">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>مقدِّران للتباين</caption>
      <thead><tr><th scope="col">المقام</th><th scope="col">التحيز</th><th scope="col">التباين</th><th scope="col">متوسط مربع الخطأ</th></tr></thead>
      <tbody>
        <tr><td><span dir="ltr" style="white-space:nowrap">n − 1 = 9</span></td><td>0</td><td>0.222</td><td>0.222</td></tr>
        <tr><td><span dir="ltr" style="white-space:nowrap">n = 10</span></td><td>−0.100</td><td>0.180</td><td>0.190</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    للمقدِّر المتحيز متوسط مربع خطأ أصغر: <span dir="ltr" style="white-space:nowrap">0.180 + 0.100² = 0.190</span>.
    <a href="/ar/mathematical-statistics/estimator-properties/unbiasedness-and-bias-correction/">الدرس 2</a> فيه مستكشف تفاعلي لهذه المفاضلة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) كيف نقرأ متوسط مربع الخطأ؟</h2>
  </div>

  <div class="card">
    <strong>الوحدات.</strong> متوسط مربع الخطأ بوحدات مربعة. أما جذره التربيعي (RMSE) فبوحدات المعلمة نفسها. في المثال أعلاه <span dir="ltr" style="white-space:nowrap">√0.190 = 0.436</span>، أي إن الخطأ المعتاد نحو 44% من <span dir="ltr" style="white-space:nowrap">σ²</span>.
  </div>

  <div class="card">
    <strong>يعتمد على المعلمة المجهولة.</strong> التحيز والتباين ومتوسط مربع الخطأ دوال في <span dir="ltr" style="white-space:nowrap">θ</span>. فقد يكون مقدِّر أفضل عند بعض قيم <span dir="ltr" style="white-space:nowrap">θ</span> وأسوأ عند غيرها.
  </div>

  <div class="card">
    <strong>هو متوسط على العيّنات.</strong> يصف متوسط مربع الخطأ الطريقة، لا خطأ التقدير الواحد الذي بين يديك.
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تعريف التحيز بدقة</li>
        <li>تعريف التباين بدقة</li>
        <li>تعريف متوسط مربع الخطأ</li>
        <li>اشتقاق تفكيك متوسط مربع الخطأ</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        ندرس الآن عدم التحيز بتفصيل أكبر، ونتعرف على طرائق تصحيح التحيز.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/estimator-properties/unbiasedness-and-bias-correction/">
          تابع إلى الدرس 2 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الوحدة السابقة</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/maximum-likelihood-estimation/" style="color:#1a73e8; text-decoration:underline;">
            الوحدة 3: التقدير بالإمكان الأعظم
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
