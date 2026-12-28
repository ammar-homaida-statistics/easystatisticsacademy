"""Batch #146: corrected statements (assumption A4 on ten regression pages, bootstrap interval, bounds for missing scores, pointers), Arabic
Reporting unit, regression lesson 4.1 with scripts and the selection lab, ten glossary terms, pinned MathJax and the print button.
Criteria of the car models: the published scripts, run in R 4.3 and in Python, gave the same values. Lab: compared with 40,000 least squares
fits in NumPy per setting (constants below)."""
import html
import json
import math
import re
import subprocess
import unittest
from statistics import NormalDist
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums
from test_batch140_math import main

N=NormalDist();RG="/courses/regression/";L41=RG+"module-4/selection-criteria/";RP="/applied-statistics/reporting/"
UNIT=[RP]+[RP+s+"/" for s in ("writing-statistical-statements","presenting-results-in-tables","presenting-results-in-figures","reporting-effect-sizes-and-confidence-intervals","transparency-and-reproducibility")]
TERMS=("risk-ratio","reproducibility","data-leakage","prevalence","sensitivity","specificity","positive-predictive-value","auc","calibration","rmse")
course=lambda u:(ROOT/u.strip("/")/"index.html").read_text(encoding="utf-8")
def lab(calls):
    code=("global.window={};global.document={getElementById:()=>null};(0,eval)(require('fs').readFileSync(process.argv[1],'utf8'));const L=window.esaSelect;"
          "console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([f,a])=>L[f](...a))));")
    return json.loads(subprocess.run(["node","-e",code,str(ROOT/"js/selection-criteria-lab.js"),json.dumps(calls)],check=True,capture_output=True,text=True).stdout)

class Corrections(unittest.TestCase):
    def test_joint_normality(self):
        n=0
        for f in (ROOT/"courses/regression").rglob("index.html"):
            t=f.read_text(encoding="utf-8");self.assertNotIn("this makes the errors independent",t,f);n+=t.count("The errors are <em>jointly</em> normal.")
        self.assertEqual(n,10);t=text(course(RG+"module-1/what-is-regression/"));self.assertIn("they all have the same absolute value",t);self.assertIn("Three clarifications",t)
    def test_bootstrap_caveat(self):
        x=[12,15,9,22,17,11,30,14,13,19,8,25];m=sum(x)/12;s=math.sqrt(sum((v-m)**2 for v in x)/11);h=2.200985*s/math.sqrt(12);self.assertEqual((f"{m-h:.1f}",f"{m+h:.1f}"),("12.0","20.5"))
        for p in ("","/ar"):t=text(page(p+UNIT[5]));[self.assertIn(w,t) for w in ("20,000","91%","87%","12.0","20.5")]
    def test_bounds(self):
        t=text(page("/applied-statistics/practice/understanding-limitations/"))
        for v,m,d in ((100,"70.3","3.9"),(0,"66.3","7.9")):y=(48*69.1+2*v)/50;self.assertEqual((f"{y:.1f}",f"{74.2-y:.1f}"),(m,d));self.assertIn("%s %s"%(m,d),t)
        self.assertIn("between 3.9 and 7.9 points",t);self.assertNotIn("and 6.3",t)
    def test_pointers(self):
        for l,bad in (("interpreting-coefficients","Module 3 discusses when and why"),("confidence-and-prediction-intervals","Module 3 treats transformations"),("what-is-regression","Module 3 shows how to detect"),("goodness-of-fit","in Module 4.")):self.assertNotIn(bad,course(RG+"module-1/%s/"%l))
        for u in ("module-1/goodness-of-fit/","module-2/hypothesis-tests-model-comparison/"):self.assertIn('href="%s"'%L41,course(RG+u))

