---
layout: default
title: "المربعات الصغرى في الانحدار الخطي البسيط"
description: "درس عربي في طريقة المربعات الصغرى: لماذا نربّع البواقي وكيف يتحدد خط الانحدار، مع مستكشف تفاعلي يقارن الخط الملائَم بأي خط آخر."
permalink: /ar/modeling/simple-linear-regression/least-squares/
lang: ar
sidebar: false
learning_resource: true
translation_pair: slr-least-squares
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">النمذجة</span><span class="badge">الوحدة 2</span><span class="badge">الانحدار الخطي البسيط</span><span class="badge">المربعات الصغرى</span></div>
<h1>المربعات الصغرى</h1>
{% include lab-noscript.html %}
<p class="lead">لا يُختار خط الانحدار اعتباطًا.</p>
<p class="lead">تختار طريقة المربعات الصغرى الخط الذي يجعل خطأ التنبؤ الكلي أصغر ما يمكن، وهي الأسلوب المعياري لملاءمة نماذج الانحدار الخطي.</p>
<p><a href="/modeling/simple-linear-regression/least-squares/" lang="en" dir="ltr">English version</a> · <a href="/ar/modeling/simple-linear-regression/residuals/">الدرس السابق: البواقي</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. لماذا نحتاج إلى طريقة للملاءمة؟</h2>
<p>لنفترض أن لدينا مخطط انتشار يبيّن العلاقة بين متغيرين.</p>
<p>يمكن رسم خطوط مختلفة كثيرة عبر البيانات.</p>
<p>فيصبح السؤال:</p>
<div class="example-box"><p>أي خط ينبغي أن نختار؟</p></div>
<p>وتقدم طريقة المربعات الصغرى جوابًا رياضيًا.</p>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>تختار المربعات الصغرى خط الانحدار الذي يجعل مجموع مربعات البواقي أصغر ما يمكن.</p></div>

<h2>2. تذكير: ما البقية؟</h2>
<p>تقيس البقية خطأ التنبؤ:</p>
<div class="esa-math-ltr">
\[e_i = y_i - \hat{y}_i, \qquad \hat{y}_i = b_0 + b_1 x_i\]
</div>
<p>هنا <span dir="ltr" style="white-space:nowrap">y<sub>i</sub></span> هي القيمة المشاهدة، و<span dir="ltr" style="white-space:nowrap">ŷ<sub>i</sub></span> هي القيمة التي يتنبأ بها الخط للمشاهدة i.</p>
<p>وتبيّن البواقي مدى بعد المشاهدات عن خط الانحدار الملائَم.</p>
<p>وفي البيانات المشاهدة تعني البواقي الأصغر أن الخط يمر أقرب إلى النقاط.</p>

<h2>3. لماذا لا نصغّر مجموع البواقي نفسها؟</h2>
<p>لو جمعنا البواقي ببساطة لألغت القيم الموجبة والسالبة بعضها بعضًا.</p>
<p>مثال:</p>
<div class="example-box"><p dir="ltr" style="text-align:right">+5 + (−5) = 0</p></div>
<p>وقد يوحي المجموع الصفري خطأً بأن التنبؤات تامة.</p>
<p>فنحن بحاجة إلى طريقة لقياس الخطأ تتجنب هذا الإلغاء.</p>

<h2>4. تربيع البواقي</h2>
<p>تحل المربعات الصغرى هذه المشكلة بتربيع كل بقية.</p>
<p>وللتربيع فائدتان:</p>
<ul class="bullets">
<li>تصبح كل القيم غير سالبة؛</li>
<li>تنال الأخطاء الكبيرة عقوبة أكبر.</li>
</ul>
<p>مثال:</p>
<div class="table-wrap">
<table>
<caption>بواقٍ ومربعاتها</caption>
<thead><tr><th scope="col">البقية</th><th scope="col">مربع البقية</th></tr></thead>
<tbody>
<tr><td>2</td><td>4</td></tr>
<tr><td>5</td><td>25</td></tr>
<tr><td><span dir="ltr" style="white-space:nowrap">-5</span></td><td>25</td></tr>
</tbody>
</table>
</div>
<p>فالأخطاء الكبيرة تسهم أكثر بكثير في الخطأ الكلي.</p>

