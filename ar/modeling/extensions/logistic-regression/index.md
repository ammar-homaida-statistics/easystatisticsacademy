---
layout: default
title: "الانحدار اللوجستي"
description: "درس عربي في الانحدار اللوجستي: نمذجة الاحتمال للنتائج الثنائية، والتقدير بالإمكان الأعظم، والانفصال التام، مع مستكشفين تفاعليين."
permalink: /ar/modeling/extensions/logistic-regression/
lang: ar
sidebar: false
learning_resource: true
translation_pair: ext-logistic-regression
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">النمذجة</span><span class="badge">الوحدة 7</span><span class="badge">توسيعات الانحدار</span><span class="badge">الانحدار اللوجستي</span></div>
<h1>الانحدار اللوجستي</h1>
{% include lab-noscript.html %}
<p class="lead">تتضمن أسئلة مهمة كثيرة نتائج ليس لها إلا فئتان ممكنتان.</p>
<p class="lead">ومن أمثلتها: هل يشتري العميل؟ وهل ينجو المريض بعد العلاج؟ وهل يتعثر سداد القرض؟</p>
<p class="lead">ويوسّع الانحدار اللوجستي نمذجة الانحدار لمعالجة هذه النتائج الثنائية معالجة مناسبة.</p>
<p><a href="/modeling/extensions/logistic-regression/" lang="en" dir="ltr">English version</a> · <a href="/ar/modeling/extensions/why-extensions/">الدرس السابق: لماذا التوسيعات؟</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. ما الانحدار اللوجستي؟</h2>
<p>الانحدار اللوجستي (logistic regression) نموذج إحصائي يُستعمل حين يكون لمتغير النتيجة فئتان ممكنتان.</p>
<p>وتُرمَّز الفئتان غالبًا هكذا:</p>
<ul class="bullets">
<li>0 = لا؛</li>
<li>1 = نعم.</li>
</ul>
<p>ويقدّر النموذج احتمال انتماء المشاهدة إلى إحدى الفئتين.</p>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>ينمذج الانحدار اللوجستي احتمال نتيجة ثنائية باستعمال متغيرات متنبئة.</p></div>

<h2>2. لماذا لا نستعمل الانحدار الخطي؟</h2>
<p>لنفترض أننا نريد التنبؤ بما إذا كان عميل سيشتري.</p>
<p>يجب أن يقع الاحتمال دائمًا بين 0 و1.</p>
<p>ولا يضمن الانحدار الخطي الاعتيادي ذلك.</p>
<p>فقد ينتج تنبؤات مستحيلة مثل:</p>
<div class="example-box"><p>الاحتمال = <span dir="ltr" style="white-space:nowrap">-0.15</span></p><p>الاحتمال = 1.27</p></div>
<p>ولأن هذه القيم ليست احتمالات صالحة نحتاج إلى أسلوب مختلف.</p>

<h2>3. النتائج الثنائية في كل مكان</h2>
<p>يشيع استعمال الانحدار اللوجستي لأن نتائج واقعية كثيرة ثنائية.</p>
<p>ومن أمثلتها:</p>
<ul class="bullets">
<li>مرض أو عدم مرض؛</li>
<li>نجاح أو رسوب؛</li>
<li>نقر أو عدم نقر؛</li>
<li>تعثر أو عدم تعثر؛</li>
<li>شراء أو عدم شراء.</li>
</ul>
<p>وتقود هذه الحالات طبيعيًا إلى نمذجة الاحتمال.</p>

<h2>4. هدف الانحدار اللوجستي</h2>
<p>بدل التنبؤ بالنتيجة مباشرة يتنبأ الانحدار اللوجستي بما يلي:</p>
<div class="example-box"><p>احتمال أن تساوي النتيجة 1</p></div>
<p>ويمكن بعد ذلك استعمال هذا الاحتمال لتصنيف المشاهدات أو تقدير المخاطر.</p>

<h2>5. نموذج قائم على الاحتمال</h2>
<p>تخيل التنبؤ بنجاح طالب في امتحان.</p>
<p>بدل التنبؤ بأن:</p>
<div class="example-box"><p>النجاح = 0.82</p></div>
<p>يتنبأ النموذج بأن:</p>
<div class="example-box"><p>احتمال النجاح = 82%</p></div>
<p>وهذا التفسير أوضح معنًى للنتائج الثنائية.</p>
<div class="concept-box"><strong>فكرة محورية:</strong><p>يركز الانحدار اللوجستي على الاحتمالات بدل التنبؤ المباشر بتسميات الفئات.</p></div>

