---
layout: default
title: "تطبيقات وحالات قصيرة"
description: "سبع حالات قصيرة تجمع التوقع والتباين والتغاير والارتباط والمتغيرات المؤشرة: الزبائن والتأمين والمحافظ الاستثمارية والإعلانات والتصنيع."
permalink: /ar/probability/expectation-variance/applications-mini-cases/
lang: ar
sidebar: false
learning_resource: true
translation_pair: ev-applications
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span> <span class="badge">الوحدة 4</span> <span class="badge">التوقع والتباين</span> <span class="badge">التطبيقات</span>
    </div>

    <h1>تطبيقات وحالات قصيرة</h1>

    <p><a href="/probability/expectation-variance/applications-mini-cases/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">تصبح مفاهيم الاحتمالات قيّمة حقًا عندما تُطبَّق على قرارات وبيانات واقعية.</p>

    <p class="lead">يجمع هذا الدرس التوقع والتباين والتغاير والارتباط والمتغيرات المؤشرة في أمثلة عملية.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/probability/expectation-variance/indicator-random-variables/">→ الدرس السابق</a>
      <a class="btn btn-outline" href="/ar/probability/distributions/bernoulli-distribution/">الوحدة التالية: توزيع برنولي ←</a>
    </div>

  </div>

</section>

<section>

  <div class="content-narrow">


    <h2>جمع الأفكار معًا</h2>

    <p>درسنا في هذه الوحدة عدة مفاهيم مهمة:</p>

    <ul class="bullets">

      <li>التوقع</li>

      <li>التباين</li>

      <li>التغاير</li>

      <li>الارتباط</li>

      <li>المتغيرات المؤشرة</li>

    </ul>

    <p>نادرًا ما تظهر هذه الأفكار منفردة.</p>

    <p>تحتاج المسائل الواقعية كثيرًا إلى عدة مفاهيم تعمل معًا.</p>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>تصبح النماذج الاحتمالية قوية عندما يُستعمل التوقع والتشتت معًا لوصف عدم اليقين.</p>

    </div>

    <h2>الحالة 1: وصول الزبائن</h2>

    <p>يسجل مقهى صغير عدد الزبائن الذين يصلون كل ساعة.</p>

    <p>تشير البيانات السابقة إلى أن:</p>

    <div class="example-box">

      <p>العدد المتوقع = 30 زبونًا</p>

      <p>الانحراف المعياري = 5 زبائن</p>

    </div>

    <p>ماذا تعني هاتان القيمتان؟</p>

    <ul class="bullets">

      <li>يصل في الساعة نحو 30 زبونًا في المتوسط.</li>

      <li>تتغير الأعداد الفعلية حول هذا المتوسط.</li>

      <li>يدل انحراف معياري قدره 5 على تشتت متوسط.</li>

    </ul>

    <p>يمكن للمديرين استعمال هذه المعلومات في تحديد عدد الموظفين.</p>

    <h2>الحالة 2: مخاطر التأمين</h2>

    <p>تقدّر شركة تأمين أن:</p>

    <div class="example-box">

      <p>التكلفة المتوقعة للمطالبة = 500 دولار</p>

      <p>الانحراف المعياري = 2,000 دولار</p>

    </div>

    <p>تبدو التكلفة المتوسطة مقبولة.</p>

    <p>لكن الانحراف المعياري الكبير يدل على قدر كبير من عدم اليقين.</p>

    <p>كثيرًا ما يكون التشتت مهمًا بقدر أهمية المتوسط نفسه.</p>

    <h2>الحالة 3: الأداء في الامتحان</h2>

    <p>لنفترض أن لصفين النتائج الآتية:</p>

    <div class="table-wrap">

      <table>
