"""Batch #132: two-dice, sampling-distribution and event-relationship labs, corrections in Probability Basics and Inference Foundations,
five Reporting Results lessons, and the Arabic Probability Basics unit. SciPy 1.x and NumPy references are frozen as constants."""
import html
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
PB="/probability/basics/";IF="/inference/foundations/";RP="/applied-statistics/reporting/"
BASICS=("what-is-probability","outcomes-sample-spaces-events","probability-axioms-and-basic-rules","union-intersection-and-venn-thinking",
        "equally-likely-and-counting-intuition","independence-vs-disjointness","conditional-language-traps","modeling-randomness-mini-cases")
LESSONS=("writing-statistical-statements","presenting-results-in-tables","presenting-results-in-figures","reporting-effect-sizes-and-confidence-intervals","transparency-and-reproducibility")
phi=lambda z:0.5*math.erfc(-z/math.sqrt(2))

def page(route):return (ROOT/route.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):
    t=re.sub(r"^---.*?^---","",t,count=1,flags=re.S|re.M);t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}"," ",t,flags=re.S)
    return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
def node(script,name):
    code=("const fs=require('fs'),vm=require('vm');const c={window:{},document:{getElementById:()=>null}};vm.createContext(c);"
          "vm.runInContext(fs.readFileSync(process.argv[1],'utf8'),c);const L=c.window;console.log(JSON.stringify(%s));"%script)
    return json.loads(subprocess.run(["node","-e",code,str(ROOT/"js"/name)],check=True,capture_output=True,text=True).stdout)

class DiceLab(unittest.TestCase):
    F="two-dice-lab.js"
    def test_counts_against_enumeration(self):
        grid=[(a,b) for a in range(1,7) for b in range(1,7)]
        rules={"equal":lambda a,b,k:a+b==k,"atleast":lambda a,b,k:a+b>=k,"double":lambda a,b,k:a==b,"six":lambda a,b,k:6 in (a,b)}
        for k in range(2,13):
            for e,f in rules.items():
                r=node("(r=>[r.count,r.exact,r.pairs])(L.esaDice.analyze('%s',%d,10,1))"%(e,k),self.F);want=[list(p) for p in grid if f(*p,k)]
                self.assertEqual((r[0],r[2]),(len(want),want));self.assertAlmostEqual(r[1],len(want)/36,places=14)
        rows=node("L.esaDice.analyze('equal',7,3600,132).rows",self.F);self.assertEqual([r["pairs"] for r in rows],[1,2,3,4,5,6,5,4,3,2,1]);self.assertAlmostEqual(sum(r["share"] for r in rows),1,places=12)
    def test_simulation_and_limits(self):
        r=node("L.esaDice.analyze('equal',7,100000,132).rows",self.F)
        for v in r:self.assertLess(abs(v["share"]-v["exact"]),4.5*math.sqrt(v["exact"]*(1-v["exact"])/100000))
        self.assertEqual(node("[['equal',1,100,1],['equal',13,100,1],['atleast',2.5,100,1],['equal',7,9,1],['equal',7,100001,1],['equal',7,100,0],['toString',7,100,1]].map(a=>L.esaDice.analyze(...a))",self.F),[None]*7)
        self.assertEqual(node("L.esaDice.analyze('double',NaN,100,1).count",self.F),6)

