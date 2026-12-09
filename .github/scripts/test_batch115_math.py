"""Batch #115: weighted-mean explorer (js/weighted-mean-lab.js) checked against frozen NumPy 2.5.3
references (frequency SE = ordinary SE of the expanded data; precision SE = 1/sqrt(sum w); survey
linearization SE; Kish effective n), mobile-safe display formulas on Trimmed Mean, Winsorized Mean
and Chi-Square and Variance, the winsorizing-methods caveat, and four new Arabic Center lessons
(weighted, trimmed, winsorized, ordinal) with pairs, hreflang, home links and the Arabic chain."""
import html
import json
import re
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
LAB="js/weighted-mean-lab.js"
C="/descriptive/center/"
NEW={s:C+s+"/" for s in ("weighted-mean","trimmed-mean","winsorized-mean","center-for-ordinal-data")}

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

def front(rel):
    head=page(rel).split("---",2)[1]
    return dict(re.findall(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$',head,re.M))

# Frozen NumPy references (seed 115 for the random cases).
REF=json.loads('''[{"x": [12.0, 15.0, 9.0, 20.0, 14.0, 11.0, 17.0, 10.0], "w": [3.0, 1.0, 4.0, 1.0, 2.0, 5.0, 1.0, 3.0], "mean": 11.85, "freq": 0.6459387293739732, "prec": 0.22360679774997896, "survey": 0.9264139771953234, "kish": 6.0606060606060606}, {"x": [90.0, 80.0, 70.0], "w": [20.0, 30.0, 50.0], "mean": 77.0, "freq": 0.7849596270902193, "prec": 0.1, "survey": 5.452522352086235, "kish": 2.6315789473684212}, {"x": [5.0, 5.0, 5.0], "w": [1.0, 2.0, 3.0], "mean": 5.0, "freq": 0.0, "prec": 0.4082482904638631, "survey": 0.0, "kish": 2.5714285714285716}, {"x": [-1000000000.0, 0.0, 1000000000.0], "w": [1.0, 2.0, 1.0], "mean": 0.0, "freq": 408248290.463863, "prec": 0.5, "survey": 433012701.8922193, "kish": 2.6666666666666665}, {"x": [1.5, 2.25, -3.75, 4.0], "w": [0.0, 2.0, 1.0, 7.0], "mean": 2.875, "freq": 0.7712273767616568, "prec": 0.31622776601683794, "survey": 1.2696579263722965, "kish": 1.8518518518518519}, {"x": [10.74, 35.48, 68.49, 50.24, 32.02, 50.03, 45.42, 36.17, 32.03, 56.38, 40.71, -2.04, 48.64, 39.47, 39.35, 50.81, 37.29, 52.16, 59.85], "w": [6.0, 0.0, 2.0, 3.0, 3.0, 4.0, 8.0, 5.0, 2.0, 4.0, 7.0, 2.0, 0.0, 4.0, 0.0, 0.0, 5.0, 8.0, 0.0], "mean": 40.073174603174586, "freq": 1.8888441433641328, "prec": 0.1259881576697424, "survey": 4.0580872656107, "kish": 11.639296187683284}, {"x": [50.0, 54.69, 57.21, 79.86, 27.26, 59.63, 41.36, 90.23, 57.52, 41.36, 67.94, 37.63, 50.38, 36.28], "w": [8.0, 0.0, 6.0, 5.0, 3.0, 4.0, 2.0, 3.0, 5.0, 0.0, 7.0, 2.0, 6.0, 8.0], "mean": 55.0377966101695, "freq": 2.0618725220920116, "prec": 0.13018891098082389, "survey": 4.656784623558346, "kish": 10.208211143695015}, {"x": [12.14, 75.51, 33.91, 30.91, 72.31, 56.88, 39.49, 68.07, 65.64, 38.95, 55.49, 46.07, 59.19, 85.87, 39.13, 44.99, 48.5, 34.32, 65.04, 84.47], "w": [0.0, 6.0, 2.0, 8.0, 8.0, 5.0, 0.0, 1.0, 6.0, 1.0, 5.0, 6.0, 0.0, 8.0, 5.0, 7.0, 2.0, 6.0, 6.0, 2.0], "mean": 56.49297619047619, "freq": 1.94766690958666, "prec": 0.1091089451179962, "survey": 5.108690110627447, "kish": 13.83529411764706}, {"x": [60.17, 41.52, 26.37, 57.76, 76.86, 60.1, 12.26, 93.51, 48.5, 67.23, 24.07, 64.11, 38.98, 29.43, 14.37, 34.86, 57.13, 43.07], "w": [5.0, 3.0, 3.0, 4.0, 1.0, 3.0, 6.0, 3.0, 3.0, 5.0, 8.0, 7.0, 0.0, 2.0, 6.0, 3.0, 2.0, 7.0], "mean": 44.15774647887326, "freq": 2.589664569666822, "prec": 0.11867816581938533, "survey": 5.938479385495985, "kish": 13.887052341597796}, {"x": [63.49, 62.84, 66.64, 21.16, 42.54, 69.36, 53.19, 45.74, 29.24, 85.59, 41.38, 61.12, 19.15, 30.97], "w": [3.0, 7.0, 1.0, 6.0, 8.0, 8.0, 7.0, 8.0, 3.0, 6.0, 2.0, 2.0, 4.0, 7.0], "mean": 49.40347222222223, "freq": 2.2652914666294324, "prec": 0.11785113019775793, "survey": 5.630598470857556, "kish": 11.418502202643172}, {"x": [74.94, 44.7, 32.41, 70.52, 58.24, 45.53, 75.12, 69.21, 84.67, 34.64, 34.44, 78.2], "w": [5.0, 6.0, 1.0, 8.0, 0.0, 6.0, 0.0, 2.0, 3.0, 8.0, 6.0, 3.0], "mean": 54.654999999999994, "freq": 2.671943040173027, "prec": 0.14433756729740646, "survey": 6.505216193320282, "kish": 8.112676056338028}]''')

class WeightedMeanLab(unittest.TestCase):
    def test_against_numpy_references(self):
        out=js("%s.map(c=>['freq','prec','survey'].map(t=>window.esaWeightedMean.analyze(c.x,c.w,t)))"%json.dumps(REF))
        for c,(f,p,s) in zip(REF,out):
            with self.subTest(x=c["x"][:4]):
                scale=max(1.0,abs(c["mean"]))
                for r in (f,p,s):self.assertLess(abs(r["mean"]-c["mean"])/scale,1e-12)
                for r,key in ((f,"freq"),(p,"prec"),(s,"survey")):
                    self.assertLess(abs(r["se"]-c[key]),1e-12*max(1.0,c[key]),key)
                self.assertAlmostEqual(s["kish"],c["kish"],places=10)
                self.assertAlmostEqual(s["hi"]-s["mean"],1.959963984540054*c["survey"],places=9)

    def test_default_example_numbers(self):
        r=js("window.esaWeightedMean.analyze([12,15,9,20,14,11,17,10],[3,1,4,1,2,5,1,3],'survey')")
        self.assertEqual([f"{r[k]:.3f}" for k in ("mean","unweighted","seFreq","sePrec","seSurvey")],["11.850","13.500","0.646","0.224","0.926"])
        self.assertEqual(f"{r['kish']:.2f}","6.06");self.assertEqual(r["sumW"],20)
        self.assertEqual(round(100*(1-r["seFreq"]/r["seSurvey"])),30)
        for p in (NEW["weighted-mean"],"/ar"+NEW["weighted-mean"]):
            t=page(p)
            for s in ("11.850","13.500","0.646","0.224","6.06","0.926","30%","n = 20","n = 60","n = 200","n = 800"):
                self.assertIn(s,t,(p,s))

    def test_scale_and_special_cases(self):
        # Rescaling weights leaves the mean and the survey SE unchanged; precision SE scales by 1/sqrt(c).
        a=js("window.esaWeightedMean.analyze([3,8,1,9],[1,2,3,4],'survey')");b=js("window.esaWeightedMean.analyze([3,8,1,9],[10,20,30,40],'survey')")
        self.assertAlmostEqual(a["mean"],b["mean"],places=12);self.assertAlmostEqual(a["seSurvey"],b["seSurvey"],places=12)
        self.assertAlmostEqual(a["sePrec"]/b["sePrec"],10**0.5,places=12)
        e=js("window.esaWeightedMean.analyze([2,4,6],[1,1,1],'survey')")
        self.assertAlmostEqual(e["kish"],3);self.assertAlmostEqual(e["mean"],4)
        z=js("window.esaWeightedMean.analyze([5,5,5],[1,2,3],'freq')");self.assertEqual(z["se"],0)
        # Zero-weight rows are ignored.
        k=js("window.esaWeightedMean.analyze([1,2,100],[1,1,0],'survey')");self.assertEqual(k["n"],2);self.assertAlmostEqual(k["mean"],1.5)

    def test_validation(self):
        for expr,code in (("[1],[1],'freq'","count"),("[1,2],[1],'freq'","length"),("[1,2],[1.5,2],'freq'","integer"),
                          ("[1,2],[0,2],'prec'","positive"),("[1,2],[-1,2],'prec'","weight"),("[1,2],[1,2e6],'prec'","weight"),
                          ("[1,2e9],[1,2],'prec'","range"),("[1,NaN],[1,2],'prec'","number"),("[1,2],[1,2],'x'","type")):
            with self.subTest(expr=expr):self.assertEqual(js("window.esaWeightedMean.analyze(%s)"%expr).get("error"),code)
        self.assertEqual(js("window.esaWeightedMean.analyze(Array(201).fill(1),Array(201).fill(1),'freq')")["error"],"count")
        self.assertEqual(js("window.esaWeightedMean.parse('1, 2;3  4')"),{"vals":[1,2,3,4],"ok":True})
        self.assertFalse(js("window.esaWeightedMean.parse('1, two')")["ok"])

class EnglishFixes(unittest.TestCase):
    def test_no_wide_display_formulas(self):
        for rel,banned,kept in ((C+"trimmed-mean/",(r"\frac{10+11+12+13+14+15+100}{7}",r"\frac{11+12+13+14+15}{5}"),(r"\bar{x}=\frac{175}{7}=25",r"\bar{x}_{\text{trimmed}}=\frac{65}{5}=13")),
                                (C+"winsorized-mean/",(r"\frac{10+11+12+13+14+15+100}{7}",r"\frac{11+11+12+13+14+15+15}{7}"),(r"\bar{x}=\frac{175}{7}=25",r"\bar{x}_{\text{winsorized}}=\frac{91}{7}=13")),
                                ("/probability/sampling-distributions/chi-square-and-variance/",(r"\overset{\mathrm{iid}}",r"(\text{normal iid sample})"),(r"\sum_{i=1}^{k}Z_i^2\sim\chi^2_{k}",))):
            t=page(rel)
            for b in banned:self.assertNotIn(b,t,(rel,b))
            for k in kept:self.assertIn(k,t,(rel,k))
            for block in re.findall(r"\\\[(.*?)\\\]",t,re.S):
                self.assertLessEqual(len(re.sub(r"\s+","",block)),70,(rel,block))
        for rel in (C+"trimmed-mean/",C+"winsorized-mean/"):self.assertIn("10 + 11 + 12 + 13 + 14 + 15 + 100 = 175",page(rel))
        self.assertIn("when the observations are independent and come from a normal population",page("/probability/sampling-distributions/chi-square-and-variance/"))

    def test_sums_and_winsorizing_caveat(self):
        self.assertEqual((sum([10,11,12,13,14,15,100]),sum([11,12,13,14,15]),sum([11,11,12,13,14,15,15])),(175,65,91))
        w=page(C+"winsorized-mean/")
        # Frozen NumPy references: np.percentile([10..15,100],[5,95]) = 10.3, 74.5; clipped mean 21.4;
        # scipy.stats.mstats.winsorize(scores, limits=(0.2, 0.2)).mean() = 13.0.
        for s in ("10.3 and 74.5","a mean of 21.4","⌊7 × 0.05⌋ = 0","winsorize(scores, limits=(0.2, 0.2)).mean())   # 13.0"):
            self.assertIn(s,w)
        self.assertIn("A single Likert item is ordinal.",page(C+"center-for-ordinal-data/"))

class ArabicLessons(unittest.TestCase):
    def test_pairs_front_matter_hreflang_home(self):
        p=pairs();layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");home=(ROOT/"ar/index.md").read_text(encoding="utf-8")
        for pid,en in NEW.items():
            with self.subTest(pair=pid):
                ar="/ar"+en
                self.assertEqual(p[pid],{"en":en,"ar":ar})
                fe,fa=front(en),front(ar)
                self.assertEqual((fe["translation_pair"],fa["translation_pair"]),(pid,pid))
                self.assertEqual((fa["lang"],fa["permalink"],fe["permalink"]),("ar",ar,en))
                self.assertTrue(fa["description"]);self.assertNotEqual(fa["title"],fe["title"])
                self.assertIn('{%% elsif page.translation_pair == "%s" %%}'%pid,layout)
                self.assertIn('hreflang="ar" href="{{ site.url }}%s"'%ar,layout)
                self.assertIn('<p><a href="%s">'%ar,home)
                self.assertIn('href="%s" lang="ar" dir="rtl" hreflang="ar"'%ar,page(en))
                self.assertIn('href="%s" lang="en" dir="ltr">English version'%en,page(ar))
        order=[home.index('<p><a href="/ar%s">'%NEW[k]) for k in ("weighted-mean","trimmed-mean","winsorized-mean","center-for-ordinal-data")]
        self.assertEqual(order,sorted(order))
        self.assertLess(order[-1],home.index('<p><a href="/ar/descriptive/center/reporting-center-properly/">'))

    def test_same_numbers_and_code(self):
        def text(t):return html.unescape(re.sub(r"<[^>]+>"," ",t.replace("<-","&lt;-")))
        for pid,vals in (("trimmed-mean",["175","65","13","1.4","trim_mean(scores, 0.20)","trim = 0.20","0.224","0.739","0.277"]),
                         ("winsorized-mean",["175","91","13","21.4","10.3","74.5","limits=(0.2, 0.2)","0.285"]),
                         ("center-for-ordinal-data",[]),
                         ("weighted-mean",["77","80","20, 30, 50","np.average(scores, weights=weights)","weighted.mean(scores, weights)"])):
            en,ar=text(page(NEW[pid])),text(page("/ar"+NEW[pid]))
            for v in vals:
                with self.subTest(pair=pid,value=v):self.assertIn(v,en);self.assertIn(v,ar)
            ce=[html.unescape(c) for c in re.findall(r"<code>(.*?)</code>",page(NEW[pid]),re.S) if "\n" in c]
            ca=[html.unescape(c) for c in re.findall(r"<code>(.*?)</code>",page("/ar"+NEW[pid]),re.S) if "\n" in c]
            self.assertEqual(ce,ca,pid)

    def test_arabic_labs_reuse_ids(self):
        for pid,prefix,script in (("trimmed-mean","esa-rc","robust-center-lab.js"),("winsorized-mean","esa-rc","robust-center-lab.js"),("weighted-mean","esa-wm","weighted-mean-lab.js")):
            en,ar=page(NEW[pid]),page("/ar"+NEW[pid])
            with self.subTest(pair=pid):
                self.assertIn('data-locale="ar"',ar);self.assertEqual(ar.count("{% include lab-noscript.html %}"),1)
                self.assertEqual(en.count("{% include lab-noscript.html %}"),1)
                self.assertEqual(sorted(set(re.findall(r'id="(%s-[a-z]+)"'%prefix,en))),sorted(set(re.findall(r'id="(%s-[a-z]+)"'%prefix,ar))))
                self.assertEqual(ar.count('src="/js/%s"'%script),1)
        lab=(ROOT/LAB).read_text(encoding="utf-8");self.assertIn('root.dataset.locale==="ar"',lab);self.assertIn("حجم العيّنة الفعّال",lab)

    def test_arabic_chain(self):
        a="/ar"+C
        chain=["mean-vs-median","weighted-mean","trimmed-mean","winsorized-mean","center-for-ordinal-data","reporting-center-properly"]
        for prev,cur in zip(chain,chain[1:]):
            with self.subTest(link=prev+"->"+cur):
                self.assertIn('href="%s%s/"'%(a,cur),page(a+prev+"/"))
                self.assertIn('href="%s%s/"'%(a,prev),page(a+cur+"/"))
        rep=page(a+"reporting-center-properly/")
        self.assertNotIn('href="/descriptive/center/center-for-ordinal-data/" hreflang="en"',rep)

if __name__=="__main__":unittest.main()
