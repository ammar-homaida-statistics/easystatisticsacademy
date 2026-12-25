---
layout: default
title: "التجارب"
seo_title: "التجارب في الإحصاء"
description: "درس عربي في التجارب والتوزيع العشوائي على المجموعات، مع مختبر تفاعلي يقارن التوزيع العشوائي بالاختيار الشخصي وعدم التوازن بالصدفة."
permalink: /ar/foundations/experiments/
lang: ar
sidebar: false
learning_resource: true
translation_pair: fnd-experiments
---

<section class="hero hero-section">
  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">السببية</span>
      <span class="badge">الضبط</span>
      <span class="badge">التوزيع العشوائي</span>
    </div>

    <h1>التجارب</h1>
    {% include lab-noscript.html %}

    <p><a href="/foundations/experiments/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">
      تدعم التجارب الاستنتاجات السببية بضبط الظروف واستخدام التوزيع العشوائي.
    </p>

    <div class="hero-actions">
      <a class="btn" href="#content">ابدأ الدرس</a>
      <a class="btn btn-outline" href="/ar/">الدروس العربية</a>
    </div>

  </div>
</section>

<section class="section" id="content">

    <div class="section-block">
    <h2>ما التجربة؟</h2>

    <p>
      التجربة دراسة يتحكم فيها الباحثون بالمتغيرات ويغيّرونها عمدًا.
    </p>

    <ul class="bullets">
      <li>إدخال معالجة</li>
      <li>ضبط الظروف</li>
      <li>مشاهدة النتائج</li>
    </ul>

    <p>
      تتضمن التجارب تدخلًا، على خلاف الدراسات الرصدية.
    </p>
  </div>

    <div class="section-block">
    <h2>المكونات الأساسية</h2>

    <p><strong>1. المعالجة</strong></p>
    <ul class="bullets">
      <li>الظرف المطبَّق (مثل دواء أو طريقة أو تدخل)</li>
    </ul>

    <p><strong>2. المجموعة الضابطة</strong></p>
    <ul class="bullets">
      <li>المجموعة التي لا تتلقى المعالجة</li>
    </ul>

    <p><strong>3. المجموعة التجريبية</strong></p>
    <ul class="bullets">
      <li>المجموعة التي تتلقى المعالجة</li>
    </ul>

    <p><strong>4. متغير النتيجة</strong></p>
    <ul class="bullets">
      <li>النتيجة التي تُقاس</li>
    </ul>
  </div>

    <div class="section-block">
    <h2>التوزيع العشوائي (عنصر حاسم)</h2>

    <p>
      يوزَّع المشاركون عشوائيًا على المجموعات.
    </p>

    <ul class="bullets">
      <li>يمنع الفروق المنهجية بين من يتلقون المعالجة ومن لا يتلقونها</li>
      <li>يوازن المتغيرات المقيسة والخفية في المتوسط</li>
      <li>لا يترك بين المجموعات قبل المعالجة إلا فروق الصدفة</li>
    </ul>

    <p>
  هذا ما يسمح بالاستنتاجات السببية مع تصميم تجريبي سليم.
</p>
  </div>

  <div class="section-block">
  <h2>التوزيع العشوائي مقابل المعاينة العشوائية</h2>

  <p>
    هاتان فكرتان مختلفتان:
  </p>

  <ul class="bullets">
    <li><strong>المعاينة العشوائية:</strong> كيف يُختار المشاركون</li>
    <li><strong>التوزيع العشوائي:</strong> كيف يوضع المشاركون في المجموعات</li>
  </ul>

  <p>
    يتيح التوزيع العشوائي الاستنتاجات السببية. وتتيح المعاينة العشوائية التعميم على المجتمع.
  </p>
</div>

  <div class="section-block">
  <h2>مثال</h2>

  <p>
    يُختبر دواء جديد بتجربة:
  </p>

  <ul class="bullets">
    <li>يوزَّع المشاركون عشوائيًا على مجموعتين</li>
    <li>المجموعة أ ← تتلقى الدواء</li>
    <li>المجموعة ب ← تتلقى دواءً وهميًا</li>
  </ul>

  <p>
    ولأن التوزيع عشوائي، لا تختلف المجموعتان قبل المعالجة إلا بالصدفة.
  </p>

  <p>
    إذا اختلفت النتائج أكثر مما تفسره الصدفة، أمكننا أن ننسب الفرق إلى المعالجة لا إلى عوامل أخرى.
  </p>
