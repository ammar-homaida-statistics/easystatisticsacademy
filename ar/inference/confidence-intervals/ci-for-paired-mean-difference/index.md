---
layout: default
title: فترة الثقة لمتوسط الفروق الزوجية
description: "شرح عربي لفترة الثقة لمتوسط الفروق في البيانات الزوجية: تحويل الأزواج إلى فروق، والخطأ المعياري، وفترة t، ومثالان محسوبان، ولماذا يرفع الاقتران الدقة، مع مختبرين."
permalink: /ar/inference/confidence-intervals/ci-for-paired-mean-difference/
lang: ar
sidebar: false
math: true
learning_resource: true
translation_pair: ci-for-paired-mean-difference
---
<section class="hero hero-section"><div class="hero-card">
<div class="badge-row"><span class="badge">الاستدلال</span><span class="badge">فترات الثقة</span><span class="badge">البيانات الزوجية</span></div>
<h1>فترة الثقة لمتوسط الفروق الزوجية</h1>
{% include lab-noscript.html %}
<p class="lead">ليست كل المقارنات بين مجموعتين مستقلتين.</p>
<p class="lead">تجمع دراسات كثيرة مشاهدات زوجية تنتمي فيها القياسات بعضها إلى بعض بطبيعتها؛ وعندها يركّز الاستدلال على الفروق داخل الأزواج لا على مقارنة مجموعتين منفصلتين.</p>
<p><a href="/inference/confidence-intervals/ci-for-paired-mean-difference/" lang="en" dir="ltr">English version</a> · <a href="/ar/inference/confidence-intervals/width-and-precision-what-controls/">الدرس التالي: عرض فترة الثقة ودقتها</a></p>
</div></section>
<section><div class="content-narrow">

<section class="concept-box" id="esa-paired-ci-lab" data-locale="ar" aria-labelledby="esa-pci-heading" style="min-width:0;overflow-wrap:anywhere">
<h2 id="esa-pci-heading">مختبر تفاعلي لفترة الثقة لمتوسط الفروق الزوجية</h2>
<p>أدخل متوسط <strong>الفروق داخل الأزواج</strong> (بعد − قبل) وانحرافها المعياري، لا الانحرافين المعياريين لعيّنتين مستقلتين. ويجب أن يتكوّن كل زوج من الفرد نفسه أو من وحدتين متطابقتين.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,175px),1fr));gap:12px">
<label for="esa-pci-mean">متوسط الفروق الزوجية <input id="esa-pci-mean" aria-describedby="esa-pci-error" type="number" step="any" value="4.2" dir="ltr" style="width:100%"></label>
<label for="esa-pci-sd">الانحراف المعياري للفروق <input id="esa-pci-sd" aria-describedby="esa-pci-error" type="number" min="0" step="any" value="3" dir="ltr" style="width:100%"></label>
<label for="esa-pci-n">عدد الأزواج المكتملة <input id="esa-pci-n" aria-describedby="esa-pci-error" type="number" min="2" max="1000000" step="1" value="10" dir="ltr" style="width:100%"></label>
<label for="esa-pci-level">مستوى الثقة<select id="esa-pci-level" aria-describedby="esa-pci-error" style="width:100%"><option value="90">90%</option><option value="95" selected>95%</option><option value="99">99%</option></select></label></div>
<p id="esa-pci-error" role="alert" hidden></p><div id="esa-pci-results" aria-live="polite">
<p>درجات الحرية: <output id="esa-pci-df" dir="ltr">—</output>؛ الخطأ المعياري: <output id="esa-pci-se" dir="ltr">—</output>؛ قيمة t الحرجة: <output id="esa-pci-critical" dir="ltr">—</output>؛ هامش الخطأ: <output id="esa-pci-margin" dir="ltr">—</output>.</p>
<p><strong>فترة الثقة لمتوسط الفروق داخل الأزواج:</strong> <span dir="ltr">[<output id="esa-pci-lower">—</output>, <output id="esa-pci-upper">—</output>]</span></p>
<p id="esa-pci-zero"></p></div>
<svg id="esa-pci-chart" viewBox="0 0 630 135" role="img" style="width:100%;height:auto;display:block;direction:ltr" aria-label="فترة t لمتوسط الفروق الزوجية مع الصفر مرجعًا"></svg>
<button class="btn btn-outline" id="esa-pci-reset" type="button">إعادة المثال</button>
<p class="muted-mini">الافتراضات: أزواج مستقلة بعضها عن بعض، وتوزيع طبيعي تقريبًا للفروق داخل الأزواج، ولا سيما عندما يكون n صغيرًا؛ ومع n أكبر قد يصلح تقريب مبرهنة النهاية المركزية. والانحراف المعياري الصفري للعيّنة يعطي تقديرًا متحللًا للتباين ولا تدعمه حسابات t هذه. ولا تعني فترة الثقة أن للمتوسط الثابت في المجتمع الاحتمالَ المذكور للوقوع داخل هذه الفترة بعينها. وعند القيم الافتراضية <span dir="ltr">(4.2, 3, 10, 95%)</span> تكون الفترة <span dir="ltr">[2.05393, 6.34607]</span>، وهو ما يطابق <code dir="ltr">scipy.stats.t</code>.</p>
</section>
<script defer src="/js/paired-mean-ci-explorer.js"></script>

