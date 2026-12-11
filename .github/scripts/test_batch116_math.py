"""Batch #116: skewness explorer (js/skewness-lab.js) checked against frozen SciPy 1.18.1 / pandas
3.0.5 references (g1 = skew(bias=True), G1 = skew(bias=False) = Series.skew(), b1 = g1((n-1)/n)^1.5)
and an independent NumPy simulation (200,000 samples, seed 20261211); Shape unit audit fixes
(Empirical Rule vs Chebyshev, normal / t3 / uniform coverage, Shiffler's maximum z bound, von Hippel's
binomial counterexample, rebuilt Normal Distribution lesson, chain repair); five new Arabic Shape
lessons; Arabic Center and Spread hubs; and a guard that every meta description is 70-200 characters."""
import html
import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
LAB="js/skewness-lab.js"
SH="/descriptive/shape/"
LESSONS=("why-shape-matters","symmetry-and-skewness","skewness-and-center-choice","tails-outliers-and-extremes","normal-distribution-concept")
NEW={s:SH+s+"/" for s in LESSONS}
HUBS={"center-hub":"/descriptive/center/","spread-hub":"/descriptive/spread/"}

def js(expression,f=LAB):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document,Float64Array});
console.log(JSON.stringify(%s));'''%expression
    p=subprocess.run(["node","-e",runner,str(ROOT/f)],text=True,capture_output=True,check=True)
    return json.loads(p.stdout)

def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):return html.unescape(re.sub(r"<[^>]+>"," ",t))

def pairs():
    out={};cur=None
    for line in (ROOT/"_data/translations.yml").read_text(encoding="utf-8").splitlines():
        m=re.match(r'^- id:\s*(\S+)\s*$',line)
        if m:cur=m.group(1);out[cur]={};continue
        m=re.match(r'^\s+(en|ar):\s*(\S+)\s*$',line)
        if m and cur:out[cur][m.group(1)]=m.group(2)
    return out

def front(rel):
    head=page(rel).split("---",2)[1]
    return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',head,re.M))

# Frozen SciPy / NumPy references (numpy.random.default_rng(116) for the random cases).
REF=json.loads('''[{"x": [2, 3, 3, 4, 4, 5, 6, 7, 9, 15], "g1": 1.4380562577948226, "G1": 1.7053249417837153, "b1": 1.227833958084275, "median": 4.5, "sd": 3.8528488738133038, "se": 0.6870429186215167, "pearson": 1.0122379900512497}, {"x": [1, 2, 3], "g1": 0.0, "G1": 0.0, "b1": 0.0, "median": 2.0, "sd": 1.0, "se": 1.224744871391589, "pearson": 0.0}, {"x": [10, 11, 12, 13, 14, 15, 100], "g1": 2.0298506528524665, "G1": 2.630987147526149, "b1": 1.6108084576690707, "median": 13.0, "sd": 33.115957885386116, "se": 0.7937253933193772, "pearson": 1.0870891950217934}, {"x": [-5, 1, 1, 2, 3], "g1": -1.2332361516034986, "G1": -1.8383999115304395, "b1": -0.8824319575346111, "median": 1.0, "sd": 3.1304951684997055, "se": 0.9128709291752769, "pearson": -0.5749889084999459}, {"x": [100000000.0, 100000001.0, 100000003.0, 100000010.0], "g1": 0.9067529857542798, "G1": 1.5705422412411907, "b1": 0.5889533404654467, "median": 100000002.0, "sd": 4.509249752822894, "se": 1.01418510567422, "pearson": 0.9979487157886733}, {"x": [0.5, -2.25, 7.75, 3.0, 3.0, 1.0], "g1": 0.48150179009225946, "G1": 0.6593234797816201, "b1": 0.3662908221009001, "median": 2.0, "sd": 3.352859476128796, "se": 0.8451542547285166, "pearson": 0.14912644074701825}, {"x": [5.95, 10.26, 21.64, 2.62, 9.19], "g1": 0.863410263905663, "G1": 1.2870960283760635, "b1": 0.6178060936205106, "median": 9.19, "sd": 7.194739050167143, "se": 0.9128709291752769, "pearson": 0.30939273606431694}, {"x": [61.85, 54.47, 41.93, 42.82, 50.41, 62.58, 46.09, 58.87, 40.96, 46.7, 46.61, 56.46], "g1": 0.2630836724680372, "G1": 0.3022601275547863, "b1": 0.23089315299323956, "median": 48.555, "sd": 7.78917445152974, "se": 0.6373020054525532, "pearson": 0.86947596849239}, {"x": [51.64, 62.4, 49.78, 48.01, 54.14, 41.74, 44.88, 45.16, 49.21, 41.29, 33.58, 33.88, 40.17, 60.53, 54.39, 52.53, 51.12, 52.91, 32.42, 53.36, 46.3, 47.25, 50.01, 53.94, 49.08, 35.37, 42.43, 50.87, 45.49, 59.55, 50.14, 68.45, 39.36, 49.4, 62.98, 52.13, 47.31, 42.08, 31.46, 54.21], "g1": -0.02808928278976392, "G1": -0.029195730960506466, "b1": -0.02704254580216912, "median": 49.305, "sd": 8.511182896335374, "se": 0.37378336538586837, "pearson": -0.3634923650074614}, {"x": [44.32, 54.62, 49.71, 54.25, 48.8, 52.55, 57.1, 41.88, 25.99, 47.6, 57.68, 44.53, 46.2, 64.16, 41.27, 53.42, 50.07, 43.9, 40.17, 48.76, 34.87, 40.17, 50.98, 46.73, 42.51, 52.89, 49.99, 38.84, 46.89, 53.33, 62.39, 38.67, 38.74, 50.11, 49.02, 61.81, 38.65, 55.2, 56.73, 60.68, 56.57, 61.6, 54.94, 52.98, 60.57, 47.42, 63.78, 50.24, 51.98, 35.78, 54.23, 66.31, 54.27, 59.45, 33.05, 52.65, 55.12, 39.72, 46.47, 63.85, 54.6, 47.55, 54.44, 47.75, 61.55, 59.17, 49.54, 32.47, 43.19, 51.61, 51.39, 46.92, 62.23, 46.62, 58.69, 41.61, 31.3, 55.4, 44.8, 63.92, 59.82, 43.44, 43.4, 39.95, 51.92, 30.05, 54.44, 47.26, 50.32, 58.4, 42.72, 41.98, 40.2, 55.33, 33.0, 49.87, 55.94, 45.34, 42.83, 60.72, 44.19, 49.01, 37.76, 61.48, 50.89, 54.34, 39.95, 51.83, 50.44, 48.79, 43.87, 59.91, 34.02, 45.78, 64.93, 56.92, 58.24, 48.2, 43.71, 61.46, 47.05, 45.6, 42.75, 64.37, 42.67, 66.75, 50.4, 44.96, 56.46, 57.42, 43.62, 51.76, 52.4, 50.12, 36.1, 60.7, 44.73, 59.38, 44.74, 43.58, 50.2, 49.36, 50.92, 45.76, 39.41, 58.48, 37.64, 53.82, 56.94, 44.91, 49.14, 44.74, 54.17, 56.96, 50.18, 56.02, 43.97, 35.29, 48.07, 47.12, 54.12, 70.67, 33.38, 45.43, 39.35, 48.4, 43.89, 46.54, 44.14, 49.68, 57.21, 58.7, 56.57, 50.69, 41.92, 55.08, 43.85, 54.48, 51.65, 55.82, 45.14, 42.03, 43.28, 43.32, 49.7, 56.38, 44.14, 59.19, 52.53, 56.89, 46.25, 56.39, 46.64, 53.23, 47.37, 49.37, 44.24, 50.51, 62.54, 55.27], "g1": -0.1249797591417921, "G1": -0.1259261800027515, "b1": -0.12404358361171033, "median": 49.79, "sd": 8.084807453352797, "se": 0.1719247962911448, "pearson": -0.03488023699105362}]''')
# Frozen independent NumPy simulation, 200,000 samples (seed 20261211): average G1, g1, b1 and SD(G1).
NUMPY_MC={("exponential",20):(1.428,1.319,1.221,0.679),("lognormal",20):(1.115,1.03,0.954,0.707),("normal",20):(0.001,0.001,0.001,0.513)}

class SkewnessLab(unittest.TestCase):
    def test_against_scipy_references(self):
        out=js("%s.map(c=>window.esaSkewness.analyze(c.x))"%json.dumps(REF))
        for c,r in zip(REF,out):
            with self.subTest(x=c["x"][:4]):
                for k in ("g1","G1","b1","median","sd","se","pearson"):
                    self.assertLess(abs(r[k]-c[k]),1e-9*max(1.0,abs(c[k])),k)
                self.assertLessEqual(abs(r["b1"]),abs(r["g1"]));self.assertLessEqual(abs(r["g1"]),abs(r["G1"]))

    def test_default_example_numbers(self):
        r=js("window.esaSkewness.analyze([2,3,3,4,4,5,6,7,9,15])")
        self.assertEqual([f"{r[k]:.3f}" for k in ("g1","G1","b1","se")],["1.438","1.705","1.228","0.687"])
        self.assertEqual(f"{r['G1']/r['se']:.1f}","2.5")
        se=js("[10,20,50,100].map(n=>window.esaSkewness.seG1(n))")
        self.assertEqual([f"{v:.3f}" for v in se[:3]],["0.687","0.512","0.337"])
        # Factors relating the coefficients at n = 100 are within 2% of 1.
        self.assertLess(abs(math.sqrt(100*99)/98-1),0.02);self.assertLess(abs((99/100)**1.5-1),0.02)
        for p in (NEW["symmetry-and-skewness"],"/ar"+NEW["symmetry-and-skewness"]):
            t=page(p)
            for s in ("1.438","1.705","1.228","0.687","0.512","0.337","2.5","1.297","1.405","1.201","0.700","0.31","3.05","0.515","1.750","200,000","0.03"):
                self.assertIn(s,t,(p,s))

    def test_simulation_defaults_and_numpy(self):
        d=js("window.esaSkewness.simulate(20,'exponential',116)")
        self.assertEqual(d["reps"],2000)
        self.assertEqual([f"{d[k]['avg']:.3f}" for k in ("g1","G1","b1")],["1.297","1.405","1.201"])
        self.assertEqual((f"{d['G1']['sd']:.3f}",f"{d['G1']['lo']:.2f}",f"{d['G1']['hi']:.2f}"),("0.700","0.31","3.05"))
        n=js("window.esaSkewness.simulate(20,'normal',116)");self.assertEqual(f"{n['G1']['sd']:.3f}","0.515")
        self.assertAlmostEqual(js("window.esaSkewness.TRUE_SKEW.lognormal"),(math.exp(.25)+2)*math.sqrt(math.exp(.25)-1),places=12)
        for (dist,size),(G,g,b,sd) in NUMPY_MC.items():
            with self.subTest(dist=dist):
                r=js("window.esaSkewness.simulate(%d,'%s',7,20000)"%(size,dist))
                self.assertLess(abs(r["G1"]["avg"]-G),0.03);self.assertLess(abs(r["g1"]["avg"]-g),0.03);self.assertLess(abs(r["b1"]["avg"]-b),0.03)
                self.assertLess(abs(r["G1"]["sd"]-sd),0.03)
                if dist=="normal":self.assertLess(abs(r["G1"]["sd"]-js("window.esaSkewness.seG1(20)")),0.02)
        # Default results agree with the independent simulation within 0.03.
        self.assertLess(abs(d["G1"]["avg"]-1.428),0.03);self.assertLess(abs(d["g1"]["avg"]-1.319),0.03)

    def test_validation_and_reproducibility(self):
        for expr,code in (("'1 2'","count"),("'1, x, 3'","number"),("'1, 2, 2e10'","range")):
            with self.subTest(expr=expr):self.assertEqual(js("window.esaSkewness.parseData(%s)"%expr).get("error"),code)
        self.assertEqual(js("window.esaSkewness.parseData(Array(501).fill(1).join(','))")["error"],"count")
        self.assertEqual(js("window.esaSkewness.analyze([4,4,4,4])")["error"],"constant")
        self.assertEqual(js("window.esaSkewness.analyze([1,2])")["error"],"count")
        self.assertEqual(js("window.esaSkewness.parseData('1, 2;3  4')"),{"values":[1,2,3,4]})
        a=js("window.esaSkewness.simulate(15,'lognormal',42)");b=js("window.esaSkewness.simulate(15,'lognormal',42)");self.assertEqual(a,b)
        s=js("window.esaSkewness.analyze([1,2,3,4,5])");self.assertEqual((s["g1"],s["G1"],s["b1"]),(0,0,0))

class ShapeAudit(unittest.TestCase):
    def test_empirical_rule_and_chebyshev(self):
        # Frozen SciPy: 2*norm.cdf(k)-1 and t(3) coverage at k*sqrt(3); uniform k/sqrt(3).
        norm=(0.6826894921370859,0.9544997361036416,0.9973002039367398);t3=(0.8183098861837905,0.9594806736461661,0.986153167011141)
        self.assertEqual([f"{100*v:.2f}%" for v in norm],["68.27%","95.45%","99.73%"])
        self.assertEqual([f"{100*v:.1f}%" for v in t3],["81.8%","95.9%","98.6%"])
        self.assertEqual(f"{100/math.sqrt(3):.1f}%","57.7%");self.assertEqual(f"{100*(1-1/9):.1f}%","88.9%")
        self.assertEqual(round((1-t3[2])/(1-norm[2])),5)
        t=page(SH+"empirical-rule/")
        for s in ("68.27%, 95.45% and 99.73%","1.96 standard deviations","57.7%","81.8%","95.9%","98.6%","at least 75%","at least 88.9%","Chebyshev"):
            self.assertIn(s,t)
        self.assertNotIn("The rule works because bell-shaped distributions are symmetric.",t)
        for block in re.findall(r"\\\[(.*?)\\\]",t,re.S):self.assertLessEqual(len(re.sub(r"\s+","",block)),70,block)

    def test_z_score_limits(self):
        cap=lambda n:(n-1)/math.sqrt(n)
        self.assertEqual(f"{cap(10):.2f}","2.85");self.assertLess(cap(10),3);self.assertGreater(cap(11),3)
        x=[10,11,12,13,14,15,100];m=sum(x)/7;s=math.sqrt(sum((v-m)**2 for v in x)/6)
        self.assertEqual((m,f"{s:.1f}",f"{(100-m)/s:.2f}"),(25,"33.1","2.26"))
        t=page(SH+"z-scores/")
        for v in ("2.85","n = 11","2.26","33.1","Shiffler","masking"):self.assertIn(v,t)
        self.assertEqual(t.count(r"\["),3)  # test_search keeps exactly three display formulas here

    def test_mean_median_counterexample(self):
        # Frozen SciPy binom(10, 0.09): mean 0.9, median 1, skewness 0.9061, P(X=0) = 0.3894.
        self.assertEqual(f"{0.906091176980121:+.2f}","+0.91");self.assertEqual(f"{0.3894161181181073:.3f}","0.389")
        for p in (SH+"skewness-and-center-choice/","/ar"+SH+"skewness-and-center-choice/"):
            t=page(p)
            for s in ("+0.91","0.389","0.9","jse.amstat.org/v13n2/vonhippel.html","13(2)"):self.assertIn(s,t,(p,s))
            self.assertNotRegex(t,r"Mean < Median|Mean > Median")

    def test_chain_and_rebuilt_normal_page(self):
        tails=page(SH+"tails-outliers-and-extremes/");emp=page(SH+"empirical-rule/");nd=page(SH+"normal-distribution-concept/")
        self.assertNotIn('href="/descriptive/shape/empirical-rule/"',tails);self.assertEqual(tails.count('href="/descriptive/shape/normal-distribution-concept/"'),2)
        self.assertNotIn('href="/descriptive/shape/tails-outliers-and-extremes/"',emp);self.assertEqual(emp.count('href="/descriptive/shape/normal-distribution-concept/"'),2)
        self.assertNotIn("Under Construction",nd);self.assertIn('label: "The Normal Distribution (Conceptual)"',nd);self.assertIn("try {",nd)
        self.assertIn('"/descriptive/shape/normal-distribution-concept/": "The Normal Distribution (Conceptual)"',page(SH))
        self.assertNotIn("Kurtosis",page(SH+"why-shape-matters/"))
        self.assertIn("The normal distribution as a reference model",page(SH+"shape-in-reporting/"))
        for rel in (SH+"normal-distribution-concept/","/ar"+SH+"normal-distribution-concept/",SH+"symmetry-and-skewness/","/ar"+SH+"symmetry-and-skewness/"):
            for block in re.findall(r"\\\[(.*?)\\\]",page(rel),re.S):self.assertLessEqual(len(re.sub(r"\s+","",block)),70,(rel,block))

class MetaDescriptions(unittest.TestCase):
    def test_all_descriptions_70_to_200(self):
        bad=[]
        for f in list(ROOT.glob("**/*.md"))+list(ROOT.glob("**/*.html")):
            rel=f.relative_to(ROOT).as_posix()
            if rel.startswith(("_site/","node_modules/","vendor/","_layouts/","_includes/",".github/")):continue
            t=f.read_text(encoding="utf-8",errors="replace")
            m=re.match(r"---\n(.*?)\n---",t,re.S)
            if not m:continue
            d=re.search(r'^description:\s*(.*)$',m.group(1),re.M)
            if not d:continue
            v=d.group(1).strip()
            if len(v)>=2 and v[0]==v[-1] and v[0] in "\"'":v=v[1:-1].replace('\\"','"')
            if not 70<=len(v)<=200:bad.append((rel,len(v)))
        self.assertEqual(bad,[])

class ArabicPages(unittest.TestCase):
    def test_pairs_front_matter_hreflang_home(self):
        p=pairs();layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        allp=dict(NEW);allp.update(HUBS)
        for pid,en in allp.items():
            with self.subTest(pair=pid):
                ar="/ar"+en
                self.assertEqual(p[pid],{"en":en,"ar":ar})
                fe,fa=front(en),front(ar)
                self.assertEqual((fe["translation_pair"],fa["translation_pair"]),(pid,pid))
                self.assertEqual((fa["lang"],fa["permalink"],fe["permalink"]),("ar",ar,en))
                self.assertTrue(70<=len(fa["description"])<=200);self.assertNotEqual(fa["title"],fe["title"])
                self.assertIn('{%% elsif page.translation_pair == "%s" %%}'%pid,layout)
                self.assertIn('hreflang="ar" href="{{ site.url }}%s"'%ar,layout)
                self.assertIn('<p><a href="%s">'%ar,home)
                self.assertIn('href="%s" lang="ar" dir="rtl" hreflang="ar"'%ar,page(en))
                self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page(ar))
        order=[home.index('<p><a href="/ar%s">'%NEW[k]) for k in LESSONS]
        self.assertEqual(order,sorted(order))
        self.assertGreater(order[0],home.index('<p><a href="/ar/descriptive/center/reporting-center-properly/">'))
        self.assertLess(order[-1],home.index('<p><a href="/ar/inference/classical-tests/mcnemar-test/">'))

    def test_same_numbers_and_code(self):
        for pid,vals in (("symmetry-and-skewness",["2, 3, 3, 4, 4, 5, 6, 7, 9, 15","n = 100","2%","scipy.stats.skew(x)","bias=False","Series.skew()","type = 3"]),
                         ("skewness-and-center-choice",["0.09","0.9","0.389","+0.91","78,000","52,000"]),
                         ("tails-outliers-and-extremes",["10, 11, 12, 13, 14, 15, 100","60–90","100"]),
                         ("normal-distribution-concept",["70","10","5","N(0,\\,1)","\\sigma\\sqrt{2\\pi}"]),
                         ("why-shape-matters",[])):
            en,ar=text(page(NEW[pid])),text(page("/ar"+NEW[pid]))
            for v in vals:
                with self.subTest(pair=pid,value=v):self.assertIn(v,en);self.assertIn(v,ar)
            fe=re.findall(r"\\\[(.*?)\\\]",page(NEW[pid]),re.S);fa=re.findall(r"\\\[(.*?)\\\]",page("/ar"+NEW[pid]),re.S)
            self.assertEqual([re.sub(r"\s+","",f) for f in fe],[re.sub(r"\s+","",f) for f in fa],pid)
            ar_raw=page("/ar"+NEW[pid])
            for block in re.findall(r"\\\[.*?\\\]",ar_raw,re.S):
                self.assertIn('<div class="esa-math-ltr">\n'+block,ar_raw,pid)

    def test_arabic_lab_reuses_ids(self):
        en,ar=page(NEW["symmetry-and-skewness"]),page("/ar"+NEW["symmetry-and-skewness"])
        self.assertIn('data-locale="ar"',ar)
        for t in (en,ar):self.assertEqual(t.count("{% include lab-noscript.html %}"),1);self.assertEqual(t.count('src="/js/skewness-lab.js"'),1)
        self.assertEqual(sorted(set(re.findall(r'id="(esa-sk-[a-z]+)"',en))),sorted(set(re.findall(r'id="(esa-sk-[a-z]+)"',ar))))
        lab=(ROOT/LAB).read_text(encoding="utf-8");self.assertIn('root.dataset.locale==="ar"',lab);self.assertIn("الخطأ المعياري",lab)

    def test_arabic_chain_and_hubs(self):
        a="/ar"+SH
        chain=list(LESSONS)
        for prev,cur in zip(chain,chain[1:]):
            with self.subTest(link=prev+"->"+cur):
                self.assertIn('href="%s%s/"'%(a,cur),page(a+prev+"/"))
                self.assertIn('href="%s%s/"'%(a,prev),page(a+cur+"/"))
        self.assertIn('href="/ar/descriptive/spread/reporting-spread-properly/"',page(a+"why-shape-matters/"))
        self.assertIn('href="/ar/descriptive/shape/why-shape-matters/"',page("/ar/descriptive/spread/reporting-spread-properly/"))
        nd=page(a+"normal-distribution-concept/")
        self.assertIn('href="/descriptive/shape/empirical-rule/" hreflang="en" lang="en" dir="ltr"',nd)
        self.assertIn('href="/ar/probability/lln-clt/central-limit-theorem/"',nd)
        mv=page("/ar/descriptive/center/mean-vs-median/")
        self.assertEqual(mv.count('href="/ar/descriptive/center/"'),2);self.assertNotIn('href="/ar/"',mv)
        ch,sh=page("/ar/descriptive/center/"),page("/ar/descriptive/spread/")
        for hub,base,slugs in ((ch,"/ar/descriptive/center/",("what-is-center","arithmetic-mean","median","mode","mean-vs-median","weighted-mean","trimmed-mean","winsorized-mean","center-for-ordinal-data","reporting-center-properly")),
                               (sh,"/ar/descriptive/spread/",("what-is-variability","range","interquartile-range","variance","standard-deviation","coefficient-of-variation","reporting-spread-properly"))):
            pos=[hub.index('<h3><a href="%s%s/">'%(base,s)) for s in slugs]
            self.assertEqual(pos,sorted(pos))
            for s in slugs:self.assertTrue((ROOT/base.strip("/")/s/"index.md").exists(),s)
        self.assertIn('href="/ar/descriptive/spread/"',ch);self.assertIn('href="/ar/descriptive/shape/why-shape-matters/"',sh)

if __name__=="__main__":unittest.main()
