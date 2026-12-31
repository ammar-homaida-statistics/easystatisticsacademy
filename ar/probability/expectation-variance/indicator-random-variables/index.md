---
layout: default
title: "المتغيرات العشوائية المؤشرة"
description: "المتغير المؤشر يحوّل الحدث إلى 0 أو 1. تعلّم توقعه وتباينه، وكيف يحل مسائل العدّ مع خطية التوقع دون الحاجة إلى الاستقلال."
permalink: /ar/probability/expectation-variance/indicator-random-variables/
lang: ar
sidebar: false
learning_resource: true
translation_pair: ev-indicators
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span> <span class="badge">الوحدة 4</span> <span class="badge">التوقع والتباين</span> <span class="badge">العدّ</span>
    </div>

    <h1>المتغيرات العشوائية المؤشرة</h1>

    <p><a href="/probability/expectation-variance/indicator-random-variables/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">تصبح بعض أصعب مسائل الاحتمالات بسيطة على نحو مفاجئ عندما نحوّلها إلى مسائل عدّ.</p>

    <p class="lead">تقدم المتغيرات العشوائية المؤشرة طريقة قوية لعدّ الأحداث وتطبيق خطية التوقع بأقل قدر من الحسابات.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/probability/expectation-variance/correlation/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/probability/expectation-variance/applications-mini-cases/">التالي: تطبيقات وحالات قصيرة ←</a>
    </div>

  </div>

</section>

<section>

  <div class="content-narrow">


    <h2>ما المتغير العشوائي المؤشر؟</h2>

    <p>المتغير العشوائي المؤشر متغير عشوائي خاص يسجل هل وقع حدث ما أم لا.</p>

    <div class="concept-box">

      <strong>التعريف:</strong>

      <p>يأخذ المتغير العشوائي المؤشر القيمة 1 عندما يقع الحدث، والقيمة 0 في غير ذلك.</p>

    </div>

    <h2>الصورة العامة</h2>

    <p>ليكن <span dir="ltr" style="white-space:nowrap">A</span> حدثًا.</p>

    <p>المتغير المؤشر للحدث <span dir="ltr" style="white-space:nowrap">A</span> هو:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">I<sub>A</sub> = 1</span> إذا وقع <span dir="ltr" style="white-space:nowrap">A</span></p>

      <p><span dir="ltr" style="white-space:nowrap">I<sub>A</sub> = 0</span> إذا لم يقع <span dir="ltr" style="white-space:nowrap">A</span></p>

    </div>

    <p>يحوّل المؤشر سؤال «نعم أو لا» إلى متغير عددي.</p>

    <h2>لماذا المؤشرات نافعة؟</h2>

    <p>تطرح الاحتمالات كثيرًا أسئلة مثل:</p>

    <ul class="bullets">

      <li>كم نجاحًا يحدث؟</li>

      <li>كم عيبًا يظهر؟</li>

      <li>كم زبونًا يشتري منتجًا؟</li>

      <li>كم تطابقًا نجد؟</li>

    </ul>

    <p>تتيح المؤشرات التعبير عن مسائل العدّ هذه رياضيًا.</p>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>يمكن كثيرًا إعادة صياغة عدّ الأحداث بوصفه جمع متغيرات مؤشرة.</p>

    </div>

    <h2>مثال رمي قطعة نقود</h2>

    <p>نعرّف:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">I = 1</span> إذا ظهرت الصورة</p>

      <p><span dir="ltr" style="white-space:nowrap">I = 0</span> إذا ظهرت الكتابة</p>

    </div>

    <p>عندئذ يكون <span dir="ltr" style="white-space:nowrap">I</span> متغيرًا عشوائيًا مؤشرًا.</p>

    <p>قيمتاه الممكنتان هما 0 و1 فقط.</p>

    <h2>توقع المؤشر</h2>

    <p>من أهم نتائج الاحتمالات:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    E[I_A]=P(A)
    \]
    </div>


    <p>القيمة المتوقعة للمؤشر تساوي احتمال الحدث.</p>

    <h2>لماذا يصح هذا؟</h2>

    <p>يأخذ المؤشر قيمتين فقط.</p>

    <div class="table-wrap">

      <table>
