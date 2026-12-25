"""Batch #145: corrected statements in the Center and Spread units (EN + AR), Arabic Common Mistakes unit, Machine Learning block 3
(evaluation metrics) with the threshold lab and scripts, self-check questions for three Descriptive units and search titles.
Closed forms are recomputed with the standard library. AUC, F1, Brier score, MAE and RMSE were compared with scikit-learn 1.9.1, the tests
of the Common Mistakes lessons with SciPy 1.18.1 and NumPy simulations (see the pull request)."""
import html
import json
import math
import re
import statistics as st
import subprocess
import unittest
from statistics import NormalDist
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums
from test_batch140_math import main,tex
from update_last_modified import pages

N=NormalDist();D="/descriptive/";CM="/applied-statistics/common-mistakes/";ML="/machine-learning/evaluation-metrics/"
UNIT=[CM]+[CM+s+"/" for s in ("choosing-the-wrong-statistical-test","misinterpreting-p-values","multiple-comparisons-problem","misinterpreting-non-significant-results","overinterpretation-of-results")]
BLOCK=[ML]+[ML+s+"/" for s in ("confusion-matrix","roc-auc-and-thresholds","mae-and-rmse")]
QUIZ={D+"center/":("esa-center-check","acbacb"),D+"spread/":("esa-spread-check","bcabac"),D+"shape/":("esa-shape-check","bcabca")}
norm=lambda t:re.sub("نقطتين|نقطتان|(?<!ال)انحرافين"," 2 ",t)
def lab(calls):
    code=("global.window={};global.document={getElementById:()=>null};(0,eval)(require('fs').readFileSync(process.argv[1],'utf8'));const L=window.esaThresh;"
          "console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([f,a])=>L[f](...a))));")
    return json.loads(subprocess.run(["node","-e",code,str(ROOT/"js/threshold-lab.js"),json.dumps(calls)],check=True,capture_output=True,text=True).stdout)

class Corrections(unittest.TestCase):
    CASES=[(D+"spread/standard-deviation/",("typical distance","typically fall","typical amount"),("root-mean-square distance","average distance from it is 1.5"),(),("متوسط المسافات عنه 1.5",)),
        (D+"spread/",("typical distance",),("spread around the mean",),("البُعد النموذجي",),("التشتت حول المتوسط",)),
        ("/probability/random-variables/variance-and-standard-deviation/",("typical distance",),("root-mean-square distance",),(),()),
        (D+"spread/range/",(),("about 3.1 standard deviations with 10 observations and about 5.0 with 100",),(),("نحو 3.1 انحراف معياري مع 10 مشاهدات، ونحو 5.0 مع 100",)),
        (D+"spread/coefficient-of-variation/",("two investments","Mean Return"),("net weight of two products","5/100 = 5%"),("متوسط العائد لاستثمار",),("الوزن الصافي","5/100 = 5%")),
        (D+"center/trimmed-mean/",("Lies Between Mean and Median","More stable than the ordinary mean"),("does not have to lie between the other two","trimmed mean of 2.67"),("يقع بين المتوسط الحسابي والوسيط","أكثر استقرارًا من المتوسط"),("متوسطًا مشذَّبًا قدره 2.67",)),
        (D+"center/reporting-center-properly/",("immediately suggests skewness",),("The gap alone does not prove it",),("يوحي الفرق بينهما فورًا",),("الفرق وحده لا يثبت ذلك",)),
        (D+"center/mean-vs-median/",("median to describe skewness",),("as a clue to skewness, not as proof",),(),())]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for v,b,g in ((u,bad,good),("/ar"+u,abad,agood)):
                t=text(page(v));[self.assertNotIn(x,t,v) for x in b];[self.assertIn(x,t,v) for x in g];balanced(self,page(v),v)
    def test_numbers(self):
        x=[2,4,4,4,5,5,7,9];self.assertEqual((st.mean(x),st.pstdev(x),sum(abs(v-5) for v in x)/8),(5,2,1.5))
        y=[0,1,3,4,6];self.assertEqual((st.mean(y),st.median(y),f"{st.mean(y[1:4]):.2f}"),(2.8,3,"2.67"))
        def mean_range(n,h=.002):return sum(1-N.cdf(z)**n-(1-N.cdf(z))**n for z in (-9+h*(i+.5) for i in range(int(18/h))))*h   # integral of 1 - F^n - (1 - F)^n
        self.assertEqual((f"{mean_range(10):.3f}",f"{mean_range(100):.3f}"),("3.078","5.015"))

