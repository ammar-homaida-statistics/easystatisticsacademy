---
layout: default
title: "ويلش مقابل التباين المشترك: محاكاة مونت كارلو"
description: "مختبر عربي بمحاكاة مونت كارلو قابلة للتكرار يبيّن أثر عدم تساوي التباينات وحجمي العيّنتين في معدل الخطأ من النوع الأول لاختباري t لويلش وذي التباين المشترك."
permalink: /ar/inference/classical-tests/welch-pooled-monte-carlo/
lang: ar
sidebar: false
learning_resource: true
translation_pair: welch-pooled-monte-carlo
math: true
---
<section class="hero hero-section"><div class="hero-card">
<h1>اختبارا <span dir="ltr" style="white-space:nowrap">t</span> لويلش وذي التباين المشترك: محاكاة مونت كارلو</h1>
      <p><a href="/inference/classical-tests/welch-pooled-monte-carlo/" lang="en" dir="ltr">English version</a></p>
{% include lab-noscript.html %}
      <p class="lead">افحص كيف يؤثر عدم تساوي حجمي العيّنتين وتبايني المجتمعين في معدلات الرفض لاختباري <span dir="ltr" style="white-space:nowrap">t</span> لعينتين مستقلتين: ويلش وذي التباين المشترك.</p>