<h2>6. المنحنى اللوجستي</h2>
<p>يستعمل الانحدار اللوجستي علاقة على شكل حرف S تُعرف بالمنحنى اللوجستي.</p>
<p>ولهذا المنحنى خاصيتان مهمتان:</p>
<ul class="bullets">
<li>تبقى الاحتمالات المتنبأ بها بين 0 و1؛</li>
<li>قد يكون لتغير المتنبئات أثر لاخطي في الاحتمال.</li>
</ul>
<p>وتجعل هاتان الخاصيتان الانحدار اللوجستي مناسبًا لنمذجة الاحتمال.</p>
<section id="esa-logistic-lab" data-locale="ar" class="example-box" aria-labelledby="esa-logistic-title">
<h2 id="esa-logistic-title">مستكشف تفاعلي: الانحدار اللوجستي</h2>
<p>عدّل نموذجًا افتراضيًا لاستجابة ثنائية. المعاملات أمثلة تعليمية، لا تقديرات من مشاهدات.</p>
<div class="esa-math-ltr">
\[
\eta=\beta_0+\beta_1x
\]
</div>
<div class="esa-math-ltr">
\[
p(x)=\frac{1}{1+\exp(-\eta)}
\]
</div>
<div class="esa-math-ltr">
\[
\mathrm{odds}(x)=\exp(\eta)
\]
</div>
<div class="esa-logistic-controls">
<label>الحد الثابت β₀ <input dir="ltr" id="esa-logistic-b0" type="number" min="-10" max="10" step="0.1" value="-2"></label>
<label>الميل β₁ <input dir="ltr" id="esa-logistic-b1" type="number" min="-10" max="10" step="0.1" value="1"></label>
<label>المتنبئ x <input dir="ltr" id="esa-logistic-x" type="number" min="-8" max="8" step="0.5" value="2"></label>
<label>عتبة التصنيف <input dir="ltr" id="esa-logistic-threshold" type="number" min="0" max="1" step="0.05" value="0.5"></label>
</div>
<p id="esa-logistic-error" role="alert" hidden></p>
<svg id="esa-logistic-chart" viewBox="0 0 440 255" width="440" height="255" role="img"
aria-label="منحنى الاحتمال اللوجستي والمتنبئ المختار وعتبة التصنيف">
<line x1="44" y1="210" x2="414" y2="210" stroke="currentColor"></line>
<line x1="44" y1="20" x2="44" y2="210" stroke="currentColor"></line>
<text x="15" y="25" font-size="12" fill="currentColor">p</text>
<text x="414" y="240" font-size="12" text-anchor="end" fill="currentColor">x</text>
<text x="44" y="229" font-size="11" fill="currentColor">−8</text>
<text x="229" y="229" font-size="11" text-anchor="middle" fill="currentColor">0</text>
<text x="414" y="229" font-size="11" text-anchor="end" fill="currentColor">8</text>
<path id="esa-logistic-curve" stroke="#0d9488" stroke-width="2.5" fill="none"></path>
<line id="esa-logistic-threshold-line" x1="44" x2="414" stroke="#64748b" stroke-dasharray="6 4"></line>
<line id="esa-logistic-selected-line" stroke="#0d9488" stroke-dasharray="3 4"></line>
<circle id="esa-logistic-selected-dot" r="5" fill="#0d9488"></circle>
</svg>
<p class="muted-mini">الأخضر المزرق: الاحتمال والمتنبئ المختار. الخط الأفقي المتقطع: العتبة المستعملة لتحويل الاحتمال إلى تصنيف.</p>
<div role="status" aria-live="polite" aria-atomic="true">
<p>لوغاريتم الأرجحية (η): <output dir="ltr" id="esa-logistic-eta">0.000000</output>؛
الاحتمال المتنبأ به (p): <output dir="ltr" id="esa-logistic-prob">0.500000</output>.</p>
<p>الأرجحية: <output dir="ltr" id="esa-logistic-odds">1.000000</output>؛
نسبة الأرجحية (لكل زيادة بوحدة واحدة في x): <output dir="ltr" id="esa-logistic-or">2.718282</output>.</p>
<p>التصنيف وفق العتبة: <strong><output id="esa-logistic-class">1 (إيجابي)</output></strong>.</p>
</div>
<button type="button" class="btn btn-outline" id="esa-logistic-reset">إعادة ضبط المثال اللوجستي</button>
<p class="muted-mini">تصف نسب الأرجحية تغيرات ضربية في الأرجحية، لا تغيرات في الخطر أو الاحتمال. وهذه العتبة توضيحية ولم تُضبط لتكون مثلى. والاقترانات ليست سببية تلقائيًا.</p>
</section>
<style>
#esa-logistic-lab{max-width:100%;min-width:0;box-sizing:border-box;overflow-wrap:anywhere}
#esa-logistic-lab .esa-logistic-controls{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));gap:12px;margin:14px 0}
#esa-logistic-lab label{display:flex;flex-direction:column;min-width:0;gap:6px;font-weight:600}
#esa-logistic-lab input{box-sizing:border-box;width:100%;max-width:100%;min-width:0;padding:8px;font:inherit}
#esa-logistic-lab svg{display:block;max-width:540px;width:100%;height:auto;margin:12px auto}
#esa-logistic-lab mjx-container[display="true"]{max-width:100%;overflow-x:auto;overflow-y:hidden}
#esa-logistic-lab [hidden]{display:none!important}
#esa-logistic-lab p{margin:11px 0}
</style>
<script src="/js/logistic-curve-lab.js" defer></script>

