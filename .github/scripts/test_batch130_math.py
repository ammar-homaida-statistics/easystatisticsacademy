"""Batch #130: Cramer-Rao and convergence lessons, two explorers, regression formulas on phones, the Reporting unit in
English and Arabic, and the Effect Sizes lessons. SciPy 1.x and NumPy references are frozen as constants."""
import html
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
MS="/mathematical-statistics/";CRLB=MS+"fisher-information-and-efficiency/cramer-rao-lower-bound";MODES=MS+"asymptotic-theory/modes-of-convergence-review"
REP="/descriptive/reporting/";EFF="/applied-statistics/effect-sizes/";CR="/courses/regression/"
UNIT=("from-numbers-to-message","complete-description-checklist","how-to-write-a-summary-paragraph","reporting-tables-properly","reporting-graphs-properly",
      "comparing-groups-responsibly","association-not-causation","outliers-and-exclusions","mini-case-study-end-to-end")
LESSONS=("what-is-effect-size","statistical-vs-practical-significance","direction-and-strength","confidence-intervals-in-interpretation","common-interpretation-mistakes")
WRAPPED={"module-1/what-is-regression":8,"module-1/correlation-vs-regression":9,"module-1/ordinary-least-squares":9,"module-1/ols-properties":24,"module-1/inference":13,
         "module-1/goodness-of-fit":9,"module-1/confidence-and-prediction-intervals":4,"module-1/interpreting-coefficients":13,"module-1/case-study":0,"module-2/from-one-to-many-predictors":13}

def page(route):
    d=ROOT/route.strip("/")
    for n in ("index.md","index.html"):
        if (d/n).is_file():return (d/n).read_text(encoding="utf-8")
    raise FileNotFoundError(route)
def text(t):
    t=re.sub(r"^---.*?^---","",t,count=1,flags=re.S|re.M);t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}"," ",t,flags=re.S)
    return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)).replace("\u2066","").replace("\u2069",""))
def node(script,name):
    code=("const fs=require('fs'),vm=require('vm');const c={window:{},document:{getElementById:()=>null},Math,Number};vm.createContext(c);"
          "vm.runInContext(fs.readFileSync(process.argv[1],'utf8'),c);const L=c.window;console.log(JSON.stringify(%s,(k,v)=>v===Infinity?'inf':v));"%script)
    return json.loads(subprocess.run(["node","-e",code,str(ROOT/"js"/name)],check=True,capture_output=True,text=True).stdout)

class CramerRao(unittest.TestCase):
    def test_numbers(self):
        n,p=20,0.3
        self.assertAlmostEqual(p*(1-p)/n,0.0105);self.assertAlmostEqual(0.81*p*(1-p)/n,0.008505);self.assertAlmostEqual((0.1*p)**2,0.0009)
        self.assertAlmostEqual(0.81*p*(1-p)/n+(0.1*p)**2,0.009405);self.assertAlmostEqual((1-2*p)**2*p*(1-p)/n,0.00168)
        for q,var in ((0.3,0.00191),(0.5,0.00033)):  # exact variance of n phat (1 - phat)/(n - 1) by enumeration
            w=[math.comb(n,k)*q**k*(1-q)**(n-k) for k in range(n+1)];e=[n/(n-1)*(k/n)*(1-k/n) for k in range(n+1)];m=sum(a*b for a,b in zip(w,e))
            self.assertAlmostEqual(m,q*(1-q));self.assertAlmostEqual(sum(a*b*b for a,b in zip(w,e))-m*m,var,delta=5e-6)
        x=[1,2,3,4,5];sx,sxx=sum(x),sum(v*v for v in x);self.assertEqual((sx,sxx),(15,55));self.assertAlmostEqual(5/(5*sxx-sx**2),0.1);self.assertAlmostEqual(0.1/(1/55),5.5)
        self.assertAlmostEqual(1/(10*12),0.00833,places=5)
    def test_both_languages(self):
        en,ar=page(CRLB),page("/ar"+CRLB);self.assertNotIn("Under Construction",en);self.assertNotIn("**",ar)
        f=lambda t:[re.sub(r"\s+","",m) for m in re.findall(r"\\\[(.*?)\\\]",t.split('id="esa-crlb-lab"')[0],re.S)]
        a,b=f(en),f(ar);self.assertEqual(len(a),len(b))
        same=sum(x==y for x,y in zip(a,b));self.assertGreaterEqual(same,len(a)-1)  # one formula has its English words outside in Arabic
        for v in ("0.010500","0.008505","0.000900","0.009405","0.0105","0.00168","0.00191","0.00033","1/55 = 0.018","0.100","5.5","0.00833","0.01000"):
            self.assertIn(v,text(en),v);self.assertIn(v,text(ar),v)
        self.assertIn("score identity",en)

