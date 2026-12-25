---
layout: default
title: "التقدير النقطي البايزي (تمهيد)"
description: "التوزيع القبلي والإمكان والتوزيع البعدي، والمتوسط والوسيط والمنوال البعدي، ومتى يكون التقدير البايزي أدق من نسبة العيّنة."
permalink: /ar/mathematical-statistics/alternative-estimation-methods/bayesian-point-estimation-preview/
lang: ar
sidebar: false
learning_resource: true
translation_pair: bayesian-point-estimation-preview
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 7</span>
        <span class="badge">الدرس 3</span>
        <span class="badge">بايزي</span>
        <span class="badge">التوزيع البعدي</span>
      </div>

      <h1>3. التقدير النقطي البايزي (تمهيد)</h1>
      <p><a href="/mathematical-statistics/alternative-estimation-methods/bayesian-point-estimation-preview/" lang="en" dir="ltr">English version</a></p>

      <p class="lead">
        يصف التقدير البايزي عدم اليقين في المعلمات بتوزيعات احتمالية، ويجمع المعلومات القبلية مع البيانات من خلال التوزيع البعدي.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/alternative-estimation-methods/">العودة إلى الوحدة 7</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        في التفكير البايزي يُنمذَج عدم اليقين في المعلمات صراحةً.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      فهم كيف يجمع التقدير البايزي بين المعتقدات القبلية والبيانات، وتعريف مقدِّر الكثافة البعدية العظمى (MAP) ومقدِّر المتوسط البعدي.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) القبلي والإمكان والبعدي</h2>
  </div>

  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    p(\theta\mid x) = \frac{p(x\mid\theta)\,p(\theta)}{p(x)}
    \]</div>
  </div>
  <p>
    يصف التوزيع القبلي <span dir="ltr" style="white-space:nowrap">p(θ)</span> عدم اليقين في θ قبل البيانات، ويُدخل الإمكان <span dir="ltr" style="white-space:nowrap">p(x | θ)</span> البيانات، ويصف التوزيع البعدي <span dir="ltr" style="white-space:nowrap">p(θ | x)</span> عدم اليقين بعدها. والتوزيع البعدي هو النتيجة الكاملة، وما التقدير النقطي إلا ملخص له.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) مثال محلول: نسبة</h2>
  </div>

  <p>
    لنفترض أننا شاهدنا 7 نجاحات في 10 محاولات واستخدمنا التوزيع القبلي <span dir="ltr" style="white-space:nowrap">Beta(2, 2)</span> المتمركز عند 0.5. توزيع بيتا القبلي <strong>مرافق</strong> لإمكان ذي الحدين: فالتوزيع البعدي توزيع بيتا أيضًا، ولا نفعل سوى إضافة الأعداد.
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \text{Beta}(2+7,\;2+3) = \text{Beta}(9,\,5)
    \]</div>
  </div>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="تقديرات نقطية لنسبة من البيانات نفسها">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>7 نجاحات في 10 محاولات</caption>
      <thead><tr><th scope="col">التقدير</th><th scope="col">الصيغة</th><th scope="col">القيمة</th></tr></thead>
      <tbody>
        <tr><th scope="row">الإمكان الأعظم</th><td><span dir="ltr">7/10</span></td><td><span dir="ltr">0.700</span></td></tr>
        <tr><th scope="row">المتوسط البعدي</th><td><span dir="ltr">9/14</span></td><td><span dir="ltr">0.643</span></td></tr>
        <tr><th scope="row">الوسيط البعدي</th><td>عدديًا</td><td><span dir="ltr">0.650</span></td></tr>
        <tr><th scope="row">المنوال البعدي (MAP)</th><td><span dir="ltr">8/12</span></td><td><span dir="ltr">0.667</span></td></tr>
      </tbody>
    </table>
  </div>
  <p>
    المتوسط البعدي متوسط مرجّح للمتوسط القبلي ونسبة العيّنة. ويعادل التوزيع القبلي 4 محاولات سابقة:
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \frac{9}{14} = \frac{4}{14}(0.5)+\frac{10}{14}(0.7).
    \]</div>
  </div>
  <p>
    كلما زادت البيانات قلّ وزن التوزيع القبلي. فمع 700 نجاح في <span dir="ltr">1,000</span> محاولة يكون المتوسط البعدي <span dir="ltr" style="white-space:nowrap">702/1004 = 0.699</span>.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) أي تقدير نقطي نختار؟</h2>
  </div>

  <p>
    يتوقف الاختيار على طريقة معاقبة الأخطاء:
  </p>
  <div class="grid grid-2">

    <div class="card">
      <h3>المتوسط البعدي</h3>
      <p style="margin:0;">
        يصغّر القيمة المتوقعة البعدية لمربع الخطأ، إذا كان التباين البعدي منتهيًا.
      </p>
    </div>

    <div class="card">
      <h3>الوسيط البعدي</h3>
      <p style="margin:0;">
        يصغّر القيمة المتوقعة البعدية للخطأ المطلق.
      </p>
    </div>

    <div class="card">
      <h3>المنوال البعدي (MAP)</h3>
      <p style="margin:0;">
        النقطة ذات الكثافة البعدية العليا. ومع توزيع قبلي مستوٍ يساوي مقدِّر الإمكان الأعظم.
      </p>
    </div>

    <div class="card">
      <h3>التوزيع البعدي كله</h3>
      <p style="margin:0;">
        تقول فترة المصداقية (Credible interval) أكثر مما يقوله أي عدد منفرد. والفترة المركزية 95% هنا من 0.386 إلى 0.861.
      </p>
    </div>

  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) تنبيه بشأن MAP</h2>
  </div>

  <div class="card">
    في المعلمة المتصلة ليست قيمة MAP «القيمة الأكثر احتمالًا»: فاحتمال كل قيمة منفردة يساوي الصفر. إنها أعلى نقطة في الكثافة، والكثافة تتغير عندما يتغير مقياس المعلمة.
  </div>
  <p>
    في المثال يساوي تقدير MAP للنسبة p القيمة 0.667. وإذا كُتب التوزيع البعدي نفسه بدلالة لوغاريتم الأرجحية، قابل منواله <span dir="ltr" style="white-space:nowrap">p = 9/14 = 0.643</span>. فالاحتمالات هي نفسها، لكن القمة تحركت. أما مقدِّر الإمكان الأعظم والوسيط البعدي فلا يتغيران على هذا النحو.
  </p>
  <p>
    وللسبب نفسه ليس التوزيع القبلي «المستوي» محايدًا تلقائيًا: فالتوزيع المستوي للنسبة p ليس مستويًا للوغاريتم الأرجحية.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) هل التقدير البايزي أدق؟</h2>
  </div>

  <p>
    عبر عيّنات متكررة من قيمة p ثابتة، يمكن الحكم على المتوسط البعدي السابق كأي مقدِّر آخر. وعند <span dir="ltr" style="white-space:nowrap">n = 10</span> يكون متوسط مربع خطئه بالضبط
  </p>
  <div class="card">
    <div class="esa-math-ltr" dir="ltr">\[
    \frac{10\,p(1-p)+(2-4p)^2}{14^2}.
    \]</div>
  </div>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="متوسط مربع الخطأ لنسبة العيّنة وللمتوسط البعدي عند n = 10">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>متوسط مربع الخطأ، <span dir="ltr" style="white-space:nowrap">n = 10</span></caption>
      <thead><tr><th scope="col">قيمة p الحقيقية</th><th scope="col">نسبة العيّنة</th><th scope="col">المتوسط البعدي</th></tr></thead>
      <tbody>
        <tr><th scope="row"><span dir="ltr">0.5</span></th><td><span dir="ltr">0.0250</span></td><td><span dir="ltr">0.0128</span></td></tr>
        <tr><th scope="row">0.3 أو 0.7</th><td><span dir="ltr">0.0210</span></td><td><span dir="ltr">0.0140</span></td></tr>
        <tr><th scope="row">0.1 أو 0.9</th><td><span dir="ltr">0.0090</span></td><td><span dir="ltr">0.0177</span></td></tr>
      </tbody>
    </table>
  </div>
  <p>
    يفيد التوزيع القبلي عندما تكون القيمة الحقيقية قريبة من مركزه، ويضر عندما تكون بعيدة عنه. وهذا موضوع الدرس التالي.
  </p>
  <p class="muted-mini">
    ينبغي ذكر التوزيع القبلي مع النتائج، والتحقق منها بتوزيعات قبلية معقولة أخرى.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>تحديث توزيع بيتا القبلي ببيانات ذات الحدين</li>
        <li>ربط المتوسط والوسيط والمنوال بدوال الخسارة</li>
        <li>معرفة أن MAP يتوقف على مقياس المعلمة</li>
        <li>الحكم على التوزيع القبلي بمتى يفيد ومتى يضر</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>الدرس التالي</h2>
      <p style="margin:0;">
        ندرس الآن الانكماش، حيث يمكن أن يقلل إدخال التحيز خطأ التقدير الكلي.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/ar/mathematical-statistics/alternative-estimation-methods/shrinkage-intuition-preview/">
          تابع إلى الدرس 4 ←
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/alternative-estimation-methods/estimating-equations-preview/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 2: معادلات التقدير
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
