"""Batch #114: Center unit corrections, the robust-center explorer checked against frozen
NumPy 2.5.3 / SciPy 1.18.1 references (scipy.stats.trim_mean, scipy.stats.mstats.winsorize and an
independent 200,000-sample NumPy simulation), eight new Arabic lessons (Center and Model Fit),
their pairs, hreflang branches, Arabic home links and chains, the bootstrap small-sample caveat
(EN + AR) and the chi-square definition wording."""
import html
import json
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
LAB="js/robust-center-lab.js"
C="/descriptive/center/"
MF="/modeling/model-fit-comparison/"
NEW={"what-is-center":C+"what-is-center/","arithmetic-mean":C+"arithmetic-mean/","median":C+"median/",
     "mode":C+"mode/","reporting-center-properly":C+"reporting-center-properly/",
     "what-is-model-fit":MF+"what-is-model-fit/","model-comparison":MF+"model-comparison/",
     "model-selection-thinking":MF+"model-selection-thinking/"}

def js(expression,f=LAB):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document,Float64Array});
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

TRIMS=[0,0.05,0.1,0.15,0.2,0.25,0.3,0.4]
# Frozen rows [mean, median, trim_mean(x, g), mean(mstats.winsorize(x, limits=(g, g)))] for each g.
REF=json.loads('''{"example":{"data":[10,11,12,13,14,15,100],"rows":[[25.0,13.0,25.0,25.0],[25.0,13.0,25.0,25.0],[25.0,13.0,25.0,25.0],[25.0,13.0,13.0,13.0],[25.0,13.0,13.0,13.0],[25.0,13.0,13.0,13.0],[25.0,13.0,13.0,13.0],[25.0,13.0,13.0,13.0]]},"ties":{"data":[3,3,3,5,5,7,7,7,7,40,-20,3],"rows":[[5.833333333333333,5.0,5.833333333333333,5.833333333333333],[5.833333333333333,5.0,5.833333333333333,5.833333333333333],[5.833333333333333,5.0,5.0,5.0],[5.833333333333333,5.0,5.0,5.0],[5.833333333333333,5.0,5.0,5.0],[5.833333333333333,5.0,5.0,5.0],[5.833333333333333,5.0,5.0,5.0],[5.833333333333333,5.0,5.0,5.0]]},"skew":{"data":[0.427,1.237,0.41,2.417,3.309,1.221,0.684,1.156,0.774,0.514,0.659,1.131,2.343,1.517,0.451,0.163,0.37,0.568,2.468,0.784,0.193,3.184,2.992],"rows":[[1.2596521739130437,0.784,1.2596521739130437,1.2596521739130437],[1.2596521739130437,0.784,1.2142857142857144,1.255521739130435],[1.2596521739130437,0.784,1.1643684210526317,1.254217391304348],[1.2596521739130437,0.784,1.1035882352941175,1.191086956521739],[1.2596521739130437,0.784,1.0588666666666666,1.1851739130434782],[1.2596521739130437,0.784,1.003,1.174304347826087],[1.2596521739130437,0.784,0.9313636363636363,0.9752608695652173],[1.2596521739130437,0.784,0.9057999999999999,0.9169130434782606]]},"heavy":{"data":[2.81,26.85,-6.05,16.85,50.64,4.53,-13.17,-2.47,-28.7,5.7,-3.06,-132.81,-32.2,25.49,1.46,2.62,-1.05,15.19,11.64,-3.59,-2.61,3.15,22.25,-25.85,-11.43,211.73,-2.33,-6.51,-0.59,37.61,-3.36,-23.9,18.12,-5.37,6.09,-20.73,5.17,1.18,-0.6,-10.3,8.93,-10.67,85.38,-6.67,-6.06,-9.44,-0.18,12.43,-26.02,1.87,7.97,5.83,-16.75,-1.11,-8.17,27.9,30.92],"rows":[[4.009824561403509,-0.59,4.009824561403509,4.009824561403509],[4.009824561403509,-0.59,1.8199999999999998,2.4621052631578952],[4.009824561403509,-0.59,1.231063829787234,1.3659649122807016],[4.009824561403509,-0.59,0.9512195121951221,1.9585964912280702],[4.009824561403509,-0.59,0.48714285714285727,1.2428070175438592],[4.009824561403509,-0.59,0.19655172413793104,0.6550877192982454],[4.009824561403509,-0.59,0.08478260869565225,-0.03140350877192987],[4.009824561403509,-0.59,-0.07692307692307696,0.05964912280701766]]},"neg":{"data":[-1000000000.0,-5.5,-5.5,0,0.25,2,1000000000.0,3.75,4],"rows":[[-0.1111111111111111,0.25,-0.1111111111111111,-0.1111111111111111],[-0.1111111111111111,0.25,-0.1111111111111111,-0.1111111111111111],[-0.1111111111111111,0.25,-0.1111111111111111,-0.1111111111111111],[-0.1111111111111111,0.25,-0.14285714285714285,-0.2777777777777778],[-0.1111111111111111,0.25,-0.14285714285714285,-0.2777777777777778],[-0.1111111111111111,0.25,0.1,-0.3333333333333333],[-0.1111111111111111,0.25,0.1,-0.3333333333333333],[-0.1111111111111111,0.25,0.75,0.9166666666666666]]}}''')
# Frozen SDs (mean, median, trimmed, winsorized) from 200,000 NumPy samples (seed 7, independent RNG).
MC={(20,0.2,0,10):[0.22398,0.27133,0.23884,0.23553],(20,0.2,0.1,10):[0.74011,0.30071,0.27457,0.2826],
    (50,0.1,0.05,3):[0.16724,0.181,0.15317,0.15372],(10,0.4,0.2,10):[1.44241,0.48879,0.48879,0.48879]}
