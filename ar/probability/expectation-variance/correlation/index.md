---
layout: default
title: "الارتباط بين متغيرين عشوائيين"
description: "الارتباط صيغة معيارية من التغاير بين −1 و+1: تعريفه وتفسير قوته، ولماذا لا يعني الارتباط الصفري الاستقلال ولا يعني الارتباط السببية."
permalink: /ar/probability/expectation-variance/correlation/
lang: ar
sidebar: false
learning_resource: true
translation_pair: ev-correlation
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span> <span class="badge">الوحدة 4</span> <span class="badge">التوقع والتباين</span> <span class="badge">العلاقة</span>
    </div>

    <h1>الارتباط بين متغيرين عشوائيين</h1>

    <p><a href="/probability/expectation-variance/correlation/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">يخبرنا التغاير هل يتغير المتغيران معًا، لكن مقداره يعتمد على وحدات القياس.</p>

    <p class="lead">يحل الارتباط هذه المشكلة بتقديم مقياس معياري لقوة العلاقة الخطية واتجاهها.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/probability/expectation-variance/covariance/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/probability/expectation-variance/indicator-random-variables/">التالي: المتغيرات العشوائية المؤشرة ←</a>
    </div>

  </div>

</section>

<section>

  <div class="content-narrow">


    <h2>لماذا نحتاج إلى الارتباط؟</h2>

    <p>تعلمنا في الدرس السابق أن التغاير يقيس كيف يتغير متغيران معًا.</p>

    <p>لكن للتغاير عيبًا كبيرًا.</p>

    <div class="example-box">

      <p>يغير تغيير وحدات القياس قيمة التغاير.</p>

      <p>يغير التحويل من المتر إلى السنتيمتر قيمته.</p>

    </div>

    <p>وهذا يجعل المقارنات صعبة.</p>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>الارتباط صيغة معيارية من التغاير، تقع دائمًا بين <span dir="ltr" style="white-space:nowrap">−1</span> و<span dir="ltr" style="white-space:nowrap">+1</span>.</p>

    </div>

    <h2>صيغة الارتباط</h2>

    <p>الارتباط بين متغيرين عشوائيين <span dir="ltr" style="white-space:nowrap">X</span> و<span dir="ltr" style="white-space:nowrap">Y</span> هو:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \rho_{X,Y}=\frac{\operatorname{Cov}(X,Y)}{\sigma_X\sigma_Y},\qquad \sigma_X,\sigma_Y>0
    \]
    </div>


    <p>حيث:</p>

    <ul class="bullets">

      <li><span dir="ltr" style="white-space:nowrap">Cov(X,Y)</span> هو التغاير</li>

      <li><span dir="ltr" style="white-space:nowrap">σX</span> هو الانحراف المعياري للمتغير <span dir="ltr" style="white-space:nowrap">X</span></li>

      <li><span dir="ltr" style="white-space:nowrap">σY</span> هو الانحراف المعياري للمتغير <span dir="ltr" style="white-space:nowrap">Y</span></li>

    </ul>

    <p>تزيل القسمة على الانحرافين المعياريين أثر وحدات القياس.</p>

    <h2>رمز الارتباط</h2>

    <p>يُرمز إلى الارتباط عادة بالرمز:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \rho_{X,Y}
    \]
    </div>


    <p>لارتباط المجتمع.</p>

    <p>أما ارتباط العيّنة فيُرمز إليه كثيرًا بالرمز:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">r</span></p>

    </div>

    <h2>مجال الارتباط</h2>

    <p>يحقق الارتباط دائمًا:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    -1\le\rho_{X,Y}\le1
    \]
    </div>


    <p>هذا المجال الثابت يجعل التفسير سهلًا.</p>

    <h2>الارتباط الموجب</h2>

    <p>يدل الارتباط الموجب على أن المتغيرين يميلان إلى التغير في الاتجاه نفسه.</p>

    <div class="example-box">

      <p>وقت دراسة أطول ← درجات أعلى</p>

      <p>إعلان أكثر ← مبيعات أعلى</p>

    </div>

    <p>تحقق الارتباطات الموجبة:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \rho_{X,Y}>0
    \]
    </div>


    <h2>الارتباط السالب</h2>

    <p>يدل الارتباط السالب على أن المتغيرين يميلان إلى التغير في اتجاهين متعاكسين.</p>

    <div class="example-box">

      <p>أسعار أعلى ← طلب أقل</p>

      <p>مسافة مقطوعة أطول ← وقود متبقٍ أقل</p>

    </div>

    <p>تحقق الارتباطات السالبة:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \rho_{X,Y}<0
    \]
    </div>


    <h2>الارتباط الصفري</h2>

    <p>يدل الارتباط الصفري على عدم وجود علاقة خطية.</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \rho_{X,Y}=0
    \]
    </div>


    <p>معرفة أحد المتغيرين لا تقدم معلومات عن ميل خطي في الآخر.</p>

    <h2>تفسير قوة الارتباط</h2>

    <div class="table-wrap">

      <table>
