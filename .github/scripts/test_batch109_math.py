"""Batch #109: effect-size explorer checked against frozen SciPy 1.18.1 references
(scipy.stats.nct.cdf, scipy.stats.t.sf and brentq inversion of nct for the exact interval),
independent checks of Hedges' J with math.lgamma and of the large-sample limit; restored
Block 6 formulas and numbers; the bilingual multiple-testing lab; three new Arabic lessons,
their pairs, hreflang branches, Arabic home links and the Arabic chain."""
import json
import math
import re
import subprocess
import unittest
from pathlib import Path
from statistics import NormalDist

ROOT=Path(__file__).resolve().parents[2]
LAB="js/effect-size-sample-size-lab.js"
MT="js/multiple-testing-lab.js"
N=NormalDist()
B6="/inference/interpretation-reporting/"
NEW=("p-values-what-they-mean","interpreting-confidence-intervals","multiple-testing-and-false-positives")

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

def close(a,b,abs_tol=1e-9,rel_tol=1e-6):return math.isclose(a,b,abs_tol=abs_tol,rel_tol=rel_tol)

# (t, df, ncp) -> scipy.stats.nct.cdf
CDF=[[1.5,2,0.5,0.7489742041010297],[0.3,10,1.0,0.24013891523617192],[5,78,4.7,0.603754247575712],
     [-2,18,0.4,0.012037210074165835],[150,9998,148,0.9146174941117358],[150,9998,152,0.08470620287239614],
     [30,200,28,0.8621268752565978],[1.79,18,0.0,0.9548546488673375],[-40,500,-38,0.10945652007317642]]
# (d, n per group, level) -> two-sided p (scipy.stats.t.sf), exact interval for delta (brentq on nct, xtol 1e-14)
REF=[[0.6,40,0.95,0.008898208692712663,0.14993167922240028,1.0463896850108274],
     [0.8,10,0.95,0.09048100735607027,-0.12427405842421464,1.7039595708763549],
     [0.05,5000,0.95,0.012435222729774681,0.010793344963918549,0.08920415530729107],
     [3,2,0.95,0.09546596626670913,-0.3946744065767934,6.282832575405299],
     [-3,5000,0.99,0.0,-3.075100625242299,-2.9248985551874584],
     [0,2,0.9,1.0,-1.644853626951473,1.644853626951473],
     [2.5,3,0.99,0.037590111511146454,-0.5151671962187482,5.550975729562771],
     [0.2,1000,0.9,8.178887881530007e-06,0.12623112537713618,0.27371896942800417],
     [-0.45,17,0.95,0.19886646785969747,-1.1277579644037428,0.23458492070160514],
     [1.2,250,0.99,2.9691194194093776e-35,0.9492375061542799,1.449904547439181]]

