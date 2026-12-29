---
layout: default
title: "مخططات الانتشار"
seo_title: "مخططات الانتشار: قراءة العلاقات في البيانات"
description: "درس عربي في مخططات الانتشار: اتجاه الارتباط وقوته وشكله والتجمعات والقيم الشاذة، مع مستكشف تفاعلي لمعامل بيرسون."
permalink: /ar/descriptive/visualization/scatterplots/
lang: ar
sidebar: false
learning_resource: true
translation_pair: vis-scatterplots
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الإحصاء الوصفي</span><span class="badge">الوحدة 3</span><span class="badge">التمثيل البياني</span><span class="badge">العلاقات</span></div>
<h1>مخططات الانتشار</h1>
{% include lab-noscript.html %}
<p class="lead">تتناول أسئلة إحصائية كثيرة فهم العلاقات بين المتغيرات.</p>
<p class="lead">مخططات الانتشار هي الأداة البيانية الأولى لدراسة كيف يتغير متغيران عدديان معًا، وهي تكشف أنماطًا قد لا تظهر في الجداول أو الإحصاءات الملخّصة.</p>
<p><a href="/descriptive/visualization/scatterplots/" lang="en" dir="ltr">English version</a> · <a href="/ar/descriptive/visualization/boxplots/">الدرس السابق: المخططات الصندوقية</a></p>
</div></section>
<section><div class="content-narrow">
<h2>ما مخطط الانتشار؟</h2>
<p><strong>مخطط الانتشار</strong> رسم يُستعمل لعرض العلاقة بين متغيرين عدديين.</p>
<p>تمثّل نقطة واحدة كل مشاهدة.</p>
<p>يعتمد موضع النقطة على قيمتي المتغيرين.</p>
<div class="concept-box">
<strong>ملاحظة مهمة:</strong>
<p>تمثّل كل نقطة مشاهدة واحدة. فقد تمثّل النقطة مثلًا ساعات دراسة طالب ودرجة امتحانه، أو طول شخص ووزنه.</p>
</div>
<div class="concept-box">
<strong>الفكرة الأساسية:</strong>
<p>تمثّل كل نقطة مشاهدة واحدة قيست بمتغيرين عدديين.</p>
</div>
<h2>مثال بسيط</h2>
<p>لنفترض أننا سجّلنا ساعات الدراسة ودرجات الامتحان لعدة طلاب.</p>
<p>يوحي النمط بأن الطلاب الذين يدرسون أكثر يميلون إلى الحصول على درجات أعلى.</p>
<img src="{{ 'descriptive/images/study-hours-scatterplot.png' | relative_url }}" width="900" height="500"
alt="مخطط انتشار لساعات الدراسة ودرجات الامتحان"
style="margin-top:15px; max-width:100%; height:auto;">
<h2>المحوران</h2>
<p>يحتوي مخطط الانتشار على محورين عدديين.</p>
<ul class="bullets">
<li>المحور الأفقي (محور <span dir="ltr">x</span>)</li>
<li>المحور الرأسي (محور <span dir="ltr">y</span>)</li>
</ul>
<p>تأخذ كل مشاهدة قيمة واحدة على كل محور.</p>
<p>تحدد القيمتان معًا موضع النقطة.</p>
<h2>لماذا تهمّ مخططات الانتشار؟</h2>
<p>تتناول أسئلة إحصائية مهمة كثيرة العلاقات.</p>
<p>من الأمثلة:</p>
<ul class="bullets">
<li>الطول والوزن</li>
<li>العمر والدخل</li>
<li>الإعلان والمبيعات</li>
<li>هطول الأمطار وغلّة المحاصيل</li>
<li>التمرين الرياضي وضغط الدم</li>
</ul>
<p>تتيح مخططات الانتشار رؤية هذه العلاقات مباشرة.</p>
<h2>الارتباط الموجب</h2>
<p>يحدث <strong>الارتباط الموجب</strong> عندما تميل القيم الكبيرة لأحد المتغيرين إلى الظهور مع القيم الكبيرة للآخر.</p>
<p>مثال:</p>
<ul class="bullets">
<li>وقت الدراسة ودرجة الامتحان</li>
<li>الخبرة والراتب</li>
<li>الإنفاق على الإعلان والمبيعات</li>
</ul>
<p>تميل النقاط إلى الارتفاع كلما انتقلت من اليسار إلى اليمين.</p>
<h2>الارتباط السالب</h2>
<p>يحدث <strong>الارتباط السالب</strong> عندما تميل القيم الكبيرة لأحد المتغيرين إلى الظهور مع القيم الصغيرة للآخر.</p>
<p>أمثلة:</p>
<ul class="bullets">
<li>سعر المنتج والطلب عليه</li>
<li>عمر المركبة وقيمة إعادة بيعها</li>
<li>البعد عن مصدر الإشارة وقوة الإشارة</li>
</ul>
<p>تميل النقاط إلى الانخفاض كلما انتقلت من اليسار إلى اليمين.</p>
<h2>لا ارتباط ظاهر</h2>
<p>لا تُظهر المتغيرات أحيانًا علاقة مرئية، أو تُظهر علاقة ضعيفة.</p>
<p>في هذه الحالات تبدو النقاط مبعثرة دون نمط واضح.</p>
<p>ليست كل المتغيرات مترابطة.</p>
<img src="{{ 'descriptive/images/types-of-association.png' | relative_url }}" width="1200" height="400"
alt="ارتباط موجب وسالب ومعدوم"
style="margin-top:15px; max-width:100%; height:auto;">
<h2>اتجاه الارتباط</h2>
<div class="example-box">
<p>قاعدة سريعة:</p>
<ul class="bullets">
<li>اتجاه صاعد ← ارتباط موجب</li>
<li>اتجاه هابط ← ارتباط سالب</li>
<li>لا اتجاه صاعد ولا هابط ← لا ارتباط خطيًا، لكن ابحث عن نمط منحنٍ</li>
</ul>
</div>
<p>قد لا يكون للنمط المنحني اتجاه عام، وتكون العلاقة مع ذلك قوية. فمع <span dir="ltr" style="white-space:nowrap">y = x²</span> عند القيم <span dir="ltr" style="white-space:nowrap">x = −5, −4, …, 5</span> يكون معامل ارتباط بيرسون r مساويًا 0، مع أن x تحدد y تحديدًا تامًا.</p>
<p>تساعد مخططات الانتشار على الإجابة عن:</p>
<ul class="bullets">
<li>هل العلاقة موجبة؟</li>
<li>هل العلاقة سالبة؟</li>
<li>هل لا توجد علاقة؟</li>
</ul>
<p>يسمى هذا <strong>اتجاه</strong> الارتباط.</p>
<h2>قوة الارتباط</h2>
<img src="{{ 'descriptive/images/strong-vs-weak-association.png' | relative_url }}" width="1000" height="500"
alt="ارتباطات قوية وضعيفة"
style="margin-top:15px; max-width:100%; height:auto;">
<p>قد تكون العلاقات:</p>
<ul class="bullets">
<li>قوية</li>
<li>متوسطة</li>
<li>ضعيفة</li>
</ul>
<p>في العلاقات القوية تتجمع النقاط قريبًا من نمط معين.</p>
<p>وتُظهر العلاقات الضعيفة تبعثرًا أكبر بكثير.</p>
<h2>شكل العلاقة</h2>
<p>يدرس الإحصائيون شكل العلاقة إضافة إلى الاتجاه والقوة.</p>
<ul class="bullets">
<li>تتبع الأنماط الخطية خطًا مستقيمًا تقريبًا</li>
<li>تتبع الأنماط غير الخطية منحنى أو اتجاهًا متغيرًا</li>
</ul>
<p>يساعد تحديد الشكل على معرفة الطرق الإحصائية المناسبة.</p>
<h2>العلاقات الخطية</h2>
<p>تتبع علاقات كثيرة نمط خط مستقيم تقريبًا.</p>
<p>تسمى هذه <strong>علاقات خطية</strong>.</p>
<p>الأنماط الخطية مهمة خصوصًا لأن طرقًا إحصائية كثيرة بُنيت حولها.</p>
<h2>العلاقات غير الخطية</h2>
<img src="{{ 'descriptive/images/linear-vs-nonlinear.png' | relative_url }}" width="1000" height="500"
alt="علاقات خطية وغير خطية"
style="margin-top:15px; max-width:100%; height:auto;">
<p>ليست كل العلاقات خطية.</p>
<p>تنحني بعض العلاقات أو تستقر أو تغيّر اتجاهها.</p>
<p>مخططات الانتشار قيّمة لأنها تكشف هذه الأنماط بصريًا.</p>
<h2>التجمعات</h2>
<img src="{{ 'descriptive/images/scatterplot-clusters.png' | relative_url }}" width="900" height="500"
alt="تجمعات في مخطط انتشار"
style="margin-top:15px; max-width:100%; height:auto;">
<p>تشكّل النقاط أحيانًا مجموعات منفصلة.</p>
<p>تسمى هذه المجموعات <strong>تجمعات</strong>.</p>
<p>قد تشير التجمعات إلى:</p>
<ul class="bullets">
<li>مجتمعات مختلفة</li>
<li>فئات مخفية</li>
<li>مجموعات فرعية مهمة</li>
</ul>
<h2>القيم الشاذة</h2>
<img src="{{ 'descriptive/images/scatterplot-outlier.png' | relative_url }}" width="900" height="500"
alt="قيمة شاذة في مخطط انتشار"
style="margin-top:15px; max-width:100%; height:auto;">
<p>مخططات الانتشار أدوات ممتازة لكشف القيم الشاذة.</p>
<p>تظهر القيمة الشاذة نقطةً بعيدة عن النمط العام.</p>
<p>قد تنتج القيم الشاذة من:</p>
<ul class="bullets">
<li>أخطاء القياس</li>
<li>أخطاء إدخال البيانات</li>
<li>مشاهدات نادرة</li>
<li>أحداث واقعية مهمة</li>
</ul>
<h2>الارتباط لا يعني السببية</h2>
<p>من أهم مبادئ الإحصاء:</p>
<div class="example-box">
<strong>الارتباط لا يعني السببية.</strong>
</div>
<p>على سبيل المثال، قد تزداد مبيعات المثلجات وحوادث الغرق معًا في الصيف. الارتباط موجود، لكن المثلجات لا تسبب الغرق.</p>
<p>حتى إذا تغير متغيران معًا، فإن ذلك لا يثبت أن أحدهما يسبب الآخر.</p>
<p>يلزم دليل إضافي قبل الوصول إلى استنتاجات سببية.</p>
<h2>مخططات الانتشار ومعامل الارتباط</h2>
<img src="{{ 'descriptive/images/correlation-preview.png' | relative_url }}" width="900" height="500"
alt="مخطط انتشار يُظهر ارتباطًا موجبًا قويًا"
style="margin-top:15px; max-width:100%; height:auto;">
<p>تقدّم دروس لاحقة <strong>معامل الارتباط</strong>، وهو مقياس عددي لقوة العلاقة الخطية.</p>
<p>توفّر مخططات الانتشار الأساس المرئي لفهم معامل الارتباط.</p>
<section class="concept-box" id="esa-scatter-correlation-lab" aria-labelledby="esa-scatter-title" data-locale="ar">
<h2 id="esa-scatter-title">مستكشف تفاعلي: مخطط الانتشار ومعامل الارتباط</h2>
<p>ابدأ بستة أزواج من المشاهدات. أضف نقطة سابعة مميزة أو احذفها، وغيّر إحداثيّيها لترى كيف تؤثر مشاهدة واحدة غير معتادة في <strong>معامل بيرسون للارتباط الخطي</strong>. هذا توضيح محدد، وليس عيّنة عشوائية ولا تحليلًا سببيًا.</p>
<form id="esa-scatter-controls" novalidate>
<div class="esa-scatter-controls">
<label><input type="checkbox" id="esa-scatter-include" checked> إضافة قيمة شاذة توضيحية</label>
<div><label for="esa-scatter-outlier-x">النقطة المضافة: x</label><input dir="ltr" id="esa-scatter-outlier-x" type="number" min="-20" max="20" step="any" value="7"></div>
<div><label for="esa-scatter-outlier-y">النقطة المضافة: y</label><input dir="ltr" id="esa-scatter-outlier-y" type="number" min="-20" max="20" step="any" value="0"></div>
<button class="btn btn-outline" type="button" id="esa-scatter-reset">إعادة ضبط المثال</button>
</div>
</form>
<p id="esa-scatter-error" role="alert" hidden></p>
<div class="esa-scatter-panels">
<div><h3>المشاهدات الست الأصلية</h3><svg dir="ltr" id="esa-scatter-base-svg" focusable="false"></svg></div>
<div><h3>مع النقطة المضافة أو دونها</h3><svg dir="ltr" id="esa-scatter-new-svg" focusable="false"></svg></div>
</div>
<div class="example-box esa-scatter-results" role="status" aria-live="polite">
<p>معامل بيرسون الأصلي <span dir="ltr">r</span>: <output id="esa-scatter-base-r" dir="ltr">—</output></p>
<p>معامل بيرسون بعد التعديل <span dir="ltr">r</span>: <output id="esa-scatter-new-r" dir="ltr">—</output></p>
<p>التغير في <span dir="ltr">r</span> (بعد التعديل − الأصلي): <output id="esa-scatter-change-r" dir="ltr">—</output></p>
<p id="esa-scatter-status"></p>
</div>
<p class="muted-mini"><strong>التفسير:</strong> يقع معامل بيرسون <span dir="ltr">r</span> بين <span dir="ltr">−1</span> و1 عندما يتغير المتغيران كلاهما. وهو غير معرَّف عندما يكون أحد المتغيرين ثابتًا. ويدل التغير الكبير بعد إضافة نقطة واحدة على الحساسية للمشاهدات المؤثرة، فافحص الرسم قبل تفسير <span dir="ltr">r</span>. ولا يثبت الارتباط القوي ولا القيمة الشاذة وجود سببية.</p>
</section>
<style>
#esa-scatter-correlation-lab{min-width:0;max-width:100%;overflow-wrap:anywhere}
#esa-scatter-correlation-lab .esa-scatter-controls{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;align-items:end;margin:12px 0}
#esa-scatter-correlation-lab .esa-scatter-controls>div{min-width:0}
#esa-scatter-correlation-lab label{display:block;font-weight:650}
#esa-scatter-correlation-lab input[type="number"]{display:block;width:100%;min-width:0;box-sizing:border-box;background:var(--surface);color:var(--text);border:1px solid var(--border-strong);border-radius:8px;font:inherit;padding:10px}
#esa-scatter-correlation-lab input:focus-visible,#esa-scatter-correlation-lab button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
#esa-scatter-correlation-lab .esa-scatter-panels{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
#esa-scatter-correlation-lab .esa-scatter-panels>div{min-width:0}
#esa-scatter-correlation-lab svg{width:100%;height:auto;max-width:100%;display:block;background:var(--surface);border:1px solid var(--border);border-radius:10px}
#esa-scatter-correlation-lab .esa-scatter-results p{margin:4px 0}
#esa-scatter-correlation-lab output{font-variant-numeric:tabular-nums}
#esa-scatter-correlation-lab #esa-scatter-error{color:#b42318;font-weight:650}
#esa-scatter-correlation-lab [hidden]{display:none!important}
@media(max-width:670px){#esa-scatter-correlation-lab .esa-scatter-panels,#esa-scatter-correlation-lab .esa-scatter-controls{grid-template-columns:minmax(0,1fr)}}
</style>
<script src="{{ '/js/scatterplot-correlation-explorer.js' | relative_url }}" defer></script>
<h2>متى نستعمل مخططات الانتشار؟</h2>
<p>استعمل مخطط الانتشار عندما:</p>
<ul class="bullets">
<li>يكون لديك متغيران عدديان</li>
<li>تريد استكشاف العلاقات</li>
<li>تريد تحديد الاتجاهات</li>
<li>تريد كشف التجمعات أو القيم الشاذة</li>
<li>تريد تقييم الارتباط بصريًا</li>
</ul>
<h2>أخطاء شائعة</h2>
<p>من الأخطاء الشائعة في مخططات الانتشار:</p>
<ul class="bullets">
<li>استعمال متغيرات فئوية</li>
<li>الازدحام بنقاط كثيرة جدًا</li>
<li>تجاهل القيم الشاذة</li>
<li>افتراض السببية من الارتباط</li>
<li>استعمال مقاييس غير مناسبة</li>
</ul>
<p>التفسير المتأني ضروري.</p>
<h2>لماذا مخططات الانتشار مهمة؟</h2>
<p>كثيرًا ما تعطي مخططات الانتشار أول إشارة إلى أن متغيرًا قد يساعد على التنبؤ بآخر.</p>
<p>مخططات الانتشار من أهم الرسوم في الإحصاء.</p>
<p>تتيح النظر مباشرة إلى العلاقات، وهي محور التنبؤ والنمذجة والبحث العلمي واتخاذ القرار.</p>
<p>يبدأ جزء كبير من تحليل البيانات الحديث بمخطط انتشار.</p>
<div class="concept-box">
<strong>عند تفسير مخطط انتشار، ابحث عن:</strong>
<ul class="bullets">
<li>الاتجاه</li>
<li>القوة</li>
<li>الشكل</li>
<li>القيم الشاذة</li>
</ul>
</div>
<div class="example-box">
<h3>التطبيق في SPSS</h3>
<p>لإنشاء مخطط انتشار في SPSS:</p>
<ol>
<li>انقر <strong dir="ltr">Graphs → Chart Builder</strong></li>
<li>اختر <strong dir="ltr">Scatter/Dot</strong></li>
<li>اختر <strong dir="ltr">Simple Scatter</strong></li>
<li>اسحب أحد المتغيرين إلى المحور <span dir="ltr">X</span></li>
<li>اسحب المتغير الثاني إلى المحور <span dir="ltr">Y</span></li>
<li>انقر <strong dir="ltr">OK</strong></li>
</ol>
<p>ينشئ SPSS مخطط انتشار يُظهر العلاقة بين المتغيرين.</p>
</div>
<div style="flex:1; min-width:min(300px, 100%);">
<img src="{{ '/descriptive/images/spss_scatterplot_output.png' | relative_url }}" width="1165" height="727"
alt="مخرجات SPSS: مخطط انتشار"
style="width:100%; height:auto;">
<p style="text-align:center;">مخطط انتشار يُظهر العلاقة بين ساعات الدراسة ودرجات الامتحان</p>
</div>
<h3>مثال في Python</h3>
<p>ينشئ هذا المثال مخطط انتشار لساعات الدراسة ودرجات الامتحان.</p>
<pre dir="ltr" style="text-align:left"><code>import matplotlib.pyplot as plt

hours = [1,2,2,3,4,4,5,6,7,8]
scores = [55,60,63,65,70,72,78,82,88,92]

plt.scatter(hours, scores)

plt.xlabel("Study Hours")
plt.ylabel("Exam Score")

plt.show()
</code></pre>
<h3>مثال في R</h3>
<p>ينشئ هذا المثال مخطط انتشار لساعات الدراسة ودرجات الامتحان.</p>
<pre dir="ltr" style="text-align:left"><code>hours <- c(1,2,2,3,4,4,5,6,7,8)
scores <- c(55,60,63,65,70,72,78,82,88,92)

plot(hours,
     scores,
     xlab = "Study Hours",
     ylab = "Exam Score")
</code></pre>
<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>تعرض مخططات الانتشار العلاقات بين متغيرين عدديين</li>
<li>تمثّل كل نقطة مشاهدة واحدة</li>
<li>تكشف مخططات الانتشار اتجاه الارتباط وقوته</li>
<li>قد تكون العلاقات موجبة أو سالبة أو معدومة</li>
<li>قد تكون الأنماط خطية أو غير خطية</li>
<li>تساعد مخططات الانتشار على تحديد التجمعات والقيم الشاذة</li>
<li>الارتباط وحده لا يثبت السببية</li>
</ul>
</div>
<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/descriptive/visualization/boxplots/">→ السابق: المخططات الصندوقية</a>
<a class="btn" href="/ar/descriptive/visualization/time-series-line-charts/">التالي: السلاسل الزمنية والمخططات الخطية ←</a>
</div>
</div></section>
