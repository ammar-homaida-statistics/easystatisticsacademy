---
layout: default
title: "التقدير النقطي مقابل التقدير بفترة"
description: "درس عربي في الفرق بين التقدير النقطي والتقدير بفترة، ولماذا لا يكفي عدد واحد، مع أمثلة على فترات لا تتمركز حول التقدير."
permalink: /ar/inference/foundations/point-vs-interval-estimation/
lang: ar
sidebar: false
learning_resource: true
translation_pair: inf-point-vs-interval-estimation
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">

      <span class="badge">الاستدلال</span>

      <span class="badge">الوحدة 1</span>

      <span class="badge">أسس الاستدلال</span>

      <span class="badge">التقدير</span>

    </div>

    <h1>التقدير النقطي مقابل التقدير بفترة</h1>

    <p><a href="/inference/foundations/point-vs-interval-estimation/" lang="en" dir="ltr">English version</a></p>
<p class="lead">
      التقدير أحد الأهداف الرئيسية للاستدلال الإحصائي.
    </p>

    <p class="lead">
      نلخص المعلمة أحيانًا بأفضل قيمة واحدة، ونقدم أحيانًا أخرى مجالًا من القيم المعقولة. ويسمى هذان الأسلوبان التقدير النقطي والتقدير بفترة.
    </p>

    <div class="hero-actions">

      <a class="btn" href="/ar/inference/foundations/inference-pipeline-estimator-se-ci-test/">→ الدرس السابق</a>

      <a class="btn btn-outline" href="/ar/inference/foundations/confidence-vs-significance-preview/">التالي: الثقة مقابل الدلالة (تمهيد) ←</a>

    </div>

  </div>

</section>

<section>

  <div class="content-narrow">

    <style>
      /* Batch #131: the hidden screen-reader copy of a formula must not widen the page on phones. */
      .content-narrow mjx-assistive-mml{width:1px!important;height:1px!important;overflow:hidden!important}
    </style>

    <h2>ما التقدير الإحصائي؟</h2>

    <p>
      التقدير هو عملية استخدام بيانات العيّنة للتعلم عن معلمة مجهولة في المجتمع.
    </p>

    <p>
      ومن الأمثلة:
    </p>

    <ul class="bullets">

      <li>متوسط الدخل في مدينة</li>

      <li>تأييد مرشح سياسي</li>

      <li>متوسط أثر العلاج</li>

      <li>معدل العيوب في المجتمع</li>

    </ul>

    <p>
      بما أن المعلمة مجهولة نستخدم معلومات العيّنة لتقديرها.
    </p>

    <h2>طريقتان للتقدير</h2>

    <p>
      يوفر الاستدلال الإحصائي أسلوبين رئيسيين:
    </p>

    <div class="table-wrap">

      <table>
        <caption>ناتج التقدير النقطي والتقدير بفترة</caption>

        <thead>

          <tr>
            <th scope="col">الطريقة</th>
            <th scope="col">الناتج</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>التقدير النقطي</td>
            <td>قيمة واحدة</td>
          </tr>

          <tr>
            <td>التقدير بفترة</td>
            <td>مجال من القيم</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>ما التقدير النقطي؟</h2>

    <div class="concept-box">

      <strong>تعريف:</strong>

      <p>
        التقدير النقطي قيمة عددية واحدة تُستخدم لتقدير معلمة في المجتمع.
      </p>

    </div>

    <p>
      تقدم التقديرات النقطية أفضل تخمين واحد بناءً على العيّنة المشاهدة.
    </p>

    <h2>أمثلة على التقديرات النقطية</h2>

    <div class="table-wrap">

      <table>
        <caption>التقديرات النقطية لمعلمات شائعة</caption>

        <thead>

          <tr>
            <th scope="col">المعلمة</th>
            <th scope="col">التقدير النقطي</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>متوسط المجتمع <span dir="ltr">(μ)</span></td>
            <td>متوسط العيّنة <span dir="ltr">(x̄)</span></td>
          </tr>

          <tr>
            <td>نسبة المجتمع <span dir="ltr">(p)</span></td>
            <td>نسبة العيّنة <span dir="ltr">(p̂)</span></td>
          </tr>

          <tr>
            <td>تباين المجتمع <span dir="ltr">(σ²)</span></td>
            <td>تباين العيّنة <span dir="ltr">(s²)</span></td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>مثال على تقدير نقطي</h2>

    <p>
      لنفترض أن عيّنة من العملاء أعطت:
    </p>

    <div class="example-box">

      <p>
        متوسط الإنفاق في العيّنة = <span dir="ltr">$125</span>
      </p>

    </div>

    <p>
      إذن:
    </p>

    <div class="example-box">

      <p>
        التقدير النقطي لمتوسط المجتمع = <span dir="ltr">$125</span>
      </p>

    </div>

    <p>
      هذا أفضل تقدير مفرد لدينا للمعلمة المجهولة.
    </p>

    <h2>قصور التقديرات النقطية</h2>

    <p>
      لا يقدم التقدير النقطي أي معلومة عن عدم اليقين.
    </p>

    <p>
      انظر إلى دراستين:
    </p>

    <div class="example-box">

      <p>
        الدراسة A: التقدير = 125
      </p>

      <p>
        الدراسة B: التقدير = 125
      </p>

    </div>

    <p>
      التقديران متطابقان.
    </p>

    <p>
      لكن قد تعتمد إحداهما على 20 مشاهدة والأخرى على 20,000 مشاهدة.
    </p>

    <p>
      فموثوقيتهما ليست متساوية.
    </p>

    <h2>لماذا يهمّ عدم اليقين؟</h2>

    <p>
      يخضع كل تقدير لتباين المعاينة.
    </p>

    <p>
      ستعطي العيّنات المختلفة تقديرات مختلفة.
    </p>

    <p>
      لذلك نادرًا ما يعبّر عدد واحد عن القصة كاملة.
    </p>

    <h2>ما التقدير بفترة؟</h2>

    <div class="concept-box">

      <strong>تعريف:</strong>

      <p>
        يوفر التقدير بفترة مجالًا من القيم المعقولة لمعلمة مجهولة في المجتمع.
      </p>

    </div>

    <p>
      وبدلًا من ذكر قيمة واحدة فقط، يذكر التقدير بفترة عدم اليقين أيضًا.
    </p>

    <h2>مثال على فترة ثقة</h2>

    <p>
      لنفترض أن متوسط الإنفاق المقدَّر هو:
    </p>

    <div class="example-box">

      <p>
        التقدير = <span dir="ltr">$125</span>
      </p>

    </div>

    <p>
      قد تكون فترة الثقة:
    </p>

    <div class="example-box">

      <p>
        من <span dir="ltr">$118</span> إلى <span dir="ltr">$132</span>
      </p>

    </div>

    <p>
      تنقل هذه الفترة التقدير وعدم اليقين فيه معًا.
    </p>

    <h2>مقارنة الأسلوبين</h2>

    <div class="table-wrap">

      <table>
        <caption>خصائص التقدير النقطي والتقدير بفترة</caption>

        <thead>

          <tr>
            <th scope="col">التقدير النقطي</th>
            <th scope="col">التقدير بفترة</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>قيمة واحدة</td>
            <td>مجال من القيم</td>
          </tr>

          <tr>
            <td>سهل الذكر</td>
            <td>يشمل عدم اليقين</td>
          </tr>

          <tr>
            <td>معلوماته أقل</td>
            <td>معلوماته أكثر</td>
          </tr>

          <tr>
            <td>بلا مقياس للدقة</td>
            <td>يُظهر الدقة</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>كيف تُبنى فترات الثقة؟</h2>

    <p>
      فترات الثقة هي أكثر التقديرات بفترة شيوعًا في الإحصاء التمهيدي.
    </p>

    <p>
      يجمع كثير منها بين:
    </p>

    <ul class="bullets">

      <li>تقدير نقطي</li>

      <li>خطأ معياري</li>

      <li>قيمة حرجة</li>

    </ul>

    <p>
      البنية العامة:
    </p>

    <div class="esa-math-ltr">