class EffectSizeLab(unittest.TestCase):
    def test_nct_cdf_matches_scipy(self):
        got=js("[%s].map(a=>window.esaEffectSize.nctCDF(...a))"%",".join(json.dumps(r[:3]) for r in CDF))
        for r,g in zip(CDF,got):
            with self.subTest(case=r[:3]):self.assertTrue(close(g,r[3],1e-10),(g,r[3]))

    def test_p_value_and_exact_interval_match_scipy(self):
        got=js("[%s].map(a=>window.esaEffectSize.analyze(...a))"%",".join(json.dumps(r[:3]) for r in REF))
        for r,g in zip(REF,got):
            with self.subTest(case=r[:3]):
                self.assertTrue(close(g["p"],r[3],1e-12,1e-6),(g["p"],r[3]))
                self.assertTrue(close(g["lower"],r[4],1e-8,0),(g["lower"],r[4]))
                self.assertTrue(close(g["upper"],r[5],1e-8,0),(g["upper"],r[5]))
                self.assertLess(g["lower"],g["upper"])

    def test_hedges_j_and_large_sample_interval(self):
        got=js("[[0.6,5,0.95],[0.6,40,0.95],[-1,400,0.9],[0.3,5000,0.99]].map(a=>window.esaEffectSize.analyze(...a))")
        for g in got:
            df=g["df"];J=math.exp(math.lgamma(df/2)-math.lgamma((df-1)/2))/math.sqrt(df/2)
            self.assertAlmostEqual(g["J"],J,places=9);self.assertAlmostEqual(g["g"],J*g["d"],places=9)  # Lanczos log-gamma: ~1e-11
            self.assertLess(abs(J-(1-3/(4*(df+2)-9))),1e-3)
            self.assertAlmostEqual(g["se"],math.sqrt(2/g["n"]+g["d"]**2/(4*g["n"])),places=12)
        # For n = 5000 the exact and large-sample intervals agree to about 1e-4.
        last=got[-1];self.assertLess(abs(last["lower"]-last["approxLower"]),3e-4);self.assertLess(abs(last["upper"]-last["approxUpper"]),3e-4)

    def test_p_shrinks_and_interval_narrows_as_n_grows(self):
        got=js("window.esaEffectSize.LADDER.map(n=>window.esaEffectSize.analyze(0.6,n,0.95))")
        ps=[g["p"] for g in got];widths=[g["upper"]-g["lower"] for g in got]
        self.assertEqual(ps,sorted(ps,reverse=True));self.assertEqual(widths,sorted(widths,reverse=True))
        self.assertTrue(all(g["d"]==0.6 for g in got))
        self.assertAlmostEqual(got[0]["p"],0.19639447228338258,places=10)  # scipy t.sf, d=0.6, n=10 (page text "about 0.20")

    def test_invalid_inputs_return_null(self):
        bad=js("[[NaN,40,.95],[3.01,40,.95],[0.5,1,.95],[0.5,5001,.95],[0.5,40.5,.95],[0.5,40,.8]].map(a=>window.esaEffectSize.analyze(...a))")
        self.assertEqual(bad,[None]*6)

    def test_page_wiring(self):
        t=page(B6+"interpreting-effect-sizes/")
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
        self.assertEqual(t.count('<script src="/js/effect-size-sample-size-lab.js" defer></script>'),1)
        for i in ("d","n","level","run","reset","status","t","p","g","ci","approx","width","ladder"):self.assertIn('id="esa-es-%s"'%i,t)
        self.assertLess(t.index("<h1>"),t.index("{% include lab-noscript.html %}"))

class RestoredBlock6(unittest.TestCase):
    def test_no_empty_formula_slots(self):
        slot=re.compile(r'<p>\s*([^<]{0,200}?):\s*</p>\s*(?=<(?:p|h2|h3)\b)')
        for slug in ("interpreting-effect-sizes","multiple-testing-and-false-positives",
                     "statistical-vs-practical-significance","tables-figures-and-visual-communication"):
            with self.subTest(slug=slug):self.assertEqual(slot.findall(page(B6+slug+"/")),[])

    def test_multiple_testing_formulas_and_numbers(self):
        t=page(B6+"multiple-testing-and-false-positives/")
        self.assertNotIn("An Approximation",t);self.assertIn("An Exact Formula Under Independence",t)
        for f in (r"\text{FWER} = 1-(1-\alpha)^{m}",r"\text{FWER}\le m\alpha",r"1-0.95^{20} \approx 0.6415",
                  r"\alpha_{\text{Bonferroni}} = \frac{\alpha}{m}",r"\frac{0.05}{10} = 0.005"):self.assertIn(f,t)
        self.assertEqual(round(1-0.95**20,4),0.6415);self.assertEqual(round(1-0.95**10,3),0.401);self.assertEqual(round(1-0.995**10,4),0.0489)
        self.assertNotIn("\\\\[",t)

    def test_effect_size_formulas_and_numbers(self):
        t=page(B6+"interpreting-effect-sizes/")
        for f in (r"d=\frac{\bar{x}_1-\bar{x}_2}{s_p}",r"s_p=\sqrt{\frac{(n_1-1)s_1^2+(n_2-1)s_2^2}{n_1+n_2-2}}",
                  r"g=J\,d,\qquad J\approx 1-\frac{3}{4(n_1+n_2)-9}"):self.assertIn(f,t)
        self.assertNotIn("effect sizes are not directly driven by sample size",t)
        J=lambda df:math.exp(math.lgamma(df/2)-math.lgamma((df-1)/2))/math.sqrt(df/2)
        self.assertEqual(round(J(18),3),0.958);self.assertEqual(round(J(78),3),0.990)
        self.assertIn("With 40 participants per group",t)

    def test_practical_significance_example(self):
        t=page(B6+"statistical-vs-practical-significance/")
        z=0.5/(10*math.sqrt(2/20000));self.assertAlmostEqual(z,5.0,places=12)
        self.assertLess(2*(1-N.cdf(z)),1e-6)
        half=N.inv_cdf(.975)*10*math.sqrt(2/20000);self.assertEqual((round(0.5-half,2),round(0.5+half,2)),(0.3,0.7))
        q=2.1009220402410382;half=q*10*math.sqrt(.2)  # scipy t.ppf(0.975, 18)
        self.assertEqual((round(8-half,1),round(8+half,1)),(-1.4,17.4))
        for s in ("20,000","0.5 mmHg","(0.30, 0.70) mmHg","≈ 0.09","(−1.4, 17.4) mmHg","0.80"):self.assertIn(s,t)

