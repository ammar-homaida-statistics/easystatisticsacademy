"""Batch #108: Type S / Type M error explorer checked against frozen SciPy 1.18.1 references
(scipy.stats.norm and scipy.integrate.quad of |x| over the rejection region), an independent
pure-Python midpoint integration with statistics.NormalDist, and its own seeded simulation; the
corrected English power-block lessons; the bilingual sensitivity lab; four new Arabic lessons,
their pairs, hreflang branches, Arabic home links and the Arabic lesson chain."""
import json
import math
import re
import subprocess
import unittest
from pathlib import Path
from statistics import NormalDist

ROOT=Path(__file__).resolve().parents[2]
LAB="js/type-sm-error-lab.js"
N=NormalDist()

def js(expression,f=LAB):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
console.log(JSON.stringify(%s,(k,v)=>v instanceof Float64Array?undefined:v));'''%expression
    p=subprocess.run(["node","-e",runner,str(ROOT/f)],text=True,capture_output=True,check=True)
    return json.loads(p.stdout)

def front_matter(path):
    text=path.read_text(encoding="utf-8");head=text.split("---",2)[1] if text.startswith("---") else ""
    return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',head,re.M))

def pairs():
    out={};cur=None
    for line in (ROOT/"_data/translations.yml").read_text(encoding="utf-8").splitlines():
        m=re.match(r'^- id:\s*(\S+)\s*$',line)
        if m:cur=m.group(1);out[cur]={};continue
        m=re.match(r'^\s+(en|ar):\s*(\S+)\s*$',line)
        if m and cur:out[cur][m.group(1)]=m.group(2)
    return out

def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")

# (D, s, alpha) -> power, Type S rate, exaggeration ratio.
# References: scipy.stats.norm.sf/cdf and scipy.integrate.quad(|x| phi(x - D/s)) over |x| >= z.
REF=[[1,1,0.05,0.17007504575308752,0.009045271962580561,2.49092844250335],
     [0.05,1,0.05,0.050286425739456804,0.4418190412628931,46.77115987858842],
     [2,1,0.1,0.638893803326934,0.00020938067312924302,1.2931200366364721],
     [0.5,0.3162277660168379,0.05,0.3526080824447026,0.000565015801567178,1.6662413917326253],
     [0.5,0.1414213562373095,0.05,0.9424375431875084,2.067031414641708e-08,1.0346060155526027],
     [3,2,0.01,0.14102472742683703,0.0001625624306828265,2.0574338527816862],
     [0.001,0.02,0.1,0.10042408152856852,0.4486134701570412,41.2703328379342],
     [10,0.5,0.05,1.0,3.477707543957968e-107,0.9999999999999998]]

def midpoint(D,s,alpha,steps=200000):
    """Independent reference: midpoint rule for P(|X| >= z) and E[|X|; |X| >= z], X ~ N(D/s, 1)."""
    z=N.inv_cdf(1-alpha/2);l=D/s;hi=l+12;h=(hi-z)/steps;up=0.0;upm=0.0
    for i in range(steps):
        x=z+(i+.5)*h;f=N.pdf(x-l)*h;up+=f;upm+=x*f
    lo_start,lo_end=-l-12,-z;h2=(lo_end-lo_start)/steps;pl=0.0;plm=0.0
    for i in range(steps):
        x=lo_start+(i+.5)*h2;f=N.pdf(x-l)*h2;pl+=f;plm+=-x*f
    power=up+pl
    return power,pl/power,(upm+plm)/power/l

class TypeSMLab(unittest.TestCase):
    def test_formulas_match_scipy(self):
        for D,s,a,pw,ts,ex in REF:
            with self.subTest(D=D,s=s,alpha=a):
                r=js("window.esaTypeSM.analytic(%r,%r,%r)"%(D,s,a))
                self.assertLess(abs(r["power"]-pw)/pw,1e-10)
                self.assertLess(abs(r["typeS"]-ts),max(1e-12,1e-9*ts))
                self.assertLess(abs(r["exaggeration"]-ex)/ex,1e-10)
                self.assertAlmostEqual(r["minSig"],N.inv_cdf(1-a/2)*s,places=9)

    def test_independent_midpoint_integration(self):
        for D,s,a in ((1,1,0.05),(0.5,0.3162277660168379,0.05),(3,2,0.01),(0.05,1,0.05)):
            with self.subTest(D=D,s=s,alpha=a):
                r=js("window.esaTypeSM.analytic(%r,%r,%r)"%(D,s,a));pw,ts,ex=midpoint(D,s,a)
                self.assertLess(abs(r["power"]-pw),1e-7)
                self.assertLess(abs(r["typeS"]-ts),1e-6)
                self.assertLess(abs(r["exaggeration"]-ex)/ex,1e-6)

    def test_limits(self):
        # D/s -> 0: power -> alpha and Type S -> 1/2; large D/s: power -> 1, ratio -> 1, Type S -> 0.
        r=js("window.esaTypeSM.analytic(0.05,1,0.05)")
        self.assertLess(abs(r["power"]-0.05),5e-4);self.assertLess(abs(r["typeS"]-0.5),0.06)
        r=js("window.esaTypeSM.analytic(20,1,0.01)")
        self.assertEqual(r["power"],1);self.assertLess(r["typeS"],1e-80);self.assertLess(abs(r["exaggeration"]-1),1e-12)
        # The exaggeration ratio decreases and power increases as D/s grows.
        seq=[js("window.esaTypeSM.analytic(%r,1,0.05)"%d) for d in (0.25,0.5,1,2,3,4)]
        for a,b in zip(seq,seq[1:]):
            self.assertGreater(b["power"],a["power"]);self.assertLess(b["exaggeration"],a["exaggeration"])
            self.assertLess(b["typeS"],a["typeS"])

    def test_input_validation(self):
        for expr in ("analytic(0,1,0.05)","analytic(1,0,0.05)","analytic(1,1,0.02)","analytic(21,1,0.05)",
                     "analytic(0.04,1,0.05)","analytic(1001,100,0.05)","analytic(NaN,1,0.05)",
                     "simulate(1,1,0.05,0)","simulate(1,1,0.05,1.5)","simulate(1,1,0.05,1000000)"):
            with self.subTest(expr=expr):self.assertIsNone(js("window.esaTypeSM."+expr))
        self.assertIsNotNone(js("window.esaTypeSM.analytic(0.05,1,0.05)"))
        self.assertIsNotNone(js("window.esaTypeSM.analytic(20,1,0.1)"))

    def test_seeded_simulation_is_deterministic_and_agrees(self):
        a=js("window.esaTypeSM.simulate(1,1,0.05,2026)");b=js("window.esaTypeSM.simulate(1,1,0.05,2026)")
        self.assertEqual(a,b);self.assertEqual(a["n"],20000)
        for D,s,seed in ((1,1,2026),(0.5,0.3162277660168379,7),(2,1,99)):
            with self.subTest(D=D,s=s,seed=seed):
                sim=js("window.esaTypeSM.simulate(%r,%r,0.05,%d)"%(D,s,seed));r=js("window.esaTypeSM.analytic(%r,%r,0.05)"%(D,s))
                se=math.sqrt(r["power"]*(1-r["power"])/sim["n"])
                self.assertLess(abs(sim["power"]-r["power"]),4.5*se)
                self.assertLess(abs(sim["exaggeration"]-r["exaggeration"])/r["exaggeration"],0.03)

    def test_generator_moments(self):
        m=js("(()=>{const e=window.esaTypeSM.normals(2026,200000);let m=0,v=0,k=0;for(const x of e)m+=x;m/=e.length;"
             "for(const x of e){v+=(x-m)**2;k+=(x-m)**4;}v/=e.length-1;return [m,v,k/e.length/v/v];})()")
        self.assertLess(abs(m[0]),4.5/math.sqrt(200000));self.assertLess(abs(m[1]-1),4.5*math.sqrt(2/200000))
        self.assertLess(abs(m[2]-3),0.06)

class EnglishLessons(unittest.TestCase):
    def test_underpowered_fix_and_numbers(self):
        t=page("/inference/power-sample-size/underpowered-studies/")
        self.assertNotRegex(t,r"Consider two studies investigating the same effect\.\s*</p>\s*<p>")
        z=N.inv_cdf(.975)
        for n,se,pw,lo,mean in ((20,"0.316","0.353","0.620","0.833 (1.67 × d)"),(100,"0.141","0.942","0.277","0.517 (1.03 × d)")):
            s=math.sqrt(2/n);r=js("window.esaTypeSM.analytic(0.5,%r,0.05)"%s)
            self.assertEqual(f"{s:.3f}",se);self.assertEqual(f"{r['power']:.3f}",pw);self.assertEqual(f"{z*s:.3f}",lo)
            self.assertEqual(f"{0.5*r['exaggeration']:.3f} ({r['exaggeration']:.2f} × d)",mean)
            self.assertIn("<td>%d</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td>"%(n,se,pw,lo,mean),t)
        # Exact two-sample t powers quoted on the page (SciPy 1.18.1 nct): 0.3379 and 0.9404.
        self.assertIn("(0.338 and 0.940)",t)
        r=js("window.esaTypeSM.analytic(1,1,0.05)")
        self.assertEqual(f"{r['power']:.3f}","0.170");self.assertEqual(round(1/r["typeS"]),111)
        self.assertIn("power 0.170",t);self.assertIn("roughly 1 in 110",t)
        self.assertLessEqual(0.5/math.sqrt(20000),0.0036)
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
        self.assertIn("for a specified effect misses an effect of exactly that size",t)

    def test_precision_table(self):
        t=page("/inference/power-sample-size/precision-vs-detectability/")
        for se,d,shown in ((0.5,0.5,"0.170"),(0.5,3,"&gt; 0.999"),(2,10,"0.999")):
            l=d/se;p=N.cdf(l-1.96)+N.cdf(-l-1.96)
            self.assertEqual(f"{p:.3f}" if p<0.9995 else "&gt; 0.999",shown)
        self.assertIn("<td>±0.98</td>",t);self.assertIn("<td>±3.92</td>",t)
        self.assertNotIn("High precision means estimates tend to fall close to the true value.",t)

    def test_software_page(self):
        t=page("/inference/power-sample-size/software-and-power-analysis/")
        for code in ("power.t.test","power.prop.test","pwr.t.test","statsmodels.stats.power","PROC POWER","PROC GLMPOWER"):
            self.assertIn(code,t)
        self.assertIn("Hoenig &amp; Heisey, 2001",t)

    def test_sensitivity_page_structure(self):
        t=page("/inference/assumptions-robustness/sensitivity-analysis-and-specification/")
        self.assertLess(t.index("<h1>"),t.index('id="esa-sensitivity-lab"'))
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1);self.assertNotIn("<noscript>",t)
        self.assertEqual(t.count('src="/js/sensitivity-summary-lab.js"'),1)
        self.assertNotIn("Confidence intervals overlap substantially",t)

    def test_sensitivity_math_unchanged(self):
        r=js("window.esaSensitivityMath.summarize(11)","js/sensitivity-summary-lab.js")
        self.assertAlmostEqual(r["mean"],96/11,places=12);self.assertEqual(r["median"],9)
        self.assertAlmostEqual(r["trimmed"],79/9,places=12)

NEW={"precision-vs-detectability":"/inference/power-sample-size/precision-vs-detectability/",
     "underpowered-studies":"/inference/power-sample-size/underpowered-studies/",
     "software-and-power-analysis":"/inference/power-sample-size/software-and-power-analysis/",
     "sensitivity-analysis-and-specification":"/inference/assumptions-robustness/sensitivity-analysis-and-specification/"}

class ArabicLessons(unittest.TestCase):
    def test_pairs_front_matter_hreflang_home(self):
        p=pairs();layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        for pid,en in NEW.items():
            with self.subTest(pair=pid):
                ar="/ar"+en
                self.assertEqual(p[pid],{"en":en,"ar":ar})
                fe=front_matter(ROOT/en.strip("/")/"index.md");fa=front_matter(ROOT/ar.strip("/")/"index.md")
                self.assertEqual(fe["translation_pair"],pid);self.assertEqual(fa["translation_pair"],pid)
                self.assertEqual(fa["lang"],"ar");self.assertEqual(fa["permalink"],ar);self.assertEqual(fe["permalink"],en)
                self.assertTrue(fa["description"]);self.assertNotEqual(fa["title"],fe["title"])
                self.assertIn('{%% elsif page.translation_pair == "%s" %%}'%pid,layout)
                self.assertIn('hreflang="ar" href="{{ site.url }}%s"'%ar,layout)
                self.assertIn('<p><a href="%s">'%ar,home)
                self.assertIn('href="%s" lang="ar" dir="rtl" hreflang="ar"'%ar,page(en))
                self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page(ar))
        self.assertLess(layout.index('"sensitivity-analysis-and-specification"'),layout.index('"classical-tests-hub"'))

    def test_same_numbers_in_both_languages(self):
        for pid,nums in (("underpowered-studies",["0.316","0.353","0.620","0.833 (1.67 × d)","0.141","0.942","0.277","0.517 (1.03 × d)","0.338","0.940","0.170","0.0036"]),
                         ("precision-vs-detectability",["±0.98","±3.92","0.170","&gt; 0.999"]),
                         ("software-and-power-analysis",["power.t.test","pwr.chisq.test","PROC GLMPOWER","strict = FALSE","55(1), 19–24"]),
                         ("sensitivity-analysis-and-specification",["2, 4, 5, 6, 8, 9, 10, 12, 14, 15","floor(0.10 × 11) = 1","1208–1214"])):
            en=page(NEW[pid]);ar=page("/ar"+NEW[pid])
            for n in nums:
                with self.subTest(pair=pid,value=n):
                    self.assertIn(n,en);self.assertIn(n,ar)

    def test_arabic_labs_reuse_ids(self):
        ar=page("/ar"+NEW["underpowered-studies"]);en=page(NEW["underpowered-studies"])
        self.assertIn('id="esa-tsm-lab" aria-labelledby="esa-tsm-heading" data-locale="ar"',ar)
        for i in re.findall(r'id="(esa-tsm-[a-z]+)"',en):self.assertIn('id="%s"'%i,ar)
        self.assertEqual(ar.count("{% include lab-noscript.html %}"),1)
        sa=page("/ar"+NEW["sensitivity-analysis-and-specification"]);se=page(NEW["sensitivity-analysis-and-specification"])
        self.assertIn('id="esa-sensitivity-lab" aria-labelledby="esa-sens-title" data-locale="ar"',sa)
        for i in re.findall(r'id="(esa-sens-[a-z]+)"',se):self.assertIn('id="%s"'%i,sa)
        lab=(ROOT/"js/sensitivity-summary-lab.js").read_text(encoding="utf-8")
        self.assertIn('root.dataset.locale==="ar"',lab);self.assertIn("المتوسط المشذَّب",lab)
        tsm=(ROOT/LAB).read_text(encoding="utf-8");self.assertIn("نسبة",page("/ar"+NEW["underpowered-studies"]))
        self.assertIn('root.dataset.locale==="ar"',tsm)
        for t in (ar,sa,page("/ar"+NEW["precision-vs-detectability"]),page("/ar"+NEW["software-and-power-analysis"])):
            # Power is "القوة"; "القدرة على" (ability to) is ordinary Arabic and allowed.
            for bad in ("القدرة الإحصائية","القدرة المستهدفة","القدرة الدقيقة","منحنى القدرة"):
                self.assertFalse(bad in t,bad)

    def test_arabic_chain(self):
        b="/ar/inference/power-sample-size/"
        self.assertIn('href="%sprecision-vs-detectability/"'%b,page(b+"sample-size-for-proportion/"))
        prec=page(b+"precision-vs-detectability/");self.assertIn('href="%ssample-size-for-proportion/"'%b,prec);self.assertIn('href="%sunderpowered-studies/"'%b,prec)
        und=page(b+"underpowered-studies/");self.assertIn('href="%sprecision-vs-detectability/"'%b,und);self.assertIn('href="%ssoftware-and-power-analysis/"'%b,und)
        sw=page(b+"software-and-power-analysis/");self.assertIn('href="%sunderpowered-studies/"'%b,sw)
        a="/ar/inference/assumptions-robustness/"
        sens=page(a+"sensitivity-analysis-and-specification/")
        self.assertIn('href="%sbootstrap-as-robust-tool/"'%a,sens);self.assertIn('href="%sreporting-assumptions-and-limitations/"'%a,sens)
        rep=page(a+"reporting-assumptions-and-limitations/")
        self.assertIn('href="%ssensitivity-analysis-and-specification/"'%a,rep)
        self.assertNotIn('href="/inference/assumptions-robustness/sensitivity-analysis-and-specification/"',rep)
        self.assertIn('href="%ssensitivity-analysis-and-specification/"'%a,page(a+"bootstrap-as-robust-tool/"))

if __name__=="__main__":unittest.main()
