"""Batch #138: corrected Method Selection lessons, bilingual case study on penguin pairs, Code Lab group 6, Arabic Fisher Information
unit and search index loaded on first use. The case study is recomputed here from the published CSV with the standard library;
its output blocks come from R 4.3.3, pandas 3.0.5 and SciPy 1.18.1."""
import csv
import html
import math
import re
import unittest
from pathlib import Path
from statistics import mean,stdev

ROOT=Path(__file__).resolve().parents[2]
FI="/mathematical-statistics/fisher-information-and-efficiency/";MS="/applied-statistics/method-selection/";CS="/applied-statistics/case-study/";CL="/code-lab/beginner/functions-and-loops/"
PAIRS=[FI]+[FI+s+"/" for s in ("fisher-information-definition","efficiency-and-achieving-the-bound","information-additivity-and-iid","information-and-mle-connection-preview")]
LABS=("first-function","loops-and-empty-input","loop-or-vectorised")

def page(route):
    d=ROOT/route.strip("/");return next(p for p in (d/"index.md",d/"index.html") if p.is_file()).read_text(encoding="utf-8")
def text(t):
    t=re.sub(r"^---.*?^---","",t,count=1,flags=re.S|re.M);t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}"," ",t,flags=re.S)
    return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
def front(t,k):return re.search(r'^%s: "?(.*?)"?$'%k,t,re.M)[1]
def balanced(case,t,u):
    t=re.sub(r"<script.*?</script>|<style.*?</style>","",t,flags=re.S)
    for tag in ("div","p","ul","ol","li","table","tr","td","th","a","span","section","details","fieldset","label","legend"):case.assertEqual(len(re.findall(r"<%s[\s>]"%tag,t)),t.count("</%s>"%tag),(u,tag))

