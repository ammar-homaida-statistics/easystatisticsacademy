---
layout: default
title: "الاستقلال وتماثل التوزيع وافتراضات النموذج"
description: "البيانات المستقلة المتماثلة التوزيع: الكثافة المشتركة، وأمثلة تغيب فيها إحدى الخاصيتين، وأثر العناقيد في الخطأ المعياري مع حساب أثر التصميم."
permalink: /ar/mathematical-statistics/statistical-models/iid-and-modeling-assumptions/
lang: ar
sidebar: false
learning_resource: true
translation_pair: iid-and-modeling-assumptions
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 1</span>
        <span class="badge">الدرس 3</span>
        <span class="badge">الاستقلال وتماثل التوزيع</span>
        <span class="badge">الافتراضات</span>
      </div>

      <h1>3. الاستقلال وتماثل التوزيع وافتراضات النموذج</h1>
      <p><a href="/mathematical-statistics/statistical-models/iid-and-modeling-assumptions/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">
        تفترض نتائج كثيرة في نظرية التقدير مشاهدات مستقلة من توزيع واحد. الافتراض مريح، لكن تصميم الدراسة هو الذي يقرر هل هو معقول.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/statistical-models/">العودة إلى الوحدة 1</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        الاستقلال وتماثل التوزيع ادعاءان مختلفان.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      تعريف الاستقلال وتماثل التوزيع، ومعرفة كيف يشكّلان التوزيع المشترك، والتعرف على البيانات التي تخالفهما.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) التعريف</h2>
  </div>

  <p>
    تكون المشاهدات <span dir="ltr" style="white-space:nowrap">X₁, …, X<sub>n</sub></span> <strong>مستقلة ومتماثلة التوزيع</strong> <span dir="ltr" style="white-space:nowrap">(IID)</span> إذا كانت مستقلة ولها كلها التوزيع نفسه. وعندئذ تكون كثافتها المشتركة
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    f(x_1,\dots,x_n;\,\theta)=\prod_{i=1}^{n} f(x_i;\,\theta).
    \]</div>
  </div>
  <p>
    الاستقلال هو الذي يعطي حاصل الضرب. وتماثل التوزيع هو الذي يعطي <span dir="ltr" style="white-space:nowrap">f</span> نفسها و<span dir="ltr" style="white-space:nowrap">θ</span> نفسها في كل عامل.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) خاصيتان منفصلتان</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="أمثلة بوجود الاستقلال وتماثل التوزيع ودونهما">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">مستقلة؟</th><th scope="col">متماثلة؟</th><th scope="col">مثال</th></tr></thead>
      <tbody>
        <tr><th scope="row">نعم</th><td>نعم</td><td>رميات قطعة نقود واحدة</td></tr>
        <tr><th scope="row">نعم</th><td>لا</td><td>الانحدار: يتغير المتوسط مع <span dir="ltr" style="white-space:nowrap">x</span></td></tr>
        <tr><th scope="row">لا</th><td>نعم</td><td>عدة تلاميذ من كل صف مختار عشوائيًا</td></tr>
        <tr><th scope="row">لا</th><td>لا</td><td>مبيعات يومية فيها اتجاه عام وأثر يمتد من يوم إلى آخر</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    في الصف الثالث من الجدول لكل تلميذ، إذا أُخذ وحده، التوزيع نفسه. لكن تلاميذ الصف الدراسي الواحد يشتركون في المعلم، فنتائجهم مرتبطة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) ماذا يعطينا الاستقلال مع تماثل التوزيع؟</h2>
  </div>

  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \ell(\theta)=\sum_{i=1}^{n}\log f(x_i;\,\theta).
    \]</div>
  </div>
  <p>
    يكون لوغاريتم الإمكان مجموع حدود مستقلة ومتماثلة التوزيع، فينطبق عليه قانون الأعداد الكبيرة ونظرية الحد المركزي عندما توجد العزوم اللازمة. والاستقلال وحده يعطي مجموعًا أيضًا، لكن لكل حد عندئذ كثافته الخاصة.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) عندما يغيب الاستقلال</h2>
  </div>

  <p>
    <strong>السلاسل الزمنية.</strong> إذا اعتمدت كل قيمة على القيمة السابقة لها فقط، فالكثافة المشتركة هي
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    f(x_1;\,\theta)\prod_{i=2}^{n} f(x_i\mid x_{i-1};\,\theta).
    \]</div>
  </div>
  <p>
    <strong>العناقيد.</strong> لتكن في كل عنقود <span dir="ltr" style="white-space:nowrap">m</span> مشاهدة، وليكن الارتباط داخل العنقود <span dir="ltr" style="white-space:nowrap">ρ</span>. يُضرب تباين المتوسط العام في أثر التصميم
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    1+(m-1)\rho.
    \]</div>
  </div>
  <div class="card">
    <strong>مثال.</strong> مع صفوف من 20 تلميذًا و<span dir="ltr" style="white-space:nowrap">ρ = 0.05</span> يكون أثر التصميم 1.95. والخطأ المعياري الحقيقي هو <span dir="ltr" style="white-space:nowrap">√1.95 = 1.40</span> مرة قيمته بافتراض الاستقلال وتماثل التوزيع. الارتباط الصغير مهم عندما تكون العناقيد كبيرة، ويحمل 1,000 تلميذ عن المتوسط معلومات تعادل تقريبًا ما يحمله 513 تلميذًا مستقلًا.
  </div>
  <p>
    للارتباط السالب الأثر المعاكس: تبالغ عندئذ صيغة الاستقلال وتماثل التوزيع في الخطأ المعياري.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) من أين يأتي هذا الافتراض؟</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li>من التصميم: تدعم المعاينة العشوائية والتوزيع العشوائي على المجموعات الاستقلال.</li>
      <li>من معرفة العملية: القياسات المتكررة والأسر والأماكن والزمن تولّد اعتمادًا.</li>
      <li>ليس من كبر العيّنة. فمزيد من البيانات من العناقيد القليلة نفسها لا يعالج الاعتماد.</li>
    </ul>
  </div>
  <p>
    تعطي المعاينة دون إرجاع من مجتمع منتهٍ مشاهدات معتمدة بعضها على بعض قليلًا. وإذا كانت العيّنة جزءًا صغيرًا من المجتمع فيُهمَل هذا الأثر عادة.
  </p>
  <p>
    عندما لا يصح الاستقلال وتماثل التوزيع تبقى طريقة الإمكان صالحة، لكن على التوزيع المشترك أن يصف الاعتماد.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>كتابة الكثافة المشتركة لعيّنة مستقلة ومتماثلة التوزيع</li>
        <li>الفصل بين الاستقلال وتماثل التوزيع</li>
        <li>حساب أثر التصميم</li>
        <li>التعرف على الاعتماد من تصميم الدراسة</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        نفحص الآن أمثلة محددة على النماذج المعلمية.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/statistical-models/examples-of-parametric-models/">
          تابع إلى الدرس 4 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/statistical-models/parameter-space-and-identifiability/">
            الدرس 2: فضاء المعلمة وقابلية التحديد
          </a>
        </div>
      </div>
    </div>
  </div>
</section>
