---
layout: default
title: "خطية التوقع"
description: "توقع المجموع يساوي مجموع التوقعات حتى دون استقلال: القاعدة وشروطها، مع أمثلة حجري النرد والمتغيرات المؤشرة ودرجات الامتحان."
permalink: /ar/probability/expectation-variance/linearity-of-expectation/
lang: ar
sidebar: false
learning_resource: true
translation_pair: ev-linearity
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span> <span class="badge">الوحدة 4</span> <span class="badge">التوقع والتباين</span> <span class="badge">خاصية أساسية</span>
    </div>

    <h1>خطية التوقع</h1>

    <p><a href="/probability/expectation-variance/linearity-of-expectation/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">للتوقع خاصية لافتة تجعل كثيرًا من مسائل الاحتمالات بسيطًا على نحو مفاجئ.</p>

    <p class="lead">القيمة المتوقعة للمجموع هي دائمًا مجموع القيم المتوقعة، حتى عندما تكون المتغيرات العشوائية غير مستقلة.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/probability/expectation-variance/">→ العودة إلى الوحدة</a>
      <a class="btn btn-outline" href="/ar/probability/expectation-variance/variance-rules-and-sums/">التالي: قواعد التباين ومجموع المتغيرات ←</a>
    </div>

  </div>

</section>

<section>

  <div class="content-narrow">


    <h2>لماذا تهمّ الخطية؟</h2>

    <p>تتعلق مسائل احتمالية كثيرة بالمجاميع.</p>

    <div class="example-box">

      <p>مجموع المبيعات في يوم</p>

      <p>مجموع الأهداف التي يسجلها فريق</p>

      <p>مجموع العيوب في دفعة إنتاج</p>

      <p>عدد مرات ظهور الصورة في رميات كثيرة لقطعة نقود</p>

    </div>

    <p>بدل حساب التوزيع الكامل للمجموع، يتيح لنا التوقع التركيز مباشرة على النتيجة المتوسطة.</p>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>تُجمع التوقعات بطريقة بسيطة يمكن معرفتها مسبقًا.</p>

    </div>

    <h2>القاعدة الأساسية</h2>

    <p>إذا كان <span dir="ltr" style="white-space:nowrap">X</span> و<span dir="ltr" style="white-space:nowrap">Y</span> متغيرين عشوائيين، فإن:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{E}(X+Y)=\operatorname{E}(X)+\operatorname{E}(Y)
\]
    </div>

    <p>تُسمى هذه القاعدة خطية التوقع.</p>

    <p>وهي من أنفع نتائج نظرية الاحتمالات.</p>

    <h2>التعميم على متغيرات كثيرة</h2>

    <p>تنطبق القاعدة على أي عدد من المتغيرات العشوائية.</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{E}\!\left(\sum_{i=1}^{n}X_i\right)=\sum_{i=1}^{n}\operatorname{E}(X_i)
\]
    </div>

    <p>لأي مجموعة منتهية من المتغيرات العشوائية ذات التوقعات المنتهية، تُجمع التوقعات ببساطة مهما كان الارتباط بينها.</p>

    <h2>الجزء المفاجئ</h2>

    <p>تحتاج بعض قواعد الاحتمالات إلى الاستقلال أو إلى افتراضات عن الاعتماد.</p>

    <p>أما خطية التوقع فلا تحتاج إليها.</p>

    <div class="concept-box">

      <strong>مهم:</strong>

      <p>تصح خطية التوقع سواء كانت المتغيرات مستقلة أم غير مستقلة، بشرط أن تكون التوقعات موجودة ومنتهية؛ ولا حاجة إلى افتراض الاستقلال.</p>

    </div>

    <p>وهذا ما يجعلها أداة قوية جدًا.</p>

    <h2>مثال: حجرا نرد</h2>

    <p>ليكن:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">X</span> = الحجر الأول</p>

      <p><span dir="ltr" style="white-space:nowrap">Y</span> = الحجر الثاني</p>

    </div>

    <p>نعلم أن:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{E}(X)=3.5
\]
    </div>

    <p>و:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{E}(Y)=3.5
\]
    </div>

    <p>إذن:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{E}(X+Y)=3.5+3.5=7
\]
    </div>

    <p>متوسط مجموع حجري النرد هو 7.</p>

    <h2>توقع الفرق</h2>

    <p>تنطبق الخطية على الطرح أيضًا.</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{E}(X-Y)=\operatorname{E}(X)-\operatorname{E}(Y)
\]
    </div>

    <p>تتصرف التوقعات هنا مثل الجبر المعتاد.</p>

    <h2>الضرب في ثابت</h2>

    <p>يمكن إخراج الثوابت خارج التوقع.</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{E}(aX)=a\operatorname{E}(X)
\]
    </div>

    <p>تُستعمل هذه الخاصية كثيرًا عند تحويل المتغيرات.</p>

    <h2>الجمع بين الثوابت والمتغيرات</h2>

    <p>في التحويل الخطي:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{E}(aX+b)=a\operatorname{E}(X)+b
\]
    </div>

    <p>تتحول القيمة المتوقعة بالطريقة نفسها تمامًا.</p>

    <h2>مثال: درجات الامتحان</h2>

    <p>لنفترض أن متوسط درجة الامتحان هو:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">E(X) = 70</span></p>

    </div>

    <p>إذا أُضيفت إلى درجة كل طالب 5 نقاط:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">Y = X + 5</span></p>

    </div>

    <p>عندئذ:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{E}(Y)=\operatorname{E}(X+5)=70+5=75
