"""Batch #140: leakage block with lab and scripts (EN + AR), six corrected statements, Arabic Alternative Estimation unit, ten glossary
terms, pinned MathJax for the browser jobs and a repository-wide check of right-to-left symbols. Reference values of the lab come from
an independent NumPy / scikit-learn 1.10.0 program (1,000 datasets); quantiles and the simulated percentages from SciPy 1.18.1."""
import html
import json
import math
import re
import subprocess
import unittest
from pathlib import Path
from statistics import NormalDist
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums

AE="/mathematical-statistics/alternative-estimation-methods/";UNIT=[AE]+[AE+s+"/" for s in ("method-of-moments","estimating-equations-preview","bayesian-point-estimation-preview","shrinkage-intuition-preview","robustness-preview")]
ML="/machine-learning/split-and-leakage/";BLOCK=[ML]+[ML+s+"/" for s in ("how-to-split-data","types-of-data-leakage","preprocessing-inside-the-split")]
IR="/inference/interpretation-reporting/";CI="/inference/confidence-intervals/"
tex=lambda t:sorted(re.sub(r"\s","",x) for g in re.findall(r"\\\[(.*?)\\\]|\\\((.*?)\\\)",t,re.S) for x in g if x)
def main(t):
    t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}","",t,flags=re.S);m=re.search(r'<div id="continue-reading',t);depth=0
    if m:
        for x in re.finditer(r"<div\b|</div>",t[m.start():]):
            depth+=1 if x[0]!="</div>" else -1
            if not depth:t=t[:m.start()]+t[m.start()+x.end():];break
    return re.sub(r'<p><a href="[^"]*" (?:lang="ar"|lang="en")[^>]*>[^<]*</a></p>',"",t[t.index("<section"):])
def lab(calls):
    code=("global.window={};global.document={getElementById:()=>null};(0,eval)(require('fs').readFileSync(process.argv[1],'utf8'));const L=window.esaLeak;"
          "console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([f,a])=>{const r=L[f](...a);if(r&&r.runs)delete r.runs;return r;})));")
    return json.loads(subprocess.run(["node","-e",code,str(ROOT/"js/leakage-selection-lab.js"),json.dumps(calls)],check=True,capture_output=True,text=True).stdout)

class Corrections(unittest.TestCase):
    CASES=[(IR+"multiple-testing-and-false-positives/",("should be observable across multiple","aim to limit the proportion"),("expected proportion","0.80 × 0.80 = 0.64"),("ينبغي أن تظهر في دراسات","الحد من نسبة النتائج"),("النسبة المتوقعة","0.80 × 0.80 = 0.64")),
        (IR+"statistical-vs-practical-significance/",("directly address practical importance",),("smallest difference worth acting on",),("تتناول أحجام الأثر الأهمية العملية",),("أصغر فرق يستحق",)),
        (CI+"ci-for-mean-sigma-unknown-t/",("Instead it follows a t distribution",),("come from a normal population, it follows a t distribution with n − 1 degrees of freedom exactly",),(),("من مجتمع طبيعي",)),
        (CI+"ci-for-difference-of-means-independent/",("0.86","11.14","5.14","rounded to 2"),("(0.87, 11.13)","0.87 and 11.13","t* ≈ 1.9963"),("نقرّبها هنا",),("0.87 و11.13",)),
        ("/probability/conditional/law-of-total-probability/",("Bₙ",),("B₁, B₂, B₃, ..., B m",),(),())]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for p,b,g in (("",bad,good),("/ar",abad,agood)):
                t=text(page(p+u));[self.assertNotIn(x,t,p+u) for x in b];[self.assertIn(x,t,p+u) for x in g];balanced(self,page(p+u),p+u)
        self.assertAlmostEqual(.8**2,.64);se=math.sqrt(100/40+144/35);self.assertEqual((f"{1.9963*se:.2f}",f"{6-1.9963*se:.2f}",f"{6+1.9963*se:.2f}"),("5.13","0.87","11.13"))
        self.assertIn(r"\sum_{i=1}^{m}",page(self.CASES[4][0]))

