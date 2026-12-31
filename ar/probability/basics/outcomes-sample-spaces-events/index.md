---
layout: default
title: "النتائج وفضاء العيّنة والأحداث"
description: "تعلّم الفرق بين النتيجة وفضاء العيّنة والحدث بأمثلة قطعة النقود وحجر النرد، ومتى يكون فضاء العيّنة كاملًا وصحيحًا."
permalink: /ar/probability/basics/outcomes-sample-spaces-events/
lang: ar
sidebar: false
learning_resource: true
translation_pair: basics-outcomes-sample-spaces-events
---

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">الاحتمالات</span>
      <span class="badge">الوحدة 1</span>
      <span class="badge">الأساسيات</span>
      <span class="badge">الأسس</span>
    </div>

    <h1>النتائج وفضاء العيّنة والأحداث</h1>

    <p><a href="/probability/basics/outcomes-sample-spaces-events/" lang="en" dir="ltr">English version</a></p>

    <p class="lead">تبدأ الاحتمالات بتحديد ما يمكن أن يحدث.</p>

    <p class="lead">قبل تعيين الاحتمالات يجب أن نحدد النتائج الممكنة للتجربة، وننظمها في فضاء عيّنة، ونحدد الأحداث التي نريد دراستها.</p>

    <div class="hero-actions">
      <a class="btn" href="/ar/probability/basics/what-is-probability/">→ الدرس السابق: ما الاحتمال؟</a>
      <a class="btn btn-outline" href="/ar/probability/basics/probability-axioms-and-basic-rules/">التالي: مسلّمات الاحتمال والقواعد الأساسية ←</a>
    </div>

  </div>

</section>

<section class="section">

  <div class="content-narrow">

    <h2>لماذا نحتاج إلى بنية منظمة؟</h2>

    <p>تدرس الاحتمالات عدم اليقين، لكن يجب وصف عدم اليقين بدقة.</p>

    <p>لحساب الاحتمالات نحتاج أولًا إلى تحديد النتائج الممكنة.</p>

    <p>يقودنا هذا إلى ثلاثة مفاهيم أساسية:</p>

    <ul class="bullets">

      <li>النتائج</li>

      <li>فضاء العيّنة</li>

      <li>الأحداث</li>

    </ul>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>تبدأ كل مسألة احتمالات بتحديد النتائج الممكنة والأحداث المطلوبة.</p>

    </div>

    <h2>ما النتيجة؟</h2>

    <p><strong>النتيجة</strong> (outcome) هي ناتج واحد ممكن لتجربة عشوائية.</p>

    <p>وهي تمثل شيئًا محددًا واحدًا يمكن أن يحدث.</p>

    <div class="example-box">

      <strong>رمي حجر نرد</strong>

      <p>النتائج الممكنة:</p>

      <p><span dir="ltr" style="white-space:nowrap">1, 2, 3, 4, 5, 6</span></p>

    </div>

    <p>كل عدد هو نتيجة مفردة.</p>

    <h2>أمثلة على النتائج</h2>

    <div class="table-wrap">

      <table>
