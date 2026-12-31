---
layout: default
title: "البيانات المنفصلة مقابل البيانات المتصلة"
seo_title: "البيانات المنفصلة مقابل المتصلة — أساسيات الإحصاء"
description: "درس عربي في الفرق بين البيانات المنفصلة التي تُعدّ والبيانات المتصلة التي تُقاس، وأثر ذلك في نماذج الاحتمال والرسوم والتحليل."
permalink: /ar/foundations/discrete-vs-continuous-data/
lang: ar
sidebar: false
learning_resource: true
translation_pair: fnd-discrete-vs-continuous-data
---

<section class="hero hero-section">
  <div class="hero-card">

    <div class="badge-row">

      <span class="badge">أساسيات الإحصاء</span>

      <span class="badge">بيانات عددية</span>

      <span class="badge">مهم جدًا</span>

    </div>

    <h1>البيانات المنفصلة مقابل البيانات المتصلة</h1>

    <p><a href="/foundations/discrete-vs-continuous-data/" lang="en" dir="ltr">English version</a></p>
<p class="lead">
      تعلّم الفرق بين البيانات التي تُعدّ والبيانات التي تُقاس، وهو تمييز أساسي للاحتمالات والتوزيعات والنمذجة.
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
      تأتي البيانات العددية في صورتين مختلفتين جوهريًا:
    </p>

    <ul class="bullets">
      <li><strong>منفصلة</strong> ← قيم تُعدّ</li>
      <li><strong>متصلة</strong> ← قيم تُقاس</li>
    </ul>

    <p>
      يحدد هذا التمييز:
    </p>

    <ul class="bullets">
      <li>نماذج الاحتمال الصالحة</li>
      <li>طريقة تمثيل البيانات بيانيًا</li>
      <li>الطرق الإحصائية التي يمكن استخدامها</li>
    </ul>
  </div>

  <div class="section-block">
    <h2>البيانات المنفصلة</h2>

    <p>
      تتكون البيانات المنفصلة من <strong>قيم متفرقة يمكن عدّها</strong>.
    </p>

    <p>
      توجد فجوات بين القيم الممكنة.
    </p>

    <p><strong>أمثلة:</strong></p>

    <ul class="bullets">
      <li>عدد الطلاب (20، 21، 22)</li>
      <li>عدد الأخطاء (0، 1، 2، 3)</li>
      <li>عدد السيارات في موقف</li>
    </ul>

    <p><strong>الخاصية الأساسية:</strong></p>

    <ul class="bullets">
      <li>تظهر القيم عادةً كأعداد صحيحة متفرقة (ولا يكون للكسور معنى في السياق غالبًا).</li>
    </ul>

    <p>
      مثال: 2.5 طالب ❌
    </p>
  </div>

  <div class="section-block">
    <h2>البيانات المتصلة</h2>

    <p>
      تتكون البيانات المتصلة من <strong>قيم يمكن قياسها</strong>.
    </p>

    <p>
      يمكن أن تأخذ القيم أي عدد ضمن مجال.
    </p>

    <p><strong>أمثلة:</strong></p>

    <ul class="bullets">
      <li>الطول (170.2 سم، 170.25 سم، 170.251 سم)</li>
      <li>الوزن (65.3 كغ)</li>
      <li>الزمن (2.5 ثانية)</li>
    </ul>

    <p><strong>الخاصية الأساسية:</strong></p>

    <ul class="bullets">
      <li>يوجد عدد لا نهائي من القيم الممكنة بين أي نقطتين. ومن الناحية العملية كثيرًا ما تُقرَّب القياسات، لكن المتغير الأصلي يبقى متصلًا.</li>
    </ul>
  </div>

  <div class="section-block">
    <h2>الفرق من حيث المفهوم</h2>

    <p>
      فكّر في الأمر هكذا:
    </p>

    <ul class="bullets">
      <li><strong>منفصلة:</strong> نقاط على خط الأعداد</li>
      <li><strong>متصلة:</strong> خط كامل بلا فجوات</li>
    </ul>

    <p>
      المنفصلة = عدّ وحدات مفردة، والمتصلة = قياس كميات
    </p>
  </div>

  <div class="section-block">
    <h2>فكرة مهمة</h2>

    <p>
      لا يتعلق الفرق بوجود الفاصلة العشرية.
    </p>

    <p><strong>مثال:</strong></p>

    <ul class="bullets">
      <li>العمر = 25 ← يبدو منفصلًا</li>
      <li>لكن العمر الحقيقي = 25.3، 25.31، 25.312 ← متصل</li>
    </ul>

    <p>
      كثير من المتغيرات التي تبدو منفصلة هي في الواقع متصلة، لكنها سُجلت مقرَّبة.
    </p>
  </div>

  <div class="section-block">
    <h2>جدول المقارنة</h2>

    <table style="width:100%; border-collapse:collapse;">