<p><a href="/ar/inference/classical-tests/two-sample-t-test-independent/">اقرأ درس اختبار <span dir="ltr" style="white-space:nowrap">t</span> لعينتين مستقلتين</a>.</p>
</div></section>
<section class="section"><div class="content-narrow">
<h2>التجربة الإحصائية</h2>
<p>نولّد <strong>مشاهدات طبيعية مستقلة</strong> من مجتمعين بانحرافين معياريين مختارين \(\sigma_1\) و\(\sigma_2\). في محاكاة الفرضية الصفرية متوسطا المجتمعين صفر. وفي محاكاة الفرضية البديلة متوسط المجتمع 1 هو الأثر المختار \(\Delta\)، ومتوسط المجتمع 2 صفر. يطبّق كل تكرار اختباري <span dir="ltr" style="white-space:nowrap">t</span> ثنائيي الطرف لويلش وللتباين المشترك عند <span dir="ltr" style="white-space:nowrap"><strong>α = 0.05</strong></span>.</p>
<p><strong>الخطأ المقدَّر من النوع الأول:</strong> نسبة رفض فرضية صفرية صحيحة (عندما \(\Delta=0\)). <strong>احتمال الرفض المقدَّر عند الفرضية البديلة:</strong> نسبة الرفض عندما يكون فرق المتوسطين هو الأثر المختار. إذا كان الأثر صفرًا تتطابق الكميتان، وإلا فالثانية هي القوة المقدَّرة لهذه البديلة المحددة.</p>
<h2>إعداد المحاكاة</h2>
<section id="esa-t89-simulation" data-locale="ar" class="concept-box" aria-labelledby="esa-sim-heading">
<h3 id="esa-sim-heading">تجربة مونت كارلو تفاعلية قابلة للتكرار</h3>
<p>مجتمعان طبيعيان · عيّنتان مستقلتان · اختباران ثنائيا الطرف · <span dir="ltr" style="white-space:nowrap">α = 0.05</span>. تُستخدم العيّنات العشوائية نفسها مع إزاحة المتوسط ودونها حتى تكون المقارنة عادلة.</p>
<div class="esa-sim-grid">
<div><label for="esa-sim-n1">حجم العيّنة <span dir="ltr" style="white-space:nowrap">A</span> (5–100)</label><input id="esa-sim-n1" type="number" dir="ltr" min="5" max="100" step="1" value="12" aria-describedby="esa-sim-status"></div>
<div><label for="esa-sim-n2">حجم العيّنة <span dir="ltr" style="white-space:nowrap">B</span> (5–100)</label><input id="esa-sim-n2" type="number" dir="ltr" min="5" max="100" step="1" value="30" aria-describedby="esa-sim-status"></div>
<div><label for="esa-sim-sd1">الانحراف المعياري للمجتمع <span dir="ltr" style="white-space:nowrap">A</span> (0.2–5)</label><input id="esa-sim-sd1" type="number" dir="ltr" min="0.2" max="5" step="any" value="1" aria-describedby="esa-sim-status"></div>
<div><label for="esa-sim-sd2">الانحراف المعياري للمجتمع <span dir="ltr" style="white-space:nowrap">B</span> (0.2–5)</label><input id="esa-sim-sd2" type="number" dir="ltr" min="0.2" max="5" step="any" value="2" aria-describedby="esa-sim-status"></div>
<div><label for="esa-sim-effect">فرق المتوسطين في البديلة <span dir="ltr" style="white-space:nowrap">Δ</span> (من <span dir="ltr" style="white-space:nowrap">−3</span> إلى 3)</label><input id="esa-sim-effect" type="number" dir="ltr" min="-3" max="3" step="any" value="1" aria-describedby="esa-sim-status"></div>
<div><label for="esa-sim-reps">عدد تكرارات مونت كارلو (100–1200)</label><input id="esa-sim-reps" type="number" dir="ltr" min="100" max="1200" step="1" value="300" aria-describedby="esa-sim-status"></div>
<div><label for="esa-sim-seed">البذرة العشوائية (1–2147483647)</label><input id="esa-sim-seed" type="number" dir="ltr" min="1" max="2147483647" step="1" value="2026" aria-describedby="esa-sim-status"></div>
</div>
<div class="esa-sim-actions"><button class="btn" id="esa-sim-run" type="button">شغّل المحاكاة</button><button class="btn btn-outline" id="esa-sim-reset" type="button">استعادة المثال</button></div>
<p id="esa-sim-status" role="status" aria-live="polite"></p>
<section id="esa-sim-results" aria-live="polite" aria-atomic="true">
<h3>معدلات الرفض المقدَّرة</h3>
<div class="table-wrap"><table><caption>معدل الرفض في المحاكاة وخطؤه المعياري وعدد حالات الرفض</caption>
<thead><tr><th scope="col">شرط توليد البيانات</th><th scope="col">ويلش</th><th scope="col">التباين المشترك</th></tr></thead>
<tbody><tr><th scope="row">الفرضية الصفرية صحيحة (الخطأ من النوع الأول)</th><td><output id="esa-sim-nullWelch"><span dir="ltr" style="white-space:nowrap">—</span></output></td><td><output id="esa-sim-nullPooled"><span dir="ltr" style="white-space:nowrap">—</span></output></td></tr>
<tr><th scope="row">البديلة المحددة (احتمال الرفض)</th><td><output id="esa-sim-altWelch"><span dir="ltr" style="white-space:nowrap">—</span></output></td><td><output id="esa-sim-altPooled"><span dir="ltr" style="white-space:nowrap">—</span></output></td></tr></tbody></table></div>
<svg dir="ltr" id="esa-sim-chart" viewBox="0 0 610 190" role="img" aria-label="نسب الرفض في المحاكاة لاختباري ويلش والتباين المشترك" style="display:block;width:100%;height:auto;max-width:100%"></svg>
<p class="muted-mini">الخط المتقطع: مستوى الاختبار الاسمي 5%. كل خطأ معياري معروض للمحاكاة هو \(\sqrt{\hat p(1-\hat p)/B}\) بالنقاط المئوية، حيث \(B\) عدد التكرارات. وهو يقيس تقلب المحاكاة فقط، لا عدم اليقين الناتج عن المعاينة في المشاهدات الأصلية.</p>
</section>
</section>
<h2>كيف تفسر هذه النتائج؟</h2>
<p>عند صحة الفرضية الصفرية ترفض كل طريقة مثاليًا في نحو 5% من العيّنات المتكررة. وتُتوقع تقلبات في المحاكاة، خاصة مع عدد قليل من التكرارات. وعند عدم تساوي تبايني المجتمعين قد يرتفع معدل الخطأ من النوع الأول للاختبار ذي التباين المشترك أو ينخفض، خاصة إذا اختلف حجما العيّنتين أيضًا. يتجنب اختبار ويلش افتراض تساوي التباينين، لكنه يبقى معتمدًا على تصميم المعاينة وعلى تقريب توزيعي مناسب. واحتمال الرفض عند البديلة ليس مقياسًا لحجم الأثر.</p>
<p>كرّر التجربة بتباينين متساويين، ثم بتباينين مختلفين مع عيّنتين متساويتين في الحجم ومختلفتين؛ وأبقِ البذرة نفسها حتى تكون المقارنات قابلة للتكرار. ولا تدّعِ أن تشغيلًا قصيرًا واحدًا للمحاكاة يثبت ترتيبًا عامًا للاختبارين.</p>
<p><a href="/ar/inference/classical-tests/two-sample-t-test-independent/">العودة إلى المقارنة بين ويلش والتباين المشترك</a></p>
</div></section>
<style>
/* Hidden MathML copy for screen readers: keep it from widening the page on phones. */
#main-content mjx-assistive-mml{width:1px!important;height:1px!important;overflow:hidden!important}
#esa-t89-simulation{box-sizing:border-box;min-width:0;max-width:100%;overflow-wrap:anywhere}
#esa-t89-simulation .esa-sim-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:14px 0}
#esa-t89-simulation label{display:block;font-weight:650;margin-bottom:6px}
#esa-t89-simulation input{display:block;box-sizing:border-box;width:100%;min-width:0;max-width:100%;padding:9px;font:inherit;border:1px solid var(--border);border-radius:8px;background:var(--surface);color:var(--text)}
#esa-t89-simulation .esa-sim-actions{display:flex;flex-wrap:wrap;gap:10px}
#esa-t89-simulation .table-wrap{display:block;max-width:100%;overflow-x:auto}
#esa-t89-simulation :is(button,input):focus-visible{outline:2px solid #0f766e;outline-offset:2px}
#esa-t89-simulation [hidden]{display:none!important}
@media(max-width:650px){#esa-t89-simulation .esa-sim-grid{grid-template-columns:minmax(0,1fr)}}
</style>
<script defer src="/js/welch-two-sample-explorer.js"></script>
<script defer src="/js/pooled-two-sample-comparison.js"></script>
<script defer src="/js/welch-pooled-monte-carlo.js"></script>
