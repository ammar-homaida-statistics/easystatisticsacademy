"""Batch #153: corrections in Tabular Summaries and two Classical Tests lessons (EN + AR), Arabic Code Lab Intermediate (9 exercises and the
level page), Machine Learning block 6 (model comparison, EN + AR) with scripts and the model-difference lab, self-checks on the last four
Modeling hubs, one shared rule for MathJax's hidden MathML.
The published numbers are recomputed here with the standard library. The scripts were run in R and Python, and the lab was compared with
200,000 independent NumPy samples (see the pull request)."""
import html
import json
import math
import re
import subprocess
import unittest
from fractions import Fraction as F
from functools import lru_cache
from statistics import NormalDist,mean,median,stdev
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums
from test_batch140_math import main
from test_batch149_math import solve
from test_batch152_math import no_english

raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
T="/descriptive/tabular-summaries/";CT="/inference/classical-tests/";CL="/code-lab/intermediate/";MC="/machine-learning/model-comparison/";M="/modeling/"
GROUPS={"simulation":("random-seeds","interval-coverage","monte-carlo-error"),"testing":("known-answers","edge-cases","reference-check"),"linear-algebra":("normal-equations-or-qr","redundant-columns","centring-and-scaling")}
NEW=[CL+g+"/"+s+"/" for g,l in GROUPS.items() for s in l]
LESSONS=[MC+s+"/" for s in ("baselines","paired-comparison","fair-comparison")];BLOCK=[MC]+LESSONS
QUIZ={M+"multiple-regression/":("esa-mr-check","acbbac"),M+"diagnostics/":("esa-diag-check","bacbac"),M+"model-fit-comparison/":("esa-mfit-check","cabcba"),M+"extensions/":("esa-ext-check","cbabca")}
EN=lambda u:raw(u.strip("/")+"/index.html")
pmf=lambda n,p:[math.comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]

class Corrections(unittest.TestCase):
    CASES=[(T+"contingency-tables/",("such differences are meaningful",),("p = 0.10","no test answers it"),("هذه الفروق ذات معنى",),("p = 0.10","ولا يجيب عنه أي اختبار")),
        (T+"relative-frequency-and-percent/",("Always Sum to 1","Standardization allows fair comparison"),("select all that apply","in 75% of cases","only 5%"),("يساوي 1 دائمًا","يسمح التوحيد بمقارنة عادلة"),("اختر كل ما ينطبق","75%","5%")),
        (T+"grouped-frequency-tables/",("For whole-number data",),("Age in completed years","70 up to 80","75 and not 74.5"),("في بيانات الأعداد الصحيحة",),("العمر بالسنوات المكتملة","74.5")),
        (T+"common-table-mistakes/",("Most table interpretation errors",),("whose calculations are all correct",),("معظم أخطاء تفسير الجداول",),("حساباته كلها صحيحة",)),
        (CT+"chi-square-independence-test/",("indicates that an association exists",),("evidence of an association, not proof",),(),("دليل على الارتباط وليست برهانًا",)),
        (CT+"fisher-exact-vs-chi-square/",(),("Fisher's test is conservative too","2.0%","4.3%","3.1%","5.0%","5.3%"),(),("اختبار فيشر محافظ أيضًا","2.0%","4.3%","3.1%","5.0%","5.3%"))]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for v,b,g in ((u,bad,good),("/ar"+u,abad,agood)):
                t=text(page(v));[self.assertNotIn(x,t,v) for x in b];[self.assertIn(x,t,v) for x in g];balanced(self,page(v),v)
    def test_contingency_example(self):
        p=lambda n:math.erfc(math.sqrt(n*.1**2/(2*.25*.75)/2))                 # chi-square with 1 df: 30% and 20% in groups of n
        self.assertEqual(f"{p(100):.2f}","0.10");self.assertLess(p(1000),1e-6)
    def test_small_samples(self):
        share=lambda n:sum(q for k,q in enumerate(pmf(n,F(2,5))) if abs(F(k,n)-F(2,5))>=F(1,10));self.assertEqual((f"{float(share(10)):.2f}",f"{float(share(100)):.2f}"),("0.75","0.05"))
    def test_actual_size(self):
        """Exact rejection rates of Fisher's test and the uncorrected Pearson test for two groups with the same true proportion."""
        def fisher(a,b,n):
            s=a+b;w={k:math.comb(n,k)*math.comb(n,s-k) for k in range(max(0,s-n),min(n,s)+1)};return sum(v for v in w.values() if v<=w[a]*(1+1e-7))/sum(w.values())<=.05
        def pearson(a,b,n):
            s=a+b;return 0<s<2*n and 2*n*(a-b)**2*n*n/(n*n*s*(2*n-s))>=3.841458820694124
        for n,p,want in ((20,.5,("2.0","4.3")),(20,.3,("2.5","5.3")),(50,.3,("3.1","5.0"))):
            w=pmf(n,p);self.assertEqual(tuple(f"{100*sum(w[a]*w[b] for a in range(n+1) for b in range(n+1) if f(a,b,n)):.1f}" for f in (fisher,pearson)),want)