<h2>7. الاحتمالات تتغير تدريجيًا</h2>
<p>مع ازدياد قيم المتنبئ تنتقل الاحتمالات المتنبأ بها عادةً بسلاسة بين:</p>
<ul class="bullets">
<li>قرب 0؛</li>
<li>قرب 1.</li>
</ul>
<p>ويحدث الانتقال تدريجيًا لا فجأة.</p>

<h2>8. المدخلات والمخرجات</h2>
<p>يستعمل الانحدار اللوجستي المتنبئات على نحو يشبه الانحدار الاعتيادي كثيرًا.</p>
<p>وقد تشمل المدخلات:</p>
<ul class="bullets">
<li>العمر؛</li>
<li>الدخل؛</li>
<li>التعليم؛</li>
<li>ساعات الدراسة.</li>
</ul>
<p>أما المخرج فاحتمال، لا تنبؤ عددي متصل.</p>

<h2>9. مثال طبي</h2>
<p>قد يرغب باحثون في التنبؤ بإصابة مريض بمرض ما.</p>
<p>وقد تشمل المتنبئات:</p>
<ul class="bullets">
<li>العمر؛</li>
<li>ضغط الدم؛</li>
<li>حالة التدخين؛</li>
<li>مؤشر كتلة الجسم.</li>
</ul>
<p>ويقدّر الانحدار اللوجستي احتمال المرض لكل مريض.</p>

<h2>10. مثال من الأعمال</h2>
<p>قد ترغب شركة في التنبؤ بما إذا كان عميل سيشتري منتجًا.</p>
<p>وقد تشمل المتنبئات:</p>
<ul class="bullets">
<li>المشتريات السابقة؛</li>
<li>النشاط في الموقع؛</li>
<li>الخصائص السكانية للعميل؛</li>
<li>التعرض للتسويق.</li>
</ul>
<p>وينتج النموذج احتمال شراء لكل عميل.</p>

<h2>11. كيف تصبح التنبؤات قرارات؟</h2>
<p>يمكن تحويل الاحتمالات المتنبأ بها إلى تصنيفات.</p>
<p>مثال:</p>
<div class="table-wrap">
<table>
<caption>احتمالات متنبأ بها وتصنيفات ممكنة</caption>
<thead><tr><th scope="col">الاحتمال المتنبأ به</th><th scope="col">التصنيف</th></tr></thead>
<tbody>
<tr><td>0.90</td><td>نعم على الأرجح</td></tr>
<tr><td>0.70</td><td>نعم على الأرجح</td></tr>
<tr><td>0.45</td><td>لا على الأرجح</td></tr>
<tr><td>0.10</td><td>لا على الأرجح</td></tr>
</tbody>
</table>
</div>
<p>وتستند قواعد التصنيف غالبًا إلى عتبات احتمالية.</p>