class Lesson41(unittest.TestCase):
    def test_exact_penalty(self):
        for n in (20,50,392):
            for k in (2,5,9):
                K=k+1;self.assertAlmostEqual(n*(n+k)/(n-k-2)-n,2*n*K/(n-K-1));self.assertAlmostEqual(2*K+2*K*(K+1)/(n-K-1),2*n*K/(n-K-1))
    def test_limits_for_t(self):
        t=text(course(L41));lim=lambda n,k,c:(n-k)*(math.exp(c/n)-1)
        self.assertEqual((f"{math.sqrt(lim(392,9,2)):.2f}",f"{math.sqrt(lim(392,9,math.log(392))):.2f}"),("1.40","2.42"));self.assertEqual((f"{lim(50,5,2):.3f}",f"{math.sqrt(lim(50,5,2)):.2f}",f"{lim(50,5,math.log(50)):.3f}",f"{math.sqrt(lim(50,5,math.log(50))):.2f}",f"{math.sqrt(math.log(50)):.2f}"),("1.836","1.36","3.662","1.91","1.98"))
        self.assertEqual((f"{200*(1-N.cdf(1)):.1f}",f"{200*(1-N.cdf(math.sqrt(2))):.1f}"),("31.7","15.7"));self.assertTrue(math.log(8)>2>math.log(7))
        for n,k,c in ((392,9,2),(50,5,math.log(50))):                      # both sides equal exactly at the limit
            sse=7.;self.assertAlmostEqual(n*math.log(sse*(1+lim(n,k,c)/(n-k)))-n*math.log(sse),c)
        for w in ("31.8%","16.2%","1.6%","1.836","3.662"):self.assertIn(w,t)
    def test_car_models(self):
        n=392;M={2:(234.5658,"0.7828","917.1","929.1"),4:(128.9098,"0.8800","686.5","706.3"),6:(126.6068,"0.8815","683.4","711.2"),8:(123.8757,"0.8835","678.9","714.6"),9:(122.5305,"0.8845","676.6","716.3")};t=text(course(L41));base=n*(1+math.log(2*math.pi/n));sst=1082.56521
        for k,(sse,adj,aic,bic) in M.items():
            self.assertEqual(f"{1-sse/sst*(n-1)/(n-k):.4f}",adj);a=base+n*math.log(sse)+2*(k+1);self.assertAlmostEqual(a,float(aic),delta=.051);self.assertAlmostEqual(a+(math.log(n)-2)*(k+1),float(bic),delta=.051)
            for w in (adj,aic,bic):self.assertIn(w,t)
        a,b,c,d=128.9098,126.6068,123.8757,122.5305;self.assertEqual((f"{(a-b)/2/(b/386):.2f}",f"{(1+2*3.5106/386)**(-193):.3f}",f"{math.sqrt((c-d)/(d/383)):.2f}",f"{math.sqrt(a/388):.3f}",f"{math.sqrt(d/383):.3f}",f"{2*10*11/(n-11):.1f}"),("3.51","0.031","2.05","0.576","0.566","0.6"))
        self.assertEqual(f"{n*(1+math.log(2*math.pi))+2:.1f}","1114.4")    # AIC() minus extractAIC() in R
    def test_code_matches_the_scripts(self):
        t=course(L41)
        for ext,lang in (("R","r"),("py","python")):
            src=(ROOT/("courses/regression/code/lesson-4-1."+ext)).read_text(encoding="utf-8");b=[html.unescape(x) for x in re.findall(r'<pre class="%s"><code>(.*?)</code></pre>'%lang,t,re.S)];self.assertEqual(len(b),2)
            code=lambda s:[l for l in s.splitlines() if l.strip() and not re.match(r"# (---|Lesson)",l)]
            self.assertEqual(code("\n".join(b)),code(src))
            if ext=="py":compile(src,"lesson-4-1.py","exec")
        for x in ("models: 128","best BIC: w hp year","w hp year disp cyl acc origin  9 0.8868 0.8845   9.0 676.6 716.3"):self.assertIn(x,html.unescape(t))
    def test_structure_and_navigation(self):
        t=course(L41);balanced(self,t,L41);ids=re.findall(r'\bid="([^"]+)"',t);self.assertEqual(len(ids),len(set(ids)));[self.assertIn(a,ids) for a in re.findall(r'href="#([^"]+)"',t)];self.assertTrue(70<=len(front(t,"description"))<=200)
        self.assertNotIn("$",re.sub(r"<pre.*?</pre>","",t,flags=re.S));self.assertEqual(t.count("\\("),t.count("\\)"));self.assertEqual(t.count("\\["),t.count("\\]"))
        self.assertIn('href="%s">Lesson 4.1'%L41,course(RG+"module-3/multicollinearity/"));self.assertIn('href="%s"'%L41,page(RG+"module-4/"));self.assertIn('href="%smodule-4/"'%RG,page(RG));self.assertIn('href="%s"'%L41,(ROOT/"index.html").read_text(encoding="utf-8"))

