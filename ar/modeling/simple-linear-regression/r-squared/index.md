---
layout: default
title: "معامل التحديد في الانحدار الخطي البسيط"
description: "درس عربي في معامل التحديد R²: معناه وتفسيره وحدوده، ولماذا يعتمد على انتشار المتنبئ، مع مستكشف تفاعلي يقارن مديين مختلفين."
permalink: /ar/modeling/simple-linear-regression/r-squared/
lang: ar
sidebar: false
learning_resource: true
translation_pair: slr-r-squared
math: true
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">النمذجة</span><span class="badge">الوحدة 2</span><span class="badge">الانحدار الخطي البسيط</span><span class="badge">معامل التحديد</span></div>
<h1>معامل التحديد</h1>
{% include lab-noscript.html %}
<p class="lead">بعد ملاءمة نموذج انحدار يبقى سؤال مهم:</p>
<p class="lead">ما مقدار تغير متغير النتيجة الذي يفسّره النموذج فعلًا؟</p>
<p><a href="/modeling/simple-linear-regression/r-squared/" lang="en" dir="ltr">English version</a> · <a href="/ar/modeling/simple-linear-regression/least-squares/">الدرس السابق: المربعات الصغرى</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. لماذا نحتاج إلى مقياس للملاءمة؟</h2>
<p>ينتج خط انحدار دائمًا متى لاءمنا نموذجًا.</p>
<p>لكن بعض خطوط الانحدار تفسّر قدرًا كبيرًا من التغير، وبعضها يفسّر القليل جدًا.</p>
<p>فنحن بحاجة إلى قياس مدى فائدة الخط الملائَم.</p>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>يقيس معامل التحديد نسبة تغير متغير النتيجة التي يفسّرها نموذج الانحدار.</p></div>

<h2>2. ما معامل التحديد؟</h2>
<p>معامل التحديد (R²) من أكثر الإحصاءات عرضًا في تحليل الانحدار.</p>
<p>وهو يقارن مجموع مربعات البواقي (RSS) بمجموع المربعات الكلي للنتيجة حول متوسطها (TSS):</p>
<div class="esa-math-ltr">
\[R^2=1-\frac{\mathrm{RSS}}{\mathrm{TSS}}\]
</div>
<p>وله تسميات أخرى شائعة:</p>
<ul class="bullets">
<li>معامل التحديد (coefficient of determination)؛</li>
<li>نسبة التباين المفسَّر؛</li>
<li>مقياس ملاءمة النموذج.</li>
</ul>

<h2>3. التفسير الأساسي</h2>
<p>يجيب معامل التحديد عن السؤال:</p>
<div class="example-box"><p>ما النسبة المئوية من تشتت النتيجة التي يفسّرها المتنبئ؟</p></div>
<p>وتدل القيم الأكبر على أن نموذج الانحدار يفسّر قدرًا أكبر من التغير المشاهد.</p>

<h2>4. مدى معامل التحديد</h2>
<p>في الانحدار الخطي البسيط الاعتيادي:</p>
<div class="example-box"><p dir="ltr" style="text-align:right">0 ≤ R² ≤ 1</p></div>
<p>ويُعبَّر عن معامل التحديد غالبًا بنسبة عشرية أو مئوية.</p>
<div class="table-wrap">
<table>
<thead><tr><th scope="col">قيمة R²</th><th scope="col">التفسير</th></tr></thead>
<tbody>
<tr><td>0</td><td>لا يفسّر شيئًا من التغير</td></tr>
<tr><td>0.25</td><td>يفسّر 25% من التغير</td></tr>
<tr><td>0.70</td><td>يفسّر 70% من التغير</td></tr>
<tr><td>1</td><td>يفسّر كل التغير تمامًا</td></tr>
</tbody>
</table>
</div>