\]
    </div>

    <p>يزداد متوسط الدرجات بخمس نقاط تمامًا.</p>

    <h2>المتغيرات المؤشرة</h2>

    <p>من أقوى تطبيقات الخطية استعمال المتغيرات المؤشرة.</p>

    <p>يساوي المتغير المؤشر:</p>

    <div class="example-box">

      <p>1 إذا وقع الحدث</p>

      <p>0 في غير ذلك</p>

    </div>

    <p>للمتغير المؤشر <span dir="ltr" style="white-space:nowrap">I</span>:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{E}(I_A)=1\cdot P(A)+0\cdot(1-P(A))=P(A)
\]
    </div>

    <p>هذه العلاقة البسيطة نافعة جدًا في مسائل العدّ.</p>

    <h2>مثال: عدد مرات ظهور الصورة</h2>

    <p>لنفترض أننا رمينا عشر قطع نقود متوازنة.</p>

    <p>نعرّف:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">Iᵢ = 1</span> إذا أظهرت الرمية <span dir="ltr" style="white-space:nowrap">i</span> صورة</p>

      <p><span dir="ltr" style="white-space:nowrap">Iᵢ = 0</span> إذا أظهرت الرمية <span dir="ltr" style="white-space:nowrap">i</span> كتابة</p>

    </div>

    <p>العدد الكلي لمرات ظهور الصورة هو:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
H=\sum_{i=1}^{10}I_i
\]
    </div>

    <p>بتطبيق الخطية:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{E}(H)=\sum_{i=1}^{10}\operatorname{E}(I_i)
\]
    </div>

    <p>وبما أن كل توقع يساوي 0.5:</p>

    <div class="esa-math-ltr" dir="ltr">
\[
\operatorname{E}(H)=10\cdot0.5=5
\]
    </div>

    <p>نتوقع في المتوسط ظهور الصورة خمس مرات.</p>

    <h2>لماذا هذا نافع؟</h2>

    <p>لاحظ أننا لم نحتج إلى التوزيع الكامل للمتغير <span dir="ltr" style="white-space:nowrap">H</span>.</p>

    <p>أتاحت لنا الخطية حساب المجموع المتوقع مباشرة.</p>

    <p>وهذا يوفر جهدًا كبيرًا في أغلب الأحيان.</p>

    <h2>تطبيقات الخطية</h2>

    <ul class="bullets">

      <li>مسائل العدّ</li>

      <li>تعلم الآلة</li>

      <li>مراقبة الجودة</li>

      <li>أنظمة الطوابير</li>

      <li>تحليل الشبكات</li>

      <li>إدارة المخاطر</li>

    </ul>

    <p>تعتمد براهين متقدمة كثيرة في الاحتمالات على هذا المبدأ.</p>

    <h2>خطأ شائع</h2>

    <p>يفترض الطلاب كثيرًا أن قواعد مشابهة تصح للتباين.</p>

    <p>التوقع خطي، أما التباين فيتصرف بطريقة مختلفة.</p>

    <div class="example-box">

      <p>تُجمع التوقعات دائمًا.</p>

      <p>يحتاج تباين المجموع إلى حدّ التغاير؛ ولا تُجمع التباينات مباشرة إلا عندما تنعدم التغايرات.</p>

    </div>

    <p>هذا التمييز مهم جدًا.</p>

    <h2>الصورة الكبرى</h2>

    <p>تحوّل خطية التوقع عمليات عشوائية معقدة إلى حسابات يسهل إجراؤها.</p>

    <p>وبالتركيز على المتوسطات، يمكننا كثيرًا أن نتجنب حسابات احتمالية صعبة.</p>

    <p>وهذا يجعل التوقع من أكثر أدوات نظرية الاحتمالات فائدة في التطبيق.</p>

    <h2>نظرة إلى الأمام</h2>

    <p>يتصرف التوقع ببساطة شديدة عند جمع المتغيرات.</p>

    <p>أما التباين فأكثر تعقيدًا.</p>

    <p>يشرح الدرس التالي كيف تُركَّب التباينات، ومتى تُجمع مباشرة، ولماذا يصبح الاستقلال مهمًا.</p>

    
    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li><span dir="ltr" style="white-space:nowrap">E(X + Y) = E(X) + E(Y)</span></li>

        <li>تمتد الخطية إلى أي عدد من المتغيرات</li>

        <li>تصح الخطية حتى عندما تكون المتغيرات غير مستقلة</li>

        <li>تخرج الثوابت خارج التوقع</li>

        <li><span dir="ltr" style="white-space:nowrap">E(aX + b) = aE(X) + b</span></li>

        <li>تقدم المتغيرات المؤشرة تطبيقات قوية للخطية</li>

        <li>خطية التوقع من أنفع أدوات الاحتمالات</li>

      </ul>

    </div>

    <div class="lesson-nav">
      <a class="btn btn-outline" href="/ar/probability/expectation-variance/">→ العودة إلى الوحدة</a>
      <a class="btn" href="/ar/probability/expectation-variance/variance-rules-and-sums/">التالي: قواعد التباين ومجموع المتغيرات ←</a>
    </div>

  </div>

</section>