<h2>12. الانحدار اللوجستي يستعمل أيضًا المتنبئات والمعاملات</h2>
<p>مع أنه مصمم للنتائج الثنائية، يحتفظ الانحدار اللوجستي بمفاهيم انحدار مألوفة كثيرة.</p>
<ul class="bullets">
<li>المتنبئات؛</li>
<li>المعاملات؛</li>
<li>ملاءمة النموذج؛</li>
<li>التنبؤ؛</li>
<li>الاستدلال.</li>
</ul>
<p>وهذا يجعله امتدادًا طبيعيًا للانحدار الاعتيادي.</p>

<h2>13. كيف يُلاءم النموذج؟</h2>
<p>لا تنتقل المربعات الصغرى إلى هنا مباشرة. فكل نتيجة مشاهدة هي 0 أو 1، ولوجيت 0 أو 1 غير محدود، فلا توجد قيم لوجيت مشاهدة نرسم عبرها خطًا. ويستعمل الانحدار اللوجستي بدلًا من ذلك <strong>الإمكان الأعظم</strong> (maximum likelihood): أي يختار المعاملات التي تكون النتائج المشاهدة في ظلها أكثر احتمالًا.</p>
<p>لنأخذ عشرة طلاب درسوا من 1 إلى 10 ساعات. نجح أصحاب 4 و6 و8 و9 و10 ساعات. في أي منحنى يسهم الطالب الناجح بمقدار <span dir="ltr" style="white-space:nowrap">log(p)</span> ويسهم الطالب الراسب بمقدار <span dir="ltr" style="white-space:nowrap">log(1 − p)</span>. ومجموع المساهمات على المشاهدات المستقلة هو لوغاريتم الإمكان (log-likelihood):</p>
<div class="esa-math-ltr">
\[\ell(\beta_0,\beta_1)=\sum_i\left[y_i\log p_i+(1-y_i)\log(1-p_i)\right]\]
</div>
<p>وهو لا يزيد على 0 أبدًا، والقيمة الأكبر أفضل. وهذه ثلاثة منحنيات لهؤلاء الطلاب:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="لوغاريتم الإمكان لثلاثة منحنيات للطلاب العشرة">
<table style="display:table;min-width:0;white-space:normal">
<caption>لوغاريتم الإمكان لثلاثة منحنيات للطلاب العشرة</caption>
<thead><tr><th scope="col">المنحنى</th><th scope="col">β₀</th><th scope="col">β₁</th><th scope="col">لوغاريتم الإمكان</th></tr></thead>
<tbody>
<tr><th scope="row"><span dir="ltr" style="white-space:nowrap">p = 0.5</span> للجميع</th><td>0</td><td>0</td><td><span dir="ltr" style="white-space:nowrap">−6.931</span></td></tr>
<tr><th scope="row">تخمين</th><td><span dir="ltr" style="white-space:nowrap">−2</span></td><td>0.5</td><td><span dir="ltr" style="white-space:nowrap">−4.925</span></td></tr>
<tr><th scope="row">الملائَم</th><td><span dir="ltr" style="white-space:nowrap">−3.722</span></td><td>0.677</td><td><span dir="ltr" style="white-space:nowrap">−4.335</span></td></tr>
</tbody>
</table>
</div>
<p>ولا يعطي أي حد ثابت وميل آخران هذه البيانات لوغاريتم إمكان أكبر مما يعطيه الزوج الملائَم. وخلافًا للمربعات الصغرى في الانحدار الخطي لا توجد صيغة عامة للحل، فتجده البرمجيات خطوة بعد خطوة. ونسبة الأرجحية الملائَمة هي <span dir="ltr" style="white-space:nowrap">exp(0.677) = 1.97</span> لكل ساعة، لكن الخطأ المعياري للميل 0.398، فعشرة طلاب يتركون قدرًا كبيرًا من عدم اليقين.</p>
<h3>حين لا يوجد تقدير محدود</h3>
<p>لنفترض بدل ذلك أن كل من درس 5 ساعات أو أقل رسب، وكل من درس 6 أو أكثر نجح. عندئذ تفصل نقطة قطع واحدة بين المجموعتين فصلًا تامًا. والمنحنى الأشد انحدارًا المار بالقيمة 5.5 ساعة أفضل ملاءمةً دائمًا:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="لوغاريتم الإمكان لمنحنيات أشد انحدارًا حين تنفصل المجموعتان">
<table style="display:table;min-width:0;white-space:normal">
<caption>لوغاريتم الإمكان لمنحنيات أشد انحدارًا حين تنفصل المجموعتان</caption>
<thead><tr><th scope="col">الميل β₁</th><th scope="col">لوغاريتم الإمكان</th></tr></thead>
<tbody>
<tr><th scope="row">1</th><td><span dir="ltr" style="white-space:nowrap">−1.590</span></td></tr>
<tr><th scope="row">2</th><td><span dir="ltr" style="white-space:nowrap">−0.739</span></td></tr>
<tr><th scope="row">5</th><td><span dir="ltr" style="white-space:nowrap">−0.159</span></td></tr>
<tr><th scope="row">10</th><td><span dir="ltr" style="white-space:nowrap">−0.013</span></td></tr>
</tbody>
</table>
</div>
<p>يقترب لوغاريتم الإمكان من 0 ولا يبلغه أبدًا، فلا يوجد تقدير إمكان أعظم. ويُسمى ذلك <strong>الانفصال التام</strong> (complete separation) كما في <span dir="ltr">Albert and Anderson, 1984, Biometrika 71, 1–10</span>. ومن علاماته المعتادة معامل كبير جدًا بخطأ معياري هائل. وتضيف بعض البرمجيات حد جزاء افتراضيًا فتعرض قيمًا محدودة. فالدالة <span dir="ltr">LogisticRegression</span> في <span dir="ltr">scikit-learn</span> مثلًا تفعل ذلك، فتقديراتها الافتراضية ليست تقديرات إمكان أعظم.</p>
<div class="concept-box" id="esa-fit-lab" data-locale="ar" aria-labelledby="esa-fit-title" style="min-width:0;overflow-wrap:anywhere">
<h3 id="esa-fit-title">مستكشف تفاعلي: ابحث عن القيمة العظمى</h3>
<p>غيّر الحد الثابت والميل لرفع لوغاريتم الإمكان لمنحناك، ثم قارنه بالمنحنى الملائَم. ويمكنك أيضًا تغيير الناجحين.</p>
<fieldset style="min-width:0;border:1px solid var(--border-strong);border-radius:9px;padding:12px;margin:0 0 1rem">
<legend>الطلاب الناجحون بحسب ساعات الدراسة</legend>
<div style="display:flex;flex-wrap:wrap;gap:.5rem 1rem">
<label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y1"> 1 س</label>
<label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y2"> 2 س</label>
<label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y3"> 3 س</label>
<label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y4" checked> 4 س</label>
<label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y5"> 5 س</label>
<label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y6" checked> 6 س</label>
<label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y7"> 7 س</label>
<label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y8" checked> 8 س</label>
<label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y9" checked> 9 س</label>
<label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y10" checked> 10 س</label>
</div>
</fieldset>
<div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
<label style="flex:1 1 130px">الحد الثابت لمنحناك
<input dir="ltr" id="esa-fit-b0" type="number" min="-100" max="100" step="0.1" value="-2" style="width:100%;max-width:130px"></label>
<label style="flex:1 1 130px">ميل منحناك
<input dir="ltr" id="esa-fit-b1" type="number" min="-20" max="20" step="0.05" value="0.5" style="width:100%;max-width:130px"></label>
<button type="button" class="btn" id="esa-fit-use">استعمل القيم الملائَمة</button>
<button type="button" class="btn btn-outline" id="esa-fit-separate">افصل المجموعتين</button>
<button type="button" class="btn btn-outline" id="esa-fit-reset">إعادة الضبط</button>
</div>
<p id="esa-fit-status" role="status" aria-live="polite"></p>
<figure style="margin:0;max-width:420px">
<svg id="esa-fit-chart" viewBox="0 0 360 230" role="img" aria-label="النتائج العشر ومنحناك والمنحنى الملائَم" style="width:100%;height:auto"></svg>
<figcaption>النقاط الممتلئة: ناجحون. النقاط المفرغة: راسبون. البرتقالي المتقطع: منحناك. الأخضر المزرق المتصل: المنحنى الملائَم.</figcaption>
</figure>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="منحناك والمنحنى الملائَم">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>منحناك مقابل المنحنى الملائَم</caption>
<thead><tr><th scope="col">الكمية</th><th scope="col">منحناك</th><th scope="col">الملائَم</th></tr></thead>
<tbody id="esa-fit-table" dir="ltr"></tbody>
</table>
</div>
<p><strong>جرّب ما يلي:</strong></p>
<ul class="bullets">
<li>اضغط «افصل المجموعتين»، ثم اجعل الحد الثابت <span dir="ltr">−11</span> والميل 2. يرتفع لوغاريتم الإمكان، ويواصل الارتفاع مع المنحنيات الأشد انحدارًا.</li>
<li>اضغط «إعادة الضبط» واعكس نتيجة طالب واحد. قد يغيّر طالب واحد الميل الملائَم كثيرًا، لأن عشر نتائج تحمل معلومات قليلة.</li>
</ul>
</div>
<script src="/js/logistic-fit-lab.js" defer></script>

