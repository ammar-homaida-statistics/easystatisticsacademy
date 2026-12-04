---
layout: default
title: معامل التحديد المعدَّل
description: "شرح عربي لمعامل التحديد المعدَّل (R² المعدَّل): لماذا لا يتناقص R² عند إضافة المتنبئات، وصيغة التعديل، ومثال رقمي، وقاعدة |t| > 1، ومستكشف تفاعلي يضيف متنبئات ضجيج ويقارن R² المعدَّل مع AIC وBIC."
permalink: /ar/modeling/model-fit-comparison/adjusted-r-squared/
lang: ar
sidebar: false
math: true
learning_resource: true
translation_pair: adjusted-r-squared
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">النمذجة</span><span class="badge">ملاءمة النماذج ومقارنتها</span><span class="badge">R² المعدَّل</span></div>
<h1>معامل التحديد المعدَّل</h1>
{% include lab-noscript.html %}
<p class="lead">يقيس معامل التحديد العادي R² نسبة التباين المفسَّر، لكن فيه نقطة ضعف مهمة.</p>
<p class="lead">فـ R² لا يتناقص أبدًا عند إضافة متنبئات، حتى لو كانت هذه المتنبئات لا تضيف إلا القليل من المعلومات المفيدة.</p>
<p class="lead">ويعالج R² المعدَّل هذا القصور بمراعاة تعقيد النموذج.</p>
<p><a href="/modeling/model-fit-comparison/adjusted-r-squared/" lang="en" dir="ltr">English version</a> · <a href="/modeling/model-fit-comparison/r-squared/" hreflang="en" lang="en" dir="ltr">Previous lesson: R-Squared (English)</a></p>
</div></section>
<section><div class="content-narrow">

<h2>1. ما مشكلة R² العادي؟</h2>
<p>لا يتناقص R² أبدًا عند إضافة متنبئات إلى نموذج الانحدار، وهو يزداد في العادة. ويحدث ذلك حتى لو لم يكن للمتنبئات الجديدة أي علاقة حقيقية تُذكر بالمتغير التابع.</p>
<p>ونتيجةً لذلك قد يجعل R² النماذج المعقدة بلا داعٍ تبدو أفضل مما هي عليه فعلًا.</p>
<div class="concept-box"><strong>الفكرة الرئيسية:</strong><p>يحسّن R² المعدَّل على R² العادي بمكافأة القدرة التفسيرية مع معاقبة التعقيد غير الضروري في النموذج.</p></div>

<h2>2. هدف R² المعدَّل</h2>
<p>يطرح R² المعدَّل سؤالًا أكثر معنى:</p>
<div class="example-box"><p>هل يسوّغ التحسّن في الملاءمة إضافة متنبئات أخرى؟</p></div>
<p>فبدلًا من مكافأة التعقيد تلقائيًا، يقيّم هل تقدّم المتغيرات الجديدة معلومات كافية لتستحق إضافتها.</p>

<h2>3. كيف يعمل R² المعدَّل؟</h2>
<p>يعدّل R² المعدَّل معاملَ التحديد العادي بإدخال:</p>
<ul class="bullets">
<li>حجم العيّنة؛</li>
<li>عدد المتنبئات؛</li>
<li>التباين المفسَّر.</li>
</ul>
<p>ويكبر التعديل كلما أُضيفت متنبئات أكثر.</p>

<h2>4. الصيغة</h2>
<p>التعريف الرياضي هو:</p>
<div class="esa-math-ltr">
\[
R^2_{\text{adj}} = 1 - (1 - R^2)\,\frac{n - 1}{n - p - 1}
\]
</div>
<p>حيث:</p>
<ul class="bullets">
<li><strong>R²</strong>: معامل التحديد العادي؛</li>
<li><strong>n</strong>: حجم العيّنة؛</li>
<li><strong>p</strong>: عدد المتنبئات (من غير احتساب الحد الثابت).</li>
</ul>
<p>تُدخل الصيغة عقوبةً على تعقيد النموذج.</p>

<h2>5. ما الذي يميّزه؟</h2>
<p>بخلاف R² العادي:</p>
<ul class="bullets">
<li>يمكن أن يزداد R² المعدَّل؛</li>
<li>ويمكن أن يتناقص R² المعدَّل؛</li>
<li>وقد تؤدي إضافة متنبئات ضعيفة إلى خفض قيمته.</li>
</ul>
<p>وهذا يجعله أنفع لمقارنة نماذج تختلف في عدد متنبئاتها.</p>
<div class="concept-box"><strong>فكرة أساسية:</strong><p>يجب أن يحسّن المتنبئ النموذجَ بما يكفي لتجاوز عقوبة التعقيد قبل أن يزداد R² المعدَّل.</p></div>