class CommonMistakes(unittest.TestCase):
    def test_structure_and_numbers(self):
        for u in UNIT:
            en,raw=main(page(u)),page("/ar"+u);ar=main(raw);en=re.sub(r'<section[^>]*id="continue-reading.*?</section>',"",en,flags=re.S);balanced(self,raw,"/ar"+u);balanced(self,page(u),u)
            for tag in ("h1","h2","h3","p","li","tr","th","td","ul","table","caption","strong","section"):self.assertEqual(len(re.findall(r"<%s[ >]"%tag,en)),len(re.findall(r"<%s[ >]"%tag,ar)),(u,tag))
            self.assertEqual(sorted(nums(en)),sorted(nums(norm(ar))),u)
            for bad in ("localStorage","[[","عبارة عن","حجوم","??"):self.assertNotIn(bad,raw,u)
    def test_worked_numbers(self):
        b,a=[142,150,138,160,155,147,135,158,149,144],[136,147,135,152,151,143,133,150,146,139];d=[p-q for p,q in zip(b,a)];s=st.stdev(d)/math.sqrt(10)
        self.assertEqual((f"{st.mean(d):.1f}",f"{st.mean(d)/s:.2f}",f"{st.mean(d)/math.sqrt((st.variance(b)+st.variance(a))/10):.2f}",f"{st.mean(d)-2.2622*s:.1f}",f"{st.mean(d)+2.2622*s:.1f}"),("4.6","6.87","1.34","3.1","6.1"))
        chi=20*(7*8-3*2)**2/(10*10*9*11);self.assertEqual(f"{math.erfc(math.sqrt(chi/2)):.3f}","0.025")
        h=lambda k:math.comb(10,k)*math.comb(10,9-k)/math.comb(20,9);self.assertEqual(f"{sum(h(k) for k in range(10) if h(k)<=h(7)*(1+1e-9)):.3f}","0.070")
        self.assertEqual([f"{100*(1-.95**k):.0f}" for k in (1,5,10,20)],["5","23","40","64"]);self.assertEqual((f"{.905**30:.2f}",f"{100*N.cdf(.4):.0f}"),("0.05","66"))
        z=N.inv_cdf;self.assertEqual((f"{z(.98):.2f}",f"{z(.97):.2f}",f"{1-N.cdf(z(.975)-z(.9975)):.2f}"),("2.05","1.88","0.80"))
        self.assertEqual((f"{45/125:.0%}",f"{25/425:.0%}"),("36%","6%"))

