---
layout: default
title: "البواقي في الانحدار الخطي البسيط"
description: "درس عربي في البواقي: تعريفها ورمزها وإشارتها وأنماطها، ولماذا لا تعني البواقي الأصغر تنبؤات أفضل بالضرورة، مع مختبر تفاعلي لخط المربعات الصغرى."
permalink: /ar/modeling/simple-linear-regression/residuals/
lang: ar
sidebar: false
learning_resource: true
translation_pair: slr-residuals
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">النمذجة</span><span class="badge">الوحدة 2</span><span class="badge">الانحدار الخطي البسيط</span><span class="badge">البواقي</span></div>
<h1>البواقي</h1>
{% include lab-noscript.html %}
<p class="lead">لا يتنبأ أي نموذج انحدار بكل مشاهدة تنبؤًا تامًا.</p>
<p class="lead">تقيس البواقي الفرق بين النتائج المشاهدة والقيم التي يتنبأ بها نموذج الانحدار، فتقدم طريقة مباشرة لتقييم أداء النموذج.</p>
<p><a href="/modeling/simple-linear-regression/residuals/" lang="en" dir="ltr">English version</a> · <a href="/ar/modeling/simple-linear-regression/intercept/">الدرس السابق: الحد الثابت</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. لماذا تهمّ البواقي؟</h2>
<p>تصف نماذج الانحدار علاقات متوسطة، ولا تطابق كل مشاهدة تمامًا.</p>
<p>ونتيجة لذلك تختلف النتائج الفعلية عادةً عن النتائج المتنبأ بها.</p>
<p>وتقيس البواقي هذه الفروق.</p>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>البقية (residual) هي الفرق بين القيمة المشاهدة والقيمة التي يتنبأ بها نموذج الانحدار.</p></div>

<h2>2. التعريف الأساسي</h2>
<p>يمكننا في كل مشاهدة أن نقارن بين:</p>
<ul class="bullets">
<li>القيمة الفعلية المشاهدة؛</li>
<li>القيمة التي يتنبأ بها النموذج.</li>
</ul>
<p>وتقيس البقية الفجوة بينهما.</p>
<div class="example-box"><p>البقية = القيمة المشاهدة − القيمة المتنبأ بها</p></div>

<h2>3. رمز البقية</h2>
<p>يُرمز إلى البواقي في الانحدار غالبًا هكذا:</p>
<div class="example-box"><p dir="ltr" style="text-align:right">e = y − ŷ</p></div>
<p>حيث:</p>
<ul class="bullets">
<li>y النتيجة المشاهدة؛</li>
<li>ŷ النتيجة المتنبأ بها؛</li>
<li>e البقية.</li>
</ul>
<p>ولكل مشاهدة بقيتها الخاصة.</p>