class Lab(unittest.TestCase):
    # n, third slope: shares (%) for 0..6 predictors and average error, from NumPy least squares fits
    REF={(100,.2):dict(adj=([0,.3,8.9,38.6,16.6,15.9,19.7],6.400),aic=([0,1.8,21.3,53.1,11.8,6.7,5.3],5.903),bic=([.1,13.9,42.9,40.3,2.3,.5,.1],6.958)),
         (1000,0):dict(adj=([0,0,41.9,14.8,12.8,13.4,17.1],5.941),aic=([0,0,74.5,11.9,6.2,4.2,3.2],4.539),bic=([0,0,99.1,.9,0,0,0],3.113)),
         (20,.2):dict(adj=([2.3,12,17.7,19.7,13.4,14.9,19.9],6.255),aic=([8.7,23.6,22.6,17.9,8.8,8.2,10],5.956),bic=([20.8,33.4,22,13.1,4.4,3.2,3.2],5.932))}
    def test_against_least_squares(self):
        for ((n,b),want),r in zip(self.REF.items(),lab([["analyze",[n,b,146]] for n,b in self.REF])):
            for k,(share,err) in want.items():
                self.assertAlmostEqual(sum(r["share"][k]),1);self.assertLess(abs(r["error"][k]-err),.3)
                for a,v in zip(r["share"][k],share):self.assertLess(abs(100*a-v),4.5,(n,b,k))   # about 4 Monte Carlo standard errors of 2000 studies
    def test_published_numbers(self):
        a,b,c,d=lab([["analyze",x] for x in ([100,.2,146],[100,0,146],[1000,0,146],[1000,.2,146])]);f=lambda v:f"{100*v:.1f}%"
        got=[f(a["share"]["aic"][3]),f(a["share"]["bic"][3]),f"{a['error']['bic']:.2f}",f"{a['error']['aic']:.2f}",f(b["share"]["bic"][2]),f(b["share"]["aic"][2]),f(c["share"]["bic"][2]),f(c["share"]["aic"][2]),f(d["share"]["aic"][3]),f(d["share"]["bic"][3])]
        self.assertEqual(got,["51.4%","39.3%","6.88","5.93","77.5%","68.3%","99.0%","73.9%","74.9%","99.0%"]);t=text(course(L41));[self.assertIn(x,t) for x in got]
        self.assertEqual([round(v,9) for v in lab([["fixed",[100,.1]]])[0]],[36,12,4,4,5,6,7])
    def test_choice_agrees_with_the_t_limits(self):
        for n,m in ((100,3),(30,2)):
            k=m+1
            for name,c in (("aic",2),("bic",math.log(n))):
                for s,want in ((1.001,m),(.999,m-1)):
                    sse=[50*(1+j) for j in range(m-1,0,-1)]+[10*(1+s*(math.exp(c/n)-1)),10];self.assertEqual(lab([["choose",[sse,n]]])[0][name],want)
    def test_limits_and_source(self):
        bad=[[19,.2,1],[5001,.2,1],[100.5,.2,1],[100,-.1,1],[100,1.1,1],[100,.2,0],[None,.2,1]];self.assertEqual(lab([["analyze",b] for b in bad]),[None]*len(bad))
        src=(ROOT/"js/selection-criteria-lab.js").read_text(encoding="utf-8");[self.assertNotIn(w,src) for w in ("innerHTML","fetch(","localStorage","Math.random")]
        t=course(L41);self.assertEqual(dict(re.findall(r'id="esa-sel4-(n|b|seed)"[^>]*? value="([^"]*)"',t)),{"n":"100","b":"0.2","seed":"146"});self.assertEqual(t.count("{% include lab-noscript.html %}"),1)

