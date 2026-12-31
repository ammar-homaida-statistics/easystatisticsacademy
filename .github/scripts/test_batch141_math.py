"""Batch #141: corrected statements in six lessons (EN + AR), visible keyboard focus, Arabic Applied Statistics section page with the
Method Selection unit, and regression lesson 3.5 with the correlated-errors lab. Reference values: NumPy 2.5.3 / SciPy 1.18.1 program
independent of the lab (100,000 samples; 20,000 for estimated r), R 4.3.3 and statsmodels 0.15.0 for the cluster standard errors."""
import html
import json
import math
import re
import subprocess
import unittest
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums
from test_batch140_math import main

C="/inference/confidence-intervals/";W="/inference/power-sample-size/";AS="/applied-statistics/";MS=AS+"method-selection/"
UNIT=[AS,MS]+[MS+s+"/" for s in ("research-questions","variable-types","comparisons-vs-relationships","common-tests","decision-framework")]
L35="/courses/regression/module-3/correlated-errors/"
course=lambda u:(ROOT/u.strip("/")/"index.html").read_text(encoding="utf-8")
def lab(calls):
    code=("global.window={};global.document={getElementById:()=>null};(0,eval)(require('fs').readFileSync(process.argv[1],'utf8'));"
          "console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([f,a])=>window.esaCorr[f](...a))));")
    return json.loads(subprocess.run(["node","-e",code,str(ROOT/"js/correlated-errors-lab.js"),json.dumps(calls)],check=True,capture_output=True,text=True).stdout)

class Corrections(unittest.TestCase):
    CASES=[(C+"ci-for-proportion/",("57.8%",),("57.7% to 66.3%","between about 57.7% and 66.3%"),("57.8%",),("57.7% إلى 66.3%","57.7% و66.3%")),
        (C+"conditions-normality-clt-independence/",("Three Major","three conditions","Condition 3"),("The Two Main Conditions","positively dependent","(N − n)/(N − 1)","about 5% too wide","does not create independence"),("الشروط الثلاثة","الشرط الثالث"),("الشرطان الرئيسان","موجبًا","(N − n)/(N − 1)","بنحو 5%","ولا يُنشئ هذا الشرط الاستقلال")),
        (W+"precision-vs-detectability/",("how accurately","close is our estimate","Accurate estimation","Precision focuses on estimation accuracy"),("how little an estimate varies","How much would our estimate vary","not on the absence of bias"),("مدى قرب تقديرنا",),("بأي مقدار يتغيّر تقديرنا",)),
        (W+"power-curve-and-tradeoffs/",("minimum target",),("not a universal minimum",),("الحد الأدنى الأكثر",),("وليس حدًّا أدنى عامًّا",)),
        (W+"what-is-statistical-power/",("because genuine effects may frequently",),("in two ways","too large on average"),(),("من وجهين","أكبر من اللازم في المتوسط")),
        ("/probability/conditional/bayes-theorem/",("Rare events remain rare","Strong evidence produces"),("likelihood ratio","99 times as likely"),(),("نسبة الإمكان","99 ضعف"))]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for p,b,g in (("",bad,good),("/ar",abad,agood)):
                t=text(page(p+u));[self.assertNotIn(x,t,p+u) for x in b];[self.assertIn(x,t,p+u) for x in g];balanced(self,page(p+u),p+u)
    def test_numbers(self):
        m=1.959964*math.sqrt(.62*.38/500);self.assertEqual((f"{100*(.62-m):.1f}",f"{100*(.62+m):.1f}"),("57.7","66.3"))
        self.assertAlmostEqual(1/math.sqrt(.9),1.054,delta=.001);self.assertAlmostEqual(.01*99/(.01*99+.99),.5,9)

class Focus(unittest.TestCase):
    def test_contrast(self):
        def lum(h):
            v=[int(h[i:i+2],16)/255 for i in (1,3,5)];v=[x/12.92 if x<=.03928 else ((x+.055)/1.055)**2.4 for x in v];return .2126*v[0]+.7152*v[1]+.0722*v[2]
        ratio=lambda a,b:(max(lum(a),lum(b))+.05)/(min(lum(a),lum(b))+.05)
        s=(ROOT/"css/style.css").read_text(encoding="utf-8");h=(ROOT/"css/home.css").read_text(encoding="utf-8");accent=re.search(r"--accent: (#\w{6})",s)[1]
        for bg in ("#ffffff","#f7f9fc","#edf4ff"):self.assertGreaterEqual(ratio(accent,bg),3)
        self.assertRegex(s,r"\n:focus-visible\{\s*outline: 3px solid var\(--accent\)");self.assertRegex(s,r'input\[type="search"\]:focus\{\s*outline: 3px solid var\(--accent\)')
        self.assertNotIn("#0c817d",h);self.assertEqual(h.count("background:#e8f7f5; color:#0a7470"),3);self.assertGreaterEqual(ratio("#0a7470","#e8f7f5"),4.5)

