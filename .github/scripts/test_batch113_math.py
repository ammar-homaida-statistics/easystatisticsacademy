"""Batch #113: Foundations/Probability empty-slot guard, Arabic AIC/BIC and Underfitting, Arabic
What Is Variability / Range / Reporting Spread, the rebuilt Arabic bootstrap page, and the new
bilingual bias-variance explorer checked against frozen NumPy 2.5.3 / SciPy 1.18.1 references
(monomial least squares and adaptive quadrature, independent of the explorer's Legendre/QR code)."""
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
LAB="js/bias-variance-lab.js"
MF="/modeling/model-fit-comparison/"
SP="/descriptive/spread/"
BOOT="/inference/assumptions-robustness/bootstrap-as-robust-tool/"
NEW={"underfitting":MF+"underfitting/","aic-bic":MF+"aic-bic/","what-is-variability":SP+"what-is-variability/",
     "range":SP+"range/","reporting-spread-properly":SP+"reporting-spread-properly/"}

def js(expression,f=LAB):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
console.log(JSON.stringify(%s));'''%expression
    p=subprocess.run(["node","-e",runner,str(ROOT/f)],text=True,capture_output=True,check=True)
    return json.loads(p.stdout)

def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")

def pairs():
    out={};cur=None
    for line in (ROOT/"_data/translations.yml").read_text(encoding="utf-8").splitlines():
        m=re.match(r'^- id:\s*(\S+)\s*$',line)
        if m:cur=m.group(1);out[cur]={};continue
        m=re.match(r'^\s+(en|ar):\s*(\S+)\s*$',line)
        if m and cur:out[cur][m.group(1)]=m.group(2)
    return out

# Frozen (squared bias, variance) by degree 0..8 from NumPy lstsq on monomial columns and
# scipy.integrate.quad; variance = sigma^2 * (1/2) * integral h(x)'(X'X)^{-1}h(x) dx.
REF={
 (30,0.3,111):[(0.5126017552944289,0.003),(0.20153258624370848,0.0060889764338035975),(0.2072858250982177,0.009035679281313427),(0.005689985914886022,0.012317942778925953),(0.006055192691044896,0.017152037475693313),(3.59653325648042e-05,0.023542457669216116),(3.96640128404495e-05,0.03297993575459379),(7.58182611911797e-08,0.04493537743582722),(9.593709547600431e-08,0.06284864297737557)],
 (30,0.3,113):[(0.54408715919879,0.003),(0.2566192467725774,0.008452926627573694),(0.6166875997556889,0.019191375174444237),(0.005851932765339388,0.03915207692769664),(0.036202719880869004,0.07929853499698714),(3.6079552621984765e-05,0.23293583032115864),(0.002767171456042302,1.210606269713802),(1.4283286380964789e-05,7.997831983073797),(7.869125660668353e-05,91.82352912706975)],
 (20,0.05,1):[(0.5119260268849475,0.00012500000000000003),(0.23528041093353022,0.00025027435458641333),(0.23474188813504365,0.0003384750261986847),(0.005993488420243538,0.00047918171229238503),(0.00883581982802474,0.0006674050095112425),(2.3283993849146664e-05,0.0010371376389601973),(2.3954891505232526e-05,0.0014092909575322613),(1.1313768800482631e-07,0.0015703288295879437),(1.7488341306028702e-07,0.0020030396457014635)],
 (200,2,999999):[(0.5064613775893905,0.02),(0.1996272844955453,0.03988378029745504),(0.1996216798787181,0.05868612440802485),(0.004410904167950508,0.07859015182756665),(0.00442044793333709,0.09891475075963979),(1.8868692864655247e-05,0.1215072701258959),(1.934560459073447e-05,0.14459450054479195),(2.675757938685869e-08,0.169377343672451),(2.85257651705788e-08,0.1949613105723884)],
 (100,0.3,113):[(0.5000337683298347,0.0009),(0.19756970772410862,0.0017734834511777772),(0.19921521882849957,0.002775377119834005),(0.004497627013373259,0.0036639080566328443),(0.004517004546734659,0.0046661043234742265),(1.95799155110702e-05,0.0057668463088473365),(1.9920329141479506e-05,0.006780217289462675),(2.6230767930168907e-08,0.007924764954677662),(2.6893793579688907e-08,0.00903181400884634)],
}
# Frozen sweep over seeds 1..1000 (n = 30, sigma = 0.3), NumPy + 400-point Gauss-Legendre:
# the degree with the smallest expected error, and average squared bias / variance.
SWEEP_BIAS={0:0.51716,3:0.005916}
SWEEP_VAR={0:0.003,3:0.015232,8:3.565362}
SLOT=re.compile(r'<p>\s*([^<]{0,200}?):\s*</p>\s*(?=<(?:h2|h3)\b)')

class BiasVarianceLab(unittest.TestCase):
    def test_exact_values_match_frozen_numpy_scipy(self):
        for (n,s,seed),rows in REF.items():
            r=js("window.esaBiasVariance.analyze(%d,%r,%d,20)"%(n,s,seed))
            with self.subTest(n=n,sigma=s,seed=seed):
                self.assertEqual(len(r["rows"]),9)
                for q,(b2,v) in zip(r["rows"],rows):
                    self.assertAlmostEqual(q["bias2"],b2,delta=1e-10+1e-8*b2)
                    self.assertAlmostEqual(q["variance"],v,delta=1e-12+1e-8*v)
                    self.assertAlmostEqual(q["total"],s*s+q["bias2"]+q["variance"],places=12)
                    self.assertEqual(q["noise"],s*s)
                var=[q["variance"] for q in r["rows"]]
                for a,b in zip(var,var[1:]):self.assertGreaterEqual(b,a-1e-15)  # nested fits: variance never falls
                self.assertEqual(r["best"],min(range(9),key=lambda i:r["rows"][i]["total"]))

    def test_monte_carlo_check_agrees_with_exact(self):
        r=js("window.esaBiasVariance.analyze(30,0.3,111)")
        self.assertEqual(r["reps"],500)
        for q in r["rows"][:6]:
            self.assertLess(abs(q["mcVar"]-q["variance"]),0.15*q["variance"])
            self.assertLess(abs(q["mcBias2"]-q["bias2"]),0.002)
        self.assertEqual(r,js("window.esaBiasVariance.analyze(30,0.3,111)"))

    def test_defaults_and_page_numbers(self):
        self.assertEqual(js("window.esaBiasVariance.DEFAULTS"),{"n":30,"sigma":0.3,"seed":111})
        r=js("window.esaBiasVariance.analyze(30,0.3,111)")["rows"]
        f3=lambda v:f"{v:.3f}"
        self.assertEqual((f3(r[0]["bias2"]),f3(r[3]["bias2"]),f3(r[8]["variance"]),f3(r[0]["variance"])),("0.513","0.006","0.063","0.003"))
        self.assertEqual((f3(r[3]["total"]),f3(r[3]["variance"]),f3(r[1]["total"])),("0.108","0.012","0.298"))
        self.assertEqual((f3(r[2]["bias2"]),f3(r[1]["bias2"])),("0.207","0.202"))
        f4=lambda v:f"{v:.4f}"
        self.assertEqual((f4(r[3]["mcBias2"]),f4(r[3]["mcVar"]),f4(r[3]["bias2"]),f4(r[3]["variance"])),("0.0060","0.0125","0.0057","0.0123"))
        self.assertTrue(all(q["bias2"]<1e-4 for q in r[5:]))
        self.assertEqual(min(range(9),key=lambda i:r[i]["total"]),3)
        self.assertGreaterEqual(min(q["total"] for q in r[:3]),0.2975)
        for rel in (MF+"underfitting/","/ar"+MF+"underfitting/"):
            t=page(rel)
            with self.subTest(page=rel):
                for s in ("0.513","0.006","0.063","0.108 = 0.090 + 0.006 + 0.012","0.298","0.207","0.202","0.517","0.015","3.57","0.0060","0.0125","0.0057","0.0123"):
                    self.assertIn(s,t)
        self.assertEqual((round(SWEEP_BIAS[0],3),round(SWEEP_VAR[3],3),round(SWEEP_VAR[8],2)),(0.517,0.015,3.57))

    def test_sweep_matches_frozen_independent_reference(self):
        r=js("""(()=>{const B=window.esaBiasVariance,best={},b=[0,0,0,0,0,0,0,0,0],v=[0,0,0,0,0,0,0,0,0];
          for(let s=1;s<=1000;s++){const a=B.analyze(30,0.3,s,2);best[a.best]=(best[a.best]||0)+1;
            a.rows.forEach((q,i)=>{b[i]+=q.bias2/1000;v[i]+=q.variance/1000;});}return {best,b,v};})()""")
        self.assertEqual(r["best"],{"3":1000})
        for d,val in SWEEP_BIAS.items():self.assertAlmostEqual(r["b"][d],val,delta=2e-6)
        for d,val in SWEEP_VAR.items():self.assertAlmostEqual(r["v"][d],val,delta=2e-6)

    def test_validation_limits(self):
        cases={"(20,0.05,1)":True,"(200,2,999999)":True,"(19,0.3,1)":False,"(201,0.3,1)":False,"(30,0.04,1)":False,
               "(30,2.01,1)":False,"(30,0.3,0)":False,"(30,0.3,1000000)":False,"(30.5,0.3,1)":False,"(30,NaN,1)":False}
        for args,ok in cases.items():
            with self.subTest(args=args):
                self.assertEqual(js("window.esaBiasVariance.valid"+args),ok)
                if not ok:self.assertIsNone(js("window.esaBiasVariance.analyze"+args))

    def test_lab_markup_en_ar(self):
        for rel,ar in ((MF+"underfitting/",False),("/ar"+MF+"underfitting/",True)):
            t=page(rel)
            with self.subTest(page=rel):
                self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
                self.assertEqual(t.count('<script src="/js/bias-variance-lab.js" defer></script>'),1)
                for i in ("esa-bv-n","esa-bv-sigma","esa-bv-seed","esa-bv-run","esa-bv-new","esa-bv-reset","esa-bv-status","esa-bv-chart","esa-bv-table"):
                    self.assertEqual(t.count('id="%s"'%i),1,i)
                self.assertIn('<tbody id="esa-bv-table" dir="ltr">',t)
                self.assertEqual('data-locale="ar"' in t,ar)
                self.assertIn(r"\operatorname{Var}\big(\hat{f}(x_0)\big)",t)
        lab=(ROOT/LAB).read_text(encoding="utf-8")
        self.assertNotIn("innerHTML",lab);self.assertNotIn("fetch(",lab)

class Pages(unittest.TestCase):
    def test_pairs_hreflang_and_home_links(self):
        p=pairs();layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");home=page("/ar/")
        for pid,en in NEW.items():
            with self.subTest(pair=pid):
                self.assertEqual(p[pid],{"en":en,"ar":"/ar"+en})
                self.assertIn('{%% elsif page.translation_pair == "%s" %%}'%pid,layout)
                for rel in (en,"/ar"+en):
                    t=page(rel);self.assertIn("translation_pair: %s\n"%pid,t);self.assertIn("learning_resource: true",t)
                    self.assertEqual(SLOT.findall(t),[])
                ar=page("/ar"+en)
                self.assertIn("lang: ar",ar);self.assertIn('<a href="%s" lang="en" dir="ltr">English version</a>'%en,ar)
                self.assertEqual(page(en).count('href="/ar%s" lang="ar" dir="rtl" hreflang="ar"'%en),1)
                self.assertEqual(home.count('href="/ar%s"'%en),1)
        self.assertEqual(home.count('href="/ar%s"'%BOOT),1)
        order=[home.index('href="/ar%s'%u) for u in (MF+"overfitting/",MF+"underfitting/",MF+"train-vs-test/",MF+"aic-bic/")]
        self.assertEqual(order,sorted(order))

    def test_arabic_chains(self):
        a=lambda rel:page("/ar"+rel)
        nav=lambda t:t[t.rindex('<div class="lesson-nav">'):]
        self.assertIn('href="/ar%sunderfitting/"'%MF,nav(a(MF+"overfitting/")))
        u=nav(a(MF+"underfitting/"));self.assertIn('href="/ar%soverfitting/"'%MF,u);self.assertIn('href="/ar%strain-vs-test/"'%MF,u)
        self.assertIn('href="/ar%sunderfitting/"'%MF,nav(a(MF+"train-vs-test/")))
        self.assertNotIn('href="%sunderfitting/" hreflang="en"'%MF,a(MF+"train-vs-test/"))
        ab=nav(a(MF+"aic-bic/"));self.assertIn('href="%smodel-comparison/" hreflang="en" lang="en" dir="ltr"'%MF,ab);self.assertIn('href="%smodel-selection-thinking/" hreflang="en"'%MF,ab)
        w=nav(a(SP+"what-is-variability/"));self.assertIn('href="/descriptive/center/reporting-center-properly/" hreflang="en"',w);self.assertIn('href="/ar%srange/"'%SP,w)
        r=nav(a(SP+"range/"));self.assertIn('href="/ar%swhat-is-variability/"'%SP,r);self.assertIn('href="/ar%sinterquartile-range/"'%SP,r)
        self.assertIn('href="/ar%srange/"'%SP,nav(a(SP+"interquartile-range/")))
        self.assertNotIn('href="%srange/" hreflang="en"'%SP,a(SP+"interquartile-range/"))
        cv=a(SP+"coefficient-of-variation/");self.assertEqual(cv.count('href="/ar%sreporting-spread-properly/"'%SP),3);self.assertNotIn('href="%sreporting-spread-properly/"'%SP,cv)
        rs=nav(a(SP+"reporting-spread-properly/"));self.assertIn('href="/ar%scoefficient-of-variation/"'%SP,rs);self.assertIn('href="/descriptive/shape/" hreflang="en"',rs)

    def test_aic_bic_formulas_example_and_label(self):
        en=page(MF+"aic-bic/");ar=page("/ar"+MF+"aic-bic/")
        for f in (r"\text{AIC} = 2k - 2\ln(\hat{L})",r"\text{BIC} = k\ln(n) - 2\ln(\hat{L})"):
            self.assertIn(f,en);self.assertIn(f,ar)
        self.assertEqual(ar.count('<div class="esa-math-ltr">'),2)
        self.assertIn("Score = Lack of Fit + Complexity Penalty",en);self.assertNotIn("Score = Model Fit + Complexity Penalty",en)
        self.assertIn("مقدار عدم الملاءمة",ar)
        c=math.log(330)-2
        for aic,bic,k in ((420,435,4),(405,428,6),(399,445,12)):self.assertEqual(round((bic-aic)/c),k)
        self.assertEqual(min((420,"A"),(405,"B"),(399,"C"))[1],"C");self.assertEqual(min((435,"A"),(428,"B"),(445,"C"))[1],"B")
        self.assertTrue(math.log(8)>2>math.log(7))
        for t in (en,ar):
            for s in ("420","435","405","428","399","445","n = 330"):self.assertIn(s,t)
        self.assertIn("k = 4, 6, 12",ar);self.assertIn("ln(n) &gt; 2",ar);self.assertIn("n ≥ 8",ar)

    def test_spread_examples(self):
        en=page(SP+"range/");ar=page("/ar"+SP+"range/")
        for data,rng in (([4,6,8,10,12],8),([65,70,75,80,95],30),([10,11,12,13,14],4),([10,11,12,13,100],90),([1,2,3,4,5],4),([1,1,1,1,5],4)):
            self.assertEqual(max(data)-min(data),rng)
            for t in (en,ar):self.assertIn(", ".join(map(str,data)),t)
        for f in (r"\operatorname{Range} = 12 - 4 = 8",r"\operatorname{Range} = 95 - 65 = 30",r"\operatorname{Range} = 14 - 10 = 4",r"\operatorname{Range} = 100 - 10 = 90"):
            self.assertIn(f,ar)
        self.assertEqual(ar.count('<div class="esa-math-ltr">'),5)
        w=page("/ar"+SP+"what-is-variability/")
        for d in ([48,49,50,51,52],[10,20,50,80,90]):
            self.assertEqual(sum(d)/5,50);self.assertEqual(sorted(d)[2],50);self.assertIn(", ".join(map(str,d)),w)
        rs=page("/ar"+SP+"reporting-spread-properly/")
        for s in ("82.4","7.8","n = 1,250","12.847392","12.85","170.4","8.2","72.1","11.4","78.4","8.1","58,000","44,000–71,000","12%"):
            self.assertIn(s,rs)
        self.assertNotIn("$",rs)

    def test_arabic_bootstrap_rebuilt(self):
        ar=page("/ar"+BOOT);en=page(BOOT)
        for s in ('<div class="badge-row">','<div class="lesson-nav">','<div class="summary-box">'):self.assertIn(s,ar)
        self.assertEqual(ar.count("{% include lab-noscript.html %}"),1)
        for i in ("esa-bootstrap-lab","esa-boot-data","esa-boot-seed","esa-boot-reps","esa-boot-run","esa-boot-status","esa-boot-stats","esa-boot-plot"):
            self.assertEqual(ar.count('id="%s"'%i),1,i);self.assertEqual(en.count('id="%s"'%i),1,i)
        self.assertEqual(len(re.findall(r"<h2>",en)),len(re.findall(r"<h2>",ar)))   # same lesson sections and takeaways
        for s in ("5, 7, 8, 10","5, 5, 8, 10","7, 7, 10, 10","5, 7, 7, 8","3, 5, 6, 8, 10, 12"):self.assertIn(s,ar);self.assertIn(s,en)
        nav=ar[ar.rindex('<div class="lesson-nav">'):]
        self.assertIn('href="/ar/inference/assumptions-robustness/robust-alternatives-nonparametric/"',nav)
        self.assertIn('href="/ar/inference/assumptions-robustness/sensitivity-analysis-and-specification/"',nav)
        self.assertIn("translation_pair: bootstrap",ar);self.assertNotIn('class="container"',ar)

class FormulaSlotAudit(unittest.TestCase):
    def test_foundations_and_probability_have_no_empty_formula_slots(self):
        slot=re.compile(r'<p[^>]*>([^<]{0,400}?):\s*</p>\s*(?=<(?:h2|h3|h4|/div|/section)\b)')
        for sec in ("foundations","probability"):
            files=sorted((ROOT/sec).rglob("index.md"))
            self.assertGreater(len(files),30)
            for f in files:
                with self.subTest(page=str(f.relative_to(ROOT))):
                    self.assertEqual(slot.findall(f.read_text(encoding="utf-8")),[])
        t=page("/foundations/what-is-statistics/")
        x=[170,175,168,180,172];m=sum(x)/5;ss=sum((v-m)**2 for v in x)
        self.assertEqual((m,ss,ss/4),(173,88,22));self.assertEqual(f"{math.sqrt(22):.2f}","4.69");self.assertEqual(f"{math.sqrt(22)/math.sqrt(5):.2f}","2.10")
        for s in ("88 cm²","22 cm²","4.69 cm","2.10 cm"):self.assertIn(s,t)

if __name__=="__main__":
    unittest.main()