<caption>قيم المتغير المؤشر واحتمالاتها</caption>

        <thead>

          <tr>
            <th scope="col">القيمة</th>
            <th scope="col">الاحتمال</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>1</td>
            <td><span dir="ltr" style="white-space:nowrap">P(A)</span></td>
          </tr>

          <tr>
            <td>0</td>
            <td><span dir="ltr" style="white-space:nowrap">1 − P(A)</span></td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>إذن:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    E[I_A]=1\cdot P(A)+0\cdot[1-P(A)]=P(A)
    \]
    </div>


    <p>هذه النتيجة البسيطة نافعة جدًا.</p>

    <h2>عدّ أحداث كثيرة</h2>

    <p>لنفترض أن لدينا عدة أحداث:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">A₁, A₂, ..., Aₙ</span></p>

    </div>

    <p>ننشئ متغيرًا مؤشرًا لكل حدث.</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">I₁, I₂, ..., Iₙ</span></p>

    </div>

    <p>العدد الكلي للأحداث الواقعة هو:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    N=\sum_{i=1}^{n}I_i
    \]
    </div>


    <p>حوّلنا مسألة عدّ إلى مجموع.</p>

    <h2>تطبيق خطية التوقع</h2>

    <p>بما أن التوقع خطي:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    E[N]=E\!\left[\sum_{i=1}^{n}I_i\right]=\sum_{i=1}^{n}E[I_i]
    \]
    </div>


    <p>وباستعمال خاصية المؤشر:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    E[N]=\sum_{i=1}^{n}P(A_i)
    \]
    </div>


    <p>تُجنّبنا هذه النتيجة في أحيان كثيرة حسابات احتمالية معقدة.</p>

    <h2>مثال: عدد مرات ظهور الصورة</h2>

    <p>لنفترض أننا رمينا عشر قطع نقود متوازنة.</p>

    <p>ليكن:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">Iᵢ = 1</span> إذا أظهرت الرمية <span dir="ltr" style="white-space:nowrap">i</span> صورة</p>

      <p><span dir="ltr" style="white-space:nowrap">Iᵢ = 0</span> في غير ذلك</p>

    </div>

    <p>العدد الكلي لمرات ظهور الصورة:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    N=\sum_{i=1}^{10}I_i
    \]
    </div>


    <p>عندئذ:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    E[N]=\sum_{i=1}^{10}E[I_i]=10(0.5)=5
    \]
    </div>


    <p>نتوقع في المتوسط ظهور الصورة خمس مرات.</p>

    <h2>مثال من الصف</h2>

    <p>لنفترض أن كل طالب ينجح في امتحان باحتمال 0.8، مستقلًا عن غيره.</p>

    <p>ليكن:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">Iᵢ = 1</span> إذا نجح الطالب <span dir="ltr" style="white-space:nowrap">i</span></p>

      <p><span dir="ltr" style="white-space:nowrap">Iᵢ = 0</span> في غير ذلك</p>

    </div>

    <p>إذا كان عدد الطلاب 100:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    E[N]=100(0.8)=80
    \]
    </div>


    <p>نتوقع أن ينجح نحو 80 طالبًا.</p>

    <h2>المؤشرات ومسائل العدّ المعقدة</h2>

    <p>تتعلق مسائل احتمالية متقدمة كثيرة بعدّ أشياء لها خصائص معينة.</p>

    <div class="example-box">

      <p>تطابق أعياد الميلاد</p>

      <p>النقاط الثابتة في التباديل</p>

      <p>الروابط في الشبكات</p>

      <p>المنتجات المعيبة</p>

    </div>

    <p>كثيرًا ما تقدم المتغيرات المؤشرة أبسط حل.</p>

    <h2>الاستقلال غير مطلوب</h2>

    <p>من المزايا المهمة أن خطية التوقع تبقى صحيحة حتى عندما تكون المتغيرات المؤشرة غير مستقلة.</p>

    <div class="concept-box">

      <strong>مهم:</strong>

      <p>تعمل طرق المؤشرات في أحيان كثيرة دون الحاجة إلى الاستقلال.</p>

    </div>

    <p>وهذا يجعلها قيّمة في كثير من مسائل العدّ الصعبة.</p>

    <h2>تباين المؤشر</h2>

    <p>للمتغير المؤشر:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">P(A) = p</span></p>

    </div>

    <p>التباين هو:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \operatorname{Var}(I_A)=p(1-p),\qquad p=P(A)
    \]
    </div>


    <p>تظهر هذه النتيجة كثيرًا في نظرية الاحتمالات والإحصاء.</p>

    <h2>المؤشرات ومتغيرات برنولي</h2>

    <p>المتغيرات المؤشرة هي في جوهرها متغيرات برنولي.</p>

    <p>وهي تمثل أبسط متغير عشوائي ممكن: نجاح أو فشل.</p>

    <div class="example-box">

      <p>نجاح ← 1</p>

      <p>فشل ← 0</p>

    </div>

    <p>تُبنى نماذج احتمالية كثيرة من مجموعات من المؤشرات.</p>

    <h2>تطبيقات في علم البيانات</h2>

    <p>تظهر المتغيرات المؤشرة في كل مجالات التحليل الحديث.</p>

    <ul class="bullets">

      <li>مؤشرات شراء الزبائن</li>

      <li>نتائج النقر أو عدم النقر</li>

      <li>تصنيفات كشف الاحتيال</li>

      <li>أهداف التصنيف</li>

      <li>فحوص مراقبة الجودة</li>

    </ul>

    <p>تُنمذج النتائج الثنائية كثيرًا باستعمال المتغيرات المؤشرة.</p>

    <h2>لماذا المتغيرات المؤشرة قوية؟</h2>

    <p>تحوّل المتغيرات المؤشرة أسئلة الاحتمالات إلى حسابات جبرية.</p>

    <p>وبالجمع بين المؤشرات وخطية التوقع، تصبح مسائل عدّ صعبة كثيرة سهلة.</p>

    <p>ولهذا السبب تُعد طرق المؤشرات من أكثر التقنيات استعمالًا في نظرية الاحتمالات.</p>

    <h2>نظرة إلى الأمام</h2>

    <p>لدينا الآن مجموعة أدوات تضم التوقع والتباين والتغاير والارتباط والمتغيرات المؤشرة.</p>

    <p>يجمع الدرس التالي هذه الأفكار في تطبيقات عملية وحالات قصيرة.</p>

    
    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>تأخذ المتغيرات المؤشرة القيمتين 0 أو 1</li>

        <li>تسجل هل وقع الحدث أم لا</li>

        <li><span dir="ltr" style="white-space:nowrap">E(I<sub>A</sub>) = P(A)</span></li>

        <li>يمكن كثيرًا التعبير عن مسائل العدّ بمجاميع من المؤشرات</li>

        <li>خطية التوقع تجعل طرق المؤشرات قوية جدًا</li>

        <li>تعمل تقنيات المؤشرات في أحيان كثيرة دون افتراض الاستقلال</li>

        <li>المتغيرات المؤشرة وثيقة الصلة بمتغيرات برنولي</li>

      </ul>

    </div>

    <div class="lesson-nav">
      <a class="btn btn-outline" href="/ar/probability/expectation-variance/correlation/">→ السابق: الارتباط بين متغيرين عشوائيين</a>
      <a class="btn" href="/ar/probability/expectation-variance/applications-mini-cases/">التالي: تطبيقات وحالات قصيرة ←</a>
    </div>

  </div>

</section>