<h2>4. مثال بسيط</h2>
<p>لنفترض أن نموذج انحدار يتنبأ بدرجة امتحان قدرها:</p>
<div class="example-box"><p dir="ltr" style="text-align:right">ŷ = 82</p></div>
<p>والدرجة الفعلية للطالب:</p>
<div class="example-box"><p dir="ltr" style="text-align:right">y = 87</p></div>
<p>فتكون البقية:</p>
<div class="example-box"><p dir="ltr" style="text-align:right">e = 87 − 82 = 5</p></div>
<p>أي أن النموذج تنبأ بأقل من الدرجة الفعلية بمقدار 5 نقاط.</p>
<section id="esa-residual-lab" data-locale="ar" class="concept-box" aria-labelledby="esa-residual-title">
<h2 id="esa-residual-title">مختبر تفاعلي: بواقي المربعات الصغرى</h2>
<p>أدخل 3–12 قيمة مزدوجة بالترتيب نفسه مفصولة بفواصل لاتينية. يجب أن تكون كل قيمة x وy عددًا محدودًا بين <span dir="ltr">−1000</span> و1000. استكشف كيف يؤثر تغيير قيمة y واحدة في خط المربعات الصغرى والبواقي وR².</p>
<div class="esa-residual-grid">
<label for="esa-residual-x">قيم المتنبئ (x)<textarea id="esa-residual-x" dir="ltr" rows="2" aria-invalid="false" aria-describedby="esa-residual-error">1, 2, 3, 4, 5</textarea></label>
<label for="esa-residual-y">النتائج المشاهدة (y)<textarea id="esa-residual-y" dir="ltr" rows="2" aria-invalid="false" aria-describedby="esa-residual-error">2, 4, 5, 4, 5</textarea></label>
</div>
<div class="esa-residual-controls">
<button type="button" class="btn btn-outline" id="esa-residual-base">استعادة المثال</button>
<button type="button" class="btn btn-outline" id="esa-residual-outlier">إضافة نتيجة غير معتادة</button>
</div>
<p role="alert" id="esa-residual-error" hidden></p>
<div id="esa-residual-results" role="status" aria-live="polite" aria-atomic="true">
<svg id="esa-residual-plot" viewBox="0 0 560 280" role="img" aria-label="مخطط انتشار وخط الانحدار الملائَم والبواقي العمودية" style="width:100%;max-width:560px;height:auto"></svg>
<p>الحد الثابت: <output dir="ltr" id="esa-residual-intercept"></output> · الميل: <output dir="ltr" id="esa-residual-slope"></output> · <span dir="ltr">SSE: <output dir="ltr" id="esa-residual-sse"></output></span> · <span dir="ltr">R²: <output dir="ltr" id="esa-residual-r2"></output></span>.</p>
<div class="table-wrap"><table><caption>القيم المشاهدة والملائَمة وبقية كل مشاهدة</caption>
<thead><tr><th scope="col">x</th><th scope="col">y المشاهدة</th><th scope="col">ŷ الملائَمة</th><th scope="col">البقية <span dir="ltr">(y−ŷ)</span></th></tr></thead>
<tbody id="esa-residual-table" dir="ltr"></tbody></table></div>
<p id="esa-residual-interpretation"></p>
</div>
<p class="muted-mini"><strong>مهم:</strong> البقية الكبيرة لا تعني بالضرورة مشاهدة شديدة التأثير. فالتأثير يصف مقدار تغير النموذج الملائَم حين تُحذف نقطة أو تُعدَّل، ويعتمد أيضًا على رفع المتنبئ. وهذا العرض وصفي وليس تشخيصًا رسميًا للتأثير. ويُعرَّف R² هنا لنتيجة غير ثابتة ونموذج ذي حد ثابت، وليس دليلًا على السببية.</p>
</section>
<style>
#esa-residual-lab{box-sizing:border-box;min-width:0;max-width:100%;overflow-wrap:anywhere}
#esa-residual-lab .esa-residual-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
#esa-residual-lab label{display:block;font-weight:600;min-width:0}
#esa-residual-lab textarea{box-sizing:border-box;display:block;width:100%;min-width:0;max-width:100%;padding:9px;margin-top:8px;border:1px solid var(--border);border-radius:8px;font:inherit;color:var(--text);background:var(--surface)}
#esa-residual-lab .esa-residual-controls{display:flex;gap:10px;flex-wrap:wrap;margin:12px 0}
#esa-residual-lab [hidden]{display:none!important}
#esa-residual-lab #esa-residual-error{color:#b42318;font-weight:600}
#esa-residual-lab :is(textarea,button):focus-visible{outline:2px solid var(--accent);outline-offset:2px}
@media(max-width:650px){#esa-residual-lab .esa-residual-grid{grid-template-columns:minmax(0,1fr)}}
</style>
<script defer src="/js/ols-residual-explorer.js"></script>

<h2>5. البواقي الموجبة</h2>
<p>تكون البقية موجبة حين:</p>
<div class="example-box"><p>القيمة المشاهدة أكبر من القيمة المتنبأ بها</p></div>
<p>وهذا يعني أن النتيجة الفعلية كانت أكبر من المتوقع.</p>
<p>فالنموذج قدّر المشاهدة بأقل من قيمتها.</p>

<h2>6. البواقي السالبة</h2>
<p>تكون البقية سالبة حين:</p>
<div class="example-box"><p>القيمة المشاهدة أصغر من القيمة المتنبأ بها</p></div>
<p>وهذا يعني أن النتيجة الفعلية كانت أصغر من المتوقع.</p>
<p>فالنموذج قدّر المشاهدة بأكثر من قيمتها.</p>

<h2>7. البواقي الصفرية</h2>
<p>تعني البقية التي تساوي صفرًا أن:</p>
<div class="example-box"><p>القيمة المشاهدة = القيمة المتنبأ بها</p></div>
<p>أي أن النموذج تنبأ بتلك المشاهدة تنبؤًا تامًا.</p>
<p>والبواقي الصفرية غير شائعة في البيانات الواقعية.</p>

<h2>8. البواقي تمثل التغير غير المفسَّر</h2>
<p>لنتذكر التمييز بين الإشارة والضجيج.</p>
<p>يحاول خط الانحدار التقاط الإشارة.</p>
<p>وتمثل البواقي ما تبقى من تغير لا يفسّره النموذج.</p>
<div class="concept-box"><strong>الصلة الأساسية:</strong><p>تقيس البواقي الضجيج المتبقي بعد أن يلتقط النموذج الإشارة.</p></div>

<h2>9. تصوّر البواقي بيانيًا</h2>
<p>في مخطط انتشار عليه خط انحدار:</p>
<ul class="bullets">
<li>لكل نقطة قيمة مشاهدة؛</li>
<li>يعطي الخط القيمة المتنبأ بها؛</li>
<li>المسافة العمودية بين النقطة والخط هي البقية.</li>
</ul>
<p>ويمكن النظر إلى البواقي على أنها أخطاء تنبؤ تُقاس عموديًا من الخط.</p>

<h2>10. البواقي الكبيرة والصغيرة</h2>
<p>يبيّن مقدار البقية دقة التنبؤ بالمشاهدة.</p>
<div class="table-wrap">
<table>
<caption>حجم البقية ومعناه</caption>
<thead><tr><th scope="col">حجم البقية</th><th scope="col">التفسير</th></tr></thead>
<tbody>
<tr><td>صغير</td><td>التنبؤ قريب من المشاهدة</td></tr>
<tr><td>كبير</td><td>التنبؤ بعيد عن المشاهدة</td></tr>
</tbody>
</table>
</div>
<p>وتكون بواقي النماذج الأفضل ملاءمةً أصغر عمومًا.</p>

<h2>11. البواقي وجودة النموذج</h2>
<p>تساعد البواقي في الإجابة عن أسئلة مثل:</p>
<ul class="bullets">
<li>ما مدى دقة التنبؤات؟</li>
<li>هل يغفل النموذج أنماطًا مهمة؟</li>
<li>هل النموذج الخطي مناسب؟</li>
<li>هل توجد مشاهدات غير معتادة؟</li>
</ul>
<p>ويعتمد كثير من تشخيص الانحدار على تحليل البواقي.</p>

<h2>12. أنماط البواقي مهمة</h2>
<p>يُفترض في الحالة المثالية أن تبدو البواقي عشوائية.</p>
<p>وقد تدل الأنماط المنتظمة على:</p>
<ul class="bullets">
<li>متغيرات ناقصة؛</li>
<li>علاقات لاخطية؛</li>
<li>خطأ في توصيف النموذج؛</li>
<li>مخالفة للافتراضات.</li>
</ul>
<p>ولهذا تُعد مخططات البواقي أدوات تشخيص قوية.</p>

<h2>13. البواقي وخطأ التنبؤ</h2>
<p>كل بقية هي الخطأ الذي يرتكبه الخط الملائَم في مشاهدة واحدة من البيانات.</p>
<p>وتلخّص البواقي مجتمعةً مدى قرب النموذج من مجموعة البيانات كلها.</p>
<p>داخل البيانات المستعملة في ملاءمة الخط تعني البواقي الأصغر ملاءمة أقرب. لكنها لا تعني وحدها تنبؤات أفضل بحالات جديدة، لأن الخط اختير بحيث تصغر هذه البواقي نفسها.</p>
<p>لنفترض أن الانحراف المعياري للأخطاء 4، وأن صيغة النموذج صحيحة، وأن نموذجًا فيه p من المعاملات لُوئم على n من المشاهدات. يقارن الجدول الحجم المعتاد (الجذر التربيعي لمتوسط المربعات) للبواقي بحجم أخطاء التنبؤ بنتائج جديدة عند قيم x نفسها:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="الحجم المعتاد للبواقي ولأخطاء التنبؤ الجديدة">
<table style="display:table;min-width:0;white-space:normal">
<caption>الحجم المعتاد للبواقي ولأخطاء التنبؤ الجديدة</caption>
<thead><tr><th scope="col">n</th><th scope="col">p</th><th scope="col">البواقي</th><th scope="col">أخطاء جديدة</th></tr></thead>
<tbody>
<tr><td>10</td><td>2</td><td>3.58</td><td>4.38</td></tr>
<tr><td>10</td><td>6</td><td>2.53</td><td>5.06</td></tr>
<tr><td>50</td><td>2</td><td>3.92</td><td>4.08</td></tr>
</tbody>
</table>
</div>
<p>القيم هي <span dir="ltr" style="white-space:nowrap">4√(1 − p/n)</span> و<span dir="ltr" style="white-space:nowrap">4√(1 + p/n)</span>. وفي الصف الثاني تجعل أربعة معاملات لا حاجة إليها البواقي أصغر والتنبؤات أسوأ. وينبغي التحقق من الأداء التنبؤي ببيانات لم تُستعمل في الملاءمة. انظر <a href="/ar/modeling/model-fit-comparison/train-vs-test/">أداء التدريب مقابل أداء الاختبار</a>.</p>

<h2>14. لماذا مجموع البواقي صفر؟</h2>
<p>في انحدار المربعات الصغرى الاعتيادية مع حد ثابت، توازن البواقي الموجبة والسالبة بعضها بعضًا.</p>
<p>ونتيجة لذلك:</p>
<div class="example-box"><p>مجموع البواقي = 0</p></div>
<p>وتنتج هذه الخاصية من طريقة ملاءمة خط الانحدار.</p>
<p>ويشرح الدرس التالي كيف تعمل عملية الملاءمة هذه بالضبط.</p>

<h2>15. البواقي مقابل الأخطاء</h2>
<p>مع أن المصطلحين يُستعملان أحيانًا بالتبادل، فهما غير متطابقين.</p>
<div class="table-wrap">
<table>
<caption>ما الذي يمكن مشاهدته: الخطأ أم البقية</caption>
<thead><tr><th scope="col">الكمية</th><th scope="col">هل تُشاهَد؟</th></tr></thead>
<tbody>
<tr><td>الخطأ</td><td>لا يُشاهَد عادةً</td></tr>
<tr><td>البقية</td><td>تُحسب من بيانات العيّنة</td></tr>
</tbody>
</table>
</div>
<p>والبواقي تقديرات لأخطاء النموذج الأصلية.</p>

<h2>16. البواقي والتعلم</h2>
<p>تحسّن طرائق إحصائية كثيرة وطرائق في تعلم الآلة نماذجها بتحليل البواقي.</p>
<p>إذا احتوت البواقي على أنماط فقد تبقى لدى النموذج معلومات يمكن تعلمها.</p>
<p>وإذا بدت البواقي عشوائية فإن الرسوم لا تُظهر علامة على شكل خاطئ للمتنبئات الموجودة في النموذج. ولا يعني ذلك أن معظم الإشارة قد التُقط. لنفترض أن النتيجة هي <span dir="ltr" style="white-space:nowrap">y = x + 3z + error</span>، وأن x وz والخطأ مستقلة وتباين كل منها 1. فنموذج فيه x وحده له R² مقداره <span dir="ltr" style="white-space:nowrap">1/11 = 9%</span> فقط، وتبقى بواقيه عشوائية المظهر لأن z غير مرتبط بـ x. وحين يدخل z النموذج يصبح R² مقداره <span dir="ltr" style="white-space:nowrap">10/11 = 91%</span>.</p>

<h2>17. الصورة الأشمل</h2>
<p>تكشف البواقي ما يعجز نموذج الانحدار عن تفسيره.</p>
<p>وهي تقيس أخطاء التنبؤ والتغير غير المفسَّر، وتقدم معلومات أساسية لتقييم جودة النموذج.</p>
<p>وفهم البواقي ضروري لأن كل تشخيص للانحدار تقريبًا مبني عليها.</p>
<div class="concept-box"><strong>الرسالة الأساسية:</strong><p>البواقي هي الفروق بين القيم المشاهدة والقيم المتنبأ بها. وهي تقيس خطأ التنبؤ، وتمثل التغير غير المفسَّر، ولها دور محوري في تقييم نماذج الانحدار.</p></div>

<h2>18. ما التالي؟</h2>
<p>إذا كانت البواقي تقيس خطأ التنبؤ، يبرز سؤال واضح:</p>
<div class="example-box"><p>كيف يُختار خط الانحدار أصلًا؟</p></div>
<p>يكمن الجواب في مبدأ المربعات الصغرى، وهو أكثر الطرائق شيوعًا في ملاءمة نماذج الانحدار.</p>
<p>ويشرح الدرس التالي كيف تستعمل المربعات الصغرى البواقي لتحديد خط الانحدار الأفضل ملاءمةً.</p>

<div class="summary-box">
<h2>خلاصات الدرس</h2>
<ul class="bullets">
<li>البقية تساوي القيمة المشاهدة ناقص القيمة المتنبأ بها؛</li>
<li>تقيس البواقي خطأ التنبؤ في المشاهدات الفردية؛</li>
<li>تدل البواقي الموجبة على تنبؤ أقل من الواقع؛</li>
<li>تدل البواقي السالبة على تنبؤ أعلى من الواقع؛</li>
<li>البقية الصفرية تعني أن الخط يمر تمامًا بتلك المشاهدة؛</li>
<li>البواقي الأصغر تعني ملاءمة أقرب لهذه البيانات، لا بالضرورة تنبؤات أفضل بحالات جديدة؛</li>
<li>تمثل البواقي التغير غير المفسَّر في البيانات؛</li>
<li>تساعد أنماط البواقي في تشخيص مشكلات النموذج؛</li>
<li>البواقي محورية في تقييم أداء الانحدار.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/modeling/simple-linear-regression/intercept/">→ السابق: الحد الثابت</a>
<a class="btn" href="/ar/modeling/simple-linear-regression/least-squares/">التالي: المربعات الصغرى ←</a>
</div>
</div></section>
