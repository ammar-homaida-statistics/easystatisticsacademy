---
layout: default
title: "القيم الشاذة"
description: "درس عربي في القيم الشاذة: أنواعها، وأثرها في المتوسط والوسيط، ومتى نحذفها ومتى نبقيها، ولماذا يسبق الفحصُ الحذف."
permalink: /ar/foundations/outliers-conceptual-introduction/
lang: ar
sidebar: false
learning_resource: true
translation_pair: fnd-outliers
---

<section class="hero hero-section">
  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">جودة البيانات</span>
      <span class="badge">القيم المتطرفة</span>
      <span class="badge">التفسير</span>
    </div>

    <h1>القيم الشاذة</h1>

    <p><a href="/foundations/outliers-conceptual-introduction/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">
      القيم الشاذة مشاهدات متطرفة، وقد تكشف معلومات مهمة أو مشكلات جدية في البيانات.
    </p>

    <div class="hero-actions">
      <a class="btn" href="#content">ابدأ الدرس</a>
      <a class="btn btn-outline" href="/ar/">الدروس العربية</a>
    </div>

  </div>
</section>

<section class="section" id="content">

    <div class="section-block">
    <h2>ما القيمة الشاذة؟</h2>

    <p>
      القيمة الشاذة نقطة بيانات بعيدة بصورة غير معتادة عن بقية البيانات.
    </p>

    <p>
      وهي لا تتبع النمط العام لمجموعة البيانات.
    </p>

    <p>
  يعتمد ما نعدّه قيمة شاذة على توزيع البيانات. فالقيمة غير المعتادة في سياق قد تكون عادية في سياق آخر.
</p>
  </div>

    <div class="section-block">
    <h2>مثال بسيط</h2>

    <p>
      انظر إلى القيم الآتية:
    </p>

    <ul class="bullets">
      <li><span dir="ltr">10, 12, 11, 13, 12, 95</span></li>
    </ul>

    <p>
      القيمة <strong>95</strong> أكبر بكثير من بقية القيم، فهي قيمة شاذة.
    </p>
  </div>

  <div class="section-block">
  <h2>نظرة مفاهيمية</h2>

  <p>
    تشكل معظم نقاط البيانات تجمعًا مركزيًا، بينما تقع القيم الشاذة بعيدًا عن هذه المنطقة المركزية.
  </p>

  <p>
    يمكن أن تؤثر هذه القيم المتطرفة في الملخصات تأثيرًا أكبر من عددها.
  </p>

  <img src="{{ '/foundations/images/boxplot-outliers.png' | relative_url }}" width="600" height="400" 
     alt="مخطط صندوقي تظهر فيه قيم شاذة كنقاط خارج الشاربين" 
     style="margin-top:15px; max-width:100%; height:auto;">
     <p>
يلخص المخطط الصندوقي التوزيع، ويبرز القيم الشاذة المحتملة كنقاط خارج الشاربين.
</p>

<p>
نستخدم في دروس لاحقة المدى الربيعي للتنبيه إلى القيم الشاذة المحتملة.
</p>
</div>

    <div class="section-block">
    <h2>أنواع القيم الشاذة</h2>

    <p><strong>1. قيم شاذة طبيعية</strong></p>
    <ul class="bullets">
      <li>مشاهدات حقيقية</li>
      <li>مثال: دخل مرتفع للغاية</li>
    </ul>

    <p><strong>2. قيم شاذة خاطئة</strong></p>
    <ul class="bullets">
      <li>سببها أخطاء</li>
      <li>مثال: خطأ في إدخال البيانات (صفر زائد)</li>
    </ul>
  </div>

  <div class="section-block">
  <h2>القيم الشاذة مقابل الأخطاء</h2>

  <p>
    ليست كل القيم الشاذة أخطاءً.
  </p>

  <ul class="bullets">
    <li>الأخطاء ← ينبغي تصحيحها أو حذفها</li>
    <li>القيم الشاذة الحقيقية ← قد تحمل معلومات مهمة</li>
  </ul>

  <p>
    معاملة كل القيم الشاذة كأخطاء تؤدي إلى تحليل غير صحيح.
  </p>
