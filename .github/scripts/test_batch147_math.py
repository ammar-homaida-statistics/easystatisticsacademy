"""Batch #147: corrected statements (regression 2.2, 2.5, 2.6 and three Code Lab exercises), Arabic Practice unit with the bilingual decision
lab, Code Lab group 8, printable summary of power and sample size, glossary term E-value, site descriptions.
Sample sizes of the t tests: SciPy noncentral t and power.t.test() in R 4.3 gave the same values (frozen below). Content of prediction
intervals: 1,000,000 simulated samples in NumPy per setting. The published Code Lab programs were run in R 4.3 and in Python."""
import html
import json
import math
import re
import subprocess
import unittest
from decimal import Decimal,ROUND_HALF_UP
from fractions import Fraction
from statistics import NormalDist
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums
from test_batch140_math import main

N=NormalDist();PR="/applied-statistics/practice/";SM="/inference/power-sample-size/summary/";TS="/code-lab/intermediate/testing/";M2="courses/regression/module-2/";CB="code-lab/beginner/"
UNIT=[PR]+[PR+s+"/" for s in ("from-results-to-decisions","practical-vs-statistical-significance","decisions-under-uncertainty","understanding-limitations","context-and-domain-knowledge")]
EXS=("known-answers","edge-cases","reference-check")
raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
def lab(calls):
    code=("global.window={};global.document={getElementById:()=>null};(0,eval)(require('fs').readFileSync(process.argv[1],'utf8'));const L=window.esaDecision;"
          "console.log(JSON.stringify(JSON.parse(process.argv[2]).map(a=>L.analyze(a))));")
    return json.loads(subprocess.run(["node","-e",code,str(ROOT/"js/decision-value-lab.js"),json.dumps(calls)],check=True,capture_output=True,text=True).stdout)

class Corrections(unittest.TestCase):
    def test_uncorrelated_and_independent(self):
        t=text(raw(M2+"matrix-formulation/index.html"));self.assertNotIn("Only for jointly normal variables",t);self.assertNotIn("Independence follows only with normality",t);self.assertIn("two variables that take only the values 0 and 1",t)
        for a,b in ((Fraction(1,3),Fraction(1,4)),(Fraction(9,10),Fraction(1,2))):          # E(XY) = ab fixes the whole table of two 0/1 variables
            p11=a*b;self.assertEqual((a-p11,b-p11,1-a-b+p11),(a*(1-b),(1-a)*b,(1-a)*(1-b)))
    def test_when_omission_pays(self):
        t=text(raw(M2+"interpreting-coefficients-multiple/index.html"));self.assertNotIn("the omitted coefficient or the correlation is small",t);self.assertIn("its standard deviation is about 0.052",t)
        d,s=-5.6502,.0521                                                                  # bias^2 and gain in variance, both times d^2
        self.assertAlmostEqual((d*s)**2,.9417**2-.8949**2,delta=.002);self.assertGreater((d*.749)**2,(d*s)**2)
        self.assertIn("is smaller than the standard deviation of its own estimate",text(raw("courses/regression/module-3/multicollinearity/index.html")))
    def test_prediction_interval(self):
        t=raw(M2+"inference-coefficients/index.html");self.assertNotIn("($ = $",t);self.assertNotIn("$",re.sub(r"<pre.*?</pre>","",t,flags=re.S))
        for w in ("between 87% and 99% in nine samples out of ten","between 94% and 96%"):self.assertIn(w,text(t))
        self.assertEqual([f"{100*v:.0f}" for v in (.8691,.9926,.9356,.9626)],["87","99","94","96"])
    def test_rounding(self):
        t=text(raw(CB+"describing-data/rounding-for-reports/index.html"));up=lambda x,d:math.floor(abs(x)*10**d+.5)/10**d
        self.assertEqual((2.675*100,round(2.675,2),up(2.675,2),up(1.005,2)),(267.5,2.67,2.68,1.0));self.assertLess(1.005*100,100.5)
        self.assertEqual(str(Decimal("1.005").quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)),"1.01")
        for bad in ("every method rounds","everywhere a computer","still 2.67"):self.assertNotIn(bad,t)
        self.assertIn("[1] 1 2 3 4\n[1] 2.68\n[1] 1</code>",raw(CB+"describing-data/rounding-for-reports/index.html"))
    def test_missing_values_and_logical(self):
        self.assertIn("missing completely at random (MCAR)",text(raw(CB+"vectors-and-arrays/missing-values/index.html")));self.assertIn("silently before R 4.2, and with a warning in R 4.2",text(raw(CB+"data-types/logical-values/index.html")))

