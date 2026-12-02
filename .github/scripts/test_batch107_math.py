"""Batch #107: two-proportion sample-size planner with exact binomial power, checked against frozen
SciPy 1.18.1 references (scipy.stats.binom/norm, full enumeration of both binomial supports) and
against an independent pure-Python enumeration with math.comb; the corrected proportion lesson;
Arabic lessons on sample size for a mean and for a proportion and on reporting assumptions."""
import json
import math
import re
import subprocess
import unittest
from pathlib import Path
from statistics import NormalDist

ROOT=Path(__file__).resolve().parents[2]
LAB="js/two-proportion-power.js"
N=NormalDist()

def js(expression,f=LAB):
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

# (p1, p2, alpha, power) -> unrounded normal n, n, Fleiss n, exact power of the pooled z test at n,
# exact power of the Yates test at the Fleiss n, exact type I error at n with p1 = p2 = p1.
# References: scipy.stats.norm.ppf and scipy.stats.binom.pmf summed over all (x1, x2) with pmf > 1e-25.
PLANS=[[0.1,0.2,0.05,0.8,198.9634,199,219,0.8088027358216403,0.8050582707482602,0.04854293814064622],
       [0.1,0.11,0.05,0.8,14750.7905,14751,14951,0.8001674024830578,0.8001407311265747,0.04998760271728812],
       [0.5,0.6,0.01,0.9,734.0538,735,754,0.8986092477200291,0.9023127572946643,0.009795912314525194],
       [0.02,0.08,0.05,0.8,205.9403,206,239,0.8286777238006273,0.8375764628088432,0.04477981666430045],
       [0.3,0.15,0.1,0.95,165.0271,166,179,0.9534838076824897,0.9533036460150612,0.10185101175867535],
       [0.9,0.95,0.05,0.9,581.0821,582,621,0.9057080847107097,0.9074595717147701,0.05004529595067606],
       [0.001,0.02,0.05,0.8,450.6082,451,551,0.8920440205809467,0.8945329275388995,0.0015193846874238489]]

def brute(p1,p2,n,alpha,yates):
    """Independent pure-Python exact power: every (x1, x2) in {0..n}^2, binomial pmf via math.comb."""
    c=N.inv_cdf(1-alpha/2);f1=[math.comb(n,k)*p1**k*(1-p1)**(n-k) for k in range(n+1)]
    f2=[math.comb(n,k)*p2**k*(1-p2)**(n-k) for k in range(n+1)];cc=1 if yates else 0;t=0.0
    for x1 in range(n+1):
        for x2 in range(n+1):
            m=x1+x2;num=abs(x1-x2)-cc
            if m in (0,2*n) or num<=0:continue
            pb=m/(2*n)
            if num/math.sqrt(2*n*pb*(1-pb))>=c:t+=f1[x1]*f2[x2]
    return t