<h2>6. مثال بسيط</h2>
<p>لنفترض أن نموذج انحدار للتنبؤ بدرجات الامتحان فيه:</p>
<div class="example-box">
<p dir="ltr">n = 49, p = 3</p>
<p dir="ltr">R² = 0.70</p>
<p dir="ltr">Adjusted R² = 1 − 0.30 × 48/45 = 0.68</p>
</div>
<p>أي 49 طالبًا و3 متنبئات. والقيمة المعدَّلة الأقل قليلًا تعكس كلفة إدخال المتنبئات في النموذج.</p>
<p>وكلما كان في النموذج متنبئ واحد على الأقل وكان R² أقل من 1، كان R² المعدَّل أصغر تمامًا من R² العادي. بل قد يكون سالبًا حين لا تفسّر المتنبئات إلا القليل جدًا.</p>

<h2>7. إضافة متنبئ مفيد</h2>
<p>تخيّل إضافة متنبئ جديد يحسّن دقة التنبؤ تحسينًا كبيرًا. ولأن التحسّن يفوق عقوبة التعقيد:</p>
<ul class="bullets">
<li>يزداد R²؛</li>
<li>ويزداد R² المعدَّل أيضًا.</li>
</ul>
<p>وهذا يشير إلى أن المتنبئ الجديد يقدّم معلومات ذات معنى.</p>

<h2>8. إضافة متنبئ غير مفيد</h2>
<p>تخيّل الآن إضافة متنبئ لا يكاد يضيف شيئًا. في هذه الحالة:</p>
<ul class="bullets">
<li>قد يزداد R² زيادة طفيفة؛</li>
<li>وقد يتناقص R² المعدَّل.</li>
</ul>
<p>فالعقوبة تفوق التحسّن الصغير في الملاءمة.</p>

<h2>9. قاعدة عملية مفيدة</h2>
<p>عند إضافة متنبئ واحد إلى نموذج المربعات الصغرى، يزداد R² المعدَّل إذا وفقط إذا حقّقت إحصاءة t للمتنبئ الجديد الشرط <span dir="ltr">|t| &gt; 1</span>، وهو ما يكافئ أن تتجاوز إحصاءة F الجزئية القيمة 1. وهذا شرط أضعف بكثير من الدلالة الإحصائية عند <span dir="ltr">α = 0.05</span>، التي تتطلب أن تقترب |t| من 2. فـ R² المعدَّل يعاقب التعقيد إذن، لكن عقوبته معتدلة.</p>

