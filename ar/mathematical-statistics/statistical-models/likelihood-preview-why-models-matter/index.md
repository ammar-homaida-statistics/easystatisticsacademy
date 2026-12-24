---
layout: default
title: "تمهيد للإمكان: لماذا تهمّ النماذج؟"
description: "كيف يعطي النموذج الإحصائي مع البيانات المشاهدة دالة الإمكان، ومقارنة بين نموذجي بواسون والهندسي على بيانات واحدة، وطرق لا تحتاج إلى نموذج كامل."
permalink: /ar/mathematical-statistics/statistical-models/likelihood-preview-why-models-matter/
lang: ar
sidebar: false
learning_resource: true
translation_pair: likelihood-preview-why-models-matter
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 1</span>
        <span class="badge">الدرس 5</span>
        <span class="badge">الإمكان</span>
        <span class="badge">جسر</span>
      </div>

      <h1>5. تمهيد للإمكان: لماذا تهمّ النماذج؟</h1>
      <p><a href="/mathematical-statistics/statistical-models/likelihood-preview-why-models-matter/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">
        يحدد النموذج والبيانات المشاهدة معًا دالة الإمكان. ونموذج مختلف يعطي إمكانًا مختلفًا للبيانات نفسها.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/statistical-models/">العودة إلى الوحدة 1</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        النموذج + البيانات = الإمكان.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      معرفة كيف يعطي النموذج مع البيانات المشاهدة دالة إمكان، ومقارنة نموذجين على البيانات نفسها، ومعرفة المقدِّرات التي لا تحتاج إلى نموذج كامل.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) من النموذج إلى الإمكان</h2>
  </div>

  <p>
    يعطي النموذج احتمالًا أو كثافة لكل البيانات الممكنة. عوّض البيانات المشاهدة ودع <span dir="ltr" style="white-space:nowrap">θ</span> تتغير، والناتج هو الإمكان. وللمشاهدات المستقلة ذات الكثافة نفسها:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    L(\theta)=\prod_{i=1}^{n} f(x_i;\,\theta).
    \]</div>
  </div>
  <p>
    يقدم النموذج <span dir="ltr" style="white-space:nowrap">f</span> وتقدم الدراسة البيانات. وإذا تغير أي منهما تغير الإمكان.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) مثال: بيانات برنولي</h2>
  </div>

  <p>
    يشاهد كل من شخصين 10 محاولات فيها 7 نجاحات، لكن بترتيب مختلف. ولكليهما الإمكان
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    L(p)=p^{7}(1-p)^{3}.
    \]</div>
  </div>
  <p>
    في هذا النموذج لا يحمل الترتيب معلومات عن <span dir="ltr" style="white-space:nowrap">p</span>. فعدد النجاحات <strong>إحصاءة كافية</strong>. وهذه نتيجة للنموذج: فلو كانت المحاولات معتمدة بعضها على بعض لأمكن أن يهم الترتيب.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) نموذجان وبيانات واحدة</h2>
  </div>

  <p>
    في خمسة أيام كان عدد الأحداث <span dir="ltr" style="white-space:nowrap">0, 0, 1, 2</span> و7، والمتوسط 2. نقارن نموذجين لكل منهما معلمة واحدة. تقدير الإمكان الأعظم في نموذج بواسون هو <span dir="ltr" style="white-space:nowrap">λ = 2</span>. وللنموذج الهندسي على القيم <span dir="ltr" style="white-space:nowrap">0, 1, 2, …</span> الاحتمال <span dir="ltr" style="white-space:nowrap">p(1 − p)<sup>x</sup></span> والمتوسط <span dir="ltr" style="white-space:nowrap">(1 − p)/p</span> وتقدير الإمكان الأعظم <span dir="ltr" style="white-space:nowrap">p = 1/3</span>. ومتوسط كلا النموذجين الملائَمين 2.
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="نموذجا بواسون والهندسي الملائَمان لخمسة أعداد">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">النموذج</th><th scope="col">التباين الملائَم</th><th scope="col">أعظم لوغاريتم إمكان</th></tr></thead>
      <tbody>
        <tr><th scope="row">بواسون</th><td>2</td><td><span dir="ltr" style="white-space:nowrap">−12.29</span></td></tr>
        <tr><th scope="row">الهندسي</th><td>6</td><td><span dir="ltr" style="white-space:nowrap">−9.55</span></td></tr>
      </tbody>
    </table>
  </div>
  <p>
    تباين البيانات، بالقاسم 5، هو 6.8. يسمح النموذج الهندسي بهذا الانتشار ويعطي البيانات احتمالًا أعلى. خمس مشاهدات أقل من أن تكفي لاختيار حاسم، لكن الحساب يبيّن المبدأ.
  </p>
  <div class="card">
    <strong>احتفظ بالثوابت.</strong> حدود مثل <span dir="ltr" style="white-space:nowrap">log x!</span> لا تؤثر في التقدير داخل نموذج بواسون. لكن يجب أن تبقى عند مقارنته بنموذج آخر.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) هل نحتاج إلى الإمكان دائمًا؟</h2>
  </div>

  <p>
    لا. تستخدم عدة طرق راسخة أقل من نموذج كامل:
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="طرق تقدير لا تحتاج إلى توزيع كامل">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">الطريقة</th><th scope="col">ما تحتاج إليه</th></tr></thead>
      <tbody>
        <tr><th scope="row"><a href="/mathematical-statistics/alternative-estimation-methods/method-of-moments/" hreflang="en" lang="en" dir="ltr">Method of moments (English)</a></th><td>صيغ لبعض العزوم</td></tr>
        <tr><th scope="row">المربعات الصغرى</th><td>نموذج للمتوسط</td></tr>
        <tr><th scope="row"><a href="/mathematical-statistics/alternative-estimation-methods/estimating-equations-preview/" hreflang="en" lang="en" dir="ltr">Estimating equations (English)</a></th><td>معادلة قيمتها المتوقعة 0 عند القيمة الحقيقية</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    تحتاج هذه الطرق إلى افتراضات أقل. والثمن في الغالب تباين أكبر عندما يكون النموذج الكامل صحيحًا. وفي المقابل يعطي الإمكان طريقة عامة للحصول على التقديرات والأخطاء المعيارية والاختبارات.
  </p>
  <p>
    وقد تختلف التقديرات نفسها. فللبيانات <span dir="ltr" style="white-space:nowrap">1, 2, 9</span> يعطي النموذج الطبيعي المركز 4، ويعطي نموذج لابلاس 2.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) قبل أن تستخدم الإمكان</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li>هل يمكن أن يولّد النموذج القيم التي شاهدتها؟</li>
      <li>هل افتراض الاستقلال معقول لهذا التصميم؟</li>
      <li>هل يعيد النموذج الملائَم إنتاج السمات التي تهمك، مثل الانتشار والذيلين؟</li>
    </ul>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>بناء الإمكان من نموذج وبيانات</li>
        <li>شرح الكفاية في نموذج برنولي</li>
        <li>مقارنة نموذجين ملائَمين</li>
        <li>ذكر طرق تعمل دون نموذج كامل</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الوحدة التالية</h2>
      <p style="margin:0;">
        نطوّر الآن الإمكان ولوغاريتم الإمكان رسميًا، ومعهما دالة الدرجة والمعلومات.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/likelihood-and-log-likelihood/">
          تابع إلى الوحدة 2 — الإمكان ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/statistical-models/examples-of-parametric-models/">
            الدرس 4: أمثلة على النماذج المعلمية
          </a>
        </div>
      </div>
    </div>
  </div>
</section>