<caption>مقارنة البيانات المنفصلة والمتصلة</caption>
      <thead>
        <tr style="background:#f3f4f6;">
          <th scope="col" style="padding:10px; border:1px solid #ddd;">الخاصية</th>
          <th scope="col" style="padding:10px; border:1px solid #ddd;">منفصلة</th>
          <th scope="col" style="padding:10px; border:1px solid #ddd;">متصلة</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td style="padding:10px; border:1px solid #ddd;">الطبيعة</td>
          <td style="padding:10px; border:1px solid #ddd;">تُعدّ</td>
          <td style="padding:10px; border:1px solid #ddd;">تُقاس</td>
        </tr>
        <tr>
          <td style="padding:10px; border:1px solid #ddd;">القيم</td>
          <td style="padding:10px; border:1px solid #ddd;">متفرقة</td>
          <td style="padding:10px; border:1px solid #ddd;">مجال متصل</td>
        </tr>
        <tr>
          <td style="padding:10px; border:1px solid #ddd;">مثال</td>
          <td style="padding:10px; border:1px solid #ddd;">عدد الطلاب</td>
          <td style="padding:10px; border:1px solid #ddd;">الطول</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="section-block">
    <h2>لماذا يهمّ هذا؟</h2>

    <p>
      يؤثر هذا التمييز في:
    </p>

    <ul class="bullets">
      <li>نماذج الاحتمال (ذو الحدين مقابل الطبيعي)</li>
      <li>الرسوم (مخطط الأعمدة مقابل المدرّج التكراري)</li>
      <li>الطرق الإحصائية</li>
    </ul>

    <p>
      يؤدي استخدام النوع الخاطئ إلى تحليل غير صحيح.
    </p>
  </div>

  <div class="section-block">
    <h2>مثال</h2>

    <p><strong>مجموعة البيانات:</strong></p>

    <ul class="bullets">
      <li>عدد الأطفال: 0، 1، 2، 3 ← منفصل</li>
      <li>الوزن: 60.2، 61.8، 59.5 ← متصل</li>
    </ul>

    <p>
      يحتاج النوعان إلى أساليب نمذجة مختلفة تمامًا.
    </p>
  </div>

  <div class="section-block">
    <h2>فكرة أساسية</h2>

    <p>
      اسأل دائمًا:
    </p>

    <ul class="bullets">
      <li>هل أعدّ أم أقيس؟</li>
    </ul>

    <p>
      يحدد هذا السؤال وحده التصنيف الصحيح.
    </p>
  </div>

  <div class="section-block">
    <h2>ما الذي يأتي بعد ذلك؟</h2>

    <p>
      ندرس بعد ذلك حالة خاصة جدًا من البيانات:
    </p>

    <ul class="bullets">
      <li>البيانات الثنائية (نعم/لا، نجاح/فشل)</li>
    </ul>

    <p>
      هذا النوع بالغ الأهمية في الإحصاء وتعلّم الآلة.
    </p>
  </div>

</section>

<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>الخطوات التالية</h2>

      <div class="hero-actions">

      <a class="btn btn-outline" href="/ar/foundations/types-of-data/">→ السابق: أنواع البيانات</a>

      <a class="btn btn-outline" href="/ar/">الدروس العربية</a>

      <a class="btn" href="/ar/foundations/binary-data/">التالي: البيانات الثنائية ←</a>

      </div>

    </div>

  </div>
</section>
