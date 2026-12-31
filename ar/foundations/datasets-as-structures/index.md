---
layout: default
title: "مجموعات البيانات كبنية منظمة"
description: "درس عربي في تنظيم مجموعات البيانات بالصفوف والأعمدة، والفرق بين الشكل العريض والشكل الطويل، ولماذا تحدد البنية التحليل الممكن."
permalink: /ar/foundations/datasets-as-structures/
lang: ar
sidebar: false
learning_resource: true
translation_pair: fnd-datasets-as-structures
---

<section class="hero hero-section">
  <div class="hero-card">

    <div class="badge-row">

      <span class="badge">أساسيات الإحصاء</span>

      <span class="badge">بنية البيانات</span>

      <span class="badge">مفهوم أساسي</span>

    </div>

    <h1>مجموعات البيانات كبنية منظمة</h1>

    <p><a href="/foundations/datasets-as-structures/" lang="en" dir="ltr">English version</a></p>
<p class="lead">
      تعلّم كيف تُنظَّم مجموعات البيانات في صفوف وأعمدة، ولماذا تحدد هذه البنية التحليل الممكن.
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
      مجموعة البيانات ليست مجرد قائمة من القيم.
    </p>

    <p>
      بل هي نظام مرتّب ينظم المعلومات في:
    </p>

    <ul class="bullets">
      <li><strong>صفوف</strong> ← وحدات المشاهدة</li>
      <li><strong>أعمدة</strong> ← المتغيرات</li>
    </ul>

    <p>
      هذه البنية هي أساس كل تحليل إحصائي.
    </p>
  </div>

  <div class="section-block">
    <h2>مثال على مجموعة بيانات</h2>

    <table style="width:100%; border-collapse:collapse; margin-top:10px;">
<caption>بيانات طلاب بصف واحد لكل طالب</caption>
      <thead>
        <tr style="background:#f3f4f6;">
          <th scope="col" style="padding:10px; border:1px solid #ddd;">الطالب</th>
          <th scope="col" style="padding:10px; border:1px solid #ddd;">العمر</th>
          <th scope="col" style="padding:10px; border:1px solid #ddd;">الدرجة</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td style="padding:10px; border:1px solid #ddd;"><span dir="ltr">A</span></td>
          <td style="padding:10px; border:1px solid #ddd;">20</td>
          <td style="padding:10px; border:1px solid #ddd;">75</td>
        </tr>
        <tr>
          <td style="padding:10px; border:1px solid #ddd;"><span dir="ltr">B</span></td>
          <td style="padding:10px; border:1px solid #ddd;">22</td>
          <td style="padding:10px; border:1px solid #ddd;">80</td>
        </tr>
      </tbody>
    </table>

    <p>
      التفسير:
    </p>

    <ul class="bullets">
      <li>كل صف = طالب واحد (وحدة مشاهدة)</li>
      <li>كل عمود = متغير واحد (العمر، الدرجة)</li>
    </ul>
  </div>

  <div class="section-block">
    <h2>لماذا تهمّ البنية؟</h2>

    <p>
      تحدد بنية مجموعة بياناتك:
    </p>

    <ul class="bullets">
      <li>الأسئلة التي يمكنك الإجابة عنها</li>
      <li>الطرق التي يمكنك استخدامها</li>
      <li>طريقة تفسير النتائج</li>
    </ul>

    <p>
      تؤدي البنية السيئة إلى تحليل غير صحيح.
    </p>
  </div>

  <div class="section-block">
    <h2>بنى مختلفة للبيانات نفسها</h2>

    <p>
      يمكن تنظيم المعلومات نفسها بطرق مختلفة.
    </p>

    <p><strong>مثال:</strong></p>

    <p>
      يمكنك تنظيم البيانات:
    </p>

    <ul class="bullets">
      <li>بحسب الطالب ← الصفوف = الطلاب</li>
      <li>بحسب الصف الدراسي ← الصفوف = الصفوف الدراسية</li>
      <li>بحسب المدرسة ← الصفوف = المدارس</li>
    </ul>

    <p>
      تجيب كل بنية عن أسئلة مختلفة.
    </p>

    <p>
      قد يُخفي اختيار البنية الخاطئة أنماطًا مهمة أو يعطي نتائج مضللة.
    </p>
  </div>

  <div class="section-block">
    <h2>الشكل العريض والشكل الطويل (تمهيد)</h2>

    <p>
      يمكن تنظيم مجموعات البيانات بأشكال مختلفة.
    </p>

    <p><strong>الشكل العريض:</strong></p>

    <ul class="bullets">
      <li>أعمدة متعددة لقياسات مترابطة</li>
    </ul>

    <p><strong>الشكل الطويل:</strong></p>

    <ul class="bullets">
      <li>عمود واحد للقيم، وعمود للفئة أو الزمن</li>
    </ul>

    <p>
      سيصبح هذا مهمًا في:
    </p>

    <ul class="bullets">
      <li>تحليل البيانات</li>
      <li>التمثيل البياني</li>
      <li>تعلّم الآلة</li>
    </ul>

    <p>
      يُفضَّل الشكل الطويل عادةً للتحليل والتمثيل البياني، أما الشكل العريض فكثيرًا ما يُستخدم لإدخال البيانات أو إعداد التقارير.
      </p>
  </div>

  <div class="section-block">
    <h2>فكرة أساسية</h2>

    <p>
      مجموعة البيانات ليست مجرد بيانات، بل هي تصميم منظم.
    </p>

    <p>
      أنت تقرر:
    </p>

    <ul class="bullets">
      <li>ما يمثله كل صف</li>
      <li>ما يمثله كل عمود</li>
      <li>كيف تُنظَّم البيانات</li>
    </ul>

    <p>
      تؤثر هذه القرارات في كل ما يأتي بعدها.
    </p>
  </div>

  <div class="section-block">
    <h2>أخطاء شائعة</h2>

    <ul class="bullets">
      <li>استعمال الأسطر لوحدات مشاهدة مختلفة في جدول واحد ❌</li>
      <li>تكرار المعلومات نفسها بأشكال مختلفة ❌</li>
      <li>تسمية الأعمدة تسمية سيئة ❌</li>
    </ul>

    <p>
      مثال على خطأ:
    </p>

    <ul class="bullets">
      <li>جدول تمثّل بعض أسطره طلابًا وتمثّل أسطر أخرى صفوفًا دراسية كاملة</li>
    </ul>

    <p>
      أما وجود عمود على مستوى الصف الدراسي في جدول للطلاب فليس خطأ. فقد يتكرر حجم الصف مثلًا أمام كل طالب من طلابه، وكثيرًا ما تُخزَّن البيانات متعددة المستويات بهذه الطريقة.
    </p>

    <p>
      يقع الخطأ لاحقًا إذا عامل التحليل القيم المتكررة كأنها معلومات مستقلة. ففي محاكاة لعدد 20 صفًا دراسيًا في كل منها 25 طالبًا، طُبّقت طريقة تدريس لا أثر لها في نصف الصفوف، وكان طلاب الصف الواحد متشابهين (معامل الارتباط داخل الصف 0.2). أعطى اختبار t على الطلاب، وعددهم 500، قيمة <span dir="ltr" style="white-space:nowrap">p &lt; 0.05</span> في نحو 42% من الدراسات، وأعطاها اختبار t على متوسطات الصفوف، وعددها 20، في نحو 5% منها.
    </p>
  </div>

  <div class="section-block">
    <h2>مثال عددي</h2>

    <p>
      لنفترض أننا نتابع الدرجات في اختبارين:
    </p>

    <p><strong>الشكل العريض:</strong></p>

    <table style="width:100%; border-collapse:collapse; margin-top:10px;">