<caption>تجارب ونتيجة ممكنة لكل منها</caption>

        <thead>
          <tr>
            <th scope="col">التجربة</th>
            <th scope="col">مثال على نتيجة</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>رمي قطعة نقود</td>
            <td>صورة</td>
          </tr>

          <tr>
            <td>رمي حجر نرد</td>
            <td>4</td>
          </tr>

          <tr>
            <td>سحب ورقة لعب</td>
            <td>الآس البستوني</td>
          </tr>

          <tr>
            <td>الطقس غدًا</td>
            <td>مطر</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>النتائج هي أصغر الوحدات في النماذج الاحتمالية.</p>

    <h2>ما فضاء العيّنة؟</h2>

    <p><strong>فضاء العيّنة</strong> (sample space) هو مجموعة كل النتائج الممكنة للتجربة.</p>

    <p>وهو يحتوي على كل نتيجة يمكن أن تقع.</p>

    <p>يُرمز إلى فضاء العيّنة عادة بالرمز:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">S</span></p>
    </div>

    <h2>فضاء العيّنة لرمي قطعة نقود</h2>

    <p>لنأخذ رمية واحدة لقطعة نقود.</p>

    <p>النتائج الممكنة هي:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">S</span> = {صورة، كتابة}</p>
    </div>

    <p>هذا فضاء عيّنة كامل لأنه يشمل كل نتيجة ممكنة.</p>

    <h2>فضاء العيّنة لرمي حجر نرد</h2>

    <p>لحجر نرد ذي ستة أوجه:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">S = {1, 2, 3, 4, 5, 6}</span></p>
    </div>

    <p>تظهر كل نتيجة ممكنة مرة واحدة تمامًا في فضاء العيّنة.</p>

    <h2>يجب أن يكون فضاء العيّنة كاملًا</h2>

    <p>يجب أن يشمل فضاء العيّنة كل نتيجة ممكنة.</p>

    <p>يؤدي نقص النتائج إلى حساب احتمالات خاطئة.</p>

    <div class="example-box">

      <p>خطأ:</p>

      <p><span dir="ltr" style="white-space:nowrap">S = {1, 2, 3, 4, 5}</span></p>
    </div>

    <p>حُذفت النتيجة 6، لذلك ليس هذا فضاء عيّنة صحيحًا لرمي حجر نرد.</p>

    <p>ويجب أيضًا أن تكون النتائج متنافية: تقع واحدة منها تمامًا في كل مرة. فالمجموعة {زوجي، أكبر من 3} ليست فضاء عيّنة لرمي حجر نرد، لأن العدد 4 ينتمي إلى الوصفين، والعدد 1 لا ينتمي إلى أي منهما.</p>

    <p>قد يكون للتجربة الواحدة أكثر من فضاء عيّنة صحيح. ففي رمي قطعتي نقود يمكن أن نكتب <span dir="ltr" style="white-space:nowrap">{HH, HT, TH, TT}</span>، حيث H صورة وT كتابة، أو أن نكتب عدد مرات ظهور الصورة فقط <span dir="ltr" style="white-space:nowrap">{0, 1, 2}</span>. كلاهما كامل، لكن الأول وحده نتائجه متساوية الاحتمال عندما تكون القطعة متوازنة.</p>

    <h2>ما الحدث؟</h2>

    <p><strong>الحدث</strong> (event) مجموعة من نتائج فضاء العيّنة. وقد يحتوي على نتيجة واحدة، أو عدة نتائج، أو كل النتائج، أو لا شيء منها.</p>

    <p>تمثل الأحداث المواقف التي نريد دراستها.</p>

    <div class="concept-box">

      <strong>الفكرة الأساسية:</strong>

      <p>النتائج نواتج مفردة، والأحداث مجموعات من النتائج.</p>

    </div>

    <h2>مثال: ظهور عدد زوجي</h2>

    <p>لنفترض أن:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">S = {1, 2, 3, 4, 5, 6}</span></p>
    </div>

    <p>الحدث:</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">E = {2, 4, 6}</span></p>
    </div>

    <p>يمثل ظهور عدد زوجي.</p>

    <p>يحتوي هذا الحدث على عدة نتائج.</p>

    <h2>مثال: ظهور عدد أكبر من 4</h2>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">E = {5, 6}</span></p>
    </div>

    <p>يقع هذا الحدث عندما تظهر النتيجة 5 أو النتيجة 6.</p>

    <h2>الأحداث البسيطة والأحداث المركبة</h2>

    <p>يمكن أن يحتوي الحدث على نتيجة واحدة أو على نتائج كثيرة.</p>

    <div class="table-wrap">

      <table>