class Lab(unittest.TestCase):
    REF=[((50,1000,10,0),(87.58,49.89,50.0)),((50,1000,10,1),(91.77,68.74,73.22)),((100,1000,10,1),(89.26,79.96,81.60)),((50,100,10,0),(76.09,49.97,50.0))]  # NumPy / scikit-learn, 1,000 datasets
    def test_against_independent_program(self):
        for (a,want),r in zip(self.REF,lab([["analyze",[*a,7,400]] for a,_ in self.REF])):
            for k,w,tol in zip(("before","inside","truth"),want,(.8,1.9,.9)):self.assertLess(abs(100*r[k]-w),tol,(a,k,r))
    def test_published_numbers(self):
        d,s,e,n=lab([["analyze",[50,1000,10,0,140]],["analyze",[50,10,10,0,140]],["analyze",[50,1000,10,1,140]],["analyze",[100,1000,10,1,140]]])
        self.assertEqual((f"{100*d['before']:.1f}",d["reps"]),("87.2",50));self.assertAlmostEqual(d["truth"],.5,9);self.assertEqual(s["before"],s["inside"]);self.assertEqual((f"{100*e['before']:.1f}",f"{100*e['truth']:.1f}"),("92.3","73.1"));self.assertTrue(0<n["before"]-n["truth"]<e["before"]-e["truth"])
        for p in ("","/ar"):
            t=text(page(p+BLOCK[3]));[self.assertIn(x,t) for x in ("87.2%","92.3%","73.1%")]
    def test_limits_and_normal_function(self):
        bad=[[45,1000,10,0,1],[10,100,5,0,1],[110,100,5,0,1],[50,9,5,0,1],[50,2001,5,0,1],[50,10,11,0,1],[50,100,0,0,1],[50,100,21,0,1],[50,100,5,-.1,1],[50,100,5,1.6,1],[50,100,5,0,0],[50,100,5,0,1.5],[None,100,5,0,1]]
        self.assertEqual(lab([["analyze",b] for b in bad]),[None]*len(bad));xs=[-6,-2.5,-1,0,.3,1.96,5]
        for x,v in zip(xs,lab([["phi",[x]] for x in xs])):self.assertLess(abs(v-NormalDist().cdf(x)),1e-7)
        src=(ROOT/"js/leakage-selection-lab.js").read_text(encoding="utf-8")
        for w in ("innerHTML","fetch(","localStorage","Math.random"):self.assertNotIn(w,src)
        for p in ("","/ar"):
            t=page(p+BLOCK[3]);self.assertEqual({k:v for k,v in re.findall(r'id="esa-leak-(n|p|k|effect|seed)"[^>]*? value="([^"]*)"',t)},{"n":"50","p":"1000","k":"10","effect":"0","seed":"140"});self.assertEqual(t.count("{% include lab-noscript.html %}"),1)

class Lessons(unittest.TestCase):
    def test_split_numbers(self):
        se=lambda n:f"{100*math.sqrt(.16/n):.1f}";self.assertEqual([se(n) for n in (50,100,200,1000)],["5.7","4.0","2.8","1.3"])
        z,p,n=NormalDist().inv_cdf(.975),.8,100;d=1+z*z/n;m=(p+z*z/2/n)/d;h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d;self.assertEqual((f"{100*(m-h):.1f}",f"{100*(m+h):.1f}"),("71.1","86.7"))
        f=[math.comb(50,k)*math.comb(950,200-k)/math.comb(1000,200) for k in range(51)];mu=sum(k*x for k,x in enumerate(f));self.assertAlmostEqual(mu,10,9);self.assertEqual((f"{math.sqrt(sum((k-10)**2*x for k,x in enumerate(f))):.1f}",f"{sum(f[:6])+sum(f[15:]):.2f}"),("2.8","0.10"))
        for u,xs in ((BLOCK[1],("71.1% to 86.7%","standard deviation of 2.8","about 10% of the splits","about 89%")),):
            t=text(page(u));[self.assertIn(x,t) for x in xs]
    def test_leakage_numbers(self):
        self.assertEqual((90+855,90+10,45+855,900/1000),(945,100,900,.9));self.assertEqual((f"{800/999:.3f}",f"{.5+.5*.2*.801:.2f}"),("0.801","0.58"))
        F=0;best=0
        for k in range(101):best+=1-F**20;F+=math.comb(100,k)/2**100   # E max = sum of P(max >= k); F is P(X < k)
        self.assertEqual(round(best-1),59);self.assertIn("shows 59% on average",text(page(BLOCK[2])));self.assertIn("294 papers from 17 fields",text(page(BLOCK[2])))
    def test_code_comes_from_the_scripts(self):
        for p in ("","/ar"):
            t=page(p+BLOCK[3])
            for cls,f,out in (("r","leakage.R",("[1] 0.8","[1] 0.42")),("python","leakage.py",("0.8200000000000001","0.52"))):
                src=(ROOT/BLOCK[3].strip("/")/f).read_text(encoding="utf-8");b=[html.unescape(x) for x in re.findall(r'<pre class="%s"[^>]*><code>(.*?)</code></pre>'%cls,t,re.S)];self.assertEqual("\n\n".join(b)+"\n",src)
                for o in out:self.assertIn("<code>%s</code>"%o,t)
    def test_overview_links_the_block(self):
        t=page("/machine-learning/");self.assertEqual(t.count('href="%s"'%ML),2);self.assertEqual(t.count("Coming soon"),4)
        for p in ("","/ar"):self.assertIn('href="%s%s"'%(p,ML),page(p+"/modeling/model-fit-comparison/train-vs-test/"))