</div>

<div class="section-block">
  <h2>مثال: اختبار نسختين</h2>

  <p>
    تريد شركة اختبار نسختين من موقع إلكتروني:
  </p>

  <ul class="bullets">
    <li>المجموعة أ ← ترى النسخة الأصلية</li>
    <li>المجموعة ب ← ترى تصميمًا جديدًا</li>
  </ul>

  <p>
    يوزَّع المستخدمون عشوائيًا على النسختين.
  </p>

  <p>
    تقارن الشركة نتائج مثل:
  </p>

  <ul class="bullets">
    <li>معدل النقر</li>
    <li>معدل الشراء</li>
  </ul>

  <p>
    ولأن التوزيع عشوائي، يمكن أن ننسب إلى تغيير التصميم فرقًا أكبر مما تفسره الصدفة.
  </p>
</div>

<img src="{{ '/foundations/images/experiment-random-assignment.png' | relative_url }}" width="800" height="500" 
     alt="رسم يوضح التوزيع العشوائي للمشاركين على مجموعتين" 
     style="margin-top:15px; max-width:100%; height:auto;">

     <p>
يوزَّع المشاركون عشوائيًا على المجموعات، فتكون المجموعات قابلة للمقارنة في المتوسط.
</p>

    <div class="concept-box" id="esa-assign-lab" data-locale="ar" aria-labelledby="esa-assign-title" style="min-width:0;overflow-wrap:anywhere">
    <h2 id="esa-assign-title">مختبر تفاعلي: توزيع عشوائي أم اختيار شخصي؟</h2>
    <p>يُختبر برنامج تدريبي. يمارس نصف الأشخاص الرياضة بانتظام من قبل، وتضيف هذه العادة وحدها 10 نقاط إلى درجتهم. ولا يعرف الباحث من لديه هذه العادة.</p>
    <ul class="bullets">
      <li><strong>توزيع عشوائي:</strong> تضع الصدفة نصف الأشخاص في البرنامج</li>
      <li><strong>اختيار شخصي:</strong> ينضم من لديهم العادة باحتمال 80%، وينضم الآخرون باحتمال 20%</li>
    </ul>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:1rem">
    <label>عدد الأشخاص (زوجي)
    <input id="esa-assign-n" type="number" dir="ltr" min="20" max="1000" step="2" value="40" style="display:block;width:100%"></label>
    <label>الأثر الحقيقي للبرنامج
    <input id="esa-assign-effect" type="number" dir="ltr" min="-10" max="10" step="any" value="2" style="display:block;width:100%"></label>
    <label>البذرة العشوائية
    <input id="esa-assign-seed" type="number" dir="ltr" min="1" max="2147483646" step="1" value="134" style="display:block;width:100%"></label>
    </div>
    <p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
    <button type="button" class="btn btn-outline" id="esa-assign-large">1000 شخص</button>
    <button type="button" class="btn btn-outline" id="esa-assign-new">دراسات جديدة</button>
    <button type="button" class="btn btn-outline" id="esa-assign-reset">إعادة</button>
    </p>
    <p id="esa-assign-status" role="status" aria-live="polite"></p>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="نتائج التصميمين">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
    <caption>نتائج التصميمين</caption>
    <thead><tr><th scope="col">النتيجة</th><th scope="col">توزيع عشوائي</th><th scope="col">اختيار شخصي</th></tr></thead>
    <tbody id="esa-assign-table"></tbody>
    </table>
    </div>
    <figure style="margin:0;max-width:460px">
    <svg id="esa-assign-chart" viewBox="0 0 360 224" role="img" dir="ltr" aria-label="التقديرات من 2000 دراسة لكل تصميم" style="width:100%;height:auto"></svg>
    <figcaption>الآثار المقدَّرة من 2000 دراسة لكل تصميم. يبيّن الخط المتقطع الأثر الحقيقي.</figcaption>
    </figure>
    <p>مع الاختيار الشخصي يكون 80% من مجموعة البرنامج ممن لديهم العادة، مقابل 20% في المجموعة الأخرى. تضيف هذه الفجوة البالغة 60 نقطة مئوية <span dir="ltr" style="white-space:nowrap">0.6 × 10 = 6</span> نقاط إلى التقدير في المتوسط، ولا تزيلها زيادة عدد الأشخاص. أما مع التوزيع العشوائي فمتوسط الخطأ صفر، لكن دراسة صغيرة واحدة قد تبقى غير متوازنة بالصدفة.</p>
  </div>
  <script src="/js/random-assignment-lab.js" defer></script>

    <div class="section-block">
    <h2>لماذا تُظهر التجارب السببية؟</h2>

    <ul class="bullets">
      <li>يُبقي الضبط الظروف الأخرى متماثلة</li>
      <li>يزيل التوزيع العشوائي الإرباك المنهجي؛ ويبقى عدم التوازن الناتج عن الصدفة، ويقل كلما كبرت المجموعات</li>
      <li>تقدّر المقارنة الأثر</li>
    </ul>

    <p>
  لهذا تُعد التجارب الجيدة التصميم المعيار الذهبي للاستدلال السببي.