class EvaluationMetrics(unittest.TestCase):
    def test_confusion_matrix(self):
        tp,fn,fp,tn=40,10,95,855;t={p:text(page(p+BLOCK[1])) for p in ("","/ar")};z=N.inv_cdf(.975)
        def wilson(k,n):p=k/n;m=(p+z*z/2/n)/(1+z*z/n);w=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n);return ["%.1f%%"%(100*v) for v in (m-w,m+w)]
        want=["40/50 = 80%","855/950 = 90%","40/135 = 29.6%","855/865 = 98.8%","895/1000 = 89.5%"];self.assertEqual([f"{x:.1%}" for x in (tp/(tp+fn),tn/(tn+fp),tp/(tp+fp),tn/(tn+fn),(tp+tn)/1000)],["80.0%","90.0%","29.6%","98.8%","89.5%"])
        for q,ppv,acc in ((.5,"88.9%","85.0%"),(.2,"66.7%","88.0%"),(.05,"29.6%","89.5%"),(.01,"7.5%","89.9%")):self.assertEqual((f"{q*.8/(q*.8+(1-q)*.1):.1%}",f"{q*.8+(1-q)*.9:.1%}"),(ppv,acc));want+=[ppv,acc]
        self.assertEqual(f"{2*tp/(2*tp+fp+fn):.3f}","0.432")
        for x in want+wilson(40,50)+wilson(855,950):[self.assertIn(x,v) for v in t.values()]
    def test_auc_costs_and_calibration(self):
        e,o=[.9,.7,.4],[.8,.5,.3,.2];self.assertEqual(sum(a>b for a in e for b in o)/12,.75);self.assertAlmostEqual(1/(1+9),.1)
        g=[(600,30,.05),(300,60,.2),(100,60,.6)];brier=lambda f:sum(k*(1-f(p))**2+(n-k)*f(p)**2 for n,k,p in g)/1000
        self.assertEqual((f"{brier(lambda p:p):.4f}",f"{brier(lambda p:p*p):.4f}",f"{brier(lambda p:.15):.4f}",f"{sum(n*p*p for n,k,p in g):.1f}"),("0.1005","0.1153","0.1275","49.5"))
        win=sum(k*(n2-k2)*(1 if i>j else .5 if i==j else 0) for i,(n,k,_) in enumerate(g) for j,(n2,k2,_) in enumerate(g));self.assertEqual(f"{win/(150*850):.3f}","0.782")
        for p in ("","/ar"):t=text(page(p+BLOCK[2]));[self.assertIn(x,t) for x in ("0.101","0.115","0.128","0.782","49.5","9/12 = 0.75","1/(1 + 9) = 0.10")]
    def test_regression_metrics(self):
        y=[10,12,14,16,18];P={"A":[12,10,16,14,20],"B":[10,12,14,16,25],"base":[15]*5};e=lambda p:[a-b for a,b in zip(y,p)];mae=lambda p:st.mean(map(abs,e(p)));sse=lambda p:sum(v*v for v in e(p))
        self.assertEqual([(f"{mae(p):.2f}",f"{math.sqrt(sse(p)/5):.2f}",f"{1-sse(p)/45:.2f}") for p in P.values()],[("2.00","2.00","0.56"),("1.40","3.13","-0.09"),("2.60","3.00","0.00")]);self.assertEqual((1-sse(P["A"])/40,1-sse(P["B"])/40),(.5,-.2250000000000001))
        v=[1,2,3,4,40];self.assertEqual([(f"{st.mean(abs(x-c) for x in v):.1f}",f"{math.sqrt(st.mean((x-c)**2 for x in v)):.1f}") for c in (3,10)],[("8.2","16.6"),("12.0","15.0")]);self.assertEqual(f"{math.sqrt(math.pi/2):.2f}","1.25")
    def test_code_comes_from_the_scripts(self):
        for p in ("","/ar"):
            t=page(p+BLOCK[3])
            for cls,f in (("r","metrics.R"),("python","metrics.py")):
                src=(ROOT/BLOCK[3].strip("/")/f).read_text(encoding="utf-8");self.assertEqual([html.unescape(x)+"\n" for x in re.findall(r'<pre class="%s" tabindex="0"><code>(.*?)</code></pre>'%cls,t,re.S)],[src])
                if cls=="python":compile(src,f,"exec")
            self.assertEqual(t.count("<noscript>"),1)
    def test_lab_against_closed_forms(self):
        grid=[(d,q,t,c) for d in (.1,1,2.12,5) for q in (.1,5,50,99) for t in (-4,0,1.28,4) for c in (1,10,1000)]
        for (d,q,t,c),r in zip(grid,lab([["analyze",g] for g in grid])):
            p=q/100;se,sp=N.cdf(d-t),N.cdf(t);w=dict(sens=se,spec=sp,precision=p*se/(p*se+(1-p)*N.cdf(-t)),accuracy=p*se+(1-p)*sp,common=max(p,1-p),auc=N.cdf(d/math.sqrt(2)),cost=p*c*N.cdf(t-d)+(1-p)*N.cdf(-t),best=d/2+math.log((1-p)/(p*c))/d)
            for k,v in w.items():self.assertLess(abs(r[k]-v),1e-6*max(1,abs(v)),(d,q,t,c,k))
            n=r["counts"];self.assertEqual(sum(n.values()),10000);self.assertTrue(all(x>=0 for x in n.values()));self.assertEqual(n["TP"]+n["FN"],round(100*q))
    def test_cheapest_threshold_is_a_minimum(self):
        for d,q,c in ((2.12,5,10),(1,20,3),(3,50,1)):
            b=lab([["best",[d,q,c]]])[0];x=[r["cost"] for r in lab([["analyze",[d,q,b+s,c]] for s in (-.05,0,.05)])];self.assertTrue(x[1]<x[0] and x[1]<x[2])
    def test_published_lab_numbers(self):
        a,b,c,d=lab([["analyze",x] for x in ([2.12,5,1.28,10],[2.12,1,1.28,10],[2.12,5,.6,50],[2.12,5,2.45,1])]);f=lambda v:f"{100*v:.1f}%"
        self.assertEqual((f(a["sens"]),f(a["spec"]),f(a["precision"]),f"{a['auc']:.3f}",f(b["precision"]),f"{c['best']:.2f}",f(c["sens"]),f"{d['best']:.2f}",f(d["accuracy"]),f(d["sens"])),("80.0%","90.0%","29.6%","0.933","7.5%","0.60","93.6%","2.45","96.2%","37.1%"))
        for p in ("","/ar"):t=text(page(p+BLOCK[2]));[self.assertIn(x,t) for x in ("80.0%","90.0%","29.6%","7.5%","0.933","0.60","93.6%","2.45","96.2%","37.1%")]
    def test_limits_and_source(self):
        bad=[[0,5,1,10],[5.1,5,1,10],[2,0,1,10],[2,99.5,1,10],[2,5,-4.1,10],[2,5,9.1,10],[2,5,1,.5],[2,5,1,1001],[None,5,1,10]];self.assertEqual(lab([["analyze",b] for b in bad]),[None]*len(bad))
        src=(ROOT/"js/threshold-lab.js").read_text(encoding="utf-8");[self.assertNotIn(w,src) for w in ("innerHTML","fetch(","localStorage","Math.random")]
        for p in ("","/ar"):
            t=page(p+BLOCK[2]);self.assertEqual(dict(re.findall(r'id="esa-thr-(d|prev|t|cost)"[^>]*? value="([^"]*)"',t)),{"d":"2.12","prev":"5","t":"1.28","cost":"10"});self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
    def test_parity(self):
        for u in BLOCK:
            en,raw=main(page(u)),page("/ar"+u);ar=main(raw);balanced(self,raw,"/ar"+u);balanced(self,page(u),u)
            for tag in ("h1","h2","h3","p","li","tr","th","td","input","button","label","svg","caption","pre","strong"):self.assertEqual(len(re.findall("<%s[ >]"%tag,en)),len(re.findall("<%s[ >]"%tag,ar)),(u,tag))
            self.assertEqual(nums(en),nums(ar),u);self.assertEqual(tex(en),tex(ar),u)
            for bad in ("localStorage","[[","{{","عبارة عن"):self.assertNotIn(bad,raw,u)
            self.assertFalse(re.findall(r'aria-label="[^"\u0600-\u06ff]*"',raw),u);ids=lambda t:re.findall(r'\bid="([^"]+)"',t);self.assertEqual(ids(en),ids(ar),u);self.assertEqual(len(ids(en)),len(set(ids(en))))
    def test_overview_links_the_block(self):
        self.assertEqual(page("/machine-learning/").count('href="%s"'%ML),1)
        for p in ("","/ar"):self.assertIn('href="%s%s"'%(p,ML),page(p+"/machine-learning/split-and-leakage/preprocessing-inside-the-split/"))