</div>

    <div class="section-block">
    <h2>لماذا تهمّ القيم الشاذة؟</h2>

    <ul class="bullets">
      <li>يمكن أن تؤثر بقوة في المتوسط الحسابي</li>
      <li>يمكن أن تشوّه التحليل الإحصائي</li>
      <li>قد تشير إلى ظواهر مهمة في الواقع</li>
    </ul>
  </div>

    <div class="section-block">
    <h2>الأثر في المتوسط</h2>

    <p>
      من دون القيمة الشاذة:
    </p>

    <ul class="bullets">
      <li><span dir="ltr" style="white-space:nowrap">10, 11, 12, 12, 13</span> ← المتوسط = 11.6</li>
    </ul>

    <p>
      مع القيمة الشاذة:
    </p>

    <ul class="bullets">
      <li><span dir="ltr" style="white-space:nowrap">10, 11, 12, 12, 13, 95</span> ← المتوسط = 25.5</li>
    </ul>

    <p>
      تغيّر القيمة الشاذة النتيجة تغييرًا كبيرًا.
    </p>
  </div>

  <div class="section-block">
  <h2>المقاييس الحصينة مقابل غير الحصينة</h2>

  <p>
    بعض المقاييس الإحصائية أكثر حساسية للقيم الشاذة من غيرها.
  </p>

  <ul class="bullets">
    <li><strong>المتوسط:</strong> يتأثر بشدة بالقيم الشاذة</li>
    <li><strong>الوسيط:</strong> أكثر حصانة (يساوي 12 مع القيمة 95 ومن دونها)</li>
  </ul>

  <p>
    اختيار الملخصات المناسبة مهم عند وجود قيم شاذة.
  </p>
</div>

    <div class="section-block">
  <h2>خطأ شائع</h2>

  <p>
    حذف القيم الشاذة تلقائيًا من دون فحص.
  </p>

  <p>
    المشكلة:
  </p>

  <ul class="bullets">
    <li>قد تحذف مشاهدات صحيحة</li>
    <li>تُدخل تحيزًا في مجموعة البيانات</li>
    <li>تشوّه التوزيع الحقيقي</li>
  </ul>
</div>

    <div class="section-block">
    <h2>الطريقة الصحيحة</h2>

    <ul class="bullets">
      <li>افحص القيمة الشاذة</li>
      <li>حدّد هل هي خطأ أم قيمة حقيقية</li>
      <li>قرّر بناءً على السياق، لا على قواعد جامدة</li>
      <li>فكّر في تأثير القيمة الشاذة في تحليلك</li>
    </ul>
  </div>

    <div class="section-block">
    <h2>متى ينبغي حذف قيمة شاذة؟</h2>

    <ul class="bullets">
      <li>إذا كانت بوضوح خطأ في القياس أو في إدخال البيانات</li>
      <li>إذا كانت مستحيلة (ماديًا أو منطقيًا)</li>
    </ul>

    <p>
      وفي غير ذلك ينبغي عادةً الإبقاء عليها.
    </p>
  </div>

    <div class="section-block">
    <h2>متى ينبغي الإبقاء على قيمة شاذة؟</h2>

    <ul class="bullets">
      <li>إذا كانت تعكس تباينًا حقيقيًا</li>
      <li>إذا كانت تقدّم معلومات مهمة</li>
      <li>إذا كانت جزءًا من المجتمع محل الاهتمام</li>
    </ul>
  </div>

  <div class="section-block">
  <h2>الفكرة الأساسية</h2>

  <p>
    يمكن أن تؤثر القيم الشاذة في الاستنتاجات، وخاصة في العيّنات الصغيرة.
  </p>

  <p>
    فهم مصدرها أهم من مجرد حذفها.
  </p>
</div>

    <div class="section-block">
    <h2>الفكرة الكبرى</h2>

    <p>
      القيم الشاذة ليست مجرد «بيانات سيئة».
    </p>

    <p>
      إنها إشارات تستدعي الفحص.
    </p>
  </div>

    <div class="section-block">
    <h2>ماذا بعد؟</h2>

    <p>
      ننتقل الآن من مشكلات البيانات إلى تلخيص البيانات.
    </p>

    <ul class="bullets">
      <li>الإحصاء الوصفي</li>
      <li>الملخصات</li>
      <li>فهم الأنماط</li>
    </ul>
  </div>

</section>

<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>الخطوات التالية</h2>

      <div class="hero-actions">

        <a class="btn btn-outline" href="/ar/foundations/missing-data/">
          → السابق: البيانات المفقودة
        </a>

        <a class="btn btn-outline" href="/ar/">
          الدروس العربية
        </a>

        <a class="btn" href="/ar/foundations/descriptive-statistics-conceptual-overview/">
          التالي: الإحصاء الوصفي ←
        </a>

      </div>

    </div>

  </div>
</section>