class SamplingDistributionLab(unittest.TestCase):
    F="sampling-distribution-lab.js"
    P={"skewed":(.40,.25,.15,.10,.06,.04),"flat":(1/6,)*6,"ends":(.35,.10,.05,.05,.10,.35)}
    def test_exact_distribution(self):
        for pop,p in self.P.items():
            self.assertAlmostEqual(sum(p),1,places=12);mu=sum((i+1)*q for i,q in enumerate(p));sd=math.sqrt(sum((i+1-mu)**2*q for i,q in enumerate(p)))
            for n in (1,2,5,30):
                r=node("(r=>[r.p,r.exact])(L.esaSampDist.analyze('%s',%d,1,1))"%(pop,n),self.F);d=[1.0]
                for _ in range(n):d=[sum(d[j]*p[i-j] for j in range(max(0,i-5),min(len(d),i+1))) for i in range(len(d)+5)]
                self.assertLess(max(abs(a-b) for a,b in zip(d,r[0])),1e-13);self.assertEqual(len(d),len(r[0]))
                self.assertAlmostEqual(r[1]["mean"],mu,places=10);self.assertAlmostEqual(r[1]["sd"],sd/math.sqrt(n),places=10)
        # NumPy convolution: P(|mean - mu| <= 0.5)
        for n,x in ((5,0.5619277500),(30,0.9453775409)):self.assertAlmostEqual(node("L.esaSampDist.analyze('skewed',%d,1,1).exact.near"%n,self.F),x,places=9)
    def test_draws(self):
        for pop,n in (("skewed",5),("ends",2),("flat",30)):
            m,s,sd=node("(z=>[z.reduce((a,r)=>a+r.drawn.mean,0)/200,z.reduce((a,r)=>a+r.drawn.sd**2,0)/200,z[0].exact])(Array.from({length:200},(_,i)=>L.esaSampDist.analyze('%s',%d,500,i+1)))"%(pop,n),self.F)
            self.assertLess(abs(m-sd["mean"]),4*sd["sd"]/math.sqrt(100000));self.assertAlmostEqual(math.sqrt(s)/sd["sd"],1,delta=0.02)
        self.assertIsNone(node("L.esaSampDist.analyze('flat',1,1,1).drawn.sd",self.F))
        self.assertEqual(node("[['flat',0,5,1],['flat',31,5,1],['flat',2.5,5,1],['flat',5,0,1],['flat',5,20001,1],['flat',5,5,0],['x',5,5,1]].map(a=>L.esaSampDist.analyze(...a))",self.F),[None]*7)

class Corrections(unittest.TestCase):
    def test_old_claims_are_gone(self):
        for route,bad in ((PB+"independence-vs-disjointness",("independence may exist","concerns influence","do not affect each other. Mutually")),(PB+"conditional-language-traps",("actually less probable",)),
                          (PB+"probability-axioms-and-basic-rules",("For a complete sample space","The first two axioms imply")),(PB+"what-is-probability",("0 Impossible event",)),
                          (PB+"outcomes-sample-spaces-events",("one or more outcomes from the sample space",)),(PB+"modeling-randomness-mini-cases",("influence one another","often reduces to counting")),
                          (PB,("influence one another","“at least,”")),(IF+"sampling-distributions-bridge",("collectively form","exactly how","approximately normal under repeated sampling")),
                          (IF+"statistics-as-random-variables",("forms a sampling distribution","has an unknown mean"))):
            t=text(page(route))
            for b in bad:self.assertNotIn(b,t,route)
    def test_numbers(self):
        die=range(1,7);P=lambda e:sum(map(e,die))/6;even=lambda x:x%2==0
        self.assertAlmostEqual(P(lambda x:even(x) and x<=4),P(even)*P(lambda x:x<=4));self.assertAlmostEqual(P(lambda x:even(x) and x<=3),1/6);self.assertAlmostEqual(P(even)*P(lambda x:x<=3),1/4)
        t=text(page(PB+"equally-likely-and-counting-intuition"))
        for v,x in ((1/36,"2.8%"),(6/36,"16.7%"),(1/11,"9.1%")):self.assertEqual(f"{v:.1%}",x);self.assertIn(x,t)
        g=text(page(IF+"what-makes-good-estimator"));self.assertIn("0 + 25 = 25",g);self.assertIn("4 + 9 = 13",g);d=2/3
        self.assertEqual(f"{phi(1.959964-d)-phi(-1.959964-d):.0%}","90%");self.assertIn("about 90% of the time",g)
    def test_option_labels_are_plain_text(self):
        for f in (ROOT/"ar").rglob("index.md"):self.assertIsNone(re.search(r"<option[^>]*>[^<]*<[a-z]",f.read_text(encoding="utf-8")),str(f))