class Planner(unittest.TestCase):
    def test_matches_scipy_references(self):
        got=js("%s.map(a=>window.esaTwoPropPower.plan(a[0],a[1],a[2],a[3]))"%json.dumps(PLANS))
        for row,g in zip(PLANS,got):
            with self.subTest(row=row[:4]):
                self.assertAlmostEqual(g["raw"],row[4],delta=6e-5)
                self.assertEqual((g["n"],g["nCC"]),(row[5],row[6]))
                self.assertAlmostEqual(g["powerN"],row[7],delta=1e-12)
                self.assertAlmostEqual(g["powerCC"],row[8],delta=1e-12)
                self.assertAlmostEqual(g["sizeN"],row[9],delta=1e-12)

    def test_closed_forms(self):
        for p1,p2,a,pw in ((0.1,0.2,0.05,0.8),(0.5,0.6,0.01,0.9),(0.3,0.15,0.1,0.95)):
            za,zb=N.inv_cdf(1-a/2),N.inv_cdf(pw);pb=(p1+p2)/2
            n=(za*math.sqrt(2*pb*(1-pb))+zb*math.sqrt(p1*(1-p1)+p2*(1-p2)))**2/(p1-p2)**2
            cc=n/4*(1+math.sqrt(1+4/(n*abs(p1-p2))))**2
            g=js("[window.esaTwoPropPower.nNormal(%r,%r,%r,%r),window.esaTwoPropPower.nFleiss(%r,%r,%r)]"%(p1,p2,a,pw,n,p1,p2))
            self.assertAlmostEqual(g[0],n,delta=1e-8*n);self.assertAlmostEqual(g[1],cc,delta=1e-8*cc)

    def test_against_independent_enumeration(self):
        cases=[[0.1,0.2,40,0.05,False],[0.1,0.2,40,0.05,True],[0.37,0.81,7,0.1,False],[0.5,0.5,60,0.05,False],
               [0.5,0.5,60,0.05,True],[0.01,0.9,3,0.01,True],[0.001,0.999,2,0.05,False],[0.95,0.6,25,0.01,False],
               [0.2,0.25,150,0.05,True],[0.66,0.12,1,0.05,False]]
        got=js("%s.map(a=>window.esaTwoPropPower.exactPower(...a))"%json.dumps(cases))
        for c,g in zip(cases,got):
            with self.subTest(case=c):self.assertAlmostEqual(g,brute(c[0],c[1],c[2],c[3],c[4]),delta=1e-12)

    def test_window_normalization(self):
        out=js("[[1000,0.1],[5000,0.002],[3,0.5],[200000,0.5],[50,0.999]].map(a=>{const w=window.esaTwoPropPower.pmfWindow(a[0],a[1]);return [w.lo,w.hi,Array.from(w.w).reduce((s,x)=>s+x,0)];})")
        for lo,hi,s in out:self.assertAlmostEqual(s,1,delta=1e-12);self.assertLessEqual(lo,hi)
        # Binomial(10, 0.3) is entirely inside its window: compare each probability with math.comb.
        w=js("Array.from(window.esaTwoPropPower.pmfWindow(10,0.3).w)")
        self.assertEqual(len(w),11)
        for k,v in enumerate(w):self.assertAlmostEqual(v,math.comb(10,k)*0.3**k*0.7**(10-k),delta=1e-15)

    def test_invalid_and_limits(self):
        for args in ("0.2,0.2,0.05,0.8","0,0.2,0.05,0.8","0.1,1,0.05,0.8","NaN,0.2,0.05,0.8","0.1,0.2,0.02,0.8",
                     "0.1,0.2,0.05,0.85","0.1,0.1005,0.05,0.8"):
            self.assertIsNone(js("window.esaTwoPropPower.plan(%s)"%args),args)
        big=js("window.esaTwoPropPower.plan(0.5,0.501,0.05,0.8)")
        self.assertFalse(big["exact"]);self.assertIsNone(big["powerN"]);self.assertGreater(big["nCC"],js("window.esaTwoPropPower.MAX_EXACT"))