<h2>5. مثال</h2>
<p>لنفترض أن نموذج انحدار يتنبأ بدرجات الامتحان من ساعات الدراسة.</p>
<p>وأعطى التحليل:</p>
<div class="example-box"><p dir="ltr" style="text-align:right">R² = 0.64</p></div>
<p>التفسير:</p>
<p>تفسّر ساعات الدراسة نحو 64% من التغير في درجات الامتحان.</p>
<p>ويبقى 36% غير مفسَّر بالنموذج.</p>

<h2>6. التغير المفسَّر وغير المفسَّر</h2>
<p>يقسم معامل التحديد تغير النتيجة في مجموعة البيانات هذه إلى جزأين.</p>
<p>وهو حصة لا مقدار. فقد يقترن حجم الخطأ نفسه بمعامل تحديد مرتفع أو منخفض، كما يتبين أدناه.</p>
<div class="table-wrap">
<table>
<thead><tr><th scope="col">المكوّن</th><th scope="col">المعنى</th></tr></thead>
<tbody>
<tr><td>التغير المفسَّر</td><td>يلتقطه نموذج الانحدار</td></tr>
<tr><td>التغير غير المفسَّر</td><td>يبقى في البواقي</td></tr>
</tbody>
</table>
</div>
<p>وتدل قيم R² الأعلى على تفسير قدر أكبر من التغير.</p>

<h2>7. الملاءمة التامة</h2>
<p>إذا كان:</p>
<div class="example-box"><p dir="ltr" style="text-align:right">R² = 1</p></div>
<p>فإن كل مشاهدة تقع تمامًا على خط الانحدار.</p>
<p>وفي هذه الحالة:</p>
<ul class="bullets">
<li>البواقي أصفار؛</li>
<li>التنبؤات تامة؛</li>
<li>كل التغير مفسَّر.</li>
</ul>
<p>والملاءمة التامة نادرة في البيانات الواقعية.</p>

<h2>8. انعدام القدرة التفسيرية</h2>
<p>إذا كان:</p>
<div class="example-box"><p dir="ltr" style="text-align:right">R² = 0</p></div>
<p>فإن نموذج الانحدار لا يفسّر شيئًا من تغير النتيجة.</p>
<p>ولا يضيف المتنبئ أي قدرة تفسيرية خطية.</p>

<h2>9. معامل التحديد يتعلق بالتغير</h2>
<p>من سوء الفهم الشائع أن معامل التحديد يقيس دقة التنبؤ مباشرة.</p>
<p>وهو لا يفعل ذلك.</p>
<p>بل يقيس معامل التحديد مقدار التغير المفسَّر.</p>
<p>وقد يكون للنموذج معامل تحديد مرتفع ومع ذلك ينتج أخطاء تنبؤ مهمة عمليًا.</p>
<div class="concept-box"><strong>تمييز مهم:</strong><p>يقيس معامل التحديد التغير المفسَّر، لا كون التنبؤات تامة.</p></div>

<h2>10. المعامل الأعلى ليس أفضل دائمًا</h2>
<p>يدل معامل التحديد الأعلى غالبًا على قدرة تفسيرية أقوى.</p>
<p>لكن القيم المرتفعة جدًا قد تدل أحيانًا على:</p>
<ul class="bullets">
<li>فرط الملاءمة؛</li>
<li>تسرب البيانات؛</li>
<li>علاقات مصطنعة.</li>
</ul>
<p>وينبغي دائمًا تفسير معامل التحديد مع أدوات تشخيص أخرى.</p>

<h2>11. المعامل المنخفض لا يعني الفشل دائمًا</h2>
<p>تحتوي بعض المجالات بطبيعتها على قدر كبير من العشوائية.</p>
<p>ومن أمثلتها:</p>
<ul class="bullets">
<li>السلوك البشري؛</li>
<li>الأسواق المالية؛</li>
<li>النتائج الاجتماعية.</li>
</ul>
<p>وفي هذه المجالات قد تكون حتى قيم R² المتواضعة مفيدة علميًا.</p>