<caption>الشكل العريض: عمود لكل امتحان</caption>
      <thead>
        <tr style="background:#f3f4f6;">
          <th scope="col" style="padding:10px; border:1px solid #ddd;">الطالب</th>
          <th scope="col" style="padding:10px; border:1px solid #ddd;">الاختبار 1</th>
          <th scope="col" style="padding:10px; border:1px solid #ddd;">الاختبار 2</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td style="padding:10px; border:1px solid #ddd;"><span dir="ltr">A</span></td>
          <td style="padding:10px; border:1px solid #ddd;">70</td>
          <td style="padding:10px; border:1px solid #ddd;">80</td>
        </tr>
      </tbody>
    </table>

    <p><strong>الشكل الطويل:</strong></p>

    <table style="width:100%; border-collapse:collapse; margin-top:10px;">
<caption>الشكل الطويل: صف لكل امتحان</caption>
      <thead>
        <tr style="background:#f3f4f6;">
          <th scope="col" style="padding:10px; border:1px solid #ddd;">الطالب</th>
          <th scope="col" style="padding:10px; border:1px solid #ddd;">الاختبار</th>
          <th scope="col" style="padding:10px; border:1px solid #ddd;">الدرجة</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td style="padding:10px; border:1px solid #ddd;"><span dir="ltr">A</span></td>
          <td style="padding:10px; border:1px solid #ddd;">1</td>
          <td style="padding:10px; border:1px solid #ddd;">70</td>
        </tr>
        <tr>
          <td style="padding:10px; border:1px solid #ddd;"><span dir="ltr">A</span></td>
          <td style="padding:10px; border:1px solid #ddd;">2</td>
          <td style="padding:10px; border:1px solid #ddd;">80</td>
        </tr>
      </tbody>
    </table>

    <p>
      البيانات نفسها، بنية مختلفة، إمكانات تحليل مختلفة.
    </p>
  </div>

  <div class="section-block">
    <h2>ما الذي يأتي بعد ذلك؟</h2>

    <p>
      بعد أن فهمنا بنية مجموعة البيانات، تكون الخطوة التالية:
    </p>

    <ul class="bullets">
      <li>فهم أنواع البيانات</li>
      <li>كيف تختلف المتغيرات في طبيعتها</li>
    </ul>

    <p>
      يقودنا هذا إلى: <strong>أنواع البيانات.</strong>
    </p>
  </div>

</section>

<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>الخطوات التالية</h2>

      <div class="hero-actions">

      <a class="btn btn-outline" href="/ar/foundations/variables/">→ السابق: المتغيرات</a>

      <a class="btn btn-outline" href="/ar/">الدروس العربية</a>

      <a class="btn" href="/ar/foundations/types-of-data/">التالي: أنواع البيانات ←</a>

      </div>

    </div>

  </div>
</section>