class ArabicCodeLab(unittest.TestCase):
    def test_same_content(self):
        for u in NEW:
            e,a=EN(u),page("/ar"+u);balanced(self,a,u);balanced(self,e,u);self.assertEqual(re.findall(r"<pre.*?</pre>",e,re.S),re.findall(r"<pre.*?</pre>",a,re.S),u)
            for tag in ("h1","h2","ol","ul","li","p","details","strong","em","sup"):self.assertEqual(len(re.findall("<%s[ >]"%tag,main(e))),len(re.findall("<%s[ >]"%tag,main(a))),(u,tag))
            code=lambda t:sorted(re.findall(r"<code[^>]*>(.*?)</code>",re.sub(r"<pre.*?</pre>","",t,flags=re.S)));self.assertEqual(code(e),code(a),u)
            self.assertEqual(re.findall(r'\bid="([^"]+)"',main(e)),re.findall(r'\bid="([^"]+)"',main(a)));self.assertFalse(re.findall(r'aria-label="[^"\u0600-\u06ff]*"',a));self.assertNotIn("<code>",re.sub(r"<pre.*?</pre>","",a,flags=re.S))
    def test_language(self):
        for u in ["/ar"+u for u in NEW+BLOCK]+["/ar"+CL]:
            t=page(u);self.assertEqual(no_english(t),[],u);self.assertNotRegex(re.sub(r"<pre.*?</pre>","",t,flags=re.S),r"\[\[|`|عبارة عن");self.assertTrue(70<=len(front(t,"description"))<=200,u);self.assertEqual((front(t,"lang"),front(t,"permalink")),("ar",u))
    def test_pairs_links_and_order(self):
        rows=pairs(ROOT);index,home,level=page("/ar/"),page("/ar/code-lab/"),page("/ar"+CL);paired={r[1] for r in rows};chain=["/code-lab/beginner/functions-and-loops/loop-or-vectorised/"]+NEW
        for u in NEW:
            e,a=EN(u),page("/ar"+u);k=front(e,"translation_pair");self.assertEqual(front(a,"translation_pair"),k);self.assertIn((k,u,"/ar"+u),rows);self.assertEqual(index.count('href="/ar%s"'%u),1);self.assertIn('href="/ar%s"'%u,home);self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,e)
            self.assertEqual((e.count("<noscript>"),a.count("<noscript>")),(1,1));[self.assertEqual(h,u) for h in re.findall(r'href="(/(?!ar/)[^"]*)"',a)]
        for a,b in zip(chain,chain[1:]):self.assertIn('<a class="btn" href="/ar%s">'%b,page("/ar"+a));self.assertIn('<a class="btn btn-outline" href="/ar%s">'%a,page("/ar"+b))
        self.assertIn(("code-lab-intermediate-section",CL,"/ar"+CL),rows)
        ex=lambda t,p:re.findall(r'<li><a href="%s(/code-lab/[^"]+)">([\d.]+)'%p,t);self.assertEqual(ex(page(CL),""),ex(level,"/ar"));self.assertEqual(len(ex(level,"/ar")),12)
        for tag in ("h1","h2","h3","p","li","section"):self.assertEqual(len(re.findall("<%s[ >]"%tag,main(page(CL)))),len(re.findall("<%s[ >]"%tag,main(level))),tag)
        self.assertIn("متاح · 12 تمرينًا (كلها بالعربية)",home)
        for f in (ROOT/"ar").rglob("*.md"):self.assertNotRegex(f.read_text(encoding="utf-8"),r'href="/code-lab/intermediate/[^"]*"(?! lang="en" dir="ltr">English version)',f)