class CaseStudy(unittest.TestCase):
    T={71:1.993943,74:1.992543,21:2.079614,26:2.055529,22:2.073873}  # 97.5% points of t, from R
    @classmethod
    def setUpClass(cls):
        cls.rows=list(csv.DictReader((ROOT/CS.strip("/")/"adelie-pairs.csv").read_text(encoding="utf-8").splitlines()));nests={}
        for r in cls.rows:nests.setdefault((r["year"],r["island"],r["nest"]),[]).append(r)
        cls.nests=nests;cls.pairs={k:{r["sex"]:int(r["mass_g"]) for r in v} for k,v in nests.items() if all(r["sex"] and r["mass_g"] for r in v)}
        cls.d=[v["male"]-v["female"] for v in cls.pairs.values()]
    def ci(self,x):h=self.T[len(x)-1]*stdev(x)/math.sqrt(len(x));return [len(x),round(mean(x)),round(mean(x)-h),round(mean(x)+h)]
    def test_data(self):
        self.assertEqual((len(self.rows),len(self.nests),len(self.pairs)),(152,76,72));self.assertEqual({len(v) for v in self.nests.values()},{2})
        self.assertEqual((sum(not r["sex"] for r in self.rows),sum(not r["mass_g"] for r in self.rows)),(6,1));self.assertEqual({k[0] for k in self.nests if k not in self.pairs},{"2007"})
        self.assertTrue(all(set(v)=={"male","female"} for v in self.pairs.values()))
    def test_results(self):
        d=self.d;self.assertEqual(self.ci(d),[72,682,587,776]);self.assertEqual((round(stdev(d)),min(d),max(d)),(402,-50,1600));self.assertEqual((sum(x>0 for x in d),sum(x==0 for x in d)),(69,1))
        self.assertEqual(f"{mean(d)/stdev(d)*math.sqrt(72):.2f}","14.38");m=[v["male"] for v in self.pairs.values()];f=[v["female"] for v in self.pairs.values()]
        self.assertEqual((round(100*mean(d)/mean(f)),round(mean(f),-1)),(20,3370));r=sum((a-mean(m))*(b-mean(f)) for a,b in zip(m,f))/71/stdev(m)/stdev(f);self.assertEqual(f"{r:.2f}","0.15")
        self.assertEqual((f"{stdev(d)/math.sqrt(72):.1f}",f"{math.sqrt((stdev(m)**2+stdev(f)**2)/72):.1f}"),("47.4","51.4"))
        for isl,want in (("Biscoe",[22,681,492,870]),("Dream",[27,724,577,871]),("Torgersen",[23,633,449,817])):self.assertEqual(self.ci([v["male"]-v["female"] for k,v in self.pairs.items() if k[1]==isl]),want)
        out=[-abs(int(a["mass_g"])-int(b["mass_g"])) for k,(a,b) in self.nests.items() if k not in self.pairs and a["mass_g"] and b["mass_g"]];self.assertEqual(self.ci(d+out),[75,633,526,739])
        for p,s in (("",("587 to 776","526 to 739","580 to 783","449 to 817","t(71) = 14.38","0.15","47.4")),("/ar",("587 إلى 776","526 إلى 739","580 إلى 783","449 إلى 817","t(71) = 14.38","0.15","47.4"))):
            t=text(page(p+CS));[self.assertIn(x,t) for x in s]
    def test_figure(self):
        counts=[sum(-190+200*i<x<10+200*i for x in self.d) for i in range(9)];self.assertEqual(sum(counts),72)
        for p in ("","/ar"):self.assertEqual([int(h)//10 for h in re.findall(r'<rect [^>]*height="(\d+)"',page(p+CS))],counts)
    def test_code_and_parity(self):
        en,ar=page(CS),page("/ar"+CS);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S);self.assertEqual(pre(en),pre(ar));self.assertEqual(len(pre(en)),20)
        for lang,name in (("r","case-study.R"),("python","case-study.py")):
            src=(ROOT/CS.strip("/")/name).read_text(encoding="utf-8")
            for b in re.findall(r'<pre class="%s" tabindex="0"><code>(.*?)</code></pre>'%lang,en,re.S):
                b=html.unescape(b)
                if b.startswith("import"):b=b.split("\n\n",1)[1]
                self.assertIn(b,src)
        for t,u in ((en,CS),(ar,"/ar"+CS)):balanced(self,t,u);self.assertTrue(70<=len(front(t,"description"))<=200);self.assertEqual(front(t,"translation_pair"),"applied-case-study");self.assertNotIn("[[",re.sub(r"<pre.*?</pre>","",t,flags=re.S))
        nums=lambda t:sorted(x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",text(re.sub(r"<pre.*?</pre>","",t,flags=re.S))));self.assertEqual(nums(en),nums(ar))
        for tag in ("h2","h3","p","li","tr","td","th","details"):self.assertEqual(en.count("<"+tag),ar.count("<"+tag),tag)
        self.assertIn("CC0",en);self.assertIn('href="%s"'%CS,page("/applied-statistics/"));self.assertEqual(page("/ar/").count('href="/ar%s"'%CS),1);self.assertNotIn("عبارة عن",ar)

class MethodSelection(unittest.TestCase):
    def test_corrected_statements(self):
        for s,bad,good in (("common-tests","regression models and explains them","Neither shows by itself that one variable causes the other"),("common-tests","Regression models and explains relationships","does not prove a cause"),
                           ("common-tests","Method selection is often refined as analysis progresses","makes false positives more likely"),("common-tests","Compare two means </","Compare two means measured in pairs"),
                           ("variable-types","Categorical vs Numerical t-tests, ANOVA","Binary Numerical or several predictors Logistic regression"),("variable-types","Gender Binary Categorical","logistic regression models how its probability changes"),
                           ("comparisons-vs-relationships","These questions require different analytical approaches","exactly those of the t-test with equal variances"),
                           ("decision-framework","begins with four questions","Are the observations independent, paired, or clustered?"),("decision-framework","Common method → t-test","Welch’s t-test"),("research-questions","Refinement often improves analytical clarity","cannot both suggest it and confirm it")):
            t=page(MS+s);self.assertNotIn(bad,text(t));self.assertIn(good,text(t));balanced(self,t,s)
            for u in re.findall(r'href="(/[^"#]+/)"',t):self.assertTrue(any((ROOT/u.strip("/")/f).is_file() for f in ("index.md","index.html")),u)
        steps=re.findall(r"<h2>Step (\d):",page(MS+"decision-framework"));self.assertEqual(steps,list("12345"))
    def test_regression_equals_pooled_t(self):
        a,b=[4,7,6,9],[8,12,9,11,15];n=len(a)+len(b);sp=math.sqrt((sum((x-mean(a))**2 for x in a)+sum((x-mean(b))**2 for x in b))/(n-2));t=(mean(b)-mean(a))/(sp*math.sqrt(1/len(a)+1/len(b)))
        x=[0]*len(a)+[1]*len(b);y=a+b;mx,my=mean(x),mean(y);sxx=sum((u-mx)**2 for u in x);k=sum((u-mx)*(v-my) for u,v in zip(x,y))/sxx;s=math.sqrt(sum((v-my-k*(u-mx))**2 for u,v in zip(x,y))/(n-2))
        self.assertAlmostEqual(k,mean(b)-mean(a));self.assertAlmostEqual(k/(s/math.sqrt(sxx)),t)

class CodeLab(unittest.TestCase):
    def test_answers(self):
        x=[4,8,6,2,10];self.assertAlmostEqual(stdev(x)/math.sqrt(5),math.sqrt(2));self.assertEqual(f"{stdev(x)/math.sqrt(6):.3f}","1.291");self.assertEqual([f"{6+s*2.776445*math.sqrt(2):.2f}" for s in (-1,1)],["2.07","9.93"])
        v=[2,4,9,1];self.assertEqual([sum(v[:i+1])/(i+1) for i in range(4)],[2,3,5,4]);self.assertEqual([1 if abs(r)<=1.345 else round(1.345/abs(r),12) for r in (.5,-1,2.69,-5.38,0)],[1,1,.5,.25,1])
    def test_pages(self):
        index,home=page("/code-lab/beginner/"),(ROOT/"index.html").read_text(encoding="utf-8")
        for i,(s,want) in enumerate(zip(LABS,(("[1] 1.414214","1.4142135623730951","ValueError: need at least two values"),("[1] 2 3 5 4","numeric(0)","[2. 3. 5. 4.]"),("[1] 1.00 1.00 0.50 0.25 1.00","[1.   1.   0.5  0.25 1.  ]","[1] TRUE"))),1):
            t=page(CL+s);balanced(self,t,s);self.assertTrue(70<=len(front(t,"description"))<=200);self.assertIn("Exercise 6.%d"%i,t)
            for w in want:self.assertIn(w,html.unescape(t))
            self.assertEqual(re.findall(r'<h2 id="[a-z]+">(\d+) ',t),[str(k) for k in range(1,11)])
            for p in (index,home):self.assertIn('href="%s%s/"'%(CL,s),p)
        self.assertNotIn("Status: Planned",index)

class Search(unittest.TestCase):
    def test_source(self):
        js=(ROOT/"js/search.js").read_text(encoding="utf-8");self.assertEqual(js.count("fetch("),1);self.assertNotIn("no-store",js);self.assertLess(js.index("async function load()"),js.index("fetch("))

class Arabic(unittest.TestCase):
    def main(self,t):
        t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}","",t,flags=re.S);m=re.search(r'<div id="continue-reading',t);depth=0
        if m:  # the "Continue reading" box exists on the English hub only
            for x in re.finditer(r"<div\b|</div>",t[m.start():]):
                depth+=1 if x[0]!="</div>" else -1
                if not depth:t=t[:m.start()]+t[m.start()+x.end():];break
        return re.sub(r'<p><a href="[^"]*" (?:lang="ar"|lang="en")[^>]*>[^<]*</a></p>',"",t[t.index("<section"):])
    def test_structure_numbers_and_formulas(self):
        for u in PAIRS:
            en,raw=self.main(page(u)),page("/ar"+u);ar=self.main(raw);balanced(self,raw,"/ar"+u);balanced(self,page(u),u)
            for tag in ("h1","h2","h3","p","li","tr","th","td","option","input","button","label","svg"):self.assertEqual(len(re.findall("<%s[ >]"%tag,en)),len(re.findall("<%s[ >]"%tag,ar)),(u,tag))
            nums=lambda t:sorted(x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",re.sub(r"[₀-₉]","",text(t))));self.assertEqual(nums(en),nums(ar),u)
            tex=lambda t:sorted(re.sub(r"\s","",x) for g in re.findall(r"\\\[(.*?)\\\]|\\\((.*?)\\\)",t,re.S) for x in g if x);self.assertEqual(tex(en),tex(ar),u)
            self.assertNotIn("localStorage",raw);self.assertNotRegex("".join(tex(raw)),"[\u0600-\u06ff]")
    def test_pairs_and_links(self):
        index=page("/ar/");layout=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");data=(ROOT/"_data/translations.yml").read_text(encoding="utf-8")
        for u in PAIRS:
            en,ar=page(u),page("/ar"+u);pair=front(ar,"translation_pair");self.assertEqual(pair,front(en,"translation_pair"));self.assertEqual((front(ar,"lang"),front(ar,"permalink")),("ar","/ar"+u))
            self.assertEqual(layout.count('translation_pair == "%s"'%pair),1,pair);self.assertEqual(data.count("- id: %s\n  en: %s\n  ar: /ar%s\n"%(pair,u,u)),1,pair);self.assertEqual(len(re.findall(r"^- id: %s$"%re.escape(pair),data,re.M)),1,pair)
            for t in (en,ar):self.assertTrue(70<=len(front(t,"description"))<=200,u)
            self.assertEqual(index.count('href="/ar%s"'%u),1,u);self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,en)
            for h,rest in re.findall(r'href="(/(?!ar/)[^"]*/)"([^>]*)>',ar):
                if h!=u:self.assertIn('lang="en" dir="ltr"',rest,(u,h));self.assertFalse((ROOT/"ar"/h.strip("/")/"index.md").is_file(),(u,h))
        order=[index.index('href="/ar%s"'%u) for u in PAIRS];self.assertEqual(order,sorted(order))
        for u in ("estimator-properties","estimator-properties/sufficiency-preview"):self.assertIn('href="/ar%s"'%FI,page("/ar/mathematical-statistics/"+u))
        self.assertNotIn("hreflang",page("/ar"+FI+"cramer-rao-lower-bound/"));self.assertIn('href="/ar%s"'%PAIRS[1],page("/ar"+FI+"cramer-rao-lower-bound/"))
    def test_wording(self):
        for u in PAIRS:t=page("/ar"+u);self.assertNotIn("عبارة عن",t);self.assertNotIn("[[",t);self.assertNotIn("under construction",t.lower())
    def test_numbers(self):
        self.assertEqual([(f"{20/(p*(1-p)):.1f}",f"{math.sqrt(p*(1-p)/20):.3f}") for p in (.5,.3,.1)],[("80.0","0.112"),("95.2","0.102"),("222.2","0.067")])
        self.assertEqual([f"{n/(1+(n-1)*.1):.2f}" for n in (10,100,1000)],["5.26","9.17","9.91"])

if __name__=="__main__":unittest.main()
