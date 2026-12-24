---
layout: default
title: "الإمكان ولوغاريتم الإمكان"
description: "إمكان العيّنة ولوغاريتمه: تتحول حواصل الضرب إلى مجاميع، ويُتجنَّب التقريب إلى الصفر في الحاسوب، ويبقى موضع القيمة العظمى نفسه. مثال برنولي بأعداد محسوبة."
permalink: /ar/mathematical-statistics/likelihood-and-log-likelihood/likelihood-and-log-likelihood/
lang: ar
sidebar: false
learning_resource: true
translation_pair: likelihood-log-likelihood-lesson
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 2</span>
        <span class="badge">الدرس 2</span>
        <span class="badge">الإمكان</span>
        <span class="badge">تحويل لوغاريتمي</span>
      </div>

      <h1>2. الإمكان ولوغاريتم الإمكان</h1>
      <p><a href="/mathematical-statistics/likelihood-and-log-likelihood/likelihood-and-log-likelihood/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">
        الإمكان هو الكائن المركزي في التقدير المعلمي. ويحمل لوغاريتم الإمكان المعلومات نفسها في صورة أسهل استخدامًا.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/likelihood-and-log-likelihood/">العودة إلى الوحدة 2</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        للدالتين <span dir="ltr" style="white-space:nowrap">L</span> و<span dir="ltr" style="white-space:nowrap">ℓ</span> موضع القيمة العظمى نفسه.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      كتابة إمكان العيّنة وأخذ لوغاريتمه، وشرح لماذا تستخدم كل الحسابات تقريبًا اللوغاريتم.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) إمكان العيّنة</h2>
  </div>

  <p>
    الإمكان هو الاحتمال المشترك أو الكثافة المشتركة للعيّنة كلها، مقروءًا دالةً في <span dir="ltr" style="white-space:nowrap">θ</span>. وإذا كانت المشاهدات مستقلة ولها الكثافة نفسها <span dir="ltr" style="white-space:nowrap">f(x; θ)</span> فهو حاصل ضرب:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    L(\theta)=\prod_{i=1}^{n} f(x_i;\,\theta).
    \]</div>
  </div>
  <p>
    يبقى الإمكان موجودًا دون الاستقلال، لكنه ليس حاصل الضرب هذا. ويجب أن يأتي عندئذ من التوزيع المشترك.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) لوغاريتم الإمكان</h2>
  </div>

  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \ell(\theta)=\log L(\theta)=\sum_{i=1}^{n}\log f(x_i;\,\theta).
    \]</div>
  </div>
  <p>
    اللوغاريتم المستخدم هو الطبيعي. يصبح حاصل الضرب مجموعًا فيه حد لكل مشاهدة. وإذا كان <span dir="ltr" style="white-space:nowrap">L(θ) = 0</span> نضع <span dir="ltr" style="white-space:nowrap">ℓ(θ) = −∞</span>.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) لماذا نستخدم اللوغاريتم؟</h2>
  </div>

  <div class="grid grid-2">
    <div class="card">
      <h3>موضع القيمة العظمى نفسه</h3>
      <p style="margin:0;">اللوغاريتم متزايد تمامًا، فتبلغ <span dir="ltr" style="white-space:nowrap">L</span> و<span dir="ltr" style="white-space:nowrap">ℓ</span> أكبر قيمة عند <span dir="ltr" style="white-space:nowrap">θ</span> نفسها.</p>
    </div>
    <div class="card">
      <h3>مشتقات بسيطة</h3>
      <p style="margin:0;">مشتقة المجموع هي مجموع المشتقات.</p>
    </div>
    <div class="card">
      <h3>استقرار عددي</h3>
      <p style="margin:0;">يصبح حاصل ضرب أعداد صغيرة كثيرة 0 في الحاسوب، ولا يحدث هذا للمجموع.</p>
    </div>
    <div class="card">
      <h3>الدقة</h3>
      <p style="margin:0;">يخبرنا انحناء <span dir="ltr" style="white-space:nowrap">ℓ</span> عند قيمتها العظمى بمدى دقة تقدير <span dir="ltr" style="white-space:nowrap">θ</span>.</p>
    </div>
  </div>
  <p>
    <strong>التقريب إلى الصفر عمليًا.</strong> لـ 2,000 رمية لقطعة نقود عادلة يساوي الإمكان عند <span dir="ltr" style="white-space:nowrap">p = 0.5</span> نحو <span dir="ltr" style="white-space:nowrap">10<sup>−602</sup></span>. وأصغر عدد موجب بالدقة المزدوجة نحو <span dir="ltr" style="white-space:nowrap">5 × 10<sup>−324</sup></span>، فيُخزَّن حاصل الضرب على أنه 0. أما لوغاريتم الإمكان فهو <span dir="ltr" style="white-space:nowrap">−1386.3</span> ولا يسبب أي مشكلة.
  </p>
  <pre style="max-width:100%;overflow-x:auto" tabindex="0"><code>import numpy as np
