---
layout: default
title: "البيانات الثنائية"
seo_title: "البيانات الثنائية في الإحصاء"
description: "درس عربي في البيانات الثنائية (نعم/لا، نجاح/فشل): ترميزها بـ 0 و1، ولماذا يساوي متوسطها نسبة، وصلتها بالاحتمالات وتعلّم الآلة."
permalink: /ar/foundations/binary-data/
lang: ar
sidebar: false
learning_resource: true
translation_pair: fnd-binary-data
---

<section class="hero hero-section">
  <div class="hero-card">

    <div class="badge-row">

      <span class="badge">أساسيات الإحصاء</span>

      <span class="badge">حالة خاصة</span>

      <span class="badge">مهم جدًا</span>

    </div>

    <h1>البيانات الثنائية</h1>

    <p><a href="/foundations/binary-data/" lang="en" dir="ltr">English version</a></p>
<p class="lead">
      تعلّم كيف تعمل بيانات نعم/لا، وهي من أهم أنواع البيانات في الإحصاء والاحتمالات وتعلّم الآلة.
    </p>

    <div class="hero-actions">

      <a class="btn" href="#content">ابدأ الدرس</a>

      <a class="btn btn-outline" href="/ar/">الدروس العربية</a>

    </div>

  </div>
</section>

<section class="section" id="content">

  <div class="section-block">
    <h2>الفكرة الجوهرية</h2>

    <p>
      البيانات الثنائية نوع خاص من البيانات له نتيجتان ممكنتان فقط.
    </p>

    <ul class="bullets">
      <li>نعم / لا</li>
      <li>نجاح / فشل</li>
      <li>صواب / خطأ</li>
      <li><span dir="ltr">0 / 1</span></li>
    </ul>

    <p>
      مع أنها كثيرًا ما تستخدم الأعداد (0 و1)، فهي في جوهرها <strong>بيانات فئوية</strong>.
    </p>
  </div>

  <div class="section-block">
    <h2>أمثلة على البيانات الثنائية</h2>

    <ul class="bullets">
      <li>اجتاز الاختبار: نعم / لا</li>
      <li>مصاب بالمرض: نعم / لا</li>
      <li>نقر على الإعلان: نعم / لا</li>
      <li>تسرب العملاء: بقي / غادر</li>
    </ul>

    <p>
      تظهر المتغيرات الثنائية في كل مكان في بيانات الواقع.
    </p>
  </div>

  <div class="section-block">
    <h2>الترميز العددي (0 و1)</h2>

    <p>
      كثيرًا ما تُرمَّز البيانات الثنائية هكذا:
    </p>

    <ul class="bullets">
      <li>1 = نعم / نجاح</li>
      <li>0 = لا / فشل</li>
    </ul>

    <p>
      يتيح هذا بعض العمليات الرياضية (مثل حساب النسب)، لكنه لا يجعل البيانات عددية حقًا.
    </p>

    <p>
      فهي ما زالت <strong>فئوية</strong>، وليست متصلة.
    </p>
  </div>

  <div class="section-block">
    <h2>خاصية مهمة</h2>

    <p>
      لمتوسط البيانات الثنائية تفسير خاص.
    </p>

    <p><strong>مثال:</strong></p>

    <p>
      البيانات: 1، 0، 1، 1، 0
    </p>

    <p>
      المتوسط = <span dir="ltr">(1 + 0 + 1 + 1 + 0) / 5 = 0.6</span>
    </p>

    <p>
      يعني هذا:
    </p>

    <ul class="bullets">
      <li>60% من المشاهدات «نجاح»</li>
    </ul>

    <p>
      إذن متوسط البيانات الثنائية = <strong>نسبة</strong>.
    </p>

    <p>
      لهذا كثيرًا ما تُنمذج البيانات الثنائية بالاحتمالات (توزيعا برنولي وذي الحدين).
    </p>
  </div>

  <div class="section-block">
    <h2>الصلة بالاحتمالات</h2>

    <p>
      البيانات الثنائية هي أساس نماذج احتمالية كثيرة.
    </p>

    <ul class="bullets">
      <li>محاولة واحدة ← توزيع برنولي</li>
      <li>محاولات متعددة ← توزيع ذي الحدين</li>
    </ul>

    <p>
      لهذا تحتل البيانات الثنائية موقعًا مركزيًا في الإحصاء.
    </p>
  </div>

  <div class="section-block">
    <h2>الصلة بتعلّم الآلة</h2>

    <p>
      كثير من مسائل تعلّم الآلة ثنائية:
    </p>

    <ul class="bullets">
      <li>بريد مزعج مقابل بريد غير مزعج</li>
      <li>احتيال مقابل عدم احتيال</li>
      <li>مريض مقابل سليم</li>
    </ul>

    <p>
      تسمى هذه <strong>مسائل التصنيف الثنائي</strong>.
    </p>
  </div>

  <div class="section-block">
    <h2>خطأ شائع</h2>

    <p>
      معاملة البيانات الثنائية كبيانات متصلة.
    </p>

    <p><strong>مثال:</strong></p>

    <ul class="bullets">
      <li>استخدام طرق مصممة للبيانات المتصلة ❌</li>
      <li>تجاهل طبيعتها الفئوية ❌</li>
    </ul>

    <p>
      تذكّر دائمًا:
    </p>

    <ul class="bullets">
      <li>الثنائي = فئوي بمستويين</li>
    </ul>
  </div>

  <div class="section-block">
    <h2>فكرة أساسية</h2>

    <p>
      البيانات الثنائية بسيطة، لكنها أساس الاحتمالات والاستدلال الإحصائي ونماذج التصنيف.
    </p>

    <ul class="bullets">
      <li>وهي تربط: البيانات ← الاحتمالات ← الاستدلال ← تعلّم الآلة</li>
    </ul>

    <p>
      بُني كثير من الطرق المتقدمة على هذه الفكرة البسيطة.
    </p>
  </div>

  <div class="section-block">
    <h2>ما الذي يأتي بعد ذلك؟</h2>

    <p>
      ننتقل الآن إلى مفهوم أعمق:
    </p>

    <ul class="bullets">
      <li>مقاييس القياس</li>
    </ul>

    <p>
      سيحدد هذا العمليات والتحليلات الصالحة.
    </p>
  </div>

</section>

<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>الخطوات التالية</h2>

      <div class="hero-actions">

      <a class="btn btn-outline" href="/ar/foundations/discrete-vs-continuous-data/">→ السابق: المنفصلة مقابل المتصلة</a>

      <a class="btn btn-outline" href="/ar/">الدروس العربية</a>

      <a class="btn" href="/ar/foundations/measurement-scales/">التالي: مقاييس القياس ←</a>

      </div>

    </div>

  </div>
</section>