<h2>1. ما البيانات الزوجية؟</h2>
<p>تنشأ البيانات الزوجية عندما ترتبط المشاهدات بطبيعتها، مثل:</p>
<ul class="bullets">
<li>قياسات قبل العلاج وبعده؛</li>
<li>الوزن قبل برنامج غذائي وبعده؛</li>
<li>ضغط الدم قبل الدواء وبعده؛</li>
<li>توأمان متطابقان يتلقى كلٌّ منهما معالجة مختلفة.</li>
</ul>
<p>يمثّل كل زوج قياسين مرتبطين بالفرد نفسه أو بوحدتين متطابقتين.</p>

<h2>2. لماذا تفشل طرائق العيّنات المستقلة؟</h2>
<p>المشاهدات الزوجية ليست مستقلة؛ فقياسات الشخص نفسه مترابطة عادةً. ومعاملة البيانات الزوجية كأنها مستقلة تتجاهل هذا الارتباط وقد تعطي تقديرًا خاطئًا لعدم اليقين.</p>
<div class="concept-box"><strong>الفكرة الأساسية:</strong><p>وحدة التحليل هي الزوج، لا القياسات الفردية.</p></div>

<h2>3. الاستراتيجية الرئيسية</h2>
<p>بدل تحليل المتغيرين كلٍّ على حدة نحوّل كل زوج إلى فرق واحد:</p>
<div dir="ltr">\[d_i=\text{after}_i-\text{before}_i\]</div>
<p>ثم يجري التحليل على هذه الفروق. ويجب تثبيت اتجاه الطرح (بعد − قبل هنا) قبل التحليل والإبلاغ عنه، لأن عكسه يعكس إشارة الفترة.</p>

<h2>4. المعلمة والمقدِّر</h2>
<p>المعلمة المطلوبة هي متوسط الفروق في المجتمع، أي متوسط التغير عبر جميع الأزواج، ومقدِّرها متوسط الفروق المشاهدة:</p>
<div dir="ltr">\[\mu_d=\operatorname{E}(D),\qquad \bar d=\frac{1}{n}\sum_{i=1}^{n}d_i\]</div>

<h2>5. مثال بيانات</h2>
<p>لنفترض أن خمسة أشخاص شاركوا في برنامج لياقة:</p>
<div class="table-wrap"><table>
<caption>القياسات قبل البرنامج وبعده مع الفروق</caption>
<thead><tr><th scope="col">الشخص</th><th scope="col">قبل</th><th scope="col">بعد</th><th scope="col">الفرق</th></tr></thead>
<tbody>
<tr><td>1</td><td>180</td><td>172</td><td dir="ltr">-8</td></tr>
<tr><td>2</td><td>165</td><td>160</td><td dir="ltr">-5</td></tr>
<tr><td>3</td><td>190</td><td>182</td><td dir="ltr">-8</td></tr>
<tr><td>4</td><td>175</td><td>169</td><td dir="ltr">-6</td></tr>
<tr><td>5</td><td>200</td><td>191</td><td dir="ltr">-9</td></tr>
</tbody></table></div>
<p>تُبنى الفترة من الفروق <span dir="ltr">-8, -5, -8, -6, -9</span> وحدها. ومنها: <span dir="ltr">d̄ = -7.2</span>، و<span dir="ltr">s_d ≈ 1.6432</span>، والخطأ المعياري نحو <span dir="ltr">0.7348</span>، و<span dir="ltr">t<sub>0.975, 4</sub> ≈ 2.7764</span>؛ فتكون فترة الثقة 95% نحو <span dir="ltr">(-9.24, -5.16)</span>. ومع خمسة أزواج فقط يعتمد هذا الحساب اعتمادًا كبيرًا على افتراض طبيعية الفروق.</p>