<div class="concept-box" id="esa-mfp-lab" aria-labelledby="esa-mfp-title" data-locale="ar" style="min-width:0;overflow-wrap:anywhere">
<h2 id="esa-mfp-title">مستكشف تفاعلي: إضافة متنبئات من الضجيج الخالص</h2>
<p>يحاكي المستكشف n مشاهدة من النموذج <span dir="ltr">y = 2 + 1.5·x₁ + ε</span>، حيث x₁ وε والمتنبئات الإضافية <span dir="ltr">z₁, …, z<sub>K</sub></span> متغيرات طبيعية معيارية مستقلة. والمتغيرات z ضجيج خالص لا علاقة لها بـ y. ثم يقدّر بالمربعات الصغرى النماذجَ المتداخلة: x₁؛ ثم x₁ + z₁؛ ثم x₁ + z₁ + z₂؛ وهكذا، ويعرض لكل نموذج R² وR² المعدَّل وAIC وBIC. ويستعمل AIC وBIC دالة الإمكان الطبيعية ويحتسبان <span dir="ltr">k = p + 2</span> معلمة (p ميلًا والحد الثابت وتباين الخطأ). والبذرة نفسها تعطي البيانات نفسها دائمًا.</p>
<div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
<label style="flex:1 1 120px">حجم العيّنة n
<input id="esa-mfp-n" type="number" min="10" max="500" step="1" value="30" dir="ltr" style="width:100%;max-width:140px"></label>
<label style="flex:1 1 120px">عدد متنبئات الضجيج K
<input id="esa-mfp-k" type="number" min="1" max="20" step="1" value="10" dir="ltr" style="width:100%;max-width:140px"></label>
<label style="flex:1 1 120px">البذرة العشوائية
<input id="esa-mfp-seed" type="number" min="1" max="999999" step="1" value="110" dir="ltr" style="width:100%;max-width:140px"></label>
<button type="button" class="btn" id="esa-mfp-run">احسب</button>
<button type="button" class="btn btn-outline" id="esa-mfp-new">بذرة جديدة</button>
<button type="button" class="btn btn-outline" id="esa-mfp-reset">إعادة الضبط</button>
</div>
<p id="esa-mfp-status" role="status" aria-live="polite"></p>
<figure style="margin:0;max-width:420px">
<svg id="esa-mfp-chart" viewBox="0 0 360 200" role="img" aria-label="R² (خط متصل) وR² المعدَّل (خط متقطع) بحسب عدد المتنبئات p" dir="ltr" style="width:100%;height:auto"></svg>
<figcaption>الخط المتصل ذو النقاط: R². الخط المتقطع: R² المعدَّل. المحور الأفقي: عدد المتنبئات p.</figcaption>
</figure>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="إحصاءات الملاءمة لكل نموذج متداخل">
<table style="min-width:480px;width:100%">
<caption>النماذج المتداخلة: تشير ★ إلى اختيار كل معيار (أكبر R² معدَّل، وأصغر AIC، وأصغر BIC)</caption>
<thead><tr><th scope="col">p</th><th scope="col">المتنبئات</th><th scope="col">R²</th><th scope="col">R² المعدَّل</th><th scope="col">AIC</th><th scope="col">BIC</th></tr></thead>
<tbody id="esa-mfp-table" dir="ltr"></tbody>
</table>
</div>
<p>لا يتناقص R² أبدًا على طول المسار، مع أن كل متغير مضاف ضجيج. وبالبذرة الافتراضية (<span dir="ltr">n = 30, K = 10</span>) يرتفع R² من <span dir="ltr">0.659</span> إلى <span dir="ltr">0.833</span>. ويختار كلٌّ من R² المعدَّل وAIC النموذج الذي فيه ثمانية متنبئات ضجيج (<span dir="ltr">p = 9</span>)، بينما يختار BIC النموذج الصحيح الذي فيه x₁ وحده. وعبر البذور من 1 إلى 1000 بالإعدادات نفسها، اختير النموذج الصحيح في 23% من الحالات بمعيار R² المعدَّل، و57% بمعيار AIC، و86% بمعيار BIC. وقد تُحقِّق من كل تقدير مقارنةً بالمربعات الصغرى في NumPy بفرق أقل من <span dir="ltr">10<sup>−12</sup></span>.</p>
</div>
<script src="/js/model-fit-penalty-lab.js" defer></script>

<h2>10. مقارنة نموذجين</h2>
<p>تأمّل النموذجين الآتيين:</p>
<div class="table-wrap"><table>
<thead><tr><th scope="col">النموذج</th><th scope="col">عدد المتنبئات</th><th scope="col">R²</th><th scope="col">R² المعدَّل</th></tr></thead>
<tbody>
<tr><td>A</td><td dir="ltr">3</td><td dir="ltr">0.72</td><td dir="ltr">0.70</td></tr>
<tr><td>B</td><td dir="ltr">8</td><td dir="ltr">0.74</td><td dir="ltr">0.68</td></tr>
</tbody></table></div>
<p>مع أن R² للنموذج B أكبر قليلًا، فإن R² المعدَّل للنموذج A هو الأعلى. وهذا يشير إلى أن النموذج A قد يحقق توازنًا أفضل بين الملاءمة والتعقيد.</p>

<h2>11. لماذا يستعمل المحللون R² المعدَّل؟</h2>
<p>يفيد R² المعدَّل خصوصًا عند:</p>
<ul class="bullets">
<li>مقارنة عدة نماذج انحدار؛</li>
<li>تقييم متنبئات إضافية؛</li>
<li>تقدير تعقيد النموذج؛</li>
<li>تجنّب إدخال متغيرات لا حاجة إليها.</li>
</ul>
<p>فهو يشجّع على النمذجة المقتصدة.</p>

<h2>12. ما مبدأ الاقتصاد؟</h2>
<p>يعني مبدأ الاقتصاد تفسير البيانات بأبسط نموذج يلتقط العلاقات المهمة التقاطًا كافيًا. والنماذج الأبسط في الغالب:</p>
<ul class="bullets">
<li>أسهل في التفسير؛</li>
<li>أسهل في الإيصال؛</li>
<li>أقل عرضة لفرط الملاءمة.</li>
</ul>
<p>ويدعم R² المعدَّل هذا المبدأ.</p>
<div class="concept-box"><strong>منظور مهم:</strong><p>كثيرًا ما يكون النموذج الأبسط قليلًا هو المفضَّل إذا كانت المتنبئات الإضافية لا تضيف إلا قيمة عملية ضئيلة.</p></div>

