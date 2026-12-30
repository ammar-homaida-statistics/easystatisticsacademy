"""Batch #142: corrected statements in six lessons (EN + AR), Arabic Study Design unit with the bilingual Simpson lab, Code Lab group 7
(simulation), self-check questions for two Probability units and the size of every image. Closed forms are recomputed here with the
standard library; quantiles of t and chi-square come from SciPy 1.18.1; the exercise outputs come from R 4.3.3 and NumPy 2.5.3."""
import html
import json
import math
import random
import re
import struct
import subprocess
import unittest
from statistics import NormalDist
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums
from test_batch140_math import main

W="/inference/power-sample-size/";H="/inference/hypothesis-testing/";SD="/applied-statistics/study-design/"
UNIT=[SD]+[SD+s+"/" for s in ("experimental-vs-observational","common-designs","sampling-representativeness","bias-confounding","design-and-conclusions")]
CL="/code-lab/intermediate/simulation/";LABS=("random-seeds","interval-coverage","monte-carlo-error")
QUIZ={"/probability/conditional/":("esa-cond-check","bcabca"),"/probability/sampling-distributions/":("esa-samp-check","bacabc")}
phi=NormalDist().cdf

class Corrections(unittest.TestCase):
    CASES=[(W+"sample-size-for-mean/",("Rounding down could","accurate within a desired"),("n = 96 gives 4.0008","average margin with n = 97 is 4.02","about 48% of samples","110 observations","in about 56% of samples"),("لا يحقق الثقة",),("4.0008","هو 4.02","نحو 48%","110 مشاهدات","نحو 56%")),
        (W+"sample-size-for-proportion/",("grows roughly with","Small gains in precision"),("a ratio of about 74","alone would give 100","four times as large"),("يكبر الحجم المطلوب تقريبًا بنسبة","فالمكاسب الصغيرة"),("تقارب 74","وحده يعطي 100","أربعة أضعاف")),
        (W+"underpowered-studies/",("perfectly designed","Did the study have enough power","Without that information"),("still contain effects that would matter","only repeats the p-value","about 50%"),("هل كانت للدراسة قوة كافية","تصميمًا جيدًا وتُنفَّذ"),("هل ما زالت فترة الثقة","تكرار القيمة الاحتمالية","تقارب 50%")),
        (H+"ci-and-test-connection/",("works for many common",),("exact when the interval is built by inverting the same test","0.088 to 0.232","z = 2.00","When the interval comes from the same test"),(),("0.088 إلى 0.232","z = 2.00","عندما تأتي الفترة من الاختبار نفسه")),
        (H+"one-sided-vs-two-sided/",("observations provide",),("Only an unusually large sample mean","Only an unusually small sample mean"),("المشاهدات الكبيرة على نحو","المشاهدات الصغيرة على نحو"),("متوسط عيّنة كبير","متوسط عيّنة صغير"))]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for p,b,g in (("",bad,good),("/ar",abad,agood)):
                t=text(page(p+u));[self.assertNotIn(x,t,p+u) for x in b];[self.assertIn(x,t,p+u) for x in g];balanced(self,page(p+u),p+u)
        u="/probability/conditional/law-of-total-probability/";t=text(page(u));self.assertNotIn("Add across branches",t);self.assertIn("Multiply along branches. Add across paths.",t);balanced(self,page(u),u)
    def test_known_sigma(self):
        self.assertEqual(f"{1.96*20/math.sqrt(96):.4f}","4.0008");self.assertLess(1.96*20/math.sqrt(97),4)
    def test_estimated_sigma(self):
        c4=lambda n:math.sqrt(2/(n-1))*math.exp(math.lgamma(n/2)-math.lgamma((n-1)/2))
        t96,t109=1.984984,1.981967                                      # 97.5% quantiles of t
        self.assertEqual(f"{t96*20*c4(97)/math.sqrt(97):.2f}","4.02")
        rng=random.Random(142)                                          # chi-square draws give s directly
        def share(n,t,reps=40000):return sum(t*20*math.sqrt(rng.gammavariate((n-1)/2,2)/(n-1))/math.sqrt(n)<=4 for _ in range(reps))/reps
        self.assertAlmostEqual(share(97,t96),.4768,delta=.011);self.assertAlmostEqual(share(110,t109),.80,delta=.02)
        self.assertAlmostEqual(sum(rng.gammavariate(4.5,2)<9 for _ in range(40000))/40000,.5627,delta=.011)
    def test_two_proportions(self):
        z,b=NormalDist().inv_cdf(.975),NormalDist().inv_cdf(.8)
        def n(p,q):m=(p+q)/2;return math.ceil((z*math.sqrt(2*m*(1-m))+b*math.sqrt(p*(1-p)+q*(1-q)))**2/(p-q)**2)
        self.assertEqual((n(.1,.11),n(.1,.2)),(14751,199));self.assertEqual(round(14751/199),74);self.assertAlmostEqual((.1/.01)**2,100)
    def test_observed_power_and_wald(self):
        z=NormalDist().inv_cdf(.975);self.assertAlmostEqual(phi(z-z)+phi(-2*z),.5,4)
        h=z*math.sqrt(.16*.84/100);self.assertEqual((f"{.16-h:.3f}",f"{.16+h:.3f}"),("0.088","0.232"));s=(.16-.1)/math.sqrt(.1*.9/100);self.assertEqual(f"{s:.2f}","2.00");self.assertLess(2*phi(-s),.05)