<h2>6. الخطأ المعياري وصيغة الفترة</h2>
<p>بعد حساب الفروق تصبح المسألة مسألة متوسط عيّنة واحدة. الخطأ المعياري المقدَّر:</p>
<div dir="ltr">\[\widehat{\operatorname{SE}}(\bar d)=\frac{s_d}{\sqrt n}\]</div>
<p>حيث \(s_d\) الانحراف المعياري للفروق، وn عدد الأزواج. ولأن تباين المجتمع مجهول عادةً نستخدم فترة t بدرجات حرية \(\nu=n-1\):</p>
<div dir="ltr">\[\bar d\pm t_{1-\alpha/2,\,n-1}\frac{s_d}{\sqrt n}\]</div>
<p>وn هنا عدد الأزواج لا عدد القياسات الكلي.</p>

<h2>7. مثال محسوب من إحصاءات ملخّصة</h2>
<p>هذا المثال منفصل عن جدول الأشخاص الخمسة. لنفترض أن دراسة أعطت: متوسط الفروق <span dir="ltr">-4.5</span>، والانحراف المعياري للفروق 8، وعدد الأزواج 36، ومستوى الثقة 95%.</p>
<h3>الخطوة 1: الخطأ المعياري</h3>
<div dir="ltr">\[\widehat{\operatorname{SE}}=\frac{8}{\sqrt{36}}=\frac{8}{6}\approx1.3333\]</div>
<h3>الخطوة 2: القيمة الحرجة</h3>
<p>درجات الحرية <span dir="ltr">ν = 36 − 1 = 35</span>، والقيمة الحرجة لـ 95% هي <span dir="ltr">t* ≈ 2.0301</span>.</p>
<h3>الخطوة 3: هامش الخطأ</h3>
<div dir="ltr">\[\text{ME}\approx2.0301\times1.3333\approx2.71\]</div>
<h3>الخطوة 4: بناء الفترة</h3>
<div dir="ltr">\[-4.5\pm2.71\approx(-7.21,\,-1.79)\]</div>

<h2>8. تفسير الفترة</h2>
<p>القيم المعقولة لمتوسط التغير في المجتمع تقع تقريبًا بين <span dir="ltr">-7.21</span> و<span dir="ltr">-1.79</span>. والقيم السالبة تعني أن القياس ينخفض في المتوسط من «قبل» إلى «بعد». لكن تصميم قبل/بعد دون مجموعة ضابطة لا يكفي وحده لنسبة هذا التغير إلى المعالجة؛ فقد يعود جزء منه إلى الزمن أو إلى الانحدار نحو المتوسط أو إلى أثر القياس المتكرر.</p>
<p>لنفترض مثلًا أن دراسة لا تقبل إلا المرضى الذين تبلغ قراءة ضغط الدم الأولى لديهم 140 أو أكثر، من مجتمع متوسطه 130 (بانحراف معياري 12 بين المرضى و8 بين قراءات المريض نفسه). من دون أي علاج تكون القراءة الثانية أقل بمقدار 5.7 في المتوسط، وتستبعد فترة 95% الصفر في 88% من الدراسات التي تضم 36 مريضًا.</p>

<h2>9. أهمية الصفر</h2>
<p>متوسط فروق يساوي الصفر يعني عدم وجود تغير في المتوسط.</p>
<ul class="bullets">
<li>الفترة <span dir="ltr">(-7.21, -1.79)</span> لا تحتوي الصفر، فالبيانات توحي بوجود تغير حقيقي في المتوسط، ويرفض اختبار t الزوجي ثنائي الطرف المقابل فرضية الصفر عند α = 0.05.</li>
<li>لو كانت الفترة <span dir="ltr">(-3, 2)</span> لبقي «عدم التغير» احتمالًا معقولًا؛ وهذا لا يثبت أن التغير صفر.</li>
</ul>

<h2>10. مزايا الاقتران</h2>
<p>كثيرًا ما يقلّل الاقتران التباين لأن كل فرد يكون ضابطًا لنفسه، فيعطي أخطاء معيارية أصغر وفترات أضيق ودقة أكبر. والسبب رياضي: إذا كان للقياسين انحرافان معياريان \(\sigma_A,\sigma_B\) وارتباط \(\rho\) داخل الزوج فإن:</p>
<div dir="ltr">\[\operatorname{Var}(A-B)=\sigma_A^2+\sigma_B^2-2\rho\,\sigma_A\sigma_B\]</div>
<p>فالارتباط الموجب يقلّل تباين الفروق، والارتباط السالب يزيده؛ أي أن الاقتران لا يحسّن الدقة دائمًا.</p>