<h2>12. معامل التحديد والارتباط</h2>
<p>في الانحدار الخطي البسيط توجد علاقة خاصة:</p>
<div class="example-box"><p dir="ltr" style="text-align:right">R² = r²</p></div>
<p>حيث r معامل الارتباط بين المتنبئ والنتيجة.</p>
<p>وهذه الصلة تربط الانحدار بالارتباط ربطًا وثيقًا.</p>

<h2>13. ما لا يخبرنا به معامل التحديد</h2>
<p>لا يستطيع معامل التحديد وحده أن يحدد:</p>
<ul class="bullets">
<li>هل العلاقة سببية؟</li>
<li>هل الافتراضات محققة؟</li>
<li>هل تُعمَّم التنبؤات جيدًا؟</li>
<li>هل النموذج مناسب؟</li>
</ul>
<p>فالتحليلات الإضافية ضرورية دائمًا.</p>

<h2>14. معامل التحديد والبواقي</h2>
<p>إذا بقي التغير الكلي للنتيجة نفسه، فإن البواقي الأصغر تعني أن:</p>
<ul class="bullets">
<li>التغير المفسَّر يزداد؛</li>
<li>معامل التحديد يرتفع.</li>
</ul>
<p>والبواقي الأكبر تعني أن:</p>
<ul class="bullets">
<li>التغير غير المفسَّر يزداد؛</li>
<li>معامل التحديد ينخفض.</li>
</ul>
<p>وحين تختلف مجموعات البيانات في تغيرها الكلي تنقطع هذه الصلة. فقد تعطي البواقي المتساوية قيمًا مختلفة لمعامل التحديد.</p>

<h2>15. حدس بصري</h2>
<p>تخيل مخطط انتشار:</p>
<ul class="bullets">
<li>النقاط قريبة من الخط مقارنةً بالانتشار الكلي لـ y: معامل R² مرتفع؛</li>
<li>النقاط متفرقة بقدر تفرق y نفسه تقريبًا: معامل R² منخفض.</li>
</ul>
<p>يقارن معامل التحديد التبعثر حول الخط بانتشار النتيجة كلها. ولا يكفي التبعثر الضيق وحده: فالنقاط القريبة من خط شبه أفقي قد تعطي مع ذلك معامل تحديد منخفضًا.</p>