<caption>المتوسط والانحراف المعياري لصفين دراسيين</caption>

        <thead>

          <tr>
            <th scope="col">الصف</th>
            <th scope="col">المتوسط</th>
            <th scope="col">الانحراف المعياري</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td><span dir="ltr" style="white-space:nowrap">A</span></td>
            <td>75</td>
            <td>4</td>
          </tr>

          <tr>
            <td><span dir="ltr" style="white-space:nowrap">B</span></td>
            <td>75</td>
            <td>15</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>للصفين المتوسط نفسه.</p>

    <p>يُظهر الصف <span dir="ltr" style="white-space:nowrap">B</span> تشتتًا أكبر بكثير.</p>

    <p>التوقع وحده لا يصف الأداء وصفًا كاملًا.</p>

    <h2>الحالة 4: تنويع المحفظة الاستثمارية</h2>

    <p>يملك مستثمر أصلين.</p>

    <p>لكل أصل عائد متوقع وتباين خاصان به.</p>

    <p>لا تعتمد المخاطرة الكلية على التباينين وحدهما، بل تعتمد أيضًا على التغاير.</p>

    <div class="example-box">

      <p>تغاير موجب ← يميل العائدان إلى الارتفاع أو الانخفاض معًا</p>

      <p>تغاير سالب ← يميل العائد المنخفض لأحد الأصلين إلى أن يأتي مع عائد مرتفع للآخر</p>

    </div>

    <p>لنفترض أن الانحراف المعياري لكل من الأصلين 20%، وأن نصف المال في كل منهما. الانحراف المعياري للمحفظة هو <span dir="ltr" style="white-space:nowrap">20% × √((1 + ρ)/2)</span>:</p>

    <div class="table-wrap">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
    <caption>الانحراف المعياري للمحفظة عند ارتباطات مختلفة</caption>
    <thead><tr><th scope="col">الارتباط <span dir="ltr" style="white-space:nowrap">ρ</span></th><th scope="col">الانحراف المعياري للمحفظة</th></tr></thead>
    <tbody>
    <tr><td>1</td><td>20.0%</td></tr>
    <tr><td>0.5</td><td>17.3%</td></tr>
    <tr><td>0</td><td>14.1%</td></tr>
    <tr><td><span dir="ltr" style="white-space:nowrap">−0.5</span></td><td>10.0%</td></tr>
    </tbody>
    </table>
    </div>

    <p>يقلل التنويع المخاطرة هنا كلما كان <span dir="ltr" style="white-space:nowrap">ρ</span> أقل من 1. ولا يلزم أن يكون التغاير سالبًا؛ فهو يزيد مقدار الانخفاض فقط.</p>

    <h2>الحالة 5: النقر على الإعلانات</h2>

    <p>يدرس فريق تسويق هل ينقر المستخدمون على إعلان.</p>

    <p>نعرّف:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">I = 1</span> إذا نقر المستخدم</p>

      <p><span dir="ltr" style="white-space:nowrap">I = 0</span> في غير ذلك</p>

    </div>

    <p>هذا متغير عشوائي مؤشر.</p>

    <p>إذا كان:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">P(click) = 0.08</span></p>

    </div>

    <p>فإن:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    E[I_{\text{click}}]=P(\text{click})=0.08
    \]
    </div>


    <p>القيمة المتوقعة تساوي احتمال النقر.</p>

    <h2>الحالة 6: عيوب التصنيع</h2>

    <p>يفحص مصنع 1,000 منتج.</p>

    <p>احتمال أن يكون كل منتج معيبًا هو 2%.</p>

    <p>نعرّف متغيرًا مؤشرًا لكل وحدة:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">Iᵢ = 1</span> إذا كانت الوحدة <span dir="ltr" style="white-space:nowrap">i</span> معيبة</p>

      <p><span dir="ltr" style="white-space:nowrap">Iᵢ = 0</span> في غير ذلك</p>

    </div>

    <p>العدد الكلي للعيوب:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    D=\sum_{i=1}^{1000}I_i
    \]
    </div>


    <p>باستعمال خطية التوقع:</p>

    
    <div class="esa-math-ltr" dir="ltr">
\[
    E[D]=\sum_{i=1}^{1000}E[I_i]=1000(0.02)=20
    \]
    </div>


    <p>يتوقع المصنع نحو 20 منتجًا معيبًا.</p>

    <h2>الحالة 7: دراسة العلاقات</h2>

    <p>يدرس باحث:</p>

    <div class="example-box">

      <p>ساعات الدراسة</p>

      <p>درجة الامتحان</p>

    </div>

    <p>يظهر ارتباط موجب.</p>

    <p>يدل هذا على أن الطلاب الذين يدرسون أكثر يميلون إلى تحقيق درجات أعلى.</p>

    <p>لكن الارتباط وحده لا يثبت السببية.</p>

    <div class="concept-box">

      <strong>تذكير:</strong>

      <p>يقيس الارتباط العلاقة، لا السبب والنتيجة.</p>

    </div>

    <h2>اختيار الكمية المناسبة</h2>

    <p>تحتاج أسئلة الاحتمالات المختلفة إلى أدوات مختلفة.</p>

    <div class="table-wrap">

      <table>