class Summary(unittest.TestCase):
    z=N.inv_cdf(.975);b=N.inv_cdf(.8)
    def test_formulas(self):
        z,b=self.z,self.b;A=math.sqrt(2*.55*.45);B=math.sqrt(.5*.5+.6*.4);self.assertEqual((f"{z:.3f}",f"{b:.3f}",f"{N.inv_cdf(.9):.3f}"),("1.960","0.842","1.282"))
        v=((1.96*20/4)**2,1.96**2*.25/.03**2,((z+b)/.3)**2,((z+b)*7.75/4)**2,2*((z+b)/.5)**2,(z*A+b*B)**2/.01)
        self.assertEqual([f"{x:.2f}" for x in v],["96.04","1067.11","87.21","29.46","62.79","387.34"]);self.assertEqual([math.ceil(x) for x in v],[97,1068,88,30,63,388])
        for p in ("","/ar"):
            t=text(page(p+SM));[self.assertIn(w,t) for w in ("96.04","1067.1","87.2","29.5","62.8","387.3","n = 97","n = 1068","n = 88","n = 30","n = 63","n = 388","63.77","387.34","394","527","0.57")]
    def test_t_test_sizes_by_simulation_free_bound(self):
        # frozen from SciPy and R: exact sizes are the z sizes plus 0 to 2 observations
        for d,p,n in ((.2,.8,394),(.5,.8,64),(.8,.8,26),(.2,.9,527),(.5,.9,86),(.8,.9,34)):self.assertIn(n-math.ceil(2*((self.z+N.inv_cdf(p))/d)**2),(0,1,2))
    def test_adjustments_and_exaggeration(self):
        self.assertEqual((f"{64/.85:.1f}",math.ceil(64/.85),f"{1+19*.05:.2f}",math.ceil(64*1.95)),("75.3",76,"1.95",125));z=self.z
        for want,ratio in ((.2,"2.3"),(.5,"1.4"),(.8,"1.1")):
            lo,hi=.01,6
            for _ in range(80):
                l=(lo+hi)/2;pw=N.cdf(l-z)+N.cdf(-l-z);lo,hi=(l,hi) if pw<want else (lo,l)
            m=(l*N.cdf(l-z)+N.pdf(z-l)-l*N.cdf(-z-l)+N.pdf(z+l))/pw/l;self.assertEqual(f"{m:.1f}",ratio)
    def test_same_content(self):
        en,ar=main(page(SM)),main(page("/ar"+SM))
        for tag in ("h1","h2","h3","p","li","tr","th","td","table","section","pre","strong"):self.assertEqual(len(re.findall(r"<%s[ >]"%tag,en)),len(re.findall(r"<%s[ >]"%tag,ar)),tag)
        self.assertEqual(sorted(nums(en)),sorted(nums(ar)));self.assertEqual(re.findall(r"\\\[.*?\\\]",en),re.findall(r"\\\[.*?\\\]",ar));self.assertEqual(len(re.findall(r"\\\[",en)),6)
        for p in ("","/ar"):
            t=page(p+SM);balanced(self,t,p+SM);self.assertIn("#esa-print-summary[hidden]{display:none}",t);self.assertIn('href="%s%s"'%(p,SM),page(p+"/inference/power-sample-size/"));self.assertTrue(70<=len(front(t,"description"))<=200)
        self.assertEqual(page("/ar/").count('href="/ar%s"'%SM),1);self.assertIn(("power-summary",SM,"/ar"+SM),pairs(ROOT))