class Parity(unittest.TestCase):
    def test_structure_numbers_and_formulas(self):
        for u in UNIT+BLOCK:
            en,raw=main(page(u)),page("/ar"+u);ar=main(raw);balanced(self,raw,"/ar"+u);balanced(self,page(u),u)
            for tag in ("h1","h2","h3","p","li","tr","th","td","option","input","button","label","svg","caption","pre","strong"):self.assertEqual(len(re.findall("<%s[ >]"%tag,en)),len(re.findall("<%s[ >]"%tag,ar)),(u,tag))
            self.assertEqual(nums(en),nums(ar),u);self.assertEqual(tex(en),tex(ar),u);self.assertNotRegex("".join(tex(raw)),"[\u0600-\u06ff]")
            for bad in ("localStorage","[[","{{","عبارة عن"):self.assertNotIn(bad,raw,u)
            self.assertFalse(re.findall(r'aria-label="[^"\u0600-\u06ff]*"',raw),u)
            self.assertEqual(raw.count('lang="ar" dir="rtl"'),0,u)
            ids=lambda t:re.findall(r'\bid="([^"]+)"',t);self.assertEqual(ids(en),ids(ar),u)
    def test_pairs_and_links(self):
        index=page("/ar/");rows=pairs(ROOT)
        for u in UNIT+BLOCK:
            en,ar=page(u),page("/ar"+u);self.assertEqual(front(ar,"translation_pair"),front(en,"translation_pair"));self.assertIn((front(en,"translation_pair"),u,"/ar"+u),rows);self.assertEqual((front(ar,"lang"),front(ar,"permalink")),("ar","/ar"+u))
            self.assertTrue(70<=len(front(ar,"description"))<=200,u);self.assertEqual(index.count('href="/ar%s"'%u),1,u);self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,en)
            for h,rest in re.findall(r'href="(/(?!ar/)[^"]*/)"([^>]*)>',ar):self.assertEqual(h,u);self.assertIn('lang="en" dir="ltr"',rest)
        for group in (UNIT,BLOCK):order=[index.index('href="/ar%s"'%u) for u in group];self.assertEqual(order,sorted(order))
        for p in (ROOT/"ar").rglob("index.md"):
            for h in re.findall(r'<a [^>]*href="((?:%s|%s)[^"]*)"[^>]*>(?!English version|leakage\.)'%(AE,ML),p.read_text(encoding="utf-8")):self.fail((p,h))

class Glossary(unittest.TestCase):
    def test_new_terms(self):
        for p in ("","/ar"):
            t=page(p+"/glossary/")
            for i in ("confidence-level","false-discovery-rate","prediction-interval","heteroscedasticity","consistency","sufficiency","asymptotic","delta-method","method-of-moments","shrinkage"):self.assertEqual(t.count('<div id="%s">'%i),1,i)
        for u in ("/glossary/","/ar/glossary/","/foundations/","/ar/foundations/","/ar/"):self.assertIn("103",text(page(u)),u);self.assertNotRegex(text(page(u)),r"\b82 (terms|statistical|مصطلح)")

class RightToLeft(unittest.TestCase):
    """In right-to-left text "1/n" is shown as "n/1", "−5" as "5−" and "mean(x)" with moved brackets, unless the expression is in an LTR element."""
    def test_no_bare_symbols(self):
        for f in sorted((ROOT/"ar").rglob("*.md")):
            t=re.sub(r"^---.*?^---","",f.read_text(encoding="utf-8"),count=1,flags=re.S|re.M);t=re.sub(r"<(script|style|svg|pre)\b.*?</\1>|<!--.*?-->|\\\(.*?\\\)|\\\[.*?\\\]","",t,flags=re.S)
            self.assertEqual(re.findall(r"<code(?![^>]*dir=)[^>]*>[^<]*[()\[\]?][^<]*</code>",t),[],f)
            t=html.unescape(re.sub(r"<[^>]+>"," ",re.sub(r'<(\w+)[^>]*dir="ltr"[^>]*>.*?</\1>',"",t,flags=re.S)))
            self.assertEqual(re.findall(r"(?<![\w/])\d+\s*/\s*[nN√]\w*|√\s?[nN]\b|(?<=[\u0600-\u06ff]\s)[−-]\d",t),[],f)

class PinnedMathJax(unittest.TestCase):
    def test_workflow(self):
        w=(ROOT/".github/workflows/jekyll-check.yml").read_text(encoding="utf-8");self.assertEqual(w.count("ESA_MATHJAX_DIR: ${{ github.workspace }}/pinned-mathjax"),4);self.assertEqual(w.count("PYTHONPATH: ${{ github.workspace }}/.github/scripts/ci"),4)
        self.assertIn("npm pack --silent mathjax@3.2.2",w);self.assertRegex(w,r'echo "[0-9a-f]{128}  mathjax-3\.2\.2\.tgz" \| sha512sum --check --strict');self.assertIn("tar -czf site.tar.gz _site pinned-mathjax",w)
    def test_pages_load_the_copy_on_the_site(self):
        """Since batch 148 the formula library is served from the site (checksum in test_batch148_math)."""
        src=re.search(r'script\.src = "([^"]+)"',(ROOT/"_layouts/default.html").read_text(encoding="utf-8"))[1];self.assertTrue(src.startswith("/js/vendor/mathjax-3.2.2/"));self.assertTrue((ROOT/src.strip("/")).is_file())

if __name__=="__main__":unittest.main()