class Bilingual(unittest.TestCase):
    def test_no_english_sentences_remain(self):
        for u in UNIT+BLOCK:
            t=re.sub(r'<a [^>]*lang="en".*?</a>|<(\w+)[^>]* dir="ltr"[^>]*>[A-Za-z].*?</\1>|<pre.*?</pre>',"",page("/ar"+u),flags=re.S);t=re.sub(r'\b[a-z-]+="[^"\u0600-\u06ff]*"',"",re.sub(r"^---.*?^---|\\\[.*?\\\]|\{%.*?%\}|<script.*?</script>","",t,flags=re.S|re.M))
            self.assertEqual(re.findall(r"[A-Za-z]{3,} [A-Za-z]{2,}",re.sub(r"</?[a-z0-9]+|\bdownload\b|>"," ",t)),[],u)
    def test_pairs_and_links(self):
        index=page("/ar/");rows=pairs(ROOT);self.assertEqual(len(rows),len({r[0] for r in rows}));paired={r[1] for r in rows}
        for u in UNIT+BLOCK:
            en,ar=page(u),page("/ar"+u);self.assertEqual(front(ar,"translation_pair"),front(en,"translation_pair"));self.assertIn((front(en,"translation_pair"),u,"/ar"+u),rows);self.assertEqual((front(ar,"lang"),front(ar,"permalink")),("ar","/ar"+u));self.assertEqual(index.count('href="/ar%s"'%u),1,u)
            for t in (en,ar):self.assertTrue(70<=len(front(t,"description"))<=200,u)
            self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,en);self.assertIn('<a href="%s" lang="en" dir="ltr">English version</a>'%u,ar)
            for h,rest,label in re.findall(r'<a\b[^>]*?href="(/(?!ar/)[^"]*)"([^>]*)>([^<]*)',ar):
                if h!=u and not re.search(r"\.(R|py)$",h):self.assertNotIn(h,paired,u);self.assertIn('hreflang="en" lang="en" dir="ltr"',rest);self.assertIn("(English)",label)
        for f in (ROOT/"ar").rglob("index.md"):
            for h in re.findall(r'<a [^>]*href="((?:%s|%s)[^".]*)"[^>]*>(?!English version)'%(CM,ML),f.read_text(encoding="utf-8")):self.fail((f,h))