class Practice(unittest.TestCase):
    def test_structure_and_numbers(self):
        for u in UNIT:
            en,r=main(page(u)),page("/ar"+u);ar=main(r);en=re.sub(r'<section[^>]*id="continue-reading.*?</section>',"",en,flags=re.S);balanced(self,r,"/ar"+u);balanced(self,page(u),u)
            for tag in ("h1","h2","h3","p","li","tr","th","td","ul","ol","table","caption","section","input","option","button","svg"):self.assertEqual(len(re.findall(r"<%s[ >]"%tag,en)),len(re.findall(r"<%s[ >]"%tag,ar)),(u,tag))
            self.assertEqual(sorted(nums(en)),sorted(nums(ar)),u)
            for bad in ("localStorage","[[","@","عبارة عن","حجوم","??"):self.assertNotIn(bad,r,u)
            self.assertFalse(re.findall(r'aria-label="[^"\u0600-\u06ff]*"',r),u)
    def test_no_english_sentences_remain(self):
        for u in UNIT+[SM]:
            t=re.sub(r"<style.*?</style>|<script.*?</script>","",page("/ar"+u),flags=re.S);t=re.sub(r'<a [^>]*lang="en".*?</a>|<(\w+)[^>]* dir="ltr"[^>]*>.*?</\1>',"",t,flags=re.S);t=re.sub(r'\b[a-z-]+="[^"\u0600-\u06ff]*"',"",re.sub(r"^---.*?^---","",t,flags=re.S|re.M))
            t=re.sub(r"\{%.*?%\}|\\\[.*?\\\]","",t,flags=re.S);self.assertEqual(re.findall(r"[A-Za-z]{3,} [A-Za-z]{2,}",re.sub(r"</?[a-z0-9]+|>"," ",t)),[],u)
    def test_pairs_and_links(self):
        index=page("/ar/");rows=pairs(ROOT);paired={r[1] for r in rows}
        for u in UNIT:
            en,ar=page(u),page("/ar"+u);i=front(en,"translation_pair");self.assertEqual(front(ar,"translation_pair"),i);self.assertEqual([r for r in rows if r[0]==i],[(i,u,"/ar"+u)]);self.assertEqual((front(ar,"lang"),front(ar,"permalink")),("ar","/ar"+u));self.assertEqual(index.count('href="/ar%s"'%u),1,u)
            for t in (en,ar):self.assertTrue(70<=len(front(t,"description"))<=200,u)
            self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,en);self.assertIn('<a href="%s" lang="en" dir="ltr">English version</a>'%u,ar)
            for h,rest,label in re.findall(r'<a\b[^>]*?href="(/(?!ar/)[^"]*)"([^>]*)>([^<]*)',ar):
                if h!=u:self.assertNotIn(h,paired,u);self.assertIn('hreflang="en" lang="en" dir="ltr"',rest);self.assertIn("(English)",label)
        for f in (ROOT/"ar").rglob("index.md"):
            for h in re.findall(r'<a [^>]*href="(%s[^"]*)"[^>]*>(?!English version)'%PR,f.read_text(encoding="utf-8")):self.fail((f,h))
    def test_lab_numbers_in_the_lesson(self):
        s=dict(est=5.1,se=2.06,cost=30,value=10,prior="none");a,b,c,d=lab([s,{**s,"est":4,"se":2.5},{**s,"est":1,"se":.3},{**s,"prior":"skeptical"}])
        got=(f"{a['breakEven']:.0f}",f"{a['net']:.0f}",f"{100*a['below']:.0f}%",f"{a['loss']:.2f}",f"{b['p']:.3f}",f"{b['net']:.0f}",f"{c['net']:.0f}",f"{d['mean']:.2f}",f"{d['net']:.2f}");self.assertEqual(got,("3","21","15%","1.65","0.110","10","-20","4.03","10.31"))
        self.assertAlmostEqual(a["below"],N.cdf((3-5.1)/2.06),places=9);u=(5.1-3)/2.06;self.assertAlmostEqual(a["loss"],10*2.06*(N.pdf(u)-u*N.cdf(-u)),places=8);self.assertEqual(round(2000*a["loss"],-2),3300)
        t=text(page("/ar"+UNIT[3]));[self.assertIn(w,t) for w in ("15%","1.65","0.110","4.03","10.31","3,300")]
    def test_other_numbers(self):
        for n,lo,hi,p in ((100,"-1.8","3.8","0.48"),(1000,"0.1","1.9","0.025"),(10000,"0.7","1.3",None)):
            se=10*math.sqrt(2/n);self.assertEqual((f"{1-1.96*se:.1f}",f"{1+1.96*se:.1f}"),(lo,hi));q=2*N.cdf(-1/se);self.assertTrue(q<.001 if p is None else f"{q:.3f}".startswith(p) or f"{q:.2f}"==p)
        self.assertEqual([f"{100*N.cdf(d/math.sqrt(2)):.0f}%" for d in (.1,.5,.8)],["53%","64%","71%"]);self.assertEqual([f"{100*.9*p/(.9*p+.1*(1-p)):.0f}%" for p in (.01,.3)],["8%","79%"])
        self.assertEqual([f"{r+math.sqrt(r*(r-1)):.2f}" for r in (2.0,1.2)],["3.41","1.69"])