<section class="concept-box" id="esa-ci-design-explorer" aria-labelledby="esa-ci-design-heading">
<h2 id="esa-ci-design-heading">استكشف الخطأ المعياري الزوجي مقابل المستقل</h2>
<p>قارن الخطأ المعياري للفرق بين متوسطي عيّنتين مستقلتين (n مشاهدة لكل مجموعة) بالخطأ المعياري لمتوسط n فرقًا زوجيًا. للقياسين الانحرافان المعياريان أنفسهم في الحالتين، ولا يتغير إلا ارتباط الاقتران.</p>
<div class="esa-ci-design-fields">
<div><label for="esa-ci-sigma-a"><strong>الانحراف المعياري للقياس A</strong></label><input id="esa-ci-sigma-a" type="number" min="0.01" max="100000" step="any" value="10" dir="ltr"></div>
<div><label for="esa-ci-sigma-b"><strong>الانحراف المعياري للقياس B</strong></label><input id="esa-ci-sigma-b" type="number" min="0.01" max="100000" step="any" value="10" dir="ltr"></div>
<div><label for="esa-ci-n"><strong>عدد الأزواج / المشاهدات في كل مجموعة</strong></label><input id="esa-ci-n" type="number" min="2" max="10000" step="1" value="25" dir="ltr"></div>
<div><label for="esa-ci-rho"><strong>الارتباط داخل الزوج (ρ): <output id="esa-ci-rho-value" for="esa-ci-rho" dir="ltr">0.70</output></strong></label><input id="esa-ci-rho" type="range" min="-0.9" max="0.9" step="0.1" value="0.7" dir="ltr"></div>
</div>
<p id="esa-ci-design-error" role="alert" hidden></p>
<div class="esa-ci-design-results" role="status" aria-live="polite">
<p><strong>الخطأ المعياري للمجموعتين المستقلتين:</strong> <output id="esa-ci-independent-se" dir="ltr">2.8284</output></p>
<p><strong>الخطأ المعياري للفروق الزوجية:</strong> <output id="esa-ci-paired-se" dir="ltr">1.5492</output></p>
<p><strong>النسبة (زوجي / مستقل):</strong> <output id="esa-ci-se-ratio" dir="ltr">0.5477</output></p>
<p id="esa-ci-design-interpretation">الارتباط الموجب داخل الزوج يقلّل الخطأ المعياري الزوجي.</p>
</div>
<button class="btn btn-outline" id="esa-ci-design-reset" type="button">إعادة المثال</button>
<p class="muted-mini">هذه أمثلة توضيحية للأخطاء المعيارية، لا فترات t كاملة. تفترض الحالة المستقلة الاستقلال داخل المجموعتين وبينهما، وتفترض الحالة الزوجية استقلال الأزواج وقياسات متطابقة ذات معنى وارتباطًا مشتركًا داخل الأزواج. ويعتمد عرض الفترة الفعلي أيضًا على القيم الحرجة ودرجات الحرية (<span dir="ltr">n − 1</span> للتصميم الزوجي مقابل نحو <span dir="ltr">2n − 2</span> للمستقل).</p>
</section>
<style>
#esa-ci-design-explorer{min-width:0;max-width:100%;overflow-wrap:anywhere}
#esa-ci-design-explorer .esa-ci-design-fields{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:14px}
#esa-ci-design-explorer label{display:block;margin-bottom:7px}
#esa-ci-design-explorer input{display:block;box-sizing:border-box;width:100%;max-width:100%;min-width:0;padding:9px;margin:0}
#esa-ci-design-explorer input[type="range"]{padding:0;cursor:pointer}
#esa-ci-design-explorer .esa-ci-design-results p{margin:6px 0}
#esa-ci-design-explorer #esa-ci-design-error{color:#b42318}
#esa-ci-design-explorer [hidden]{display:none!important}
</style>
<script>
(function(){"use strict";
const root=document.getElementById("esa-ci-design-explorer");if(!root)return;
const f=id=>root.querySelector("#"+id),A=f("esa-ci-sigma-a"),B=f("esa-ci-sigma-b"),N=f("esa-ci-n"),R=f("esa-ci-rho"),err=f("esa-ci-design-error");
const outs=["esa-ci-independent-se","esa-ci-paired-se","esa-ci-se-ratio"].map(f),msg=f("esa-ci-design-interpretation");
function update(){
const a=Number(A.value),b=Number(B.value),m=Number(N.value),c=Number(R.value);f("esa-ci-rho-value").textContent=c.toFixed(2);
const ok=A.value.trim()!==""&&B.value.trim()!==""&&N.value.trim()!==""&&Number.isFinite(a)&&a>0&&a<=100000&&Number.isFinite(b)&&b>0&&b<=100000&&Number.isInteger(m)&&m>=2&&m<=10000&&c>=-1&&c<=1;
if(!ok){err.textContent="أدخل انحرافين معياريين موجبين لا يتجاوزان 100,000 وحجم عيّنة صحيحًا من 2 إلى 10,000.";err.hidden=false;outs.forEach(o=>o.textContent="—");msg.textContent="صحّح المدخلات لعرض الأخطاء المعيارية.";return;}
err.hidden=true;err.textContent="";
const si=Math.sqrt((a*a+b*b)/m),sp=Math.sqrt(Math.max(0,a*a+b*b-2*c*a*b)/m);
outs[0].textContent=si.toFixed(4);outs[1].textContent=sp.toFixed(4);outs[2].textContent=(sp/si).toFixed(4);
msg.textContent=c>1e-6?"الارتباط الموجب داخل الزوج يقلّل الخطأ المعياري الزوجي.":c<-1e-6?"الارتباط السالب داخل الزوج يزيد الخطأ المعياري الزوجي.":"عند ارتباط صفري يتساوى الخطأان المعياريان في ظل هذه الافتراضات.";}
[A,B,N,R].forEach(x=>x.addEventListener("input",update));
f("esa-ci-design-reset").addEventListener("click",()=>{A.value="10";B.value="10";N.value="25";R.value="0.7";update();});
update();})();
</script>