<h2>13. R² المعدَّل ليس مثاليًا</h2>
<p>مع أن R² المعدَّل يحسّن على R² العادي، فهو ليس مقياسًا كاملًا لجودة النموذج. فهو لا يقيّم مباشرةً:</p>
<ul class="bullets">
<li>التنبؤ ببيانات جديدة؛</li>
<li>صحة الافتراضات؛</li>
<li>التفسير السببي؛</li>
<li>صحة النموذج.</li>
</ul>
<p>وتبقى أدوات التشخيص الأخرى مهمة.</p>

<h2>14. R² المعدَّل والتنبؤ</h2>
<p>تدل قيم R² المعدَّل الأعلى في الغالب على نماذج أحسن ملاءمة، لكنها لا تضمن أداءً تنبؤيًا أفضل على بيانات مستقبلية. ولتقييم القدرة التنبؤية الحقيقية نحتاج إلى أساليب التحقق.</p>

<h2>15. R² المعدَّل مقابل R²</h2>
<div class="table-wrap"><table>
<thead><tr><th scope="col">الخاصية</th><th scope="col">R²</th><th scope="col">R² المعدَّل</th></tr></thead>
<tbody>
<tr><td>يقيس التباين المفسَّر</td><td>نعم</td><td>نعم</td></tr>
<tr><td>يعاقب التعقيد</td><td>لا</td><td>نعم</td></tr>
<tr><td>يمكن أن يتناقص عند إضافة متنبئات</td><td>لا</td><td>نعم</td></tr>
<tr><td>مفيد لمقارنة النماذج</td><td>محدود</td><td>أفضل</td></tr>
</tbody></table></div>

<h2>16. الصورة الكبرى</h2>
<p>يقدّم R² ملخصًا مفيدًا للتباين المفسَّر، لكنه قد يشجّع على تعقيد غير ضروري في النموذج. ويعالج R² المعدَّل ذلك بالموازنة بين الملاءمة وعدد المتنبئات، مما يجعله أداة قيّمة لمقارنة نماذج الانحدار المتنافسة وتقييم هل تحسّن المتغيرات الإضافية الأداء فعلًا.</p>
<div class="concept-box"><strong>الرسالة الأساسية:</strong><p>يقيس R² المعدَّل التباين المفسَّر مع مراعاة تعقيد النموذج. وهو يساعد المحللين على الحكم هل تقدّم المتنبئات الإضافية تحسينًا ذا معنى أم أنها تزيد حجم النموذج فحسب.</p></div>

<h2>17. ما التالي؟</h2>
<p>حتى R² المعدَّل قد يفضّل أحيانًا نماذج تلائم البيانات الحالية ملاءمة مفرطة. وهذا يقود إلى أحد أهم التحديات في النمذجة الإحصائية: فرط الملاءمة. ويتناول الدرس التالي فرط الملاءمة ويشرح لماذا قد تؤدي نماذج تبدو ممتازة على بيانات التدريب أداءً ضعيفًا على مشاهدات جديدة.</p>

<div class="summary-box">
<h2>خلاصات الدرس</h2>
<ul class="bullets">
<li>يراعي R² المعدَّل الملاءمة وتعقيد النموذج معًا؛</li>
<li>يعاقب إدخال متنبئات غير ضرورية؛</li>
<li>بخلاف R² العادي، يمكن أن يتناقص عند إضافة متغيرات؛</li>
<li>يفيد في مقارنة نماذج تختلف في عدد متنبئاتها؛</li>
<li>تدل قيمه الأعلى عمومًا على توازن أفضل بين الملاءمة والتعقيد؛</li>
<li>يدعم النمذجة المقتصدة؛</li>
<li>يحسّن على R² العادي لكنه لا يغني عن أدوات التشخيص الأخرى؛</li>
<li>ينبغي أن يجمع تقييم النموذج بين R² المعدَّل وأدوات تقييم أوسع.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/modeling/model-fit-comparison/r-squared/" hreflang="en" lang="en" dir="ltr">← Previous: R-Squared (English)</a>
<a class="btn" href="/modeling/model-fit-comparison/overfitting/" hreflang="en" lang="en" dir="ltr">Next: Overfitting (English) →</a>
</div>
</div></section>