class Pages(unittest.TestCase):
    def test_english_proportion_fixes(self):
        t=page("/inference/power-sample-size/sample-size-for-proportion/")
        self.assertNotIn("The precision calculator below is not a power calculator",t)
        self.assertIn("The precision calculator above is not a power calculator",t)
        self.assertLess(t.index('id="esa-proportion-calculator"'),t.index("The precision calculator above"))
        for s in ("14{,}750.8","14,751 per group","29,502","199 per group","0.8002","0.8088","0.8986","735 per group",
                  r"\sqrt{0.18795}",r"\sqrt{0.1879}"):self.assertIn(s,t)
        self.assertEqual(t.count('<script defer src="/js/two-proportion-power.js"></script>'),1)
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
        self.assertLess(t.index("<h2>A Formula for Comparing Two Proportions</h2>"),t.index('id="esa-tpp-lab"'))
        self.assertLess(t.index('id="esa-tpp-lab"'),t.index("<h2>Polling Example</h2>"))
        za,zb=N.inv_cdf(0.975),N.inv_cdf(0.8)
        self.assertEqual(("%.5f"%za,"%.5f"%zb),("1.95996","0.84162"))
        self.assertAlmostEqual(2*0.105*0.895,0.18795,delta=1e-12);self.assertAlmostEqual(0.1*0.9+0.11*0.89,0.1879,delta=1e-12)

    def test_lab_ids_on_both_pages(self):
        src=(ROOT/LAB).read_text(encoding="utf-8");ids=set(re.findall(r'get\("([a-z0-9]+)"\)',src))|{"p1","p2","alpha","power","reset"}
        self.assertIn('root.dataset.locale==="ar"',src)
        for route in ("/inference/power-sample-size/sample-size-for-proportion/","/ar/inference/power-sample-size/sample-size-for-proportion/"):
            t=page(route)
            for i in ids:self.assertIn('id="esa-tpp-%s"'%i,t,(route,i))
        self.assertIn('id="esa-tpp-lab" data-locale="ar"',page("/ar/inference/power-sample-size/sample-size-for-proportion/"))

    def test_arabic_mean_page(self):
        t=page("/ar/inference/power-sample-size/sample-size-for-mean/");e=page("/inference/power-sample-size/sample-size-for-mean/")
        self.assertIn('id="esa-tss-lab" data-locale="ar"',t)
        src=(ROOT/"js/t-sample-size-planner.js").read_text(encoding="utf-8")
        for i in set(re.findall(r'get\("([a-z]+)"\)',src)):self.assertIn('id="esa-tss-%s"'%i,t)
        self.assertNotIn("القدرة",src);self.assertIn("القوة المستهدفة",src)
        for i in re.findall(r'id="(esa-mean-[a-z-]+)"',e):self.assertIn('id="%s"'%i,t)
        for s in ("96.04","\\lceil96.04\\rceil=97","1.645","2.576","3.9802"):self.assertIn(s,t)
        self.assertAlmostEqual((1.96*20/4)**2,96.04,delta=1e-9);self.assertEqual("%.4f"%(1.96*20/math.sqrt(97)),"3.9802")
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1)

    def test_arabic_proportion_page(self):
        t=page("/ar/inference/power-sample-size/sample-size-for-proportion/");e=page("/inference/power-sample-size/sample-size-for-proportion/")
        for i in re.findall(r'id="(esa-(?:sample|proportion)-[a-z-]+)"',e):self.assertIn('id="%s"'%i,t)
        for s in ("1067.111","\\lceil n_0\\rceil=1068","14{,}750.8","14,751","29,502","0.8002","0.8088","0.8986","735"):self.assertIn(s,t)
        self.assertEqual(t.count('<script defer src="/js/two-proportion-power.js"></script>'),1)
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
        for f in (r"z_{1-\alpha/2}\sqrt{2\bar p\,\bar q}+z_{1-\beta}\sqrt{p_1q_1+p_2q_2}",r"n_0=\frac{z_{1-\alpha/2}^{\,2}}{4E^2}",
                  r"p_{\mathrm{plan}}(1-p_{\mathrm{plan}})\le\frac14",r"n_{cc}=\tfrac{n}{4}"):
            self.assertIn(f,t);self.assertIn(f,e)

    def test_pairs_and_links(self):
        new={"sample-size-for-mean":"/inference/power-sample-size/sample-size-for-mean/",
             "sample-size-for-proportion":"/inference/power-sample-size/sample-size-for-proportion/",
             "reporting-assumptions-and-limitations":"/inference/assumptions-robustness/reporting-assumptions-and-limitations/"}
        pr=pairs();layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");home=page("/ar/")
        ids=[l.split(":",1)[1].strip() for l in (ROOT/"_data/translations.yml").read_text(encoding="utf-8").splitlines() if l.startswith("- id:")]
        self.assertEqual(len(ids),len(set(ids)))
        for pid,en in new.items():
            ar="/ar"+en
            with self.subTest(pid=pid):
                self.assertEqual(pr[pid],{"en":en,"ar":ar})
                fa=front_matter(ROOT/ar.strip("/")/"index.md");fe=front_matter(ROOT/en.strip("/")/"index.md")
                self.assertEqual((fa["permalink"],fa["lang"],fa["translation_pair"],fa["learning_resource"]),(ar,"ar",pid,"true"))
                self.assertEqual((fe["translation_pair"],fe["learning_resource"]),(pid,"true"))
                self.assertEqual(layout.count('page.translation_pair == "%s"'%pid),1)
                self.assertIn('href="%s"'%ar,page(en));self.assertIn('href="%s"'%ar,home)
                self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page(ar))
                self.assertNotEqual(fa["title"],fe["title"]);self.assertTrue(fa["description"])

    def test_arabic_chain(self):
        curve=page("/ar/inference/power-sample-size/power-curve-and-tradeoffs/")
        self.assertIn('href="/ar/inference/power-sample-size/sample-size-for-mean/"',curve)
        self.assertNotIn('href="/inference/power-sample-size/sample-size-for-mean/"',curve)
        mean=page("/ar/inference/power-sample-size/sample-size-for-mean/")
        self.assertIn('href="/ar/inference/power-sample-size/sample-size-for-proportion/"',mean)
        prop=page("/ar/inference/power-sample-size/sample-size-for-proportion/")
        self.assertIn('href="/ar/inference/power-sample-size/sample-size-for-mean/"',prop)
        # Batch #108 translated the next lesson, so the chain now continues in Arabic.
        self.assertIn('href="/ar/inference/power-sample-size/precision-vs-detectability/"',prop)

if __name__=="__main__":unittest.main()
