"""Batch #125: quartile methods on Boxplots, bandwidth explorer (js/density-bandwidth-lab.js), rate standardization
explorer (js/rate-standardization-lab.js), corrected missing-value advice, unequal bin widths, and the Arabic Descriptive
unit 1 (Data and Variables). Reference values were produced with NumPy 2.5 and SciPy 1.18 and frozen here."""
import html
import json
import math
import re
import subprocess
import unittest
from fractions import Fraction
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
VIS="/descriptive/visualization/"
DV="/descriptive/data-variables/"
SLUGS=("what-does-it-mean-to-describe-data","units-observations-and-variables","categorical-vs-numerical","nominal-vs-ordinal",
       "discrete-vs-continuous","data-structure-and-datasets","measurement-scales","valid-vs-invalid-operations")
PAIRS={"data-variables-hub":DV,**{"dv-"+s:DV+s+"/" for s in SLUGS}}
GROUPS="/descriptive/reporting/comparing-groups-responsibly/"
MISSING="/descriptive/tabular-summaries/handling-missing-values/"

def js(file,name,expression):
    runner='''const fs=require("fs"),vm=require("vm"),window={},document={getElementById:()=>null};
vm.runInNewContext(fs.readFileSync(process.argv[1],"utf8"),{window,document});
const Q=window.%s;console.log(JSON.stringify(%s));'''%(name,expression)
    return json.loads(subprocess.run(["node","-e",runner,str(ROOT/"js"/file)],text=True,capture_output=True,check=True).stdout)