def lab(calls):
    code=("global.window={};global.document={getElementById:()=>null};(0,eval)(require('fs').readFileSync(process.argv[1],'utf8'));const L=window.esaModelDiff;"
          "console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([f,a])=>L[f](...a))));")
    return json.loads(subprocess.run(["node","-e",code,str(ROOT/"js/model-difference-lab.js"),json.dumps(calls)],check=True,capture_output=True,text=True).stdout)
def cars():
    s=raw("machine-learning/model-comparison/fair-comparison/one-se.py");v,c=[list(map(int,x.split(","))) for x in re.search(r"np\.repeat\(\[(.*?)\],\s*\[(.*?)\]\)",s,re.S).groups()]
    return [a for a,k in zip(v,c) for _ in range(k)],[int(x) for x in re.search(r"dist = np\.array\(\[(.*?)\]\)",s,re.S)[1].split(",")]

class ModelComparison(unittest.TestCase):
    def test_baselines(self):
        y=[2,3,3,4,18];g=lambda c:(f"{mean((v-c)**2 for v in y):.1f}",f"{mean(abs(v-c) for v in y):.1f}");self.assertEqual((mean(y),median(y),g(6),g(3)),(6,3,("36.4","4.8"),("45.4","3.4")))
        s=raw("machine-learning/model-comparison/baselines/baselines.py");L=lambda k:[int(x) for x in re.search(k+r" = np\.array\(\[(.*?)\]\)",s)[1].split(",")];x,m=L("sales"),L("model");a,l=x[1:],x[:-1]
        r2=1-sum((p-q)**2 for p,q in zip(a,m))/sum((p-mean(a))**2 for p in a);em,el=mean(abs(p-q) for p,q in zip(a,m)),mean(abs(p-q) for p,q in zip(a,l));self.assertEqual((f"{r2:.2f}",f"{em:.2f}",f"{el:.2f}",f"{1-em/el:.2f}",x[0],min(a),max(a),len(a)),("0.79","6.50","4.08","-0.59",97,100,146,12))
    def test_paired_example(self):
        n,oa,ob=200,5,15;a,b,d=160/n,170/n,10/n;p=math.sqrt((20/n-d*d)/n);s=math.sqrt(a*(1-a)/n+b*(1-b)/n);iv=lambda e:(f"{100*(d-1.96*e):.1f}",f"{100*(d+1.96*e):.1f}")
        self.assertEqual((f"{p:.4f}",f"{s:.4f}",iv(p),iv(s)),("0.0221","0.0379",("0.7","9.3"),("-2.4","12.4")));self.assertEqual(f"{2*sum(math.comb(20,k) for k in range(6))/2**20:.3f}","0.041")
        z=NormalDist().inv_cdf;k=z(.975),z(.8);self.assertEqual((math.ceil((k[0]*.11**.5+k[1]*(.11-.0025)**.5)**2/.0025),math.ceil(sum(k)**2*(.8*.2+.85*.15)/.0025)),(343,903));self.assertEqual(f"{100*(.8*.15+.2*.85):.0f}","29")
    def test_lab(self):
        r=lab([["analyze",[200,80,5,11,153]],["analyze",[200,80,0,11,153]],["analyze",[200,80,5,30,153]],["analyze",[350,80,5,11,153]]]);q=lambda x:f"{100*x:.1f}"
        self.assertEqual([(q(x["paired"]),q(x["separate"])) for x in r],[("60.8","15.0"),("5.3","0.0"),("25.4","25.9"),("82.2","37.3")]);self.assertEqual((q(r[0]["wPaired"]),q(r[0]["wSeparate"])),("4.5","7.4"))
        for x,want in zip(r,(.5986,.0539,.2578,.8232)):self.assertLess(abs(x["paired"]-want),.03)               # 200,000 NumPy samples
        for x,want in zip(r,(.1483,.0009,.2668,.3631)):self.assertLess(abs(x["separate"]-want),.03)
        for a in ([49,80,5,11,1],[2001,80,5,11,1],[200,80,5,4,1],[200,99,5,11,1],[200,80,21,30,1],[200,80,5,11,0],[200.5,80,5,11,1],[200,49,5,11,1]):self.assertIsNone(lab([["analyze",a]])[0],a)
        c=lab([["cells",[80,5,11]]])[0];self.assertAlmostEqual(sum(c.values()),1);self.assertAlmostEqual(c["onlyB"]-c["onlyA"],.05);self.assertAlmostEqual(c["both"]+c["onlyA"],.8)
    def test_published_lab_numbers(self):
        for u in (LESSONS[1],"/ar"+LESSONS[1]):t=text(page(u));[self.assertIn(x,t,u) for x in ("60.8%","15.0%","5.3%","0.0%","25.4%","25.9%","82.2%","343","903","29%","0.041")]
    def test_more_attempts(self):
        N=NormalDist();n=500
        def best(k):
            c=0.;out=0.
            for q in pmf(n,.8)[:-1]:c+=q;out+=1-min(c,1)**k
            return out/n
        self.assertEqual([f"{100*best(k):.1f}" for k in (1,5,20,50)],["80.0","82.1","83.3","83.9"]);self.assertEqual((f"{100*50/51:.0f}",f"{100*math.sqrt(.16/n):.1f}"),("98","1.8"))
    def test_one_standard_error_table(self):
        s,y=cars();self.assertEqual((len(s),len(y),min(s),max(s),sum(y)),(50,50,4,25,2149));x=[(v-15)/10 for v in s];mse=[]
        for d in range(1,7):
            X=[[v**j for j in range(d+1)] for v in x];col=[]
            for f in range(10):
                tr=[i for i in range(50) if i%10!=f];b=solve([[sum(X[i][p]*X[i][q] for i in tr) for q in range(d+1)] for p in range(d+1)],[sum(X[i][p]*y[i] for i in tr) for p in range(d+1)])
                col.append(mean((y[i]-sum(a*c for a,c in zip(b,X[i])))**2 for i in range(f,50,10)))
            mse.append(col)
        q=lambda c:(f"{mean(c):.1f}",f"{stdev(c)/10**.5:.1f}");B=mse[1];got=[q(c)+q([a-b for a,b in zip(c,B)]) for c in mse]
        self.assertEqual(got,[tuple(r.split()) for r in ("235.0 59.9 2.9 13.4","232.0 61.4 0.0 0.0","241.4 64.3 9.3 5.5","246.2 59.3 14.2 14.4","281.1 64.8 49.0 36.2","325.4 84.6 93.3 72.5")])
        limit=mean(B)+stdev(B)/10**.5;self.assertEqual((f"{limit:.1f}",[mean(c)<=limit for c in mse]),("293.4",[True]*5+[False]))
        for u in (LESSONS[2],"/ar"+LESSONS[2]):t=text(page(u));[self.assertIn(v,t,u) for r in got for v in r if v!="0.0"]
    def test_code_comes_from_the_scripts(self):
        for u,name in zip(LESSONS,("baselines","compare","one-se")):
            for p in ("","/ar"):
                t=page(p+u)
                for cls,ext in (("r","R"),("python","py")):
                    b=[html.unescape(x) for x in re.findall(r'<pre class="%s" tabindex="0"><code>(.*?)</code></pre>'%cls,t,re.S)];self.assertEqual(len(b),1);src=raw((u+name+"."+ext).strip("/"));self.assertIn(b[0],src)
                    self.assertEqual([l for l in src.replace(b[0],"").splitlines() if l.strip() and not l.startswith("#")],[]);self.assertIn('href="%s%s.%s" download'%(u,name,ext),t)
                    if ext=="py":compile(src,name,"exec")
    def test_parity_pairs_and_links(self):
        rows=pairs(ROOT)
        for u,k in zip(BLOCK,("model-comparison-hub","ml-baselines","ml-paired-comparison","ml-fair-comparison")):
            e,a=page(u),page("/ar"+u);balanced(self,e,u);balanced(self,a,"/ar"+u);self.assertIn((k,u,"/ar"+u),rows);self.assertEqual((front(e,"translation_pair"),front(a,"translation_pair")),(k,k));self.assertTrue(70<=len(front(e,"description"))<=200,u)
            for tag in ("h1","h2","h3","p","li","tr","th","td","strong","em","input","label","button","pre","svg"):self.assertEqual(len(re.findall("<%s[ >]"%tag,main(e))),len(re.findall("<%s[ >]"%tag,main(a))),(u,tag))
            self.assertEqual(re.findall(r"\\\[.*?\\\]",e,re.S),re.findall(r"\\\[.*?\\\]",a,re.S));self.assertEqual(re.findall(r'\bid="([^"]+)"',main(e)),re.findall(r'\bid="([^"]+)"',main(a)))
            self.assertEqual(page("/ar/").count('href="/ar%s"'%u),1);self.assertNotRegex(re.sub(r'<a [^>]*lang="en" dir="ltr">.*?</a>',"",main(a)),r'href="/(?!ar/)(?![^"]*\.(?:R|py)")')
        for p in ("","/ar"):
            for f in ("/machine-learning/","/machine-learning/cross-validation/nested-cross-validation/"):self.assertIn('href="%s%s"'%(p,MC),page(p+f),p+f)
        self.assertIn(MC,raw("learning-paths/advanced.md"));self.assertIn("/ar"+MC,page("/ar/learning-paths/advanced/"))
        self.assertIn("أربع وحدات متاحة من 6",page("/ar/machine-learning/"));self.assertIn("4 of 6 blocks available",page("/machine-learning/"))