<caption>أسئلة والكمية التي تجيب عن كل منها</caption>

        <thead>

          <tr>
            <th scope="col">السؤال</th>
            <th scope="col">الأداة</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>ما النتيجة المتوسطة؟</td>
            <td>التوقع</td>
          </tr>

          <tr>
            <td>ما مدى تشتت النتائج؟</td>
            <td>التباين / الانحراف المعياري</td>
          </tr>

          <tr>
            <td>هل يتغير المتغيران معًا؟</td>
            <td>التغاير</td>
          </tr>

          <tr>
            <td>ما قوة العلاقة؟</td>
            <td>الارتباط</td>
          </tr>

          <tr>
            <td>كم حدثًا يقع؟</td>
            <td>المتغيرات المؤشرة</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>بناء وصف احتمالي</h2>

    <p>يتضمن الوصف الاحتمالي الكامل عادة:</p>

    <ul class="bullets">

      <li>القيمة المتوقعة</li>

      <li>التباين أو الانحراف المعياري</li>

      <li>العلاقات بالمتغيرات الأخرى</li>

      <li>التوزيعات الاحتمالية</li>

    </ul>

    <p>تقدم هذه العناصر معًا فهمًا أغنى بكثير من أي مقياس منفرد.</p>

    <h2>ماذا تعلمنا في الوحدة 4؟</h2>

    <p>وسّعت هذه الوحدة فهمنا للتوقع والتشتت.</p>

    <div class="table-wrap">

      <table>
<caption>الأفكار الرئيسة لدروس هذه الوحدة</caption>

        <thead>

          <tr>
            <th scope="col">الموضوع</th>
            <th scope="col">الفكرة الرئيسية</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>خطية التوقع</td>
            <td>تُجمع التوقعات دائمًا.</td>
          </tr>

          <tr>
            <td>قواعد التباين</td>
            <td>يعتمد التشتت على التغاير.</td>
          </tr>

          <tr>
            <td>التغاير</td>
            <td>يقيس التغير المشترك.</td>
          </tr>

          <tr>
            <td>الارتباط</td>
            <td>مقياس معياري للعلاقة.</td>
          </tr>

          <tr>
            <td>المتغيرات المؤشرة</td>
            <td>تبسّط مسائل العدّ.</td>
          </tr>

          <tr>
            <td>التطبيقات</td>
            <td>تجمع المفاهيم في مواقف عملية.</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>الصورة الكبرى</h2>

    <p>يصف التوقع المركز.</p>

    <p>يصف التباين التشتت.</p>

    <p>يصف التغاير والارتباط العلاقات.</p>

    <p>تبسّط المتغيرات المؤشرة العدّ.</p>

    <p>تشكّل هذه المفاهيم معًا مجموعة الأدوات الرياضية الأساسية لتحليل الظواهر العشوائية.</p>

    <h2>الاستعداد للتوزيعات</h2>

    <p>درسنا حتى الآن خصائص عامة للمتغيرات العشوائية.</p>

    <p>تقدم الوحدة التالية توزيعات احتمالية محددة.</p>

    <p>تقدم هذه التوزيعات نماذج معيارية لأنواع شائعة كثيرة من السلوك العشوائي، وهي أساس النمذجة الإحصائية.</p>

    
    <div class="summary-box">

      <h2>خلاصة الوحدة 4</h2>

      <ul class="bullets">

        <li>يقيس التوقع السلوك المتوسط على المدى الطويل</li>

        <li>تبسّط خطية التوقع حسابات كثيرة</li>

        <li>يقيس التباين عدم اليقين حول المتوسط</li>

        <li>يقيس التغاير التغير المشترك</li>

        <li>الارتباط صيغة معيارية من التغاير</li>

        <li>تبسّط المتغيرات المؤشرة مسائل العدّ</li>

        <li>التوقع والتشتت كلاهما ضروري لوصف عدم اليقين</li>

        <li>تظهر هذه المفاهيم في الإحصاء والتمويل وتعلم الآلة وعلم البيانات</li>

      </ul>

    </div>

    <div class="lesson-nav">
      <a class="btn btn-outline" href="/ar/probability/expectation-variance/indicator-random-variables/">→ السابق: المتغيرات العشوائية المؤشرة</a>
      <a class="btn" href="/ar/probability/distributions/bernoulli-distribution/">الوحدة التالية: توزيع برنولي ←</a>
    </div>

  </div>

</section>