\[
\hat\theta\pm c\times\operatorname{SE}(\hat\theta)
\]
</div>

    <p class="esa-ar-note">وهي فترة ثقة تقريبية، حيث <span dir="ltr">θ̂</span> هو التقدير و<span dir="ltr">c</span> القيمة الحرجة.</p>

    <h2>ماذا يخبرنا عرض الفترة؟</h2>

    <p>
      تدل الفترات الضيقة على دقة أكبر.
    </p>

    <p>
      وتدل الفترات العريضة على عدم يقين أكبر.
    </p>

    <div class="table-wrap">

      <table>
        <caption>ما يخبرنا به عرض الفترة</caption>

        <thead>

          <tr>
            <th scope="col">عرض الفترة</th>
            <th scope="col">التفسير</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>ضيقة</td>
            <td>دقة عالية</td>
          </tr>

          <tr>
            <td>عريضة</td>
            <td>دقة منخفضة</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>لماذا تفيد العيّنات الأكبر؟</h2>

    <p>
      تقلل العيّنات الأكبر الأخطاء المعيارية.
    </p>

    <p>
      وتعطي الأخطاء المعيارية الأصغر فترات ثقة أضيق.
    </p>

    <p>
      وهذا يحسّن دقة التقدير.
    </p>

    <h2>ما زالت التقديرات النقطية مهمة</h2>

    <p>
      لا تحل التقديرات بفترة محل التقديرات النقطية.
    </p>

    <p>
      تُبنى فترات كثيرة بإضافة هامش إلى التقدير وطرحه منه، فيقع التقدير النقطي في الوسط. ولا ينطبق هذا على كل فترة.
    </p>

    <div class="concept-box">

      <strong>العلاقة:</strong>

      <p>
        في الفترات التي صورتها «التقدير <span dir="ltr">±</span> هامش» يكون التقدير النقطي هو المركز. وتعطي طرق أخرى فترات غير متماثلة حوله.
      </p>

    </div>

    <div class="table-wrap">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
    <caption>فترات ثقة 95% لا تتمركز حول التقدير</caption>
    <thead><tr><th scope="col">الكمية</th><th scope="col">التقدير</th><th scope="col">فتري</th><th scope="col">الوسط</th></tr></thead>
    <tbody>
    <tr><td>نسبة، 2 من 20 (ويلسون)</td><td>0.10</td><td>من 0.03 إلى 0.30</td><td>0.16</td></tr>
    <tr><td>تباين، <span dir="ltr">n = 20</span>، <span dir="ltr">s² = 100</span> (كاي تربيع)</td><td>100</td><td>من 57.8 إلى 213.3</td><td>135.6</td></tr>
    </tbody>
    </table>
    </div>

    <p>
      تفترض فترة التباين بيانات طبيعية. جرّب فترة ويلسون في درس <a href="/ar/inference/confidence-intervals/ci-for-proportion/">فترة الثقة لنسبة</a>.
    </p>

    <h2>أيهما أفضل؟</h2>

    <p>
      لا تحل إحدى الطريقتين محل الأخرى تمامًا.
    </p>

    <ul class="bullets">

      <li>تلخص التقديرات النقطية أفضل تخمين.</li>

      <li>وتنقل التقديرات بفترة عدم اليقين.</li>

    </ul>

    <p>
      كثيرًا ما تعرض التقارير الإحصائية الحديثة الاثنين معًا.
    </p>

    <h2>كيف يعرض الباحثون النتائج؟</h2>

    <p>
      قد يذكر تقرير نموذجي:
    </p>

    <div class="example-box">

      <p>
        قُدِّر متوسط الإنفاق بـ <span dir="ltr">$125</span> (فترة ثقة 95%: من <span dir="ltr">$118</span> إلى <span dir="ltr">$132</span>).
      </p>

    </div>

    <p>
      يعمل التقدير النقطي وفترة الثقة معًا.
    </p>

    <h2>الصلة باختبار الفرضيات</h2>

    <p>
      ترتبط فترات الثقة واختبارات الفرضيات ارتباطًا وثيقًا.
    </p>

    <p>
      يعتمد الاثنان على:
    </p>

    <ul class="bullets">

      <li>المقدِّرات</li>

      <li>توزيعات المعاينة</li>

      <li>الأخطاء المعيارية</li>

    </ul>

    <p>
      لكنهما يجيبان عن سؤالين استدلاليين مختلفين.
    </p>

    <h2>الصورة الأوسع</h2>

    <p>
      يسأل التقدير النقطي:
    </p>

    <div class="example-box">

      <p>
        ما أفضل تقدير لدينا؟
      </p>

    </div>

    <p>
      ويسأل التقدير بفترة:
    </p>

    <div class="example-box">

      <p>
        ما مجال القيم المعقولة؟
      </p>

    </div>

    <p>
      ويقدمان معًا صورة أكمل لعدم اليقين.
    </p>

    <div class="concept-box">

      <strong>الرسالة الأساسية:</strong>

      <p>
        تقدم التقديرات النقطية أفضل تخمين، وتقدم التقديرات بفترة أفضل تخمين مع مقياس لعدم اليقين.
      </p>

    </div>

    <h2>نظرة إلى الأمام</h2>

    <p>
      للاستدلال الإحصائي محوران رئيسيان: التقدير واختبار الفرضيات.
    </p>

    <p>
      تنتمي فترات الثقة إلى التقدير.
    </p>

    <p>
      وتنتمي الدلالة الإحصائية إلى اختبار الفرضيات.
    </p>

    <p>
      يمهد الدرس التالي للعلاقة بين الثقة والدلالة، ويشرح لماذا كثيرًا ما تُناقشان معًا.
    </p>

    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>تقدم التقديرات النقطية أفضل تقدير مفرد للمعلمة</li>

        <li>تقدم التقديرات بفترة مجالًا من القيم المعقولة</li>

        <li>لا تنقل التقديرات النقطية عدم اليقين</li>

        <li>تُدخل فترات الثقة عدم اليقين عن طريق الأخطاء المعيارية</li>

        <li>تدل الفترات الضيقة على دقة أكبر</li>

        <li>تدل الفترات العريضة على عدم يقين أكبر</li>

        <li>تتمركز الفترات التي صورتها «التقدير <span dir="ltr">±</span> هامش» حول التقدير، ولا تتمركز فترات ويلسون والتباين والنسب عادةً حوله</li>

        <li>كثيرًا ما تشمل التقارير الإحصائية الحديثة التقدير النقطي والتقدير بفترة</li>

      </ul>

    </div>

    <div class="lesson-nav">

      <a class="btn btn-outline" href="/ar/inference/foundations/inference-pipeline-estimator-se-ci-test/">→ السابق: خط سير الاستدلال</a>

      <a class="btn" href="/ar/inference/foundations/confidence-vs-significance-preview/">التالي: الثقة مقابل الدلالة (تمهيد) ←</a>

    </div>

  </div>

</section>
