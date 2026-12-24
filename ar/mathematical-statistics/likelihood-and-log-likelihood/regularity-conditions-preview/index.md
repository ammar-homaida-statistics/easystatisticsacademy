---
layout: default
title: "شروط الانتظام (تمهيد)"
description: "لماذا تحتاج نظرية الإمكان إلى افتراضات، وماذا تضمن شروط الانتظام، ومتى تفشل: مثال التوزيع المنتظم الذي تتقارب فيه القيمة العظمى بمعدل مختلف."
permalink: /ar/mathematical-statistics/likelihood-and-log-likelihood/regularity-conditions-preview/
lang: ar
sidebar: false
learning_resource: true
translation_pair: regularity-conditions-preview
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">الوحدة 2</span>
        <span class="badge">الدرس 5</span>
        <span class="badge">الافتراضات</span>
        <span class="badge">النظرية</span>
      </div>

      <h1>5. شروط الانتظام (تمهيد)</h1>
      <p><a href="/mathematical-statistics/likelihood-and-log-likelihood/regularity-conditions-preview/" lang="en" dir="ltr">English version</a></p>
      <p class="lead">
        تصح النتائج القوية لنظرية الإمكان بافتراضات محددة، وتسمى هذه الافتراضات شروط الانتظام.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/ar/mathematical-statistics/likelihood-and-log-likelihood/">العودة إلى الوحدة 2</a>
        <a class="btn btn-outline" href="/ar/">فهرس الدروس العربية</a>
      </div>

      <p class="muted-mini">
        تحتاج النظريات إلى بنية.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>الهدف التعليمي</h2>
    <p>
      فهم لماذا تحتاج نتائج الإمكان، مثل كون متوسط الدرجة صفرًا ومتطابقة معلومات فيشر والتوزيع الطبيعي التقاربي، إلى افتراضات تقنية.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) لماذا نحتاج إلى افتراضات؟</h2>
  </div>

  <div class="card">
    استخدمنا في الدروس السابقة نتائج مثل:
    <div class="esa-math-ltr" dir="ltr">\[
    \mathbb{E}[U(\theta)] = 0
    \]</div>
    و
    <div class="esa-math-ltr" dir="ltr">\[
    I(\theta) = \mathbb{E}[U(\theta)^2].
    \]</div>
  </div>

  <p style="margin-top:.75rem;">
    لا تصح هذه المتطابقات تلقائيًا، بل تحتاج إلى شروط تسمح بالاشتقاق تحت إشارة التكامل.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) شروط انتظام معتادة</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>الملاسة</h3>
      <p style="margin:0;">
        لوغاريتم الإمكان أملس في المعلمة قرب القيمة الحقيقية.
      </p>
    </div>

    <div class="card">
      <h3>معلمة داخلية</h3>
      <p style="margin:0;">
        تقع القيمة الحقيقية للمعلمة داخل فضاء المعلمة، لا على حده.
      </p>
    </div>

    <div class="card">
      <h3>تبديل الاشتقاق والتوقع</h3>
      <p style="margin:0;">
        يمكن تبديل الاشتقاق والتكامل.
      </p>
    </div>

    <div class="card">
      <h3>معلومات منتهية</h3>
      <p style="margin:0;">
        يجب أن تكون معلومات فيشر منتهية وأكبر من الصفر.
      </p>
    </div>

    <div class="card">
      <h3>مجموعة قيم ثابتة</h3>
      <p style="margin:0;">
        لا تعتمد مجموعة القيم الممكنة للبيانات على المعلمة.
      </p>
    </div>

    <div class="card">
      <h3>قابلية التحديد</h3>
      <p style="margin:0;">
        تعطي قيم المعلمة المختلفة توزيعات مختلفة.
      </p>
    </div>

  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) عندما يغيب الانتظام</h2>
  </div>

  <div class="card">
    الأسباب الشائعة هي:
    <ul class="bullets">
      <li><strong>مجموعة قيم تعتمد على المعلمة</strong>، مثل المنتظم على <span dir="ltr" style="white-space:nowrap">(0, θ)</span></li>
      <li><strong>قيمة حقيقية على الحد</strong>، مثل مركّبة تباين تساوي 0</li>
      <li><strong>نماذج خليط فيها مركّبات أكثر من اللازم</strong>، حيث لا تكون بعض المعلمات قابلة للتحديد</li>
      <li><strong>فضاءات معلمات منفصلة</strong>، حيث لا توجد مشتقات</li>
    </ul>
  </div>

  <p>
    الذيول الثقيلة وحدها ليست في هذه القائمة. فليس لتوزيع كوشي متوسط، لكن معلمة موقعه تحقق الشروط، ومعلوماتها <span dir="ltr" style="white-space:nowrap">1/2</span> لكل مشاهدة عند المقياس 1. ومقدِّر الإمكان الأعظم لها طبيعي تقاربيًا، بينما متوسط العيّنة ليس متسقًا أصلًا.
  </p>

  <p class="muted-mini">
    في الحالات المذكورة أعلاه قد لا تصح النتائج التقاربية الكلاسيكية.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) مثال مضاد: المنتظم على <span dir="ltr" style="white-space:nowrap">(0, θ)</span></h2>
  </div>

  <div class="card">
    الإمكان هو <span dir="ltr" style="white-space:nowrap">θ⁻ⁿ</span> عندما تكون <span dir="ltr" style="white-space:nowrap">θ</span> مساوية لأكبر مشاهدة أو أكبر منها، و0 دونها. إذن تقدير الإمكان الأعظم هو القيمة الكبرى:
    <div class="esa-math-ltr" dir="ltr">\[
    \hat{\theta} = X_{(n)} = \max_i X_i.
    \]</div>
    الدرجة ليست صفرًا هناك، بل يقفز الإمكان.
  </div>

  <div class="card">
    للخطأ معدل مختلف ونهاية مختلفة:
    <div class="esa-math-ltr" dir="ltr">\[
    n(\theta - X_{(n)})/\theta
    \xrightarrow{d}
    \text{Exponential}(1).
    \]</div>
  </div>

  <p>
    يتناقص الخطأ مثل <span dir="ltr" style="white-space:nowrap">1/n</span> بدلًا من <span dir="ltr" style="white-space:nowrap">1/√n</span>، ولا يتجاوز التقدير القيمة الحقيقية أبدًا، ونهايته ليست طبيعية. فلا معنى هنا لفترة ثقة من الصورة «التقدير <span dir="ltr" style="white-space:nowrap">± 1.96</span> خطأ معياري».
  </p>

  <div class="table-wrap" tabindex="0" role="region" aria-label="احتمال أن يتجاوز الخطأ بعد تغيير مقياسه القيمة 1">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>القيمة الدقيقة <span dir="ltr" style="white-space:nowrap">(1 − 1/n)ⁿ</span> ونهايتها <span dir="ltr" style="white-space:nowrap">1/e</span></caption>
      <thead><tr><th scope="col"><span dir="ltr" style="white-space:nowrap">n</span></th><th scope="col"><span dir="ltr" style="white-space:nowrap">P(n(θ − max)/θ &gt; 1)</span></th></tr></thead>
      <tbody>
        <tr><td>5</td><td>0.328</td></tr>
        <tr><td>20</td><td>0.358</td></tr>
        <tr><td>100</td><td>0.366</td></tr>
        <tr><td>النهاية</td><td>0.368</td></tr>
      </tbody>
    </table>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) لماذا يهم هذا؟</h2>
  </div>

  <div class="card">
    بشروط الانتظام نحصل على:
    <div class="esa-math-ltr" dir="ltr">\[
    \sqrt{n}(\hat{\theta}-\theta)
    \xrightarrow{d}
    N\left(0, I_1(\theta)^{-1}\right).
    \]</div>
  </div>

  <p style="margin-top:.75rem;">
    هنا <span dir="ltr" style="white-space:nowrap">I₁(θ)</span> هي المعلومات في مشاهدة <strong>واحدة</strong>. وللبيانات المستقلة المتماثلة التوزيع تكون المعلومات الكلية في الدروس السابقة <span dir="ltr" style="white-space:nowrap">I(θ) = n I₁(θ)</span>، فالتباين التقريبي للمقدِّر هو <span dir="ltr" style="white-space:nowrap">1/I(θ) = 1/(n I₁(θ))</span>.
  </p>

  <p>
    تقوم فترات الثقة واختبار الفرضيات على نتيجة التوزيع الطبيعي التقاربي هذه.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>حصيلة هذا الدرس</h2>
      <ul class="bullets">
        <li>فهم لماذا تحتاج نظرية الإمكان إلى افتراضات</li>
        <li>التعرف على شروط الانتظام الشائعة</li>
        <li>تحديد الحالات التي قد تفشل فيها النظرية</li>
        <li>التهيئة للنظرية التقاربية لمقدِّر الإمكان الأعظم</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>الوحدة التالية</h2>
      <p style="margin:0;">
        نبني الآن المقدِّرات رسميًا باستخدام الإمكان.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/maximum-likelihood-estimation/" hreflang="en" lang="en" dir="ltr">
          Continue to Block 3 — Maximum Likelihood Estimation (English)
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">الدرس السابق</div>
        <div class="mini-body">
          <a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/observed-vs-expected-information/" style="color:#1a73e8; text-decoration:underline;">
            الدرس 4: المعلومات المشاهدة مقابل المعلومات المتوقعة
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