class Modes(unittest.TestCase):
    def test_lesson(self):
        t=text(page(MODES));self.assertNotIn("Under Construction",t)
        self.assertAlmostEqual(math.erfc(0.5/math.sqrt(2)),0.617,places=3)
        for s in ("do not imply each other","P(|2Z| > 1) = 0.617","converges in distribution to a constant","Borel–Cantelli"):self.assertIn(s,t)
    def test_explorer(self):
        out=node("[[1,100,10000],[2,100,10000],[1,100,1000000],[2,10,1000],[1,2,2]].map(a=>L.esaModes.analyze(...a,130,200000)).map(r=>[r.at,r.later,r.limit,r.simAt,r.simLater])","convergence-modes-lab.js")
        for (rule,m,N),r in zip(((1,100,10000),(2,100,10000),(1,100,1000000),(2,10,1000),(1,2,2)),out):
            none=1.0
            for k in range(m,N+1):none*=1-1/k**rule
            self.assertAlmostEqual(r[1],1-none,places=9);self.assertAlmostEqual(r[0],1/m**rule)
            self.assertAlmostEqual(r[2],1 if rule==1 else 1/m)
            for exact,sim in ((r[0],r[3]),(r[1],r[4])):self.assertLess(abs(exact-sim),4.5*math.sqrt(exact*(1-exact)/200000)+1e-9)
        self.assertEqual(node("[[3,100,1000,1],[1,1,10,1],[1,100,99,1],[1,2.5,10,1],[1,100,1000,0]].map(a=>L.esaModes.analyze(...a))","convergence-modes-lab.js"),[None]*5)
        self.assertEqual(node("[L.esaModes.next(1,10,0.5),L.esaModes.next(1,1,0.999999),L.esaModes.next(2,4,0.8),L.esaModes.next(2,4,0.91)]","convergence-modes-lab.js"),[20,2,"inf",8])

class Regression(unittest.TestCase):
    def test_long_formulas(self):
        for s,n in WRAPPED.items():
            t=page(CR+s);w=re.findall(r'<span class="esa-long-math"><span class="math inline">\\\((?:(?!\\\)).)*\\\)</span>[.,;:)]*</span>',t,re.S)
            self.assertEqual((len(w),t.count('class="esa-long-math"')),(n,n),s);self.assertIn("mjx-assistive-mml{width:1px!important",t);self.assertIn(".esa-long-math{display:block;max-width:100%;overflow-x:auto",t)
        for s in ("goodness-of-fit","ols-properties","ordinary-least-squares"):self.assertIn(".esa-course-lesson .math.display{display:block;max-width:100%;overflow-x:auto",page(CR+"module-1/"+s))