class StudyDesign(unittest.TestCase):
    def test_structure_and_numbers(self):
        for u in UNIT:
            en,raw=main(page(u)),page("/ar"+u);ar=main(raw);en=re.sub(r'<section[^>]*id="continue-reading.*?</section>',"",en,flags=re.S);balanced(self,raw,"/ar"+u);balanced(self,page(u),u)
            for tag in ("h1","h2","h3","p","li","tr","th","td","ul","ol","table","strong","section","input","button","em"):self.assertEqual(len(re.findall(r"<%s[ >]"%tag,en)),len(re.findall(r"<%s[ >]"%tag,ar)),(u,tag))
            self.assertEqual(nums(en),nums(ar),u);self.assertEqual(re.findall(r'\bid="([^"]+)"',en),re.findall(r'\bid="([^"]+)"',ar),u);self.assertEqual(re.findall(r'\bvalue="([^"]+)"',en),re.findall(r'\bvalue="([^"]+)"',ar),u)
            for bad in ("localStorage","[[","عبارة عن","\x01","\x02"):self.assertNotIn(bad,raw,u)
            self.assertEqual(re.findall(r"<th>",raw),[],u)
    def test_no_english_sentences_remain(self):
        for u in UNIT:
            t=re.sub(r'<a [^>]*lang="en".*?</a>',"",page("/ar"+u),flags=re.S);t=re.sub(r'\b(id|class|style|href|type|src|role|for|data-\w+|dir|scope)="[^"]*"',"",re.sub(r"^---.*?^---|\{%.*?%\}|<script.*?</script>","",t,flags=re.S|re.M))
            self.assertEqual(re.findall(r"[A-Za-z]{3,} [A-Za-z]{2,}",re.sub(r"</?[a-z0-9]+|>"," ",t)),[],u)
    def test_pairs_and_links(self):
        index=page("/ar/");rows=pairs(ROOT);self.assertEqual(len(rows),len({r[0] for r in rows}));paired={r[1] for r in rows}
        for u in UNIT:
            en,ar=page(u),page("/ar"+u);self.assertEqual(front(ar,"translation_pair"),front(en,"translation_pair"));self.assertIn((front(en,"translation_pair"),u,"/ar"+u),rows)
            self.assertEqual((front(ar,"lang"),front(ar,"permalink")),("ar","/ar"+u));self.assertTrue(70<=len(front(ar,"description"))<=200,u);self.assertEqual(index.count('href="/ar%s"'%u),1,u)
            self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,en);self.assertIn('<a href="%s" lang="en" dir="ltr">English version</a>'%u,ar)
            for h,rest,label in re.findall(r'<a\b[^>]*?href="(/(?!ar/)[^"]*)"([^>]*)>([^<]*)',ar):
                if h!=u:self.assertNotIn(h,paired,u);self.assertIn('hreflang="en" lang="en" dir="ltr"',rest);self.assertIn("(English)",label)
        order=[index.index('href="/ar%s"'%u) for u in UNIT];self.assertEqual(order,sorted(order))
        for f in (ROOT/"ar").rglob("index.md"):
            for h in re.findall(r'<a [^>]*href="(%s[^"]*)"[^>]*>(?!English version)'%SD,f.read_text(encoding="utf-8")):self.fail((f,h))
    def test_examples(self):
        o=lambda a,b:a/(1-a)/(b/(1-b));self.assertEqual([f"{o(*x):.2f}" for x in ((.4,.2),(.4,.15),(.3,.15))],["2.67","3.78","2.43"]);self.assertEqual((round(4000/60),round(4000/120)),(67,33));self.assertEqual(round(100*30/45),67)
    def test_simpson_lab_is_bilingual(self):
        src=(ROOT/"js/simpsons-paradox-lab.js").read_text(encoding="utf-8")
        for w in ("innerHTML","fetch(","localStorage"):self.assertNotIn(w,src)
        self.assertEqual(src.count("tie:"),2);self.assertIn('id="esa-simpson-lab" data-locale="ar"',page("/ar"+SD+"bias-confounding/"));self.assertEqual(page("/ar"+SD+"bias-confounding/").count("{% include lab-noscript.html %}"),1)
        a,b=(81+192)/(87+263),(234+55)/(270+80);self.assertEqual((f"{100*a:.2f}",f"{100*b:.2f}"),("78.00","82.57"))

