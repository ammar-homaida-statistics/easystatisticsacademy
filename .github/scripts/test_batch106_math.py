"""Batch #106: exact t-test sample-size planner (noncentral t, AS 243) checked against frozen
SciPy 1.18.1 references (scipy.stats.nct, a brute-force minimum-n search) and against closed
forms; Arabic lessons on the paired-mean CI, CI interpretation mistakes, the assumptions-vs-
robustness mindset and power curves, with bilingual paired-CI and power-curve labs."""
import json
import math
import re
import subprocess
import unittest
from pathlib import Path
from statistics import NormalDist

ROOT=Path(__file__).resolve().parents[2]
PLAN="js/t-sample-size-planner.js"
N=NormalDist()

def js(expression,f):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
console.log(JSON.stringify(%s));'''%expression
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

# scipy.stats.nct.cdf(t, df, nc)
NCT=[[-1.5,4,0.4,0.05241630292196173],[0.3,19,2.8,0.0061924534665580835],[1.96,99,4.5,0.005859375661771548],
     [2.6,999,2.8,0.4206179861334573],[5,7000,8,0.0013610073781824847],[-3,19,-2,0.19366881473388733],
     [1.0,1,0.5,0.5927477364400293],[2.0,33,2.9154759474226504,0.18304029881448503]]
# (d, alpha, target power, sides) -> smallest n with exact power >= target (brute force over scipy.stats.nct), power at that n
PLANS=[[0.5,0.05,0.8,2,34,0.8077775012792738],[0.5,0.05,0.8,1,27,0.8118315517081682],[0.2,0.05,0.9,2,265,0.9004175207747879],
       [0.8,0.01,0.95,2,32,0.9556539118048767],[1.5,0.1,0.8,1,4,0.8944654939838456],[3,0.05,0.8,2,4,0.9670006399114975],
       [0.05,0.05,0.8,2,3142,0.8000667584554338],[0.3,0.01,0.8,1,115,0.8030303260208693]]

class Planner(unittest.TestCase):
    def test_noncentral_t_cdf(self):
        got=js("%s.map(a=>window.esaTSampleSize.nctCDF(a[0],a[1],a[2]))"%json.dumps(NCT),PLAN)
        for row,g in zip(NCT,got):self.assertAlmostEqual(g,row[3],delta=2e-11,msg=row)

    def test_central_cases_and_symmetry(self):
        # ncp = 0 reduces to Student t; df = 1 is Cauchy; df = 2 has a closed form.
        out=js("[window.esaTSampleSize.nctCDF(1,1,0),window.esaTSampleSize.nctCDF(-2,2,0),window.esaTSampleSize.nctCDF(0,10,1.3),"
               "window.esaTSampleSize.nctCDF(1.7,12,0.9)+window.esaTSampleSize.nctCDF(-1.7,12,-0.9)]",PLAN)
        self.assertAlmostEqual(out[0],0.75,delta=1e-12)
        self.assertAlmostEqual(out[1],0.5*(1-2/math.sqrt(6)),delta=1e-12)
        self.assertAlmostEqual(out[2],N.cdf(-1.3),delta=1e-12)  # P(T <= 0) = Phi(-ncp)
        self.assertAlmostEqual(out[3],1,delta=1e-12)

    def test_plans_match_bruteforce(self):
        out=js("%s.map(a=>{const r=window.esaTSampleSize.plan(a[0],a[1],a[2],a[3]);return [r.nT,r.powerT,r.powerBelow,r.nZ,r.nG,r.raw,r.critical]})"%json.dumps(PLANS),PLAN)
        for row,o in zip(PLANS,out):
            d,a,p,s,n,pw=row
            with self.subTest(row=row):
                self.assertEqual(o[0],n);self.assertAlmostEqual(o[1],pw,delta=1e-10)
                self.assertGreaterEqual(o[1],p)
                if o[2] is not None:self.assertLess(o[2],p)   # n is minimal
                za=N.inv_cdf(1-a/s);raw=((za+N.inv_cdf(p))/d)**2
                self.assertAlmostEqual(o[5],raw,delta=1e-9*raw)
                self.assertEqual(o[3],max(2,math.ceil(raw)));self.assertEqual(o[4],max(2,math.ceil(raw+za*za/2)))
                self.assertLessEqual(o[3],o[0])  # the z formula never exceeds the exact t answer here

    def test_monotone_power_and_z_limit(self):
        p=js("[10,20,40,80,160].map(n=>window.esaTSampleSize.tPower(0.4,n,0.05,2))",PLAN)
        self.assertEqual(p,sorted(p))
        big=js("[window.esaTSampleSize.tPower(0.05,6000,0.05,2),window.esaTSampleSize.zPower(0.05,6000,0.05,2)]",PLAN)
        self.assertLess(abs(big[0]-big[1]),2e-4)    # df = 5999: t and z power almost coincide
        z=js("window.esaTSampleSize.zPower(0.5,40,0.05,2)",PLAN);c=N.inv_cdf(0.975);nc=0.5*math.sqrt(40)
        self.assertAlmostEqual(z,N.cdf(nc-c)+N.cdf(-nc-c),delta=1e-12)

    def test_invalid_inputs(self):
        for args in ("0.04,0.05,0.8,2","3.01,0.05,0.8,2","NaN,0.05,0.8,2","0.5,0.02,0.8,2","0.5,0.05,0.85,2","0.5,0.05,0.8,3","-0.5,0.05,0.8,2"):
            self.assertIsNone(js("window.esaTSampleSize.plan(%s)"%args,PLAN),args)

    def test_page_embedding(self):
        t=page("/inference/power-sample-size/sample-size-for-mean/")
        self.assertEqual(t.count('<script defer src="/js/t-sample-size-planner.js"></script>'),1)
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
        self.assertLess(t.index("<h2>Planning for Hypothesis Testing</h2>"),t.index('id="esa-tss-lab"'))
        self.assertLess(t.index('id="esa-tss-lab"'),t.index("<h2>The Role of Effect Size</h2>"))
        src=(ROOT/PLAN).read_text(encoding="utf-8");self.assertIn('root.dataset.locale==="ar"',src)
        ids=set(re.findall(r'get\("([a-z]+)"\)',src))
        for i in ids:self.assertIn('id="esa-tss-%s"'%i,t)

NEW={"ci-for-paired-mean-difference":"/inference/confidence-intervals/ci-for-paired-mean-difference/",
     "common-mistakes-and-interpretation":"/inference/confidence-intervals/common-mistakes-and-interpretation/",
     "assumptions-vs-robustness-mindset":"/inference/assumptions-robustness/assumptions-vs-robustness-mindset/",
     "power-curve-and-tradeoffs":"/inference/power-sample-size/power-curve-and-tradeoffs/"}

class ArabicLessons(unittest.TestCase):
    def test_pairs_and_links(self):
        pr=pairs();layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");home=page("/ar/")
        ids=[l.split(":",1)[1].strip() for l in (ROOT/"_data/translations.yml").read_text(encoding="utf-8").splitlines() if l.startswith("- id:")]
        self.assertEqual(len(ids),len(set(ids)))
        for pid,en in NEW.items():
            ar="/ar"+en
            with self.subTest(pid=pid):
                self.assertEqual(pr[pid],{"en":en,"ar":ar})
                fa=front_matter(ROOT/ar.strip("/")/"index.md");fe=front_matter(ROOT/en.strip("/")/"index.md")
                self.assertEqual((fa["permalink"],fa["lang"],fa["translation_pair"],fa["learning_resource"]),(ar,"ar",pid,"true"))
                self.assertEqual((fe["translation_pair"],fe["learning_resource"]),(pid,"true"))
                self.assertEqual(layout.count('page.translation_pair == "%s"'%pid),1)
                self.assertIn('href="%s"'%ar,page(en));self.assertIn('href="%s"'%ar,home)
                self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page(ar))

    def test_arabic_chain(self):
        chain={"/ar/inference/confidence-intervals/ci-for-difference-of-proportions/":"/ar/inference/confidence-intervals/ci-for-paired-mean-difference/",
               "/ar/inference/confidence-intervals/width-and-precision-what-controls/":"/ar/inference/confidence-intervals/common-mistakes-and-interpretation/",
               "/ar/inference/assumptions-robustness/model-assumptions-vs-design-assumptions/":"/ar/inference/assumptions-robustness/assumptions-vs-robustness-mindset/",
               "/ar/inference/power-sample-size/effect-size-and-practical-importance/":"/ar/inference/power-sample-size/power-curve-and-tradeoffs/"}
        for src,target in chain.items():
            t=page(src);self.assertIn('href="%s"'%target,t);self.assertNotIn('href="%s"'%target[3:],t)
        w=page("/ar/inference/confidence-intervals/width-and-precision-what-controls/")
        self.assertIn('href="/ar/inference/confidence-intervals/ci-for-paired-mean-difference/"',w)

    def test_paired_numbers_and_lab(self):
        P="js/paired-mean-ci-explorer.js"
        o=js("[window.esaPairedCIMath.paired(-4.5,8,36,95),window.esaPairedCIMath.paired(4.2,3,10,95),window.esaPairedCIMath.paired(-7.2,Math.sqrt(2.7),5,95)]",P)
        # scipy.stats.t.ppf(0.975, 35), t.ppf(0.975, 9), t.ppf(0.975, 4)
        for r,q in zip(o,(2.030107928250343,2.262157162798205,2.7764451051977934)):self.assertAlmostEqual(r["critical"],q,delta=1e-9)
        d=[-8,-5,-8,-6,-9];m=sum(d)/5;var=sum((x-m)**2 for x in d)/4;self.assertAlmostEqual(var,2.7)
        t=page("/ar/inference/confidence-intervals/ci-for-paired-mean-difference/")
        self.assertEqual(("%.4f"%o[0]["critical"],"%.2f"%o[0]["margin"],"%.2f"%o[0]["lower"],"%.2f"%o[0]["upper"]),("2.0301","2.71","-7.21","-1.79"))
        self.assertEqual(("%.5f"%o[1]["lower"],"%.5f"%o[1]["upper"]),("2.05393","6.34607"))
        self.assertEqual(("%.4f"%math.sqrt(var),"%.4f"%(math.sqrt(var/5)),"%.4f"%o[2]["critical"],"%.2f"%o[2]["lower"],"%.2f"%o[2]["upper"]),("1.6432","0.7348","2.7764","-9.24","-5.16"))
        for s in ("2.0301","(-7.21,\\,-1.79)","[2.05393, 6.34607]","1.6432","0.7348","2.7764","(-9.24, -5.16)","2.8284","1.5492","0.5477"):self.assertIn(s,t)
        self.assertEqual(("%.4f"%math.sqrt(200/25),"%.4f"%math.sqrt(60/25),"%.4f"%math.sqrt(60/200)),("2.8284","1.5492","0.5477"))
        e=page("/inference/confidence-intervals/ci-for-paired-mean-difference/")
        ids=lambda s:sorted(set(re.findall(r'id="(esa-(?:pci|ci)-[^"]*)"',s)))
        self.assertEqual(ids(t),ids(e))
        self.assertIn('id="esa-paired-ci-lab" data-locale="ar"',t)
        self.assertIn("root.dataset.locale==='ar'",(ROOT/P).read_text(encoding="utf-8"))
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1)

    def test_interpretation_numbers(self):
        t=page("/ar/inference/confidence-intervals/common-mistakes-and-interpretation/")
        z=N.inv_cdf(0.975);lo,hi=3-z*math.sqrt(2),3+z*math.sqrt(2)
        self.assertEqual(("%.2f"%lo,"%.2f"%hi,"%.2f"%(2*z)),("0.23","5.77","3.92"))
        self.assertIn("(0.23,\\,5.77)",t);self.assertIn("3.92",t)
        self.assertIn("فترة موثوقية",t)  # Bayesian credible-interval caveat

    def test_robustness_numbers(self):
        t=page("/ar/inference/assumptions-robustness/assumptions-vs-robustness-mindset/")
        z=N.inv_cdf(0.975)
        cov=lambda r:2*N.cdf(z*math.sqrt((1-r)/(1+r)))-1
        self.assertEqual(("%.3f"%cov(0.2),"%.3f"%cov(0.5)),("0.890","0.742"))
        # batch #105 independent NumPy references (200,000 samples): normal n=10, exponential n=10 and n=100
        for ref in (0.949695,0.90072,0.94169):self.assertIn(">%.3f<"%ref,t)
        for s in ("0.890","0.742","0.0007"):self.assertIn(s,t)
        self.assertAlmostEqual(math.sqrt(0.9*0.1/200000),0.00067,delta=1e-5)

    def test_power_curve_numbers_and_lab(self):
        F="js/z-test-power-curve.js";t=page("/ar/inference/power-sample-size/power-curve-and-tradeoffs/")
        rows=[(0.5,10,0.05),(0.5,20,0.05),(0.5,40,0.05),(0.5,80,0.05),(0.5,40,0.01),(0.5,40,0.1),(0.2,40,0.05),(0.8,40,0.05),(0,40,0.05)]
        got=js("%s.map(a=>window.esaPowerCurveMath.power(a[0],a[1],a[2]).power)"%json.dumps(rows),F)
        for (d,n,a),g in zip(rows,got):
            c=N.inv_cdf(1-a/2);ref=N.cdf(d*math.sqrt(n)-c)+N.cdf(-d*math.sqrt(n)-c)
            self.assertAlmostEqual(g,ref,delta=1e-9);self.assertIn(">%.4f<"%ref,t)
        e=page("/inference/power-sample-size/power-curve-and-tradeoffs/")
        ids=lambda s:sorted(set(re.findall(r'id="(esa-pcurve-[^"]*)"',s)))
        self.assertEqual(ids(t),ids(e))
        self.assertIn('id="esa-power-curve-lab" data-locale="ar"',t)
        self.assertIn('root.dataset.locale==="ar"',(ROOT/F).read_text(encoding="utf-8"))
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1)

if __name__=="__main__":unittest.main()