<h2>5. معيار المربعات الصغرى</h2>
<p>يُختار خط الانحدار بحيث تصبح الكمية الآتية أصغر ما يمكن:</p>
<div class="esa-math-ltr">
\[\operatorname{RSS}(b_0,b_1)=\sum_{i=1}^{n}\left[y_i-(b_0+b_1x_i)\right]^2\]
</div>
<p>تُسمى هذه الكمية مجموع مربعات البواقي (RSS)، وتُعرف أيضًا بمجموع البواقي المربعة أو مجموع مربعات الخطأ (SSE).</p>
<p>وما دام المتنبئ يأخذ قيمتين مختلفتين على الأقل، تكون المعاملات التي تحقق أصغر قيمة وحيدة:</p>
<div class="esa-math-ltr">
\[\hat b_1=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2}, \qquad \hat b_0=\bar y-\hat b_1\bar x.\]
</div>
<p>والخط الأفضل ملاءمةً هو الخط ذو أصغر RSS ممكن.</p>

<h2>6. ما المعنى الهندسي؟</h2>
<p>تخيل رسم مسافات عمودية من كل نقطة بيانات إلى خط الانحدار.</p>
<p>كل مسافة عمودية بقية.</p>
<p>وتجد المربعات الصغرى الخط الذي يجعل مجموع مربعات المسافات أصغر ما يمكن.</p>
<section class="example-box" id="esa-ols-explorer" data-locale="ar" aria-labelledby="esa-ols-title">
<h2 id="esa-ols-title">مستكشف تفاعلي: انحدار المربعات الصغرى</h2>
<p>عدّل خمسة أزواج مشاهدة (x, y). للخط الملائَم أصغر مجموع مربعات بواقٍ بين الخطوط ذات الحد الثابت؛ قارن ملاءمته بأي حد ثابت وميل بديلين.</p>
<div class="esa-ols-points" role="group" aria-label="خمس نقاط بيانات مشاهدة قابلة للتعديل">
<label>x للنقطة 1 <input dir="ltr" type="number" id="esa-ols-x1" step="any" value="1"></label>
<label>y للنقطة 1 <input dir="ltr" type="number" id="esa-ols-y1" step="any" value="2"></label>
<label>x للنقطة 2 <input dir="ltr" type="number" id="esa-ols-x2" step="any" value="2"></label>
<label>y للنقطة 2 <input dir="ltr" type="number" id="esa-ols-y2" step="any" value="4"></label>
<label>x للنقطة 3 <input dir="ltr" type="number" id="esa-ols-x3" step="any" value="3"></label>
<label>y للنقطة 3 <input dir="ltr" type="number" id="esa-ols-y3" step="any" value="5"></label>
<label>x للنقطة 4 <input dir="ltr" type="number" id="esa-ols-x4" step="any" value="4"></label>
<label>y للنقطة 4 <input dir="ltr" type="number" id="esa-ols-y4" step="any" value="4"></label>
<label>x للنقطة 5 <input dir="ltr" type="number" id="esa-ols-x5" step="any" value="5"></label>
<label>y للنقطة 5 <input dir="ltr" type="number" id="esa-ols-y5" step="any" value="5"></label>
</div>
<fieldset class="esa-ols-alternative">
<legend>خط المقارنة (غير ملائَم)</legend>
<label>الحد الثابت البديل <input dir="ltr" type="number" step="any" value="1" id="esa-ols-alt-intercept"></label>
<label>الميل البديل <input dir="ltr" type="number" step="any" value="1" id="esa-ols-alt-slope"></label>
</fieldset>
<p id="esa-ols-error" role="alert" hidden></p>
<svg id="esa-ols-chart" width="440" height="260" viewBox="0 0 440 260" role="img"
aria-label="خمس نقاط بيانات وخط المربعات الصغرى وخط المقارنة وفجوات البواقي العمودية">
<line x1="44" x2="410" y1="222" y2="222" stroke="currentColor"></line>
<line x1="44" x2="44" y1="22" y2="222" stroke="currentColor"></line>
<text x="412" y="241" text-anchor="end" fill="currentColor" font-size="12">x</text>
<text x="20" y="20" fill="currentColor" font-size="12">y</text>
<g id="esa-ols-plot"></g>
</svg>
<p class="muted-mini"><strong>مفتاح الرسم:</strong> الأخضر المزرق: الخط الملائَم؛ الرمادي المتقطع: الخط البديل؛ الدوائر: القيم المشاهدة؛ الخطوط العمودية: بواقي الملاءمة. ويتغير مقياس المحورين بحسب البيانات المدخلة. ويُنمذَج خمس نقاط فقط.</p>
<div class="esa-ols-results" role="status" aria-live="polite" aria-atomic="true">
<p>الحد الثابت الملائَم <span dir="ltr" style="white-space:nowrap">b₀ = <output dir="ltr" id="esa-ols-b0">2.2000</output></span>؛
والميل الملائَم <span dir="ltr" style="white-space:nowrap">b₁ = <output dir="ltr" id="esa-ols-b1">0.6000</output></span>.</p>
<p>مجموع مربعات البواقي للخط الملائَم = <output dir="ltr" id="esa-ols-rss">2.4000</output>؛
وRSS لخط المقارنة = <output dir="ltr" id="esa-ols-alt-rss">4.0000</output>.</p>
<p>R² للخط الملائَم = <output dir="ltr" id="esa-ols-r2">0.6000</output>.
<span id="esa-ols-fit-explanation">للخط الملائَم أصغر RSS لهذه المشاهدات.</span></p>
</div>
<div class="table-wrap">
<table>
<caption>التنبؤات الملائَمة والبواقي لكل مشاهدة (y المشاهدة − y الملائَمة)</caption>
<thead><tr><th scope="col">النقطة</th><th scope="col">y الملائَمة</th><th scope="col">البقية</th><th scope="col">مربع البقية</th></tr></thead>
<tbody>
<tr><th scope="row">1</th><td><output dir="ltr" id="esa-ols-fit1">2.800</output></td><td><output dir="ltr" id="esa-ols-res1">−0.800</output></td><td><output dir="ltr" id="esa-ols-sq1">0.640</output></td></tr>
<tr><th scope="row">2</th><td><output dir="ltr" id="esa-ols-fit2">3.400</output></td><td><output dir="ltr" id="esa-ols-res2">0.600</output></td><td><output dir="ltr" id="esa-ols-sq2">0.360</output></td></tr>
<tr><th scope="row">3</th><td><output dir="ltr" id="esa-ols-fit3">4.000</output></td><td><output dir="ltr" id="esa-ols-res3">1.000</output></td><td><output dir="ltr" id="esa-ols-sq3">1.000</output></td></tr>
<tr><th scope="row">4</th><td><output dir="ltr" id="esa-ols-fit4">4.600</output></td><td><output dir="ltr" id="esa-ols-res4">−0.600</output></td><td><output dir="ltr" id="esa-ols-sq4">0.360</output></td></tr>
<tr><th scope="row">5</th><td><output dir="ltr" id="esa-ols-fit5">5.200</output></td><td><output dir="ltr" id="esa-ols-res5">−0.200</output></td><td><output dir="ltr" id="esa-ols-sq5">0.040</output></td></tr>
</tbody>
</table>
</div>
<div class="esa-ols-actions">
<button type="button" class="btn btn-outline" id="esa-ols-reset">إعادة ضبط المثال</button>
<button type="button" class="btn btn-outline" id="esa-ols-outlier">جرّب مشاهدة غير معتادة</button>
</div>
<p class="muted-mini">يلزم وجود قيمتين مختلفتين على الأقل لـ x. ويُحسب R² بالصيغة <span dir="ltr">1 − RSS/TSS</span>، ولا يُعرَّف حين تتساوى كل قيم y. وأفضلية المربعات الصغرى تخص العيّنة؛ أما التفسير السببي وموثوقية التنبؤ فيحتاجان إلى افتراضات إضافية.</p>
</section>
<style>
#esa-ols-explorer{box-sizing:border-box;max-width:100%;min-width:0;overflow-wrap:anywhere}
#esa-ols-explorer .esa-ols-points{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px 14px;max-width:530px}
#esa-ols-explorer label{display:flex;flex-direction:column;gap:4px;font-weight:600;min-width:0}
#esa-ols-explorer input{box-sizing:border-box;width:100%;max-width:100%;min-width:0;padding:7px;font:inherit}
#esa-ols-explorer .esa-ols-alternative{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;max-width:530px;min-width:0;border:1px solid var(--border-strong);border-radius:9px;padding:12px;margin:16px 0}
#esa-ols-explorer .esa-ols-alternative legend{font-weight:700;padding:0 6px}
#esa-ols-explorer svg{width:100%;height:auto;max-width:550px;display:block;margin:12px auto}
#esa-ols-explorer svg[hidden],#esa-ols-explorer [hidden]{display:none!important}
#esa-ols-explorer .esa-ols-actions{display:flex;flex-wrap:wrap;gap:10px}
#esa-ols-explorer p{margin:11px 0}
@media print{#esa-ols-explorer .esa-ols-points,#esa-ols-explorer .esa-ols-alternative,#esa-ols-explorer button{display:none}}
</style>
<script src="/js/least-squares-lab.js" defer></script>

<h2>7. تفسير بصري</h2>
<p>انظر إلى كل بقية على أنها خطأ تنبؤ صغير.</p>
<p>تبحث المربعات الصغرى عن الخط الذي يجعل الأخطاء في مجموعها أصغر ما يمكن.</p>
<p>وهذا يقدم تعريفًا قائمًا على مبدأ واضح للخط «الأفضل».</p>

<h2>8. لماذا تؤثر الأخطاء الكبيرة أكثر؟</h2>
<p>لأن الأخطاء تُربَّع، تسهم البواقي الكبيرة إسهامًا غير متناسب مع حجمها.</p>
<p>قارن:</p>
<div class="table-wrap">
<table>
<caption>مربع بقية صغيرة ومربع بقية كبيرة</caption>
<thead><tr><th scope="col">البقية</th><th scope="col">القيمة المربعة</th></tr></thead>
<tbody>
<tr><td>2</td><td>4</td></tr>
<tr><td>10</td><td>100</td></tr>
</tbody>
</table>
</div>
<p>فالبقية الأكبر بخمسة أضعاف تنتج خطأ مربعًا أكبر بخمسة وعشرين ضعفًا.</p>
<p>وهذا يحدّ بقوة من أخطاء التنبؤ الكبيرة.</p>

<h2>9. المربعات الصغرى الاعتيادية (OLS)</h2>
<p>تُسمى الطريقة المعيارية لملاءمة الانحدار المربعات الصغرى الاعتيادية (OLS).</p>
<p>وهي تقدّر الميل والحد الثابت اللذين يجعلان مجموع مربعات البواقي أصغر ما يمكن.</p>
<p>ويقوم معظم تحليل الانحدار التمهيدي على OLS.</p>

<h2>10. كيف يتحدد خط الانحدار؟</h2>
<p>تختار OLS في الوقت نفسه:</p>
<ul class="bullets">
<li>الحد الثابت؛</li>
<li>الميل.</li>
</ul>
<p>بحيث يصبح مجموع مربعات البواقي أصغر ما يمكن.</p>
<p>وبعد إيجاد هاتين القيمتين يتحدد خط الانحدار تمامًا.</p>

<h2>11. لماذا شاعت المربعات الصغرى؟</h2>
<p>للمربعات الصغرى خصائص مرغوبة عدة:</p>
<ul class="bullets">
<li>سهلة المعالجة رياضيًا؛</li>
<li>كفؤة حسابيًا؛</li>
<li>تنتج تقديرات قابلة للتفسير؛</li>
<li>تعمل جيدًا في ظروف كثيرة.</li>
</ul>
<p>وقد جعلتها هذه المزايا الطريقة السائدة في ملاءمة الانحدار الخطي.</p>

<h2>12. المربعات الصغرى والتنبؤ</h2>
<p>تجعل المربعات الصغرى مربعات الأخطاء داخل العيّنة المشاهدة أصغر ما يمكن لخط مستقيم.</p>
<p>أما أخطاء البيانات الجديدة فأكبر في المتوسط، لأن الخط اختير ليناسب هذه العيّنة. ويبيّن درس <a href="/ar/modeling/simple-linear-regression/residuals/">البواقي</a> مقدار ذلك.</p>
<p>ولهذا ينبغي الحكم على ملاءمة البيانات المشاهدة وعلى جودة التنبؤات الجديدة كلًّا على حدة.</p>

<h2>13. البواقي بعد الملاءمة</h2>
<p>بعد ملاءمة خط المربعات الصغرى:</p>
<ul class="bullets">
<li>يمكن حساب البواقي؛</li>
<li>يمكن فحص افتراضات النموذج؛</li>
<li>يمكن تقييم جودة التنبؤ؛</li>
<li>يمكن تلخيص ملاءمة النموذج.</li>
</ul>
<p>ويُبنى كثير من تحليل الانحدار على هذه البواقي.</p>

<h2>14. المربعات الصغرى لا تضمن الكمال</h2>
<p>خط المربعات الصغرى هو أفضل خط وفق معيار المربعات الصغرى.</p>
<p>ولا يعني ذلك أن:</p>
<ul class="bullets">
<li>التنبؤات تامة؛</li>
<li>العلاقة قوية؛</li>
<li>النموذج سببي؛</li>
<li>الخط يفسّر كل التغير.</li>
</ul>
<p>بل يعني فقط أنه لا يوجد خط مستقيم آخر يعطي مجموع مربعات بواقٍ أصغر.</p>
<div class="concept-box"><strong>تمييز مهم:</strong><p>تحدد المربعات الصغرى الخط الأفضل ملاءمةً بين الخطوط المرشحة، لا نموذجًا كاملًا للواقع بالضرورة.</p></div>

<h2>15. ربط المربعات الصغرى بملاءمة النموذج</h2>
<p>يدل مجموع البواقي المربعة الأصغر عمومًا على ملاءمة أفضل.</p>
<p>لكن المحللين يريدون غالبًا مقياسًا معياريًا للملاءمة يسهل تفسيره.</p>
<p>وهذا يقود طبيعيًا إلى أحد أشيع مقاييس الانحدار: معامل التحديد.</p>

<h2>16. الصورة الأشمل</h2>
<p>تقدم المربعات الصغرى الأساس الرياضي للانحدار الخطي الاعتيادي.</p>
<p>فبتصغير مجموع مربعات البواقي تحدد الخط الذي يوازن أخطاء التنبؤ على أفضل وجه عبر كل المشاهدات.</p>
<p>وفهم المربعات الصغرى ضروري لأنه يشرح كيف تُلاءم نماذج الانحدار ولماذا يأتي الخط الناتج على صورته.</p>
<div class="concept-box"><strong>الرسالة الأساسية:</strong><p>تلائم طريقة المربعات الصغرى خط الانحدار بتصغير مجموع مربعات البواقي. وينتج عن ذلك خط المربعات الصغرى الاعتيادية، وهو الأسلوب المعياري في الانحدار الخطي البسيط.</p></div>

<h2>17. ما التالي؟</h2>
<p>بعد ملاءمة خط الانحدار يريد المحللون معرفة مقدار ما فُسِّر من تغير النتيجة.</p>
<p>ومن أكثر المقاييس استعمالًا للإجابة عن هذا السؤال معامل التحديد.</p>
<p>ويقدّم الدرس التالي معامل التحديد ويشرح كيف يلخص ملاءمة النموذج.</p>

<div class="summary-box">
<h2>خلاصات الدرس</h2>
<ul class="bullets">
<li>المربعات الصغرى هي الطريقة المعيارية لملاءمة نماذج الانحدار الخطي؛</li>
<li>تقيس البواقي أخطاء التنبؤ؛</li>
<li>تُربَّع البواقي لمنع الإلغاء ولإبراز الأخطاء الكبيرة؛</li>
<li>يجعل خط المربعات الصغرى مجموع مربعات البواقي أصغر ما يمكن؛</li>
<li>المربعات الصغرى الاعتيادية (OLS) أكثر طرائق ملاءمة الانحدار شيوعًا؛</li>
<li>تحدد OLS الميل والحد الثابت في الوقت نفسه؛</li>
<li>خط المربعات الصغرى هو الأفضل ملاءمةً وفق معيار الخطأ التربيعي؛</li>
<li>تشكل المربعات الصغرى الأساس الرياضي للانحدار الخطي.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/modeling/simple-linear-regression/residuals/">→ السابق: البواقي</a>
<a class="btn" href="/ar/modeling/simple-linear-regression/r-squared/">التالي: معامل التحديد ←</a>
</div>
</div></section>