class CodeLab(unittest.TestCase):
    def test_pages(self):
        index,home=page("/code-lab/intermediate/"),(ROOT/"index.html").read_text(encoding="utf-8")
        want=(("[1] 0.129","0.22","-0.308 -0.394","[-0.235  0.063 -0.129  0.684]"),("[1] 0.8784","[1] 0.8767","[1] 0.9528","0.878","0.9505"),("0.0069 -1.0157","[1] 5278","27778","0.00704","0.00689 0.0069"))
        for i,(s,w) in enumerate(zip(LABS,want),1):
            t=page(CL+s);balanced(self,t,s);self.assertTrue(70<=len(front(t,"description"))<=200);self.assertIn("Exercise 7.%d"%i,t)
            for x in w:self.assertIn(x,html.unescape(t),s)
            self.assertEqual(re.findall(r'<h2 id="[a-z]+">(\d+) ',t),[str(k) for k in range(1,11)]);ids=re.findall(r'\bid="([^"]+)"',t);[self.assertIn(a,ids) for a in re.findall(r'href="#([^"]+)"',t)]
            for p in (index,home):self.assertIn('href="%s%s/"'%(CL,s),p)
        self.assertIn("Status: Available · 12 exercises",page("/code-lab/"));self.assertIn('href="%srandom-seeds/"'%CL,page("/code-lab/beginner/functions-and-loops/loop-or-vectorised/"))
    def test_python_code_compiles(self):
        for s in LABS:
            for b in re.findall(r'<pre class="python"><code>(.*?)</code></pre>',page(CL+s),re.S):compile(html.unescape(b),s,"exec")
    def test_coverage(self):
        t=1.96;x=t/math.sqrt(4+t*t);exact=x*(1+.5*(1-x*x))               # P(|T| < t) for 4 degrees of freedom, closed form
        self.assertEqual(f"{exact:.4f}","0.8784");t=2.776445;x=t/math.sqrt(4+t*t);self.assertAlmostEqual(x*(1+.5*(1-x*x)),.95,6)
        for q,seen,lo,hi in ((exact,(.8767,.878),.868,.889),(.95,(.9528,.9505),.943,.957)):
            s=math.sqrt(q*(1-q)/10000);[self.assertLess(abs(v-q),3*s) for v in seen];self.assertTrue(lo<=q-3*s and q+3*s<=hi)
    def test_monte_carlo_error(self):
        se=math.sqrt(.95*.05/1000);self.assertEqual((f"{se:.5f}",f"{(.943-.95)/se:.4f}"),("0.00689","-1.0157"));self.assertEqual((math.ceil(.95*(1-.95)/.003**2),math.ceil(.25/.003**2)),(5278,27778))
        self.assertEqual(math.ceil(.95*(1-.95)/.005**2),1901)             # the exact answer is 1,900 (extension question)
        for v in (.00704,.0069):self.assertTrue(.0066<v<.0072);self.assertLess(abs(v/se-1),3/math.sqrt(4000))
        f=[math.exp(math.lgamma(1001)-math.lgamma(k+1)-math.lgamma(1001-k)+k*math.log(.95)+(1000-k)*math.log(.05)) for k in range(1001)]
        self.assertAlmostEqual(1-sum(f[i]*f[j] for i in range(880,1001) for j in range(max(880,i-9),min(1001,i+10))),.329,delta=.002)