class Reporting(unittest.TestCase):
    def test_hub_and_order(self):
        hub=page(RP);self.assertNotIn("lanned",hub);self.assertEqual(re.findall(r'<h3>\s*<a href="%s([a-z-]+)/">'%RP,hub),list(LESSONS))
        allowed=json.loads(re.search(r"ALLOWED = (\{.*?\});",hub,re.S).group(1));self.assertEqual(list(allowed),[RP+s+"/" for s in LESSONS])
        for s in LESSONS:self.assertIn('label: "%s"'%allowed[RP+s+"/"],page(RP+s));self.assertIn("catch (_)",page(RP+s))
        for a,b in zip(LESSONS,LESSONS[1:]):self.assertIn('href="%s%s/">Next: '%(RP,b),page(RP+a));self.assertIn('href="%s%s/">← Previous: '%(RP,a),page(RP+b))
    def test_running_example(self):
        n1,m1,s1,n2,m2,s2=50,74.2,9.8,48,69.1,10.6;v1,v2=s1**2/n1,s2**2/n2;se=math.sqrt(v1+v2);D=m1-m2
        df=(v1+v2)**2/(v1**2/(n1-1)+v2**2/(n2-1));c=1.985349  # SciPy t.ppf(.975, 94.65); p = 0.01528
        self.assertEqual((f"{D/se:.2f}",f"{df:.1f}",f"{D-c*se:.1f}",f"{D+c*se:.1f}"),("2.47","94.7","1.0","9.2"))
        self.assertIn("5.1 points (95% CI 1.0 to 9.2; Welch t-test, t = 2.47, df = 94.7, p = 0.015)",text(page(RP+LESSONS[0])));self.assertEqual(f"{s1/math.sqrt(n1):.1f}","1.4")
        sp=math.sqrt(((n1-1)*s1**2+(n2-1)*s2**2)/(n1+n2-2));d=D/sp;self.assertEqual((f"{sp:.1f}",f"{d:.2f}",f"{d*(1-3/(4*(n1+n2-2)-1)):.2f}"),("10.2","0.50","0.50"))  # SciPy nct: 0.096 to 0.901
        t=text(page(RP+LESSONS[3]));self.assertIn("0.50 (95% CI 0.10 to 0.90)",t)
        for m,s,n,q,x in ((m1,s1,n1,2.009575,"71.4 to 77.0"),(m2,s2,n2,2.011741,"66.0 to 72.2")):h=q*s/math.sqrt(n);self.assertEqual(f"{m-h:.1f} to {m+h:.1f}",x);self.assertIn(x,t)
        a,b=41,30;p,q,z=a/n1,b/n2,1.959964
        def wilson(k,n):
            r=k/n;h=z*math.sqrt(r*(1-r)/n+z*z/4/n/n);return (r+z*z/2/n-h)/(1+z*z/n),(r+z*z/2/n+h)/(1+z*z/n)
        (l1,u1),(l2,u2)=wilson(a,n1),wilson(b,n2);lo,hi=p-q-math.hypot(p-l1,u2-q),p-q+math.hypot(u1-p,q-l2)
        self.assertEqual((f"{100*(p-q):.1f}",f"{100*lo:.1f} to {100*hi:.1f}"),("19.5","1.8 to 35.9"));self.assertIn("19.5 percentage points 1.8 to 35.9",t)
        for est,s,x in ((p/q,math.sqrt(1/a-1/n1+1/b-1/n2),"1.31 1.02 to 1.69"),(a*(n2-b)/(n1-a)/b,math.sqrt(1/a+1/(n1-a)+1/b+1/(n2-b)),"2.73 1.08 to 6.92")):
            self.assertEqual(f"{est:.2f} {est*math.exp(-z*s):.2f} to {est*math.exp(z*s):.2f}",x);self.assertIn(x,t)
    def test_tables(self):
        t=text(page(RP+LESSONS[1]))
        for k,n,x in ((28,50,"56%"),(28,48,"58%"),(41,50,"82%")):self.assertEqual(f"{k/n:.0%}",x);self.assertIn("%d (%s)"%(k,x),t)
        self.assertEqual(30/48,0.625);self.assertAlmostEqual(20*0.05,1)
        for est,lo,hi,p in ((4.8,.9,8.7,.016),(3.9,1.8,6.0,.0004),(0.7,-3.2,4.6,.72)):  # estimate, limits and p agree (normal approximation to t with 94 df)
            self.assertAlmostEqual((lo+hi)/2,est,places=9);self.assertAlmostEqual(math.erfc(est/((hi-lo)/2/1.9855)/math.sqrt(2)),p,delta=0.003)
    def test_figures(self):
        src=page(RP+LESSONS[2]);t=text(src)
        for g in ((36,41,42,47,53,58,59,64),(38,39,43,44,56,57,61,62),(42,44,47,47,48,49,49,74)):self.assertEqual((sum(g)/8,math.sqrt(sum((v-50)**2 for v in g)/7)),(50,10))
        dots=[(float(x),float(y)) for x,y in re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)"',src)];self.assertEqual(len(dots),24);self.assertEqual(len(set(dots)),24)
        got=[sorted(round(30+(190-y)/170*50) for x,y in dots if abs(x-c)<20) for c in (90,190,290)]
        self.assertEqual(got,[[36,41,42,47,53,58,59,64],[38,39,43,44,56,57,61,62],[42,44,47,47,48,49,49,74]])
        self.assertEqual(f"{2.009575*9.8/math.sqrt(50):.1f}","2.8");z=3/math.sqrt(2);self.assertEqual((f"{z:.2f}",f"{math.erfc(z/math.sqrt(2)):.3f}"),("2.12","0.034"))
        self.assertEqual((f"{3-1.96*math.sqrt(2):.1f}",f"{3+1.96*math.sqrt(2):.1f}"),("0.2","5.8"));self.assertIn("3.0 (95% CI 0.2 to 5.8)",t)
    def test_transparency(self):
        t=text(page(RP+LESSONS[4]));self.assertEqual(f"{1-0.95**5:.0%}","23%")
        for s in ("1 13.00 to 20.00","2 12.92 to 20.00","3 12.75 to 20.00","with 30 items","with 22 items"):self.assertIn(s,t)  # NumPy default_rng, same code as in the lesson