<h2>16. معامل التحديد يعتمد على انتشار X</h2>
<p>لنفترض أن للخط الحقيقي ميلًا β₁ وأخطاء تباينها σ². في مجتمع تباين X فيه <span dir="ltr" style="white-space:nowrap">σ<sub>x</sub>²</span>، تكون نسبة التباين المفسَّر:</p>
<div class="esa-math-ltr">
\[\frac{\beta_1^2\sigma_x^2}{\beta_1^2\sigma_x^2+\sigma^2}\]
</div>
<p>فالميل والأخطاء جزء فقط من هذه الصيغة. ولانتشار X الأهمية نفسها. لنأخذ درجات امتحان تتبع 30 + 4 × الساعات، بانحراف معياري للأخطاء قدره 8، ولندرس ثلاث مجموعات من الطلاب تتوزع ساعاتهم بانتظام على مدى مختلف:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="معامل التحديد لثلاثة مديات من ساعات الدراسة">
<table style="display:table;min-width:0;white-space:normal">
<thead><tr><th scope="col">ساعات الدراسة</th><th scope="col">الميل</th><th scope="col">انحراف الأخطاء</th><th scope="col">R²</th></tr></thead>
<tbody>
<tr><th scope="row">من 5 إلى 8</th><td>4</td><td>8</td><td>15.8%</td></tr>
<tr><th scope="row">من 3 إلى 10</th><td>4</td><td>8</td><td>50.5%</td></tr>
<tr><th scope="row">من 1 إلى 12</th><td>4</td><td>8</td><td>71.6%</td></tr>
</tbody>
</table>
</div>
<p>تساوي الساعة الإضافية 4 نقاط في كل مجموعة، وتخطئ التنبؤات داخل كل مدى بنحو 8 نقاط. ولا يختلف إلا تنوع ساعات الدراسة. فانخفاض R² في دراسة عنه في أخرى لا يثبت أن العلاقة أضعف فيها.</p>
<div class="concept-box" id="esa-rng-lab" data-locale="ar" aria-labelledby="esa-rng-title" style="min-width:0;overflow-wrap:anywhere">
<h3 id="esa-rng-title">مستكشف تفاعلي: الخط نفسه وR² مختلف</h3>
<p>يسحب المستكشف n من الطلاب تتوزع ساعاتهم عشوائيًا توزيعًا منتظمًا حول 6.5. يستعمل أحد العمودين المدى الكامل من 1 إلى 12، ويستعمل الآخر المدى الذي تختاره. ويستعمل كلاهما الأخطاء العشوائية نفسها. وتأتي المتوسطات من 2,000 عيّنة محاكاة.</p>
<div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
<label style="flex:1 1 130px">الميل الحقيقي β₁
<input dir="ltr" id="esa-rng-beta" type="number" min="-10" max="10" step="0.5" value="4" style="width:100%;max-width:130px"></label>
<label style="flex:1 1 130px">الانحراف المعياري للأخطاء σ
<input dir="ltr" id="esa-rng-sigma" type="number" min="0.5" max="20" step="0.5" value="8" style="width:100%;max-width:130px"></label>
<label style="flex:1 1 130px">حجم العيّنة n
<input dir="ltr" id="esa-rng-n" type="number" min="10" max="200" step="1" value="60" style="width:100%;max-width:130px"></label>
<label style="flex:1 1 130px">البذرة
<input dir="ltr" id="esa-rng-seed" type="number" min="1" max="999999" step="1" value="122" style="width:100%;max-width:130px"></label>
<label style="flex:1 1 100%">مدى ساعات الدراسة: <output id="esa-rng-wvalue" for="esa-rng-width">من 5.00 إلى 8.00</output>
<input dir="ltr" id="esa-rng-width" type="range" min="1" max="11" step="0.5" value="3" style="display:block;width:100%;max-width:420px;margin:0;box-sizing:border-box"></label>
<button type="button" class="btn" id="esa-rng-new">بذرة جديدة</button>
<button type="button" class="btn btn-outline" id="esa-rng-reset">إعادة الضبط</button>
</div>
<p id="esa-rng-status" role="status" aria-live="polite"></p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="النتائج للمدى الكامل ولمداك">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>الميل والأخطاء نفسها ومديان لـ X</caption>
<thead><tr><th scope="col">الكمية</th><th scope="col">من 1 إلى 12</th><th scope="col">مداك</th></tr></thead>
<tbody id="esa-rng-table" dir="ltr"></tbody>
</table>
</div>
<figure style="margin:0;max-width:420px">
<svg id="esa-rng-chart" viewBox="0 0 360 240" role="img" aria-label="العيّنة ضمن مداك مع الخط الملائَم" style="width:100%;height:auto"></svg>
<figcaption>النقاط: عيّنتك. النطاق المظلل: مداك. الخط البرتقالي: الخط الملائَم.</figcaption>
</figure>
<p><strong>جرّب ما يلي:</strong></p>
<ul class="bullets">
<li>حرّك شريط التمرير. يتغير R² كثيرًا، أما متوسط الميل ومتوسط الخطأ المعياري للبواقي s فيبقيان كما هما تقريبًا.</li>
<li>اجعل الميل 0.5 وσ تساوي 1 على المدى الكامل. الأخطاء صغيرة، ومع ذلك لا تتجاوز قيمة R² الحقيقية 71.6%، كما في المثال، لأن المهم هو نسبة الميل إلى σ فقط.</li>
<li>اختر مدى ضيقًا واضغط «بذرة جديدة» عدة مرات. يتقلب الآن ميل العيّنة الواحدة كثيرًا، لأن المدى الضيق لا يخبرنا إلا بالقليل عنه.</li>
</ul>
</div>
<script src="/js/r-squared-range-lab.js" defer></script>
<p>اعرض الخطأ المعياري للبواقي s مع معامل التحديد. فهو بوحدات النتيجة، ويبيّن مقدار الخطأ المعتاد في التنبؤات.</p>