class Quizzes(unittest.TestCase):
    def test_structure_and_parity(self):
        for u,(pid,answers) in QUIZ.items():
            seen=[]
            for p in ("","/ar"):
                t=page(p+u);balanced(self,t,p+u);self.assertEqual(t.count("/js/self-check.js"),1);q=t[t.index('id="%s"'%pid):t.index('<script src="/js/self-check.js"')]
                f=re.findall(r'<fieldset data-answer="([abc])" data-lesson="([^"]+)" data-title="([^"]+)">(.*?)</fieldset>',q,re.S);self.assertEqual("".join(x[0] for x in f),answers)
                for i,(_,les,title,b) in enumerate(f,1):
                    self.assertTrue(les.startswith(p+u));self.assertEqual(html.unescape(title),front(page(les),"title"));self.assertEqual(re.findall(r'name="%s-(\d)" value="([abc])" data-why="[^"]{15,}"'%pid,b),[(str(i),v) for v in "abc"])
                key=re.search(r"<noscript>(.*?)</noscript>",q,re.S)[1];words=("الأول","الثاني","الثالث") if p else ("first","second","third")
                self.assertEqual("".join("abc"[words.index(w)] for w in re.findall("|".join(words),key)),answers)
                seen.append([[x[0],x[1].replace("/ar/","/"),sorted(v.rstrip(".") for v in re.findall(r"\d[\d,]*\.?\d*",html.unescape(x[3])))] for x in f])
            self.assertEqual(seen[0],seen[1])
    def test_answers(self):
        self.assertAlmostEqual(3/5*2/4,.30);self.assertAlmostEqual(.6*.02+.4*.05,.032);self.assertAlmostEqual(.4*.05/.032,.625);self.assertEqual((round(10000*.01*.9),round(10000*.99*.09),f"{100*90/981:.1f}"),(90,891,"9.2"))
        self.assertEqual((f"{50-1.96*3:.2f}",f"{50+1.96*3:.2f}"),("44.12","55.88"))

class Images(unittest.TestCase):
    def test_every_image_states_its_proportions(self):
        n=0
        for f in sorted([*ROOT.rglob("*.md"),*ROOT.rglob("*.html")]):
            if {"_site","node_modules",".git"}&set(f.parts):continue
            for tag in re.findall(r"<img\b[^>]*>",f.read_text(encoding="utf-8"),re.S):
                src=re.search(r'src="([^"]*)"',tag)[1];q=re.search(r"\{\{\s*'([^']+)'",src);path=ROOT/(q[1] if q else src).lstrip("/").split("?")[0]
                w,h=(re.search(r'\b%s="(\d+)"'%k,tag) for k in ("width","height"));self.assertTrue(w and h,(f,tag[:120]));w,h=int(w[1]),int(h[1])
                head=path.read_bytes()[:24];self.assertEqual(head[1:4],b"PNG",path);W0,H0=struct.unpack(">II",head[16:24]);self.assertLessEqual(abs(h-w*H0/W0),1,(f,tag[:120]));self.assertGreater(len(re.search(r'alt="([^"]*)"',tag)[1]),3);n+=1
        self.assertGreaterEqual(n,177)
    def test_css_keeps_images_fluid(self):
        s=(ROOT/"css/style.css").read_text(encoding="utf-8");self.assertRegex(s,r"\nimg\{\s*max-width: 100%;\s*height: auto;");self.assertRegex(s,r"\.brand img\{\s*height: 42px;\s*width: auto;")

if __name__=="__main__":unittest.main()