class Lab(unittest.TestCase):
    # design, r, n: true SD, usual SE, SD of GLS, coverage usual / Newey-West / GLS / estimated GLS, SD of estimated GLS
    REF=[(("step",.6,40),(.5863,.2936,.5252,.6762,.8009,.9496,.8726,.5394)),(("trend",.6,40),(.9912,.4959,.9589,.6795,.7763,.9503,.8626,.9651)),
         (("turns",.6,40),(.1618,.3075,.1596,.9993,.9736,.9500,.9560,.1580)),(("step",-.6,40),(.1689,.3222,.1616,.9991,.9671,.9491,.9472,.1621)),(("trend",.9,20),(1.4452,.3906,1.3096,.4052,.4847,.9495,.5708,1.3785))]
    def test_against_independent_program(self):
        for (a,w),r in zip(self.REF,lab([["analyze",[*a,5]] for a,_ in self.REF])):
            for k,v in zip(("sd","se","gls"),w):self.assertAlmostEqual(r[k],v,delta=6e-5,msg=(a,k))
            for k,v in zip(("usual","nw","known","est"),w[3:7]):self.assertAlmostEqual(r["cover"][k],v,delta=4*math.sqrt(v*(1-v)/4000)+.006,msg=(a,k))
            self.assertAlmostEqual(r["estSD"]/w[7],1,delta=.06)
    def test_independent_errors_and_published_numbers(self):
        z,d,big,tr,tu=lab([["exact",["step",0,40]],["analyze",["step",.6,40,141]],["analyze",["step",.6,200,141]],["exact",["trend",.6,40]],["exact",["turns",.6,40]]])
        for k in ("sd","se","gls"):self.assertAlmostEqual(z[k],1/math.sqrt(10),12)
        self.assertEqual([f"{100*d['cover'][k]:.1f}" for k in ("usual","nw","est")],["66.9","79.5","86.8"]);self.assertLess(abs(big["cover"]["usual"]-d["cover"]["usual"]),.03)
        for k in ("nw","est"):self.assertGreater(big["cover"][k],d["cover"][k]+.04)
        t=text(course(L35));[self.assertIn(x,t) for x in ("covers 66.9%","to 79.5%","to 86.8%","only about 67% of all studies")]
        for q,row in ((tr,"Trend 0.991 0.496 2.00 0.959"),(d,"0.586 0.294 2.00 0.525"),(tu,"0.162 0.307 0.53 0.160")):
            self.assertIn(row,t);self.assertIn(f"{q['sd']:.3f} {q['se']:.3f} {q['sd']/q['se']:.2f} {q['gls']:.3f}",row)
    def test_limits(self):
        bad=[["wave",.5,40,1],["step",.91,40,1],["step",-.91,40,1],["step",.5,41,1],["step",.5,8,1],["step",.5,202,1],["step",None,40,1],["step",.5,40,0],["step",.5,40,1.5]]
        self.assertEqual(lab([["analyze",b] for b in bad]),[None]*len(bad))
        for df,v in ((8,2.306004),(38,2.024394),(198,1.972017)):self.assertAlmostEqual(lab([["tcrit",[df]]])[0],v,delta=2e-5)
        src=(ROOT/"js/correlated-errors-lab.js").read_text(encoding="utf-8")
        for w in ("innerHTML","fetch(","localStorage","Math.random"):self.assertNotIn(w,src)
        t=course(L35);self.assertEqual({k:v for k,v in re.findall(r'id="esa-corr-(r|n|seed)"[^>]*? value="([^"]*)"',t)},{"r":"0.6","n":"40","seed":"141"});self.assertIn('<option value="step" selected>',t);self.assertEqual(t.count("{% include lab-noscript.html %}"),1)