class Reporting(unittest.TestCase):
    def test_corrections(self):
        t={s:text(page(REP+s)) for s in UNIT}
        self.assertNotIn("middle-aged adults",t["from-numbers-to-message"]);self.assertEqual((20+64)/2,42);self.assertIn("equal numbers of people aged 20 and 64",t["from-numbers-to-message"])
        self.assertNotIn("typically differ from the average",t["from-numbers-to-message"]);self.assertNotIn("directly influences another",t["association-not-causation"])
        for k,(a,b) in {1:("70.3","86.5"),2:("62.2","94.6"),3:("54.1","102.7")}.items():
            self.assertEqual((f"{78.4-8.1*k:.1f}",f"{78.4+8.1*k:.1f}"),(a,b));self.assertIn("from %s to %s"%(a,b),t["mini-case-study-end-to-end"])
        self.assertEqual((100-90)/(95-90),2);self.assertAlmostEqual(100/95-1,0.05,delta=0.004)
        for s in UNIT:  # two dollar signs in one paragraph would be read as a formula
            for lang in ("","/ar"):
                for p in re.findall(r"<p>(.*?)</p>",page(lang+REP+s),re.S):self.assertLess(p.count("$"),2,(lang,s,p[:60]))
    def test_order(self):
        for a,b in zip(UNIT,UNIT[1:]):
            for lang in ("","/ar"):
                self.assertIn('href="%s%s%s/"'%(lang,REP,b),page(lang+REP+a),(a,b));self.assertIn('href="%s%s%s/"'%(lang,REP,a),page(lang+REP+b),(b,a))
    def test_arabic_parity(self):
        """Same numbers in the lesson body, in the same order of elements, and the same structure."""
        nums=lambda t:sorted(x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",t))
        for s in UNIT:
            en=page(REP+s).split("<!-- LESSON -->")[1].split("<!-- NAVIGATION -->")[0];ar=page("/ar"+REP+s).split("</div></section>",1)[1].split('<div class="lesson-nav">')[0]
            for tag in ("h2","h3","p","li","tr","th","td","input"):
                self.assertEqual(len(re.findall("<%s[ >]"%tag,en)),len(re.findall("<%s[ >]"%tag,ar)),(s,tag))
            clean=lambda t:text(re.sub(r"\\\[.*?\\\]"," ",t,flags=re.S))
            self.assertEqual(nums(clean(en)),nums(clean(ar)),s)
            self.assertIsNone(re.search(r"[؀-ۿ]",text(page(REP+s)).replace("اقرأ هذا الدرس بالعربية","")),s)
        index=(ROOT/"ar/index.md").read_text(encoding="utf-8");hub=page("/ar"+REP)
        for s in ("",)+tuple(x+"/" for x in UNIT):self.assertIn('href="/ar%s%s"'%(REP,s),index)
        self.assertEqual(re.findall(r'<h3><a href="/ar%s([a-z-]+)/">'%REP,hub),list(UNIT))
        self.assertIn("الوحدة التالية: إعداد التقارير",page("/ar/descriptive/shape/shape-in-reporting"))

class EffectSizes(unittest.TestCase):
    def test_explorer(self):
        # SciPy: scipy.stats.t.ppf / t.sf
        ref={(4,10,50,2):("unsure",0.04826777194936758,0.031065090983037,7.968934909016963,0.6788975658685339,7.3211024341314666,0.3969309462915601),
             (4,10,200,2):("large",7.552540365699788e-05,2.0340576760237337,5.965942323976266,2.351308826040168,5.648691173959832,0.39924575738529233),
             (1,10,5000,2):("small",5.830346208766954e-07,0.6079597425286326,1.3920402574713675,0.670998790288719,1.329001209711281,0.09999249831212023),
             (8,20,10,2):("inconclusive",0.38289757303261995,-10.791217989626041,26.79121798962604,-7.509936406821085,23.509936406821083,0.3830985915492958),
             (0.5,10,2000,2):("small",0.1139254006898581,-0.11998272648461361,1.1199827264846136,-0.0202689407684995,1.0202689407684995,0.049990619723594525)}
        out=node("[%s].map(a=>L.esaEffect.analyze(...a)).map(r=>[r.verdict,r.p,...r.ci,...r.ci90,r.g])"%",".join(json.dumps(list(k)) for k in ref),"effect-interval-lab.js")
        for k,r in zip(ref,out):
            self.assertEqual(r[0],ref[k][0],k);self.assertAlmostEqual(r[1]/ref[k][1],1,places=8)
            for a,b in zip(r[2:],ref[k][2:]):self.assertAlmostEqual(a,b,places=8)
        self.assertEqual(node("[L.esaEffect.analyze(-4,10,200,2).verdict,L.esaEffect.analyze(1,1,100000,2).verdict,L.esaEffect.analyze(0,10,50,2).p,L.esaEffect.analyze(1,0,50,2),L.esaEffect.analyze(1,1,1,2),L.esaEffect.analyze(1,1,5,0)]","effect-interval-lab.js"),["large","small",1,None,None,None])
    def test_numbers_in_lessons(self):
        phi=lambda z:0.5*math.erfc(-z/math.sqrt(2));two=lambda z:2*(1-phi(abs(z)));t={s:text(page(EFF+s)) for s in LESSONS}
        self.assertAlmostEqual(phi(0.4/math.sqrt(2)),0.61,delta=0.005);self.assertAlmostEqual(0.4*(1-3/(4*98-1)),0.397,places=3)
        odds=lambda p:p/(1-p)
        for a,b,rr,o in ((.015,.01,"1.50","1.51"),(.15,.10,"1.50","1.59"),(.60,.40,"1.50","2.25")):
            self.assertEqual((f"{a/b:.2f}",f"{odds(a)/odds(b):.2f}"),(rr,o));self.assertIn(rr+" "+o,t["direction-and-strength"])
        z,h=math.atanh(0.3),1.959964/math.sqrt(47);self.assertEqual((f"{math.tanh(z-h):.2f}",f"{math.tanh(z+h):.2f}"),("0.02","0.53"));self.assertIn("0.02 to 0.53",t["direction-and-strength"])
        se=math.sqrt(1/30-1/200+1/20-1/200);lo,hi=(1.5*math.exp(s*1.959964*se) for s in (-1,1));self.assertEqual((f"{lo:.2f}",f"{hi:.2f}",f"{1.5/lo:.2f}"),("0.88","2.55","1.70"))
        self.assertAlmostEqual(two(3/math.sqrt(2)),0.034,places=3)
        for a,b in ((2.5,0.012),(1,0.32),(15/math.sqrt(200),0.29)):self.assertAlmostEqual(two(a),b,delta=0.003)
        for s in ("0.03 to 7.97","2.03 to 5.97","0.61 to 1.39","−10.79 to 26.79","−0.02 to 1.02","0.88 to 2.55"):self.assertIn(s,t["confidence-intervals-in-interpretation"])
        # NumPy, 2,000,000 studies, d = 0.2, n = 25 per group: power 0.1065, mean |difference|/sigma given significance 0.6804, mean |observed d| 0.713 (#144), wrong sign 0.0375
        for s in ("about 11%","about 0.71","About 4%"):self.assertIn(s,t["common-interpretation-mistakes"])
        x=[-2,-1,0,1,2];self.assertEqual(sum(a*(a*a-2) for a in x),0)
    def test_hub_and_order(self):
        hub=page(EFF);self.assertNotIn("lanned",hub);self.assertEqual(re.findall(r'<h3>\s*<a href="%s([a-z-]+)/">'%EFF,hub),list(LESSONS))
        allowed=json.loads(re.search(r"ALLOWED = (\{.*?\});",hub,re.S).group(1));self.assertEqual(list(allowed),[EFF+s+"/" for s in LESSONS])
        for s in LESSONS:
            t=page(EFF+s);self.assertIn('label: "%s"'%allowed[EFF+s+"/"],t);self.assertIn("catch (_)",t)
        for a,b in zip(LESSONS,LESSONS[1:]):self.assertIn('href="%s%s/">Next: '%(EFF,b),page(EFF+a));self.assertIn('href="%s%s/">← Previous: '%(EFF,a),page(EFF+b))

class CodeLab(unittest.TestCase):
    def test_beginner_status(self):
        n=len(list((ROOT/"code-lab/beginner").glob("*/*/index.html")));self.assertIn("Status: Available · %d exercises"%n,page("/code-lab/"));self.assertNotIn("In preparation",page("/code-lab/"))

if __name__=="__main__":unittest.main()