<h2>14. تطبيقات شائعة</h2>
<p>يُستعمل الانحدار اللوجستي كثيرًا في:</p>
<ul class="bullets">
<li>الطب؛</li>
<li>الصحة العامة؛</li>
<li>المالية؛</li>
<li>التسويق؛</li>
<li>العلوم الاجتماعية؛</li>
<li>تعلم الآلة.</li>
</ul>
<p>وهو لا يزال من أكثر نماذج التصنيف استعمالًا.</p>
<div class="concept-box"><strong>منظور مهم:</strong><p>الانحدار اللوجستي غالبًا أول نموذج يفكر فيه المحللون عند التعامل مع النتائج الثنائية، لأنه يجمع بين قابلية التفسير وأداء تنبؤي قوي.</p></div>

<h2>15. الصورة الأشمل</h2>
<p>يوسّع الانحدار اللوجستي أفكار الانحدار الأساسية إلى حالات لا يكون للنتائج فيها إلا فئتان.</p>
<p>وبنمذجة الاحتمالات بدل النتائج المتصلة يحل مسألة لا يستطيع الانحدار الخطي الاعتيادي معالجتها بفاعلية.</p>
<p>وهذا يجعله من أهم التوسيعات وأوسعها تطبيقًا في الإحصاء الحديث.</p>
<div class="concept-box"><strong>الرسالة الأساسية:</strong><p>الانحدار اللوجستي طريقة قائمة على الانحدار لنمذجة النتائج الثنائية. وهو يتنبأ باحتمالات تبقى بين 0 و1، ويقدم أسلوبًا قائمًا على مبادئ لتحليل نتائج مثل نعم أو لا ونجاح أو فشل.</p></div>