class Lesson35(unittest.TestCase):
    def test_theorems(self):
        n,r=12,.7;x=[(i*i)%7+.3*i for i in range(n)];m=sum(x)/n;u=[v-m for v in x];S=sum(v*v for v in u)
        direct=sum(u[i]*u[j]*r**abs(i-j) for i in range(n) for j in range(n))/S**2
        self.assertAlmostEqual(direct,(1+2*sum(r**k*sum(u[i]*u[i+k] for i in range(n-k))/S for k in range(1,n)))/S,12)   # Theorem 3.5.1
        rho,size=.3,4
        for x,f in (([g for g in (1,4,9) for _ in range(size)],1+(size-1)*rho),([(1,2,5,8)[(i+g)%4] for g in range(3) for i in range(size)],1-rho)):   # Theorem 3.5.2
            m=sum(x)/n;u=[v-m for v in x];S=sum(v*v for v in u)
            self.assertAlmostEqual(sum(u[i]*u[j]*(1 if i==j else rho if i//size==j//size else 0) for i in range(n) for j in range(n))/S,f,12)
        e=[.4,-.2,.1,.5,-.8];q=sum(v*v for v in e);d=sum((e[i]-e[i-1])**2 for i in range(1,5))/q;self.assertAlmostEqual(d,2*(1-sum(e[i]*e[i-1] for i in range(1,5))/q)-(e[0]**2+e[4]**2)/q,12)   # B.2
    def test_exercises_and_examples(self):
        self.assertAlmostEqual(1+99*.05,5.95);self.assertEqual((round(1000/2.2),f"{math.sqrt(2.2):.2f}"),(455,"1.48"))
        se=.2*math.sqrt(3.7);self.assertEqual((f"{se:.3f}",f"{.8-2.201*se:.2f}",f"{.8+2.201*se:.2f}"),("0.385","-0.05","1.65"))
        self.assertAlmostEqual((.75*2+.5*2+.5*3.5)/1.25,3.4);self.assertEqual((f"{.805-2.045*.2598:.2f}",f"{.805+2.045*.2598:.2f}",f"{.805-1.966*.16:.2f}",f"{.805+1.966*.16:.2f}"),("0.27","1.34","0.49","1.12"))
        t=text(course(L35));[self.assertIn(x,t) for x in ("0.805 0.160 0.235 0.260","−0.137 0.090 0.072 0.108","0.27 to 1.34","−0.05 to 1.65","30 makers","G - 1")]
    def test_code_comes_from_the_scripts(self):
        t=course(L35)
        for ext,lang in (("R","r"),("py","python")):
            src=(ROOT/("courses/regression/code/lesson-3-5."+ext)).read_text(encoding="utf-8");b=[html.unescape(x) for x in re.findall(r'<pre class="%s"><code>(.*?)</code></pre>'%lang,t,re.S)]
            self.assertEqual(len(b),3);[self.assertIn(x,src) for x in b];self.assertIn("lesson-3-5."+ext,t)
            left=src
            for x in b:left=left.replace(x,"")
            self.assertEqual([l for l in left.splitlines() if l.strip() and not l.startswith("#")],[])
        for x in ("horsepower     0.805  0.160  0.235    0.260          1.620","intraclass correlation of the residuals: 0.139","before/after    0.586        0.294  1.997      0.525"):self.assertIn(x,html.unescape(t))
    def test_navigation(self):
        self.assertIn('href="%s">Lesson 3.5'%L35,course("/courses/regression/module-3/unequal-variances/"));self.assertIn("unequal-variances/\">← Lesson 3.4",course(L35))
        m=page("/courses/regression/module-3/");self.assertIn('href="%s"'%L35,m);self.assertNotIn("In preparation",m);self.assertIn("6 of 6 lessons available",page("/courses/regression/"))  # 3.6 completes Module 3 (batch #143)
        t=course(L35);ids=re.findall(r'\bid="([^"]+)"',t);self.assertEqual(len(ids),len(set(ids)))
        for a in re.findall(r'href="#([^"]+)"',t):self.assertIn(a,ids)
        self.assertTrue(70<=len(front(t,"description"))<=200)

class Parity(unittest.TestCase):
    def test_structure_and_numbers(self):
        for u in UNIT:
            en,raw=main(page(u)),page("/ar"+u);ar=main(raw);en=re.sub(r'<section[^>]*id="continue-reading.*?</section>',"",en,flags=re.S);balanced(self,raw,"/ar"+u);balanced(self,page(u),u)
            for tag in ("h1","h2","h3","p","li","tr","th","td","ul","ol","table","strong","section"):self.assertEqual(len(re.findall(r"<%s[ >]"%tag,en)),len(re.findall(r"<%s[ >]"%tag,ar)),(u,tag))
            self.assertEqual(nums(en),nums(re.sub(r"Open Block \d \(English\)","",ar)),u)
            for bad in ("localStorage","[[","{{","عبارة عن","<script"):self.assertNotIn(bad,raw.replace('<script src="/js/self-check.js" defer></script>',""),u)  # Batch #158: self-check on the hub
            self.assertEqual(re.findall(r"<th>",raw),[],u)
    def test_pairs_and_links(self):
        index=page("/ar/");rows=pairs(ROOT);self.assertEqual(len(rows),len({r[0] for r in rows}))
        for u in UNIT:
            en,ar=page(u),page("/ar"+u);self.assertEqual(front(ar,"translation_pair"),front(en,"translation_pair"));self.assertIn((front(en,"translation_pair"),u,"/ar"+u),rows)
            self.assertEqual((front(ar,"lang"),front(ar,"permalink")),("ar","/ar"+u));self.assertTrue(70<=len(front(ar,"description"))<=200,u);self.assertEqual(index.count('href="/ar%s"'%u),1,u)
            self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,en);self.assertIn('<a href="%s" lang="en" dir="ltr">English version</a>'%u,ar)
            paired={r[1] for r in rows}
            for h,rest,label in re.findall(r'<a\b[^>]*?href="(/(?!ar/)[^"]*)"([^>]*)>([^<]*)',ar):
                if h!=u:self.assertNotIn(h,paired,u);self.assertIn('hreflang="en" lang="en" dir="ltr"',rest);self.assertIn("(English)",label)
        order=[index.index('href="/ar%s"'%u) for u in UNIT];self.assertEqual(order,sorted(order))
    def test_arabic_pages_link_to_the_unit(self):
        for f in (ROOT/"ar").rglob("index.md"):
            for h in re.findall(r'<a [^>]*href="(%s[^"]*)"[^>]*>(?!English version)'%MS,f.read_text(encoding="utf-8")):self.fail((f,h))

if __name__=="__main__":unittest.main()