<caption>مثالان على حدث بسيط وحدث مركّب</caption>

        <thead>
          <tr>
            <th scope="col">النوع</th>
            <th scope="col">مثال</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>حدث بسيط</td>
            <td><span dir="ltr" style="white-space:nowrap">{3}</span></td>
          </tr>

          <tr>
            <td>حدث مركب</td>
            <td><span dir="ltr" style="white-space:nowrap">{2, 4, 6}</span></td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>يحتوي الحدث البسيط على نتيجة واحدة.</p>

    <p>ويحتوي الحدث المركب على عدة نتائج.</p>

    <h2>العلاقة بين النتائج والأحداث</h2>

    <p>النتائج هي اللبنات التي تتكون منها الأحداث.</p>

    <p>يتكون كل حدث من نتائج تنتمي إلى فضاء العيّنة.</p>

    <div class="example-box">

      <p>فضاء العيّنة:</p>

      <p><span dir="ltr" style="white-space:nowrap">S = {1, 2, 3, 4, 5, 6}</span></p>

      <p>الحدث:</p>

      <p><span dir="ltr" style="white-space:nowrap">E = {1, 3, 5}</span></p>

    </div>

    <p>الحدث ببساطة مجموعة جزئية من فضاء العيّنة.</p>

    <h2>الأحداث كمجموعات</h2>

    <p>تستخدم الاحتمالات أفكارًا من نظرية المجموعات.</p>

    <p>يُعامل فضاء العيّنة والأحداث غالبًا كمجموعات.</p>

    <p>يتيح لنا هذا تطبيق العمليات الرياضية على الأحداث.</p>

    <p>تتناول الدروس اللاحقة اتحاد الأحداث وتقاطعها ومتمماتها.</p>

    <h2>الحدث المؤكد</h2>

    <p>يُسمى الحدث الذي يحتوي على كل نتائج فضاء العيّنة الحدث المؤكد.</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">S = {1, 2, 3, 4, 5, 6}</span></p>

    </div>

    <p>بما أن إحدى هذه النتائج يجب أن تقع، فإن احتمال فضاء العيّنة يساوي 1 دائمًا.</p>

    <h2>الحدث المستحيل</h2>

    <p>لا يحتوي الحدث المستحيل على أي نتيجة.</p>

    <p>ويُسمى المجموعة الخالية.</p>

    <div class="example-box">

      <p><span dir="ltr" style="white-space:nowrap">∅</span></p>
    </div>

    <p>احتمال الحدث المستحيل يساوي 0 دائمًا.</p>

    <h2>مثال كامل</h2>

    <p>لنأخذ رمي حجر نرد.</p>

    <div class="example-box">

      <p>فضاء العيّنة:</p>

      <p><span dir="ltr" style="white-space:nowrap">S = {1, 2, 3, 4, 5, 6}</span></p>

      <p>الحدث A:</p>

      <p><span dir="ltr" style="white-space:nowrap">A = {2, 4, 6}</span></p>

      <p>الحدث B:</p>

      <p><span dir="ltr" style="white-space:nowrap">B = {5, 6}</span></p>

    </div>

    <p>هنا:</p>

    <ul class="bullets">

      <li>يحتوي فضاء العيّنة على كل النتائج</li>

      <li>يمثل الحدث A الأعداد الزوجية</li>

      <li>يمثل الحدث B الأعداد الأكبر من 4</li>

    </ul>

    <p>هذه البنية هي أساس حساب الاحتمالات.</p>

    <h2>لماذا تهمّ هذه المفاهيم؟</h2>

    <p>تبدأ كل مسألة احتمالات بما يلي:</p>

    <ol>

      <li>تعريف التجربة</li>

      <li>تحديد النتائج</li>

      <li>بناء فضاء العيّنة</li>

      <li>تعريف الأحداث المطلوبة</li>

    </ol>

    <p>بعد ذلك يمكن تعيين الاحتمالات وتحليلها.</p>

    <h2>نظرة إلى الأمام</h2>

    <p>بعد أن فهمنا النتائج وفضاء العيّنة والأحداث، يمكننا البدء في تعيين احتمالاتها.</p>

    <p>يقدم الدرس التالي القواعد الأساسية التي يجب أن يحققها كل نموذج احتمالي: مسلّمات الاحتمال وقواعده الأساسية.</p>

    
    <div class="summary-box">

      <h2>خلاصة الدرس</h2>

      <ul class="bullets">

        <li>النتيجة ناتج واحد ممكن للتجربة</li>

        <li>يحتوي فضاء العيّنة على كل النتائج الممكنة</li>

        <li>الحدث مجموعة من النتائج</li>

        <li>الأحداث مجموعات جزئية من فضاء العيّنة</li>

        <li>يحتوي الحدث البسيط على نتيجة واحدة</li>

        <li>يحتوي الحدث المركب على عدة نتائج</li>

        <li>يبدأ حساب الاحتمالات بالنتائج وفضاء العيّنة والأحداث</li>

      </ul>

    </div>

    <div class="lesson-nav">
      <a class="btn btn-outline" href="/ar/probability/basics/what-is-probability/">→ السابق: ما الاحتمال؟</a>
      <a class="btn" href="/ar/probability/basics/probability-axioms-and-basic-rules/">التالي: مسلّمات الاحتمال والقواعد الأساسية ←</a>
    </div>

  </div>

</section>