class ArabicPairs(unittest.TestCase):
    def test_pairs_front_matter_and_hreflang(self):
        p=pairs();layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8")
        home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        for slug in NEW:
            with self.subTest(slug=slug):
                en=B6+slug+"/";ar="/ar"+en
                self.assertEqual(p[slug],{"en":en,"ar":ar})
                e=page(en);a=page(ar)
                self.assertIn("translation_pair: %s\n"%slug,e);self.assertIn("translation_pair: %s\n"%slug,a)
                self.assertIn("learning_resource: true",e);self.assertIn("lang: ar",a)
                self.assertIn('{%% elsif page.translation_pair == "%s" %%}'%slug,layout)
                self.assertIn('href="%s" lang="ar" dir="rtl" hreflang="ar"'%ar,e)
                self.assertIn('href="%s" lang="en" dir="ltr"'%en,a)
                self.assertEqual(home.count('href="%s"'%ar),1)
                for bad in ("القدرة الإحصائية","القدرة المستهدفة"):self.assertNotIn(bad,a)

    def test_arabic_multiple_testing_lab_parity(self):
        en=page(B6+"multiple-testing-and-false-positives/");ar=page("/ar"+B6+"multiple-testing-and-false-positives/")
        self.assertIn('class="concept-box" id="esa-mt-lab" aria-labelledby="esa-mt-title" data-locale="ar"',ar)
        for i in re.findall(r'id="(esa-mt-[a-z-]+)"',en):self.assertIn('id="%s"'%i,ar)
        self.assertEqual(ar.count("{% include lab-noscript.html %}"),1)
        lab=(ROOT/MT).read_text(encoding="utf-8")
        self.assertIn('root.dataset.locale==="ar"',lab);self.assertIn("بنيامين–هوخبرغ",lab)
        for f in (r"\text{FWER} = 1-(1-\alpha)^{m}",r"\frac{0.05}{10} = 0.005",r"1-0.95^{20} \approx 0.6415"):self.assertIn(f,ar)

    def test_arabic_chain(self):
        sw=page("/ar/inference/power-sample-size/software-and-power-analysis/")
        self.assertIn('href="/ar'+B6+'p-values-what-they-mean/"',sw)
        self.assertIn('href="/ar/inference/power-sample-size/software-and-power-analysis/"',page("/ar"+B6+"p-values-what-they-mean/"))
        ci=page("/ar"+B6+"interpreting-confidence-intervals/")
        self.assertIn('href="/ar'+B6+'interpreting-effect-sizes/"',ci)  # Batch #110 translated this lesson
        mt=page("/ar"+B6+"multiple-testing-and-false-positives/")
        self.assertIn('href="/ar'+B6+'reporting-results-clear-language/"',mt)  # Batch #111 translated this lesson

if __name__=="__main__":unittest.main()