class CodeLab(unittest.TestCase):
    def test_python_solutions_and_outputs(self):
        for s in EXS:
            t=raw("code-lab/intermediate/testing/%s/index.html"%s);balanced(self,t,s);sol=t[t.index('id="solution"'):t.index('id="check"')]
            for c in re.findall(r'<pre class="python"><code>(.*?)</code></pre>',t,re.S):compile(html.unescape(c),s,"exec")
            self.assertEqual(len(re.findall('class="clab-output"',sol)),2);self.assertTrue(70<=len(front(t,"description"))<=200);self.assertEqual(t.count("{% raw %}"),1)
        ns={};t=raw("code-lab/intermediate/testing/edge-cases/index.html");code=html.unescape(re.findall(r'<pre class="python"><code>(.*?)</code></pre>',t[t.index('id="solution"'):],re.S)[0]);out=[]
        exec(compile(code,"edge","exec"),{"print":lambda *a:out.append(" ".join(map(str,a)))});self.assertEqual(out,["[0.0, 0.1611]","[0.8389, 1.0]","True","[True, True, True, True]"]);self.assertIn(html.escape("\n".join(out),quote=False),t)
        self.assertEqual(f"{1.96**2/(20+1.96**2):.4f}","0.1611")
    def test_known_answers(self):
        x=[2,4,4,4,5,5,7,9];self.assertEqual(sum((Fraction(v)-5)**2 for v in x)/7,Fraction(32,7))
        for n in (3,10):self.assertAlmostEqual((2/n)**2/(2*(1/n)**2/(n-1)),2*n-2)         # equal sizes and variances: Welch df = n1 + n2 - 2
    def test_navigation(self):
        chain=["/code-lab/intermediate/simulation/monte-carlo-error/"]+[TS+s+"/" for s in EXS]+["/code-lab/intermediate/linear-algebra/normal-equations-or-qr/"]
        for a,b in zip(chain,chain[1:]):self.assertIn('<a class="btn" href="%s">'%b,raw(a.strip("/")+"/index.html"))
        for a,b in zip(chain,chain[1:-1]):self.assertIn('<a class="btn btn-outline" href="%s">'%a,raw(b.strip("/")+"/index.html"))
        for s in EXS:
            for f in ("code-lab/intermediate/index.md","index.html"):self.assertIn('href="%s%s/"'%(TS,s),raw(f))

class Site(unittest.TestCase):
    def test_glossary_term(self):
        for p in ("","/ar"):self.assertEqual(page(p+"/glossary/").count('<div id="e-value">'),1);self.assertNotRegex(text(page(p+"/glossary/")),r"\b102\b")
    def test_descriptions_name_existing_guides_only(self):
        for f in ("_config.yml","index.html"):self.assertNotRegex(raw(f),r"SPSS|Excel")
        guides=[d for d in (ROOT/"software").iterdir() if d.is_dir()]
        for d in guides:self.assertTrue(list(d.glob("*.R")) and list(d.glob("*.py")),d)

if __name__=="__main__":unittest.main()