</p>
  </div>

    <div class="section-block">
    <h2>القيود</h2>

    <ul class="bullets">
      <li>قد تكون مكلفة</li>
      <li>قد تكون غير أخلاقية (مثل التعريض لضرر)</li>
      <li>غير ممكنة أحيانًا</li>
      <li>قد لا تنطبق النتائج خارج ظروف الدراسة</li>
    </ul>
  </div>

  <div class="section-block">
  <h2>الصلاحية الداخلية مقابل الصلاحية الخارجية</h2>

  <p>
    تتميز التجارب الجيدة التنفيذ بقوة <strong>الصلاحية الداخلية</strong> (الاستنتاجات السببية داخل الدراسة).
  </p>

  <p>
    لكنها قد تكون أضعف في <strong>الصلاحية الخارجية</strong> (تعميم النتائج على مجتمعات أو ظروف أخرى).
  </p>
</div>

    <div class="section-block">
  <h2>الرصد مقابل التجربة</h2>

  <ul class="bullets">
    <li>الدراسة الرصدية ← تحدد الارتباطات</li>
    <li>التجربة ← تسمح بالاستدلال السببي مع تصميم سليم</li>
  </ul>

  <p>
    يعتمد الاختيار على الإمكانية والأخلاقيات وأهداف البحث.
  </p>
</div>

    <div class="section-block">
    <h2>خطأ شائع</h2>

    <p>
      قراءة الارتباط كأنه سببية من دون التحقق من تصميم الدراسة.
    </p>

    <p>
      تستند ادعاءات كثيرة في الواقع إلى بيانات رصدية فقط.
    </p>
  </div>

    <div class="section-block">
    <h2>الفكرة الكبرى</h2>

    <p>
      تكون الادعاءات السببية أقوى عندما يحدد الباحث عشوائيًا من يتلقى المعالجة.
    </p>

    <p>
      ومن دون هذا التحكم تحتاج الادعاءات السببية إلى افتراضات أقوى.
    </p>
  </div>

  <div class="section-block">
  <h2>الفكرة الأساسية</h2>

  <p>
    تحتاج السببية إلى تصميم دقيق، لا إلى البيانات وحدها.
  </p>

  <p>
    من دون التوزيع العشوائي تكون الاستنتاجات عن السبب والأثر أقل يقينًا.
  </p>
</div>

    <div class="section-block">
    <h2>ماذا بعد؟</h2>

    <p>
      تغيّر التجارب ما يحدث للناس، ولذلك تحتاج إلى قواعد أخلاقية. وحتى التجارب ليست كاملة.
    </p>

    <p>
      ندرس بعد ذلك:
    </p>

    <ul class="bullets">
      <li>الاعتبارات الأخلاقية في جمع البيانات</li>
      <li>التحيز</li>
      <li>الأخطاء المنهجية</li>
      <li>لماذا قد تبقى النتائج خاطئة</li>
    </ul>
  </div>

</section>

<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>الخطوات التالية</h2>

      <div class="hero-actions">

        <a class="btn btn-outline" href="/ar/foundations/observational-studies/">
          → السابق: الدراسات الرصدية
        </a>

        <a class="btn btn-outline" href="/ar/">
          الدروس العربية
        </a>

        <a class="btn" href="/ar/foundations/ethical-considerations-in-data-collection/">
          التالي: الأخلاقيات في جمع البيانات ←
        </a>

      </div>

    </div>

  </div>
</section>