class Reporting(unittest.TestCase):
    def test_structure_and_numbers(self):
        for u in UNIT:
            en,raw=main(page(u)),page("/ar"+u);ar=main(raw);en=re.sub(r'<section[^>]*id="continue-reading.*?</section>',"",en,flags=re.S);balanced(self,raw,"/ar"+u);balanced(self,page(u),u)
            for tag in ("h1","h2","p","li","tr","th","td","ul","table","caption","section","pre","svg","circle","sup"):self.assertEqual(len(re.findall(r"<%s[ >]"%tag,en)),len(re.findall(r"<%s[ >]"%tag,ar)),(u,tag))
            self.assertEqual(sorted(nums(en)),sorted(nums(ar)),u);self.assertEqual([html.unescape(x) for x in re.findall(r"<pre[^>]*><code>(.*?)</code>",en,re.S)],[html.unescape(x) for x in re.findall(r"<pre[^>]*><code>(.*?)</code>",ar,re.S)])
            for bad in ("localStorage","[[","**","@NEXT","عبارة عن","حجوم","??"):self.assertNotIn(bad,raw,u)
            self.assertFalse(re.findall(r'aria-label="[^"\u0600-\u06ff]*"',raw),u)
    def test_no_english_sentences_remain(self):
        for u in UNIT:
            t=re.sub(r'<a [^>]*lang="en".*?</a>|<(\w+)[^>]* dir="ltr"[^>]*>.*?</\1>',"",page("/ar"+u),flags=re.S);t=re.sub(r'\b[a-z-]+="[^"\u0600-\u06ff]*"',"",re.sub(r"^---.*?^---","",t,flags=re.S|re.M));self.assertEqual(re.findall(r"[A-Za-z]{3,} [A-Za-z]{2,}",re.sub(r"</?[a-z0-9]+|>"," ",t)),[],u)
    def test_pairs_and_links(self):
        index=page("/ar/");rows=pairs(ROOT);paired={r[1] for r in rows}
        for u in UNIT:
            en,ar=page(u),page("/ar"+u);i=front(en,"translation_pair");self.assertEqual(front(ar,"translation_pair"),i);self.assertEqual([r for r in rows if r[0]==i],[(i,u,"/ar"+u)]);self.assertEqual((front(ar,"lang"),front(ar,"permalink")),("ar","/ar"+u));self.assertEqual(index.count('href="/ar%s"'%u),1,u)
            for t in (en,ar):self.assertTrue(70<=len(front(t,"description"))<=200,u)
            self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,en);self.assertIn('<a href="%s" lang="en" dir="ltr">English version</a>'%u,ar)
            for h,rest,label in re.findall(r'<a\b[^>]*?href="(/(?!ar/)[^"]*)"([^>]*)>([^<]*)',ar):
                if h!=u:self.assertNotIn(h,paired,u);self.assertIn('hreflang="en" lang="en" dir="ltr"',rest);self.assertIn("(English)",label)
        for f in (ROOT/"ar").rglob("index.md"):
            for h in re.findall(r'<a [^>]*href="(%s[^"]*)"[^>]*>(?!English version)'%RP,f.read_text(encoding="utf-8")):self.fail((f,h))

class Site(unittest.TestCase):
    def test_glossary(self):
        for p in ("","/ar"):
            t=page(p+"/glossary/")
            for i in TERMS:self.assertEqual(t.count('<div id="%s">'%i),1,i)
            for u in ("/glossary/","/foundations/"):self.assertNotRegex(text(page(p+u)),r"\b92\b")
    def test_mathjax_is_pinned_to_the_tested_version(self):
        s=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");self.assertEqual(re.findall(r"/js/vendor/mathjax-([\d.]+)/es5/tex-mml-chtml\.js",s),["3.2.2"]);self.assertIn("npm pack --silent mathjax@3.2.2",(ROOT/".github/workflows/jekyll-check.yml").read_text(encoding="utf-8"))
    def test_print_buttons(self):
        for p in ("","/ar"):
            for u in ("confidence-intervals","hypothesis-testing"):self.assertIn("#esa-print-summary[hidden]{display:none}",page(p+"/inference/%s/summary/"%u))

if __name__=="__main__":unittest.main()