class SelfChecks(unittest.TestCase):
    def test_questions(self):
        for u,(pid,key) in QUIZ.items():
            got=[]
            for p in ("","/ar"):
                t=page(p+u);balanced(self,t,p+u);self.assertEqual(t.count("/js/self-check.js"),1);q=t[t.index('id="%s"'%pid):t.index('<script src="/js/self-check.js"')]
                F=re.findall(r'<fieldset data-answer="(.)" data-lesson="([^"]+)" data-title="([^"]+)">(.*?)</fieldset>',q,re.S);self.assertEqual("".join(f[0] for f in F),key);self.assertEqual(len({f[1] for f in F}),6)
                for _,l,title,body in F:self.assertEqual(html.unescape(title),front(page(l),"title"));self.assertTrue(l.startswith(p+u));self.assertEqual(re.findall(r'value="(.)"',body),list("abc"));self.assertTrue(all(len(w)>30 for w in re.findall(r'data-why="([^"]+)"',body)))
                note=re.search(r"<noscript>(.*?)</noscript>",q,re.S)[1];W=("first","second","third") if not p else ("الأول","الثاني","الثالث");self.assertEqual([W.index(x) for x in re.findall("|".join(W),note)],["abc".index(a) for a in key])
                got.append(sorted(re.findall(r"\d[\d,]*\.?\d*",re.sub(r'(?:id|name|class|data-lesson)="[^"]*"',"",re.sub(r"<noscript>.*?</noscript>","",html.unescape(norm(q)),flags=re.S)))))
            a,b=[sorted(x.rstrip(".,") for x in g) for g in got];self.assertEqual(a,b,u)
    def test_answers(self):
        self.assertEqual((st.mean([3,4,4,5,9]),st.mean([3,4,4,5,90]),st.median([3,4,4,5,90]),(600+2400)/40),(5,21.2,4,75));self.assertEqual((sum((v-5)**2 for v in (2,4,4,4,5,5,7,9)),(80-70)/5,(85-75)/10),(32,2,1))
        x=[1,4,5,5,10];self.assertEqual((st.mean(x),st.median(x)),(5,5));self.assertNotEqual([5-v for v in x[::-1]],[v-5 for v in x]);self.assertAlmostEqual(1-N.cdf(2),.025,delta=.003);self.assertAlmostEqual(1-N.cdf(1),.16,delta=.002)

class SearchTitles(unittest.TestCase):
    def test_titles(self):
        seen={};n=0
        for path,raw in pages():
            m=re.match(r"---\s*\n(.*?)\n---",raw,re.S)
            if not m:continue
            g=lambda k:(re.search(r'^%s: *"?(.*?)"?\s*$'%k,m[1],re.M) or [0,""])[1];s=g("seo_title")
            if s:n+=1;self.assertTrue(15<=len(s)<=70,(path,s))
            self.assertNotIn(s or g("title"),seen,path);seen[s or g("title")]=path
        self.assertGreaterEqual(n,138)
        for u,t in (("mode","Mode in Statistics: Definition and Examples"),("median","Median: How to Find and Interpret It")):self.assertEqual(front(page(D+"center/"+u+"/"),"seo_title"),t)

if __name__=="__main__":unittest.main()