KEYS=("mean","median","trimmed","winsorized")

class RobustCenterLab(unittest.TestCase):
    def test_estimators_match_frozen_scipy(self):
        out=js("(()=>{const R=window.esaRobustCenter,D=%s;const o={};for(const k in D)o[k]=R.TRIMS.map(g=>R.summarize(D[k].data,g));return o;})()"%json.dumps(REF))
        for name,ref in REF.items():
            scale=max(1.0,max(abs(v) for v in ref["data"]))
            for g,row,got in zip(TRIMS,ref["rows"],out[name]):
                with self.subTest(data=name,trim=g):
                    self.assertEqual(got["k"],int(len(ref["data"])*g+1e-9))
                    for want,key in zip(row,KEYS):
                        self.assertAlmostEqual(got[key],want,delta=1e-12*scale)

    def test_page_example_and_floor_rule(self):
        r=js("window.esaRobustCenter.summarize([10,11,12,13,14,15,100],0.2)")
        self.assertEqual((r["k"],r["mean"],r["median"],r["trimmed"],r["winsorized"]),(1,25,13,13,13))
        r=js("window.esaRobustCenter.summarize([10,11,12,13,14,15,100],0.1)")
        self.assertEqual((r["k"],r["trimmed"]),(0,25))
        ks=js("(()=>{const R=window.esaRobustCenter,o=[];for(let n=3;n<=200;n++)for(const g of R.TRIMS)o.push([n,g,R.tailCount(n,g)]);return o;})()")
        for n,g,k in ks:
            self.assertEqual(k,(n*round(g*100))//100,(n,g))
            self.assertGreaterEqual(n-2*k,1)

    def test_simulation_matches_independent_numpy(self):
        for (n,g,eps,sd),ref in MC.items():
            r=js("window.esaRobustCenter.simulate(%d,%r,%r,%r,114)"%(n,g,eps,sd))
            for key,want in zip(KEYS,ref):
                with self.subTest(n=n,g=g,eps=eps,key=key):
                    # 2,000 samples: relative MC error of an SD is about 1/sqrt(4000) = 1.6%.
                    self.assertLess(abs(r[key]["sd"]/want-1),0.06)
                    self.assertLess(abs(r[key]["avg"]),4*r[key]["sd"]/2000**0.5)
            self.assertEqual(r["mean"]["eff"],1)

    def test_defaults_are_reproducible_and_match_page_text(self):
        a=js("window.esaRobustCenter.simulate(20,0.2,0,10,114)");b=js("window.esaRobustCenter.simulate(20,0.2,0.1,10,114)")
        self.assertEqual(a,js("window.esaRobustCenter.simulate(20,0.2,0,10,114)"))
        got=[round(a[k]["sd"],3) for k in KEYS]+[round(b[k]["sd"],3) for k in KEYS]
        self.assertEqual(got,[0.224,0.275,0.24,0.236,0.739,0.305,0.277,0.285])
        self.assertEqual([round(a[k]["eff"],2) for k in ("trimmed","winsorized","median")],[0.87,0.9,0.67])
        for rel in (C+"trimmed-mean/",C+"winsorized-mean/"):
            t=page(rel)
            with self.subTest(page=rel):
                for s in ("0.224 for the mean","0.240 for the 20% trimmed mean","0.236 for the 20% winsorized mean","0.275 for the median","efficiencies 0.87, 0.90 and 0.67","rises to 0.739","(0.277)","(0.285)","(0.305)"):
                    self.assertIn(s,t)
                self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
                self.assertEqual(t.count('<script src="/js/robust-center-lab.js" defer></script>'),1)
                self.assertLess(t.index("</h1>"),t.index("{% include lab-noscript.html %}"))

    def test_input_validation(self):
        r=js("[window.esaRobustCenter.parseData('1,2'),window.esaRobustCenter.parseData('1,2,x'),window.esaRobustCenter.parseData('1,2,2e9'),window.esaRobustCenter.parseData('1; 2 3')]")
        self.assertEqual([x.get("error") for x in r[:3]],["count","number","range"]);self.assertEqual(r[3]["values"],[1,2,3])
        lab=(ROOT/LAB).read_text(encoding="utf-8")
        self.assertNotIn("innerHTML",lab);self.assertNotIn("fetch(",lab)

class CenterCorrections(unittest.TestCase):
    def test_trimmed_mean_code_and_caveats(self):
        t=page(C+"trimmed-mean/")
        self.assertIn("compares the arithmetic mean with a 20% trimmed mean",t)
        self.assertNotIn("a 10% trimmed mean.\n",t);self.assertNotIn("trim = 1/7",t)
        self.assertIn("mean(scores, trim = 0.20)  # 13",t);self.assertIn("trim_mean(scores, 0.10))     # 25.0",t)
        self.assertIn("A trimmed mean is not an estimate of the population mean in that case.",t)
    def test_other_center_fixes(self):
        self.assertIn("statistics.multimode(scores)",page(C+"what-is-center/"))
        self.assertNotIn('print("Mode =", statistics.mode(scores))',page(C+"what-is-center/"))
        m=page(C+"median/");self.assertNotIn("Half of the observations lie below",m);self.assertIn("At least 50% of observations are less than or equal to the median",m)
        self.assertIn("Using the median for nominal variables",m)
        self.assertIn("Even number of responses",page(C+"center-for-ordinal-data/"))
        self.assertIn("These relationships are guides, not a test of distribution shape.",page(C+"mean-vs-median/"))
        w=page(C+"weighted-mean/");self.assertIn("Enter the course-grade weights as whole numbers (20, 30, 50)",w)
        self.assertIn("never decreases R-squared",page(MF+"model-comparison/"))
    def test_bootstrap_caveat_parity_and_chi_square(self):
        b=page("/inference/assumptions-robustness/bootstrap-as-robust-tool/");a=page("/ar/inference/assumptions-robustness/bootstrap-as-robust-tool/")
        for s in ("87%","92%","89%","n = 10","n = 20","BCa"):
            self.assertIn(s,b);self.assertIn(s,a)
        c=page("/probability/sampling-distributions/chi-square-and-variance/")
        self.assertIn("Then the sum of their squares follows a chi-square distribution with k degrees of freedom:",c)
        self.assertNotIn("follows a chi-square distribution with:",c);self.assertIn("Takes only nonnegative values",c)

class ArabicLessons(unittest.TestCase):
    def test_pairs_front_matter_and_hreflang(self):
        p=pairs();layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8")
        for pid,en in NEW.items():
            with self.subTest(pair=pid):
                self.assertEqual(p[pid],{"en":en,"ar":"/ar"+en})
                e=page(en);a=page("/ar"+en)
                self.assertIn("translation_pair: %s\n"%pid,e);self.assertIn("translation_pair: %s\n"%pid,a)
                self.assertIn("learning_resource: true",e);self.assertIn("learning_resource: true",a)
                self.assertIn("lang: ar\n",a);self.assertIn("permalink: /ar%s\n"%en,a)
                self.assertEqual(e.count('href="/ar%s" lang="ar" dir="rtl" hreflang="ar"'%en),1)
                self.assertIn('<a href="%s" lang="en" dir="ltr">English version</a>'%en,a)
                self.assertIn('{%% elsif page.translation_pair == "%s" %%}'%pid,layout)
                self.assertIn('hreflang="ar" href="{{ site.url }}/ar%s"'%en,layout)
                self.assertEqual(a.count("<h1>"),1)
        self.assertLess(layout.index('translation_pair == "model-selection-thinking"'),layout.index('translation_pair == "classical-tests-hub"'))

    def test_arabic_chains(self):
        nav=lambda t:t[t.rindex('<div class="lesson-nav">'):]
        a=lambda rel:page("/ar"+rel)
        chain=[C+"what-is-center/",C+"arithmetic-mean/",C+"median/",C+"mode/",C+"mean-vs-median/"]
        for prev,cur in zip(chain,chain[1:]):
            self.assertIn('href="/ar%s"'%prev,a(cur))
            if cur!=C+"mean-vs-median/":self.assertIn('href="/ar%s"'%cur,nav(a(prev)))
        self.assertNotIn('href="%smode/" lang="en"'%C,a(C+"mean-vs-median/"))
        rc=nav(a(C+"reporting-center-properly/"));self.assertIn('href="/ar/descriptive/spread/what-is-variability/"',rc)
        self.assertIn('href="/ar%sreporting-center-properly/"'%C,nav(a("/descriptive/spread/what-is-variability/")))
        mchain=[MF+"what-is-model-fit/",MF+"r-squared/",MF+"adjusted-r-squared/",MF+"overfitting/",MF+"underfitting/",MF+"train-vs-test/",MF+"model-comparison/",MF+"aic-bic/",MF+"model-selection-thinking/"]
        for prev,cur in zip(mchain,mchain[1:]):
            with self.subTest(prev=prev,cur=cur):
                self.assertIn('href="/ar%s"'%cur,nav(a(prev)));self.assertIn('href="/ar%s"'%prev,nav(a(cur)))
        for rel in mchain+chain[:4]+[C+"reporting-center-properly/"]:
            t=a(rel)
            for en in NEW.values():
                self.assertNotIn('href="%s" hreflang="en"'%en,t)

    def test_arabic_home_links_in_order(self):
        home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        for en in NEW.values():self.assertEqual(home.count('href="/ar%s"'%en),1)
        order=[home.index('href="/ar%s'%u) for u in (MF+"what-is-model-fit/",MF+"r-squared/",MF+"adjusted-r-squared/",MF+"overfitting/",MF+"underfitting/",MF+"train-vs-test/",MF+"model-comparison/",MF+"aic-bic/",MF+"model-selection-thinking/")]
        self.assertEqual(order,sorted(order))
        order=[home.index('href="/ar%s'%u) for u in (C+"what-is-center/",C+"arithmetic-mean/",C+"median/",C+"mode/",C+"reporting-center-properly/")]
        self.assertEqual(order,sorted(order))
        self.assertLess(order[-1],home.index('href="/ar/inference/classical-tests/mcnemar-test/"'))

    def test_arabic_parity_of_numbers_and_code(self):
        for en in NEW.values():
            e=page(en);a=page("/ar"+en)
            with self.subTest(page=en):
                norm=lambda b:re.sub(r'\s+',' ',html.unescape(b)).strip()
                ar_code=[norm(b) for b in re.findall(r'<pre[^>]*><code>(.*?)</code></pre>',a,flags=re.S)]
                for block in re.findall(r'<pre><code>(.*?)</code></pre>',e,flags=re.S):
                    self.assertTrue(norm(block) in ar_code,norm(block)[:60])
                nums=lambda t:sorted(set(re.findall(r'(?<![\w.])\d+(?:\.\d+)?(?![\w.])',re.sub(r'<[^>]+>|\{\{.*?\}\}|^---.*?---',' ',t,flags=re.S))))
                missing=[n for n in nums(e) if n not in nums(a) and not re.fullmatch(r'\d',n)]
                self.assertEqual(missing,[],missing)
        self.assertIn("multimode",page("/ar"+C+"what-is-center/"))
        self.assertIn("الاسمية",page("/ar"+C+"median/"))
        self.assertIn("لا تؤدي إضافة المتنبئات إلى إنقاص R² أبدًا",page("/ar"+MF+"model-comparison/"))

if __name__=="__main__":
    unittest.main()