<h2>17. لماذا يعرض المحللون معامل التحديد؟</h2>
<p>يقدم معامل التحديد ملخصًا بسيطًا لما يلي:</p>
<ul class="bullets">
<li>ملاءمة النموذج؛</li>
<li>القدرة التفسيرية؛</li>
<li>مقدار التغير الملتقَط.</li>
</ul>
<p>ولسهولة تفسيره أصبح من أكثر إحصاءات الانحدار عرضًا.</p>

<h2>18. الصورة الأشمل</h2>
<p>يحاول الانحدار تفسير تغير النتائج بالمتنبئات.</p>
<p>ويقيس معامل التحديد نجاح هذه المحاولة بحساب نسبة التغير التي يلتقطها النموذج.</p>
<p>ومع أنه إحصاء تلخيصي مهم، ينبغي دائمًا تفسيره مع تحليل البواقي والافتراضات والسياق الموضوعي.</p>
<div class="concept-box"><strong>الرسالة الأساسية:</strong><p>يقيس معامل التحديد نسبة تغير متغير النتيجة التي يفسّرها نموذج الانحدار. وتدل القيم الأكبر على قدرة تفسيرية أقوى، لكن معامل التحديد وحده لا يحدد إن كان النموذج جيدًا أو سببيًا أو مناسبًا.</p></div>

<h2>19. ما التالي؟</h2>
<p>الانحدار والارتباط مفهومان متقاربان جدًا، لكنهما يجيبان عن سؤالين مختلفين.</p>
<p>يقيس الارتباط قوة الاقتران، أما الانحدار فينمذج العلاقة ويتيح التنبؤ.</p>
<p>ويستكشف الدرس التالي أوجه الشبه والاختلاف بين الارتباط والانحدار.</p>

<div class="summary-box">
<h2>خلاصات الدرس</h2>
<ul class="bullets">
<li>يقيس معامل التحديد نسبة التغير التي يفسّرها نموذج الانحدار؛</li>
<li>يقع R² بين 0 و1 في الانحدار الخطي البسيط الاعتيادي؛</li>
<li>تدل قيم R² الأعلى على قدر أكبر من التغير المفسَّر؛</li>
<li>القيمة <span dir="ltr" style="white-space:nowrap">R² = 0</span> تعني عدم تفسير أي تغير؛</li>
<li>القيمة <span dir="ltr" style="white-space:nowrap">R² = 1</span> تعني تفسير كل التغير؛</li>
<li>يقيس معامل التحديد التغير المفسَّر لا التنبؤ التام؛</li>
<li>قد تبقى قيم R² المنخفضة مفيدة في المجالات كثيرة الضجيج؛</li>
<li>يعتمد R² أيضًا على انتشار X، فلا ينبغي مقارنته بين دراسات تختلف مدياتها؛</li>
<li>يبيّن الخطأ المعياري للبواقي حجم أخطاء التنبؤ بوحدات النتيجة؛</li>
<li>في الانحدار الخطي البسيط يساوي R² مربع معامل الارتباط.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/modeling/simple-linear-regression/least-squares/">→ السابق: المربعات الصغرى</a>
<a class="btn" href="/ar/modeling/simple-linear-regression/correlation-vs-regression/">التالي: الارتباط مقابل الانحدار ←</a>
</div>
</div></section>