f = np.full(2000, 0.5)      # P(x_i) for each toss
print(np.prod(f))           # 0.0
print(np.sum(np.log(f)))    # -1386.29...</code></pre>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) مثال: نموذج برنولي</h2>
  </div>

  <p>
    ليكن <span dir="ltr" style="white-space:nowrap">s</span> عدد النجاحات في <span dir="ltr" style="white-space:nowrap">n</span> محاولة مستقلة. عندئذ
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \ell(p)=s\log p+(n-s)\log(1-p).
    \]</div>
  </div>
  <p>
    عند <span dir="ltr" style="white-space:nowrap">s = 7</span> و<span dir="ltr" style="white-space:nowrap">n = 10</span>:
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="لوغاريتم الإمكان لثلاث قيم لاحتمال النجاح عند سبعة نجاحات في عشر محاولات">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col"><span dir="ltr" style="white-space:nowrap">p</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">ℓ(p)</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">ℓ(p) − ℓ(0.7)</span></th></tr></thead>
      <tbody>
        <tr><th scope="row">0.5</th><td><span dir="ltr" style="white-space:nowrap">−6.931</span></td><td><span dir="ltr" style="white-space:nowrap">−0.823</span></td></tr>
        <tr><th scope="row">0.7</th><td><span dir="ltr" style="white-space:nowrap">−6.109</span></td><td>0.000</td></tr>
        <tr><th scope="row">0.9</th><td><span dir="ltr" style="white-space:nowrap">−7.645</span></td><td><span dir="ltr" style="white-space:nowrap">−1.537</span></td></tr>
      </tbody>
    </table>
  </div>
  <p>
    الفرق بين قيمتين للوغاريتم الإمكان هو لوغاريتم نسبة إمكان. وبما أن <span dir="ltr" style="white-space:nowrap">e<sup>0.823</sup> = 2.28</span> فالبيانات تدعم <span dir="ltr" style="white-space:nowrap">p = 0.7</span> بنحو 2.28 مرة قدر دعمها لـ <span dir="ltr" style="white-space:nowrap">p = 0.5</span>.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) نقطتان عمليتان</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li><strong>الثوابت.</strong> يمكن حذف الحدود التي لا تحتوي على <span dir="ltr" style="white-space:nowrap">θ</span> عند البحث عن القيمة العظمى أو عند مقارنة قيم <span dir="ltr" style="white-space:nowrap">θ</span> في نموذج واحد. واحتفظ بها عند مقارنة نماذج مختلفة، مثلًا بمعيار <span dir="ltr" style="white-space:nowrap">AIC</span>، لأن الثوابت المحذوفة قد تختلف.</li>
      <li><strong>الأعداد الصفرية.</strong> إذا كان <span dir="ltr" style="white-space:nowrap">s = 0</span> فالحد <span dir="ltr" style="white-space:nowrap">s log p</span> يساوي 0 حتى عند <span dir="ltr" style="white-space:nowrap">p = 0</span>. وإذا كان <span dir="ltr" style="white-space:nowrap">s &gt; 0</span> فإن <span dir="ltr" style="white-space:nowrap">ℓ(0) = −∞</span>: يستحيل النجاح عندما يكون <span dir="ltr" style="white-space:nowrap">p = 0</span>.</li>
    </ul>
  </div>
  <p>
    يكون لوغاريتم الإمكان عادةً سالبًا للبيانات المنفصلة. وقد يكون موجبًا للبيانات المتصلة، لأن الكثافة قد تتجاوز 1. ولا معنى للإشارة وحدها.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>كتابة إمكان عيّنة مستقلة</li>
        <li>تحويل حاصل الضرب إلى مجموع</li>
        <li>شرح التقريب إلى الصفر وكيف يتجنبه اللوغاريتم</li>
        <li>قراءة فروق لوغاريتم الإمكان على أنها نِسب إمكان</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        نقدم الآن دالة الدرجة، وهي مشتقة لوغاريتم الإمكان.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/likelihood-and-log-likelihood/score-function/">
          تابع إلى الدرس 3 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/probability-vs-likelihood/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 1: الاحتمال مقابل الإمكان
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