<h2>11. شروط الفترة</h2>
<ul class="bullets">
<li>الأزواج مختارة عشوائيًا أو موزّعة عشوائيًا؛</li>
<li>الفروق مستقلة من زوج إلى آخر؛</li>
<li>توزيع الفروق طبيعي تقريبًا، أو حجم العيّنة كبير بما يكفي لمبرهنة النهاية المركزية.</li>
</ul>
<p>لاحظ أننا نفحص الافتراضات على <strong>الفروق</strong> لا على القياسات الأصلية.</p>

<h2>12. التصميم المستقل مقابل الزوجي</h2>
<div class="table-wrap"><table>
<caption>ما يحلله التصميم المستقل والتصميم الزوجي</caption>
<thead><tr><th scope="col">التصميم</th><th scope="col">ما يُحلَّل</th></tr></thead>
<tbody>
<tr><td>عيّنتان مستقلتان</td><td>الفرق بين متوسطي المجموعتين</td></tr>
<tr><td>عيّنات زوجية</td><td>متوسط الفروق داخل الأزواج</td></tr>
</tbody></table></div>
<p>تختلف الصيغ لأن تصاميم الدراسة مختلفة، ويُختار التحليل وفق طريقة جمع البيانات لا وفق النتيجة المرغوبة.</p>
<div class="concept-box"><strong>الرسالة الأساسية:</strong><p>في البيانات الزوجية يجري الاستدلال على الفروق داخل الأزواج؛ وفترة الثقة الزوجية ليست سوى فترة t لعيّنة واحدة مطبَّقة على تلك الفروق.</p></div>

<h2>13. ماذا بعد؟</h2>
<p>رأينا عدة صيغ لفترات الثقة. ويبقى سؤال طبيعي: لماذا تكون بعض الفترات واسعة وأخرى ضيقة؟ يدرس الدرس التالي العوامل التي تتحكم في عرض فترة الثقة ودقتها.</p>

<div class="summary-box">
<h2>خلاصة الدرس</h2>
<ul class="bullets">
<li>المشاهدات الزوجية قياسات مرتبطة بطبيعتها.</li>
<li>يركّز الاستدلال على الفروق داخل الأزواج.</li>
<li>المعلمة المطلوبة \(\mu_d\)، ومقدِّرها \(\bar d\).</li>
<li>صيغة الفترة: \(\bar d\pm t^{*}\,\widehat{\operatorname{SE}}\) بدرجات حرية \(n-1\).</li>
<li>الصفر يمثّل عدم وجود تغير في المتوسط.</li>
<li>الاقتران يحسّن الدقة عندما يكون الارتباط داخل الأزواج موجبًا.</li>
<li>تصميم قبل/بعد دون مجموعة ضابطة لا يثبت السببية وحده.</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/ar/inference/confidence-intervals/ci-for-difference-of-proportions/">→ السابق: فترة الثقة للفرق بين نسبتين</a>
<a class="btn" href="/ar/inference/confidence-intervals/width-and-precision-what-controls/">التالي: عرض فترة الثقة ودقتها ←</a>
</div>
</div></section>