def kde(e):return js("density-bandwidth-lab.js","esaDensity",e)
def rates(e):return js("rate-standardization-lab.js","esaRates",e)
def page(rel):return (ROOT/rel.strip("/")/"index.md").read_text(encoding="utf-8")
def text(t):return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",re.sub(r"<!--.*?-->|<script.*?</script>"," ",t.replace("<- ","&lt;- "),flags=re.S))))
def front(rel):return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',page(rel).split("---",2)[1],re.M))
def rows(t,label):
    body=t[t.index('aria-label="%s"'%label):];body=body[:body.index("</table>")]
    return [[text(c).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>",r,re.S)] for r in re.findall(r"<tr>(.*?)</tr>",body,re.S)][1:]
def normal_cdf(z):return .5*math.erfc(-z/math.sqrt(2))
def median(a):n=len(a);return a[n//2] if n%2 else (a[n//2-1]+a[n//2])/2
def quartiles(x,method):
    x=sorted(x);n=len(x)
    if method in ("halves","hinges"):
        k=n//2 if method=="halves" else (n+1)//2
        return median(x[:k]),median(x[-k:])
    out=[]
    for p in (Fraction(1,4),Fraction(3,4)):
        h=(n-1)*p if method=="linear" else (n+1)*p-1;i=math.floor(h)
        out.append(float(x[i]+(h-i)*(x[i+1]-x[i])) if i+1<n else x[-1])
    return tuple(out)

class Quartiles(unittest.TestCase):
    X=[5,7,8,10,12,13,15,17,20]
    def test_methods_against_numpy(self):
        """numpy.percentile: method="linear" gives 8 and 15, method="weibull" gives 7.5 and 16."""
        self.assertEqual([quartiles(self.X,m) for m in ("halves","hinges","linear","weibull")],[(7.5,16),(8,15),(8,15),(7.5,16)])
        self.assertEqual(quartiles(range(1,11),"hinges"),(3,8));self.assertEqual(quartiles(range(1,11),"linear"),(3.25,7.75))  # R documentation example
    def test_table_and_claims(self):
        t=page(VIS+"boxplots/");got=rows(t,"Quartiles and upper fence of the nine values under four methods");f=lambda v:"%g"%v
        want=[]
        for m in ("halves","hinges","linear","weibull"):
            a,b=quartiles(self.X,m);want.append([f(a),f(b),f(b+1.5*(b-a))])
        self.assertEqual([r[1:] for r in got],want)
        self.assertEqual((sum(7.5<=v<=16 for v in self.X),sum(v<7.5 for v in self.X)),(5,2));self.assertEqual((round(500/9),round(200/9)),(56,22))
        p=text(t);self.assertIn("which is 56%, and 2 of the 9 lie below Q1, which is 22%",p);self.assertIn("50(4), 361–365",p)
        for old in ("always contains the middle 50%","four equal parts"):self.assertNotIn(old,p)
        y=self.X[:-1]+[27]
        self.assertEqual([27>q3+1.5*(q3-q1) for q1,q3 in (quartiles(y,m) for m in ("halves","hinges","linear","weibull"))],[False,True,True,False])

class Bandwidth(unittest.TestCase):
    # shape, multiplier (n 200, seed 125): bandwidth, peaks, misplaced area, area below zero; SciPy gaussian_kde on a fine grid
    REF={("normal",.2):(.593779,18,.11799,None),("normal",1):(2.968897,1,.02975,None),("normal",4):(11.875587,1,.20824,None),
         ("groups",.2):(.843656,13,.11819,None),("groups",.5):(2.109141,2,.06674,None),("groups",1):(4.218281,2,.10945,None),
         ("groups",2):(8.436562,2,.22278,None),("groups",4):(16.873125,1,.33760,None),
         ("waiting",.5):(1.317025,8,.14519,.04781),("waiting",1):(2.634050,4,.17090,.08715),("waiting",4):(10.536200,1,.35684,.23214)}
    def test_against_scipy(self):
        for (shape,m),(h,peaks,gap,below) in self.REF.items():
            r=kde('Q.analyze("%s",200,%r,125)'%(shape,m));self.assertAlmostEqual(r["h"],h,places=5);self.assertEqual(r["peaks"],peaks,(shape,m))
            self.assertAlmostEqual(r["misplaced"],gap,delta=.001);self.assertAlmostEqual(r["area"],1,places=5)
            if below is None:self.assertIsNone(r["below"])
            else:self.assertAlmostEqual(r["below"],below,delta=1e-4)
    def test_rule_of_thumb(self):
        """0.9 min(SD, IQR/1.34) n^(-1/5) for 1..10: SD 3.02765, IQR 4.5."""
        self.assertAlmostEqual(kde("Q.ruleOfThumb([1,2,3,4,5,6,7,8,9,10])"),.9*min(3.0276503541,4.5/1.34)*10**-.2,places=9)
        self.assertGreater(kde("Q.ruleOfThumb([3,3,3,3])"),0)
    def test_simulated_averages(self):
        """Independent NumPy run, 4,000 samples: peaks 11.62 / 2.53 / 2.00 / 1.94 / 1.00, area .1132 / .0731 / .1028 / .2253 / .3441."""
        ref={.2:(11.62,.1132),.5:(2.53,.0731),1:(2.00,.1028),2:(1.94,.2253),4:(1.00,.3441)}
        got=kde("[.2,.5,1,2,4].map(m=>{let p=0,g=0;for(let s=1;s<=120;s++){const r=Q.analyze('groups',200,m,s);p+=r.peaks/120;g+=r.misplaced/120;}return [p,g];})")
        for (m,(p,g)),(a,b) in zip(ref.items(),got):self.assertLess(abs(a-p),.12*p+.05,m);self.assertLess(abs(b-g),.008,m)
        t=rows(page(VIS+"density-curves/"),"Average number of peaks and misplaced area for five bandwidth multipliers")
        self.assertEqual(t,[["%g"%m,"%.1f"%p,"%d%%"%round(100*g)] for m,(p,g) in ref.items()])
    def test_input_limits_and_repeatability(self):
        for a in ('"other",200,1,1','"groups",19,1,1','"groups",1001,1,1','"groups",50.5,1,1','"groups",200,.05,1','"groups",200,5.1,1','"groups",200,NaN,1','"groups",200,1,0'):self.assertIsNone(kde("Q.analyze(%s)"%a),a)
        self.assertTrue(kde('Q.analyze("normal",50,1,9).misplaced===Q.analyze("normal",50,1,9).misplaced'))
        for shape in ("normal","groups","waiting"):
            for n,m in ((20,.1),(1000,5)):self.assertAlmostEqual(kde('Q.analyze("%s",%d,%r,3)'%(shape,n,m))["area"],1,places=4)
    def test_histogram_density(self):
        got=rows(page(VIS+"histograms/"),"Frequency and density of three exam score intervals");n=2+5+10+15+12+6
        self.assertEqual(n,50);self.assertEqual(got,[[s,str(w),str(f),"%.3f"%(f/n/w)] for s,w,f in (("60–69",10,10),("70–79",10,15),("80–99",20,18))])

class Rates(unittest.TestCase):
    def test_presets(self):
        r=rates("Q.analyze(Q.PRESETS.same.a,Q.PRESETS.same.b,40)")
        for k,want in (("a",(3,24,7.2,11.4,.2)),("b",(2,20,12.8,9.2,.6))):
            for key,w,s in zip(("young","old","crude","standard","own"),want,(1000,)*4+(1,)):self.assertAlmostEqual(r[k][key]*s,w,places=9)
        self.assertIsNone(r["crossing"])
        r=rates("Q.analyze(Q.PRESETS.cross.a,Q.PRESETS.cross.b,37.5)");self.assertAlmostEqual(r["crossing"],3/8,places=12);self.assertAlmostEqual(r["a"]["standard"],r["b"]["standard"],places=12)
        self.assertGreater(rates("Q.analyze(Q.PRESETS.cross.a,Q.PRESETS.cross.b,30)")["a"]["standard"],rates("Q.analyze(Q.PRESETS.cross.a,Q.PRESETS.cross.b,30)")["b"]["standard"])
    def test_crude_is_own_weighted_average(self):
        for a in ([1,0,1,1],[900,9,100,50],[1000000,0,3,3]):
            r=rates("Q.region(%s,%r)"%(a,a[2]/(a[0]+a[2])));self.assertAlmostEqual(r["crude"],r["standard"],places=12)
    def test_input_limits(self):
        good="[10,1,10,1]"
        for bad in ("[0,0,10,1]","[10,11,10,1]","[10,-1,10,1]","[10.5,1,10,1]","[1000001,1,10,1]","[NaN,1,10,1]"):self.assertIsNone(rates("Q.analyze(%s,%s,40)"%(bad,good)),bad)
        for s in ("-1","101","NaN"):self.assertIsNone(rates("Q.analyze(%s,%s,%s)"%(good,good,s)),s)
    def test_page_numbers(self):
        t=page(GROUPS);p=text(t)
        self.assertEqual(round(100*normal_cdf(5/math.hypot(12,6))),65);self.assertIn("only about 65% of pairs",p)
        self.assertEqual(["%.1f"%(100*normal_cdf((60-m)/s)) for m,s in ((80,12),(75,6))],["4.8","0.6"]);self.assertIn("about 4.8% of class A scores below 60, but only 0.6% of class B",p)
        self.assertEqual(["%.2g"%(100*math.sqrt(.09/n)) for n in (20,2000)],["6.7","0.67"]);self.assertIn("6.7 percentage points, and samples of 2,000 give 0.67",p)
        self.assertEqual(rows(t,"People, cases and rates per 1,000 in two regions by age"),[["Under 65","24 / 8,000 (3.0)","8 / 4,000 (2.0)"],["65 and over","48 / 2,000 (24.0)","120 / 6,000 (20.0)"],["All ages","72 / 10,000 (7.2)","128 / 10,000 (12.8)"]])
        self.assertIn("0.6 × 3 + 0.4 × 24 = 11.4",p);self.assertIn("0.6 × 2 + 0.4 × 20 = 9.2",p)
        for old in ("Under Construction","added later","🚧"):self.assertNotIn(old,t)

class Missing(unittest.TestCase):
    def test_numbers(self):
        t=page(MISSING);p=text(t);self.assertEqual(((3000+3500+4000)/4,(3000+3500+4000+10000)/4),(2625,5125))
        for s in ("10500 / 4 = 2625","20500 / 4 = 5125","120 / 200 = 60.0%","135 / 200 = 67.5%"):self.assertIn(s,p)
        for name,c in (("Yes",120),("No",65)):self.assertIn("%s %d %.1f%% %.1f%%"%(name,c,c/2,100*c/185),p)
        self.assertIn("Missing 15 7.5% —",p);self.assertNotIn("The mean should be calculated from the available values",p);self.assertIn('href="/foundations/missing-data/"',t)

class DataVariables(unittest.TestCase):
    def test_corrections(self):
        for a in ("","/ar"):
            t=html.unescape(page(a+DV+"nominal-vs-ordinal/"));self.assertIn('categories=["Poor", "Fair", "Good", "Excellent"]',t);self.assertIn('levels = c("Poor", "Fair", "Good", "Excellent")',t)
            m=page(a+DV+"measurement-scales/");self.assertNotIn("<li>IQ",m);self.assertIn("103(2684), 677–680",m);self.assertIn("47(1), 65–72",m)
        self.assertEqual(sorted(["Poor","Good","Excellent"])[0],"Excellent")
        self.assertNotIn("not just table\n",page(DV+"units-observations-and-variables/"));self.assertNotIn("\\$",page(DV+"what-does-it-mean-to-describe-data/"))
        self.assertAlmostEqual(.4*1+.6*2,1.6);self.assertIn("= 1.6",page(DV+"valid-vs-invalid-operations/"))
        for s in SLUGS:
            for u in (DV+s+"/","/ar"+DV+s+"/"):
                for img in re.findall(r"<img[^>]*>",page(u)):self.assertRegex(img,r'alt="[^"]{8,}"',u)
    def test_pairs(self):
        y=(ROOT/"_data/translations.yml").read_text(encoding="utf-8");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8")
        for i,en in PAIRS.items():
            fe,fa=front(en),front("/ar"+en)
            self.assertIn("- id: %s\n  en: %s\n  ar: /ar%s\n"%(i,en,en),y);self.assertEqual(layout.count('{%% elsif page.translation_pair == "%s" %%}'%i),1)
            self.assertEqual((fe["translation_pair"],fa["translation_pair"],fa["lang"],fa["permalink"]),(i,i,"ar","/ar"+en))
            self.assertIn('href="/ar%s" lang="ar" dir="rtl" hreflang="ar"'%en,page(en));self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page("/ar"+en))
        home=(ROOT/"ar/index.md").read_text(encoding="utf-8");o=[home.index('<p><a href="/ar%s">'%u) for u in [*PAIRS.values(),"/descriptive/spread/"]];self.assertEqual(o,sorted(o))
    def test_structure_and_numbers(self):
        num=lambda t:sorted(re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?",text(re.sub(r"<h2>\d+\. ","<h2>",t[t.index("content-narrow"):t.index('class="lesson-nav"')]))))
        code=lambda t:[html.unescape(c) for c in re.findall(r"<pre[^>]*>(.*?)</pre>",t,re.S)]
        for s in SLUGS:
            en,ar=page(DV+s+"/"),page("/ar"+DV+s+"/");ar_body=ar[ar.index("content-narrow"):];en_body=en[en.index("content-narrow"):]
            for item in ("<h2>","<h3>","<li>","<td>","<tr>","<th","concept-box","example-box","<img","<table"):self.assertEqual(en_body.count(item),ar_body.count(item),(s,item))
            self.assertEqual(num(en),num(ar),s);self.assertEqual(code(en),code(ar),s);self.assertEqual(ar.count("<span"),ar.count("</span>"),s)
            self.assertEqual([int(k) for k in re.findall(r"<h2>(\d+)\. ",ar)],list(range(1,ar.count("<h2>"))),s)
    def test_hub(self):
        en,ar=page(DV),page("/ar"+DV);slugs=re.findall(r'<h3>\s*<a href="%s([a-z-]+)/"'%DV,en);self.assertEqual(tuple(slugs),SLUGS)
        self.assertEqual(tuple(re.findall(r'<h3><a href="/ar%s([a-z-]+)/"'%DV,ar)),SLUGS)
        for item in ("<li>",'class="pill"'):self.assertEqual(en.count(item),ar.count(item),item)
    def test_no_arabic_page_links_to_the_english_versions(self):
        for p in (ROOT/"ar").rglob("*.md"):
            t=p.read_text(encoding="utf-8")
            for u in PAIRS.values():
                for a in re.findall(r'<a [^>]*href="%s"[^>]*>[^<]*</a>'%re.escape(u),t):self.assertIn("English version",a,p)

class Labs(unittest.TestCase):
    def test_sources_and_ids(self):
        for file,root,rel in (("density-bandwidth-lab.js","esa-kde-lab",VIS+"density-curves/"),("rate-standardization-lab.js","esa-rates-lab",GROUPS)):
            src=(ROOT/"js"/file).read_text(encoding="utf-8");self.assertIn('root.dataset.locale==="ar"',src)
            for bad in ("innerHTML","fetch(","eval("):self.assertNotIn(bad,src,file)
            t=page(rel);self.assertEqual(t.count("/js/%s"%file),1);self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
            for i in set(re.findall(r'"(esa-(?:kde|rates)-[a-z-]+)"',src))|{root}:self.assertEqual(t.count('id="%s"'%i),1,i)

if __name__=="__main__":unittest.main()