class SelfChecks(unittest.TestCase):
    def test_structure_keys_and_parity(self):
        for u,(pid,key) in QUIZ.items():
            opts=[]
            for p in ("","/ar"):
                t=page(p+u);balanced(self,t,p+u);self.assertEqual(t.count("/js/self-check.js"),1);q=t[t.index('id="%s"'%pid):t.index('<script src="/js/self-check.js"')];self.assertNotRegex(q,r"\$|\[\[")
                S=re.findall(r'<fieldset data-answer="(.)" data-lesson="([^"]+)" data-title="([^"]+)">(.*?)</fieldset>',q,re.S);self.assertEqual("".join(f[0] for f in S),key);opts.append([f[1][len(p):] for f in S])
                for _,l,title,body in S:
                    self.assertTrue(l.startswith(p+u));h=re.sub(r"<[^>]+>","",re.search(r"<h1[^>]*>(.*?)</h1>",page(l),re.S)[1]);self.assertEqual(html.unescape(title)," ".join(html.unescape(h).split()))
                    self.assertEqual(re.findall(r'value="(.)"',body),list("abc"));self.assertTrue(all(len(w)>12 for w in re.findall(r'data-why="([^"]+)"',body)))
                note=re.search(r"<noscript>(.*?)</noscript>",q,re.S)[1];W=("first","second","third") if not p else ("الأول","الثاني","الثالث");self.assertEqual([W.index(x) for x in re.findall("|".join(W),note)],["abc".index(a) for a in key]);self.assertEqual(q.count("\u2066"),q.count("\u2069"))
            self.assertEqual(*opts)
    def test_answers(self):
        self.assertEqual((math.sqrt(4),f"{1-.95**10:.2f}",f"{math.log(1000):.1f}",f"{math.sqrt(3):.1f}",f"{2/3:.2f}",math.sqrt(2*8),mean((2,8))),(2,"0.40","6.9","1.7","0.67",4,5));self.assertEqual(F(8,10)/F(2,10),4)
        self.assertIn("11.4%",page(M+"diagnostics/diagnostic-workflow/"))

class HiddenMathML(unittest.TestCase):
    def test_shared_rule(self):
        c=raw("css/style.css");self.assertEqual(c.count("mjx-assistive-mml[display=\"block\"]"),1);self.assertRegex(c,r'main mjx-assistive-mml,main mjx-assistive-mml\[display="block"\]\{width:1px!important;height:1px!important;overflow:hidden!important\}');self.assertIn("/css/style.css?v=8",raw("_layouts/default.html"))

if __name__=="__main__":unittest.main()