<h2>16. ما التالي؟</h2>
<p>يتنبأ الانحدار اللوجستي بالاحتمالات، لكن النموذج نفسه مبني حول كمية محوَّلة تُسمى اللوجيت.</p>
<p>وفهم الفرق بين الاحتمال واللوجيت ضروري لتفسير معاملات الانحدار اللوجستي.</p>
<p>ويقدّم الدرس التالي العلاقة بين الاحتمالات وقيم اللوجيت ويشرح سبب استعمال هذا التحويل.</p>

<div class="summary-box">
<h2>خلاصات الدرس</h2>
<ul class="bullets">
<li>الانحدار اللوجستي مصمم للنتائج الثنائية؛</li>
<li>يتنبأ بالاحتمالات لا بنتائج متصلة؛</li>
<li>تبقى الاحتمالات المتنبأ بها دائمًا بين 0 و1؛</li>
<li>يحل مسائل لا يستطيع الانحدار الخطي معالجتها كما ينبغي؛</li>
<li>النتائج الثنائية شائعة في تطبيقات واقعية كثيرة؛</li>
<li>يمكن تحويل الاحتمالات إلى تصنيفات؛</li>
<li>يحتفظ الانحدار اللوجستي بمفاهيم انحدار مألوفة كثيرة؛</li>
<li>تُقدَّر المعاملات بالإمكان الأعظم، لا بالمربعات الصغرى على قيم اللوجيت؛</li>
<li>إذا فصلت نقطة قطع واحدة بين النتيجتين فصلًا تامًا فلا يوجد تقدير إمكان أعظم محدود؛</li>
<li>هو من أكثر تقنيات النمذجة الإحصائية استعمالًا.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/modeling/extensions/why-extensions/">→ السابق: لماذا التوسيعات؟</a>
<a class="btn" href="/ar/modeling/extensions/probability-vs-logit/">التالي: الاحتمال مقابل اللوجيت ←</a>
</div>
</div></section>