<caption>قراءة قيمة الارتباط</caption>

        <thead>

          <tr>
            <th scope="col">الارتباط</th>
            <th scope="col">التفسير</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>+1</td>
            <td>علاقة خطية موجبة تامة</td>
          </tr>

          <tr>
            <td>من 0.7 إلى أقل من 1</td>
            <td>علاقة موجبة قوية</td>
          </tr>

          <tr>
            <td>من 0.3 إلى أقل من 0.7</td>
            <td>علاقة موجبة متوسطة</td>
          </tr>

          <tr>
            <td>بين 0 و0.3</td>
            <td>علاقة موجبة ضعيفة</td>
          </tr>

          <tr>
            <td>0</td>
            <td>لا توجد علاقة خطية</td>
          </tr>

          <tr>
            <td>بين 0 و<span dir="ltr" style="white-space:nowrap">−0.3</span></td>
            <td>علاقة سالبة ضعيفة</td>
          </tr>

          <tr>
            <td>من <span dir="ltr" style="white-space:nowrap">−0.3</span> نزولًا إلى <span dir="ltr" style="white-space:nowrap">−0.7</span></td>
            <td>علاقة سالبة متوسطة</td>
          </tr>

          <tr>
            <td>من <span dir="ltr" style="white-space:nowrap">−0.7</span> نزولًا إلى <span dir="ltr" style="white-space:nowrap">−1</span></td>
            <td>علاقة سالبة قوية</td>
          </tr>

          <tr>
            <td><span dir="ltr" style="white-space:nowrap">−1</span></td>
            <td>علاقة خطية سالبة تامة</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>هذه المجالات إرشادات تقريبية وليست قواعد صارمة. وما يُعد قويًا يعتمد على المجال وعلى السؤال.</p>

    <h2>الارتباط الموجب التام</h2>

    <p>عندما يكون:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \rho_{X,Y}=1
    \]
    </div>


    <p>تقع القيم كلها على خط مستقيم متزايد واحد (باحتمال 1).</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">Y = 2X</span></p>

    </div>

    <p>كل زيادة في <span dir="ltr" style="white-space:nowrap">X</span> تقابلها زيادة في <span dir="ltr" style="white-space:nowrap">Y</span> يمكن التنبؤ بها تمامًا.</p>

    <h2>الارتباط السالب التام</h2>

    <p>عندما يكون:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    \rho_{X,Y}=-1
    \]
    </div>


    <p>تقع القيم كلها على خط مستقيم متناقص واحد (باحتمال 1).</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">Y = 100 − X</span></p>

    </div>

    <p>كل زيادة في <span dir="ltr" style="white-space:nowrap">X</span> يقابلها نقصان محدد تمامًا في <span dir="ltr" style="white-space:nowrap">Y</span>.</p>

    <h2>الارتباط يقيس العلاقات الخطية</h2>

    <p>صُمم الارتباط لكشف العلاقات الخطية تحديدًا.</p>

    <p>قد تعطي علاقة غير خطية قوية ارتباطًا قريبًا من الصفر.</p>

    <div class="concept-box">

      <strong>مهم:</strong>

      <p>الارتباط الصفري لا يعني بالضرورة عدم وجود علاقة.</p>

    </div>

    <h2>مثال غير خطي</h2>

    <p>لنفترض:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">Y = X²</span></p>

    </div>

    <p>العلاقة قوية بوضوح.</p>

    <p>ومع ذلك قد يكون الارتباط صفرًا تمامًا. ليأخذ <span dir="ltr" style="white-space:nowrap">X</span> القيم <span dir="ltr" style="white-space:nowrap">−1</span> و0 و1 باحتمال <span dir="ltr" style="white-space:nowrap">1/3</span> لكل منها. عندئذ <span dir="ltr" style="white-space:nowrap">E[X] = 0</span> و<span dir="ltr" style="white-space:nowrap">E[XY] = E[X³] = 0</span>، فيكون التغاير والارتباط 0، مع أن <span dir="ltr" style="white-space:nowrap">X</span> يحدد <span dir="ltr" style="white-space:nowrap">Y</span> تحديدًا كاملًا.</p>

    <h2>الارتباط والاستقلال</h2>

    <p>المتغيرات المستقلة ذات التباينات المنتهية وغير الصفرية ارتباطها صفر دائمًا.</p>

    <div class="example-box">

      <p>الاستقلال ⇐ ارتباط صفري</p>

    </div>

    <p>لكن العكس غير صحيح عمومًا.</p>

    <div class="concept-box">

      <strong>مهم:</strong>

      <p>الارتباط الصفري لا يستلزم الاستقلال.</p>

    </div>

    <h2>الارتباط في تحليل البيانات</h2>

    <p>يُستعمل الارتباط كثيرًا في:</p>

    <ul class="bullets">

      <li>الإحصاء</li>

      <li>تعلم الآلة</li>

      <li>التمويل</li>

      <li>الاقتصاد</li>

      <li>مراقبة الجودة</li>

      <li>البحث العلمي</li>

    </ul>

    <p>يقدم ملخصًا سريعًا للعلاقة الخطية بين المتغيرات.</p>

    <h2>الارتباط ليس سببية</h2>

    <p>من أهم مبادئ الإحصاء:</p>

    <div class="concept-box">

      <strong>تحذير:</strong>

      <p>الارتباط لا يستلزم السببية.</p>

    </div>

    <p>قد يرتبط متغيران ارتباطًا قويًا دون أن يسبب أحدهما الآخر.</p>

    <p>قد تنشأ العلاقة المشاهدة من عوامل خفية أو من المصادفة.</p>

    <h2>لماذا يهمّ الارتباط؟</h2>

    <p>يقدم الارتباط مقياسًا معياريًا للاعتماد الخطي.</p>

    <p>بخلاف التغاير، لا يتغير الارتباط عندما تتغير وحدات القياس.</p>

    <p>لكنه يعتمد على مدى تشتت X، ولذلك قد تعطي العلاقة نفسها ارتباطات مختلفة. لنفترض أن <span dir="ltr">Y = 0.8X + error</span>، حيث الانحراف المعياري للخطأ (error) يساوي 0.6 والخطأ غير مرتبط مع X. إذا كان الانحراف المعياري للمتغير X يساوي 1، فالارتباط 0.80. وفي مجموعة يكون فيها الانحراف المعياري للمتغير X مساويًا 0.5، يبقى الخط والخطأ كما هما، لكن الارتباط يصبح 0.55 فقط. لا تقارن الارتباطات بين مجموعات البيانات إلا عندما يكون تشتت المتغيرات متقاربًا.</p>

    <p>وهذا يجعله من أكثر المقاييس الإحصائية ورودًا في التقارير.</p>

    <h2>الصلة بالاحتمالات</h2>

    <p>يساعدنا الارتباط على فهم العلاقة بين المتغيرات العشوائية.</p>

    <p>ومع التوقع والتباين والتغاير، يشكّل مجموعة أدوات كاملة لوصف عدم اليقين والاعتماد.</p>

    <h2>نظرة إلى الأمام</h2>

    <p>ركزنا حتى الآن على التوقع والتباين والتغاير والارتباط.</p>

    <p>يقدم الدرس التالي المتغيرات العشوائية المؤشرة، وهي أداة بسيطة وقوية جدًا تُستعمل في نظرية الاحتمالات والتوافقيات.</p>

    
    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>الارتباط صيغة معيارية من التغاير</li>

        <li>يقع الارتباط دائمًا بين <span dir="ltr" style="white-space:nowrap">−1</span> و<span dir="ltr" style="white-space:nowrap">+1</span></li>

        <li>تدل القيم الموجبة على أن المتغيرين يتغيران معًا</li>

        <li>تدل القيم السالبة على أن المتغيرين يتغيران في اتجاهين متعاكسين</li>

        <li>يدل الارتباط الصفري على عدم وجود علاقة خطية</li>

        <li>يقيس الارتباط العلاقة الخطية فقط</li>

        <li>الارتباط الصفري لا يستلزم الاستقلال</li>

        <li>الارتباط لا يستلزم السببية</li>

      </ul>

    </div>

    <div class="lesson-nav">
      <a class="btn btn-outline" href="/ar/probability/expectation-variance/covariance/">→ السابق: التغاير</a>
      <a class="btn" href="/ar/probability/expectation-variance/indicator-random-variables/">التالي: المتغيرات العشوائية المؤشرة ←</a>
    </div>

  </div>

</section>