class Arabic(unittest.TestCase):
    def test_structure_and_numbers(self):
        for s in BASICS:
            en=page(PB+s).split('<div class="content-narrow">')[1].split('<!-- NAVIGATION -->')[0];ar=page("/ar"+PB+s).split('<div class="content-narrow">')[1].split('<div class="lesson-nav">')[0]
            for tag in ("h2","h3","p","li","tr","th","td","input","button","option","output"):self.assertEqual(len(re.findall("<%s[ >]"%tag,en)),len(re.findall("<%s[ >]"%tag,ar)),(s,tag))
            nums=lambda t:sorted(x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",text(re.sub(r"\\\[.*?\\\]"," ",t,flags=re.S))))
            self.assertEqual(nums(en),nums(ar),s);f=lambda t:re.findall(r"\\\[(.*?)\\\]",t,re.S);self.assertEqual(len(f(en)),len(f(ar)),s)
            for a,b in zip(f(en),f(ar)):
                self.assertNotIn(r"\text",b)
                if r"\text" not in a:self.assertEqual(re.sub(r"\s","",a),re.sub(r"\s","",b))
            self.assertNotIn("[[",ar);self.assertIsNone(re.search(r"[؀-ۿ]",text(en)),s)
            for link in re.findall(r'href="(/(?!ar/)[^"]*)"',ar):self.fail((s,link))
    def test_navigation(self):
        index=(ROOT/"ar/index.md").read_text(encoding="utf-8");self.assertEqual(re.findall(r'<h3><a href="/ar%s([a-z-]+)/">'%PB,page("/ar"+PB)),list(BASICS))
        for s in ("",)+tuple(x+"/" for x in BASICS):self.assertIn('href="/ar%s%s"'%(PB,s),index)
        for a,b in zip(BASICS,BASICS[1:]):self.assertIn('href="/ar%s%s/">التالي: '%(PB,b),page("/ar"+PB+a));self.assertIn('href="/ar%s%s/">→ السابق: '%(PB,a),page("/ar"+PB+b))

if __name__=="__main__":unittest.main()
