"""Batch #149: corrected statements in Model Fit & Comparison (EN + AR), Machine Learning block 5 (cross-validation) with scripts and the
nested cross-validation lab, the penguin case study with logistic regression, and four Arabic learning paths.
Fits are recomputed here with the standard library. The lab was compared with an independent NumPy program, the case study was run in
R 4.3.3 and in statsmodels 0.15.0, and the simulated percentages of lesson 2 come from 20,000 NumPy datasets (see the pull request)."""
import csv
import html
import json
import math
import re
import subprocess
import unittest
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums
from test_batch140_math import main,tex

MF="/modeling/model-fit-comparison/";CV="/machine-learning/cross-validation/";CASE="/modeling/case-study/";LP="/learning-paths/"
BLOCK=[CV]+[CV+s+"/" for s in ("k-fold-cross-validation","repeated-and-grouped-cross-validation","nested-cross-validation")]
raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
PATHS={"index":LP,"beginner":LP+"beginner/","intermediate":LP+"intermediate/","advanced":LP+"advanced/"}
def solve(a,b):
    n=len(b);m=[r[:]+[v] for r,v in zip(a,b)]
    for i in range(n):
        p=max(range(i,n),key=lambda r:abs(m[r][i]));m[i],m[p]=m[p],m[i]
        for r in range(n):
            if r!=i:
                f=m[r][i]/m[i][i];m[r]=[x-f*y for x,y in zip(m[r],m[i])]
    return [m[i][n]/m[i][i] for i in range(n)]
def lab(calls):
    code=("global.window={};global.document={getElementById:()=>null};(0,eval)(require('fs').readFileSync(process.argv[1],'utf8'));const L=window.esaNested;"
          "console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([f,a])=>L[f](...a))));")
    return json.loads(subprocess.run(["node","-e",code,str(ROOT/"js/nested-cv-lab.js"),json.dumps(calls)],check=True,capture_output=True,text=True).stdout)
blocks=lambda t,cls:[html.unescape(x) for x in re.findall(r'<pre class="%s" tabindex="0"><code>(.*?)</code></pre>'%cls,t,re.S)]

class Corrections(unittest.TestCase):
    CASES=[(MF+"underfitting/",("makes underfitting easier to detect","These symptoms suggest"),("even the correct model performs weakly","1/(1 + 9) = 10%","look at the residual plots"),("يجعل اكتشاف نقص الملاءمة أسهل","وتدل هذه الأعراض"),("كان أداء النموذج الصحيح نفسه ضعيفًا","1/(1 + 9) = 10%")),
        (MF+"train-vs-test/",("provides evidence that the model has learned noise","Large gaps suggest","becomes the central criterion"),("A gap alone does not prove overfitting","Underfitting, or an outcome with much noise","56.6%","use the test set once at the end"),("دليل على أن النموذج تعلّم الضجيج","وتشير الفجوات الكبيرة"),("الفجوة وحدها لا تثبت فرط الملاءمة","56.6%","مرة واحدة في النهاية")),
        (MF+"aic-bic/",("Prediction on future data","Indirectly","estimates how much information is lost"),("up to a constant that is the same for all models","No: 2 per parameter","marginal likelihood","A model for y and a model for log(y)"),("التنبؤ ببيانات مستقبلية","على نحو غير مباشر"),("بفارق ثابت واحد لجميع النماذج","الإمكان الهامشي","لا: 2 لكل معلمة"))]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for v,b,g in ((u,bad,good),("/ar"+u,abad,agood)):
                t=text(page(v));[self.assertNotIn(x,t,v) for x in b];[self.assertIn(x,t,v) for x in g];balanced(self,page(v),v)
    def test_numbers(self):
        """Random normal predictors: E(training MSE) = s2 (n - p - 1)/n, E(error on new cases) = s2 (n + 1)(n - 2)/(n (n - p - 2))."""
        n=60;new=lambda p,s:s*(n+1)*(n-2)/(n*(n-p-2));tr=lambda p,s:s*(n-p-1)/n;a,b=(tr(1,1+9*.25),new(1,1+9*.25)),(tr(10,1),new(10,1))
        got=[f"{x:.2f}" for x in (*a,a[1]-a[0],*b,b[1]-b[0])];self.assertEqual(got,["3.14","3.36","0.22","0.82","1.23","0.41"])
        for p in ("","/ar"):t=text(page(p+MF+"train-vs-test/"));[self.assertIn(x,t) for x in got]
        s=0;prev=best=0
        for k in range(201):s+=math.comb(200,k);c=(s/2**200)**20;best+=k*(c-prev);prev=c
        self.assertEqual(f"{best/200:.1%}","56.6%")

class CrossValidation(unittest.TestCase):
    def test_scripts_and_published_results(self):
        x=list(range(1,11));y=[2.1,3.9,5.2,7.4,7.9,9.6,9.8,11.4,11.1,12.0];rows=[]
        def fit(X,Y):q=range(len(X[0]));return solve([[sum(r[i]*r[j] for r in X) for j in q] for i in q],[sum(r[i]*v for r,v in zip(X,Y)) for i in q])
        dot=lambda a,b:sum(p*q for p,q in zip(a,b))
        for d in (1,2,3):
            X=[[((v-5.5)/4.5)**k for k in range(d+1)] for v in x];b=fit(X,y);res=[v-dot(r,b) for r,v in zip(X,y)];e=[0]*10;loo=0
            for f in range(5):
                keep=[i for i in range(10) if i%5!=f];c=fit([X[i] for i in keep],[y[i] for i in keep])
                for i in (f,f+5):e[i]=y[i]-dot(X[i],c)
            for i in range(10):
                keep=[j for j in range(10) if j!=i];loo+=(y[i]-dot(X[i],fit([X[j] for j in keep],[y[j] for j in keep])))**2/10   # really leaves the case out
            rows.append([f"{v:.3f}" for v in (sum(r*r for r in res)/10,sum(r*r for r in e)/10,loo)])
        self.assertEqual(rows,[["0.526","0.819","0.920"],["0.104","0.194","0.177"],["0.104","0.329","0.264"]])
        out=[" ".join([str(i+1),*r]) for i,r in enumerate(rows)]
        for p in ("","/ar"):
            t=page(p+BLOCK[1]);self.assertEqual([[l.strip() for l in o.splitlines()] for o in blocks(t,"clab-output")],[out,out])
            for cls,f in (("r","cv.R"),("python","cv.py")):src=raw(BLOCK[1].strip("/")+"/"+f);self.assertEqual([b+"\n" for b in blocks(t,cls)],[src]);compile(src,f,"exec") if cls=="python" else None
            for r in rows:self.assertIn("</th><td>%s</td>"%"</td><td>".join(r),t)
    def test_expected_error_by_folds(self):
        e=lambda m,p=10:(m+1)*(m-2)/(m*(m-p-2));want=[f"{e(m):.3f}" for m in (25,40,45,49,50)];self.assertEqual(want,["1.840","1.391","1.332","1.296","1.288"]);self.assertEqual((50-11)/50,.78)
        for p in ("","/ar"):t=text(page(p+BLOCK[1]));[self.assertIn(x,t) for x in want+["0.78"]]
    def test_lesson_two_probabilities(self):
        self.assertEqual((f"{math.comb(90,10)/math.comb(100,10):.2f}",f"{19*18*17*16/(99*98*97*96):.3f}"),("0.33","0.001"));self.assertAlmostEqual(math.sqrt(.357**2-.157**2*(1-1/20)),.32,delta=.005)
        for p in ("","/ar"):t=text(page(p+BLOCK[2]));[self.assertIn(x,t) for x in ("0.33","0.001","0.16","0.36","0.32","86%","84%","1.39")]
    def test_lab_on_a_fixed_dataset(self):
        """Reference from NumPy least squares with refitted folds."""
        z=[.3,-1,2,.5,1,-.7,.2,1.4,-1.1,.6,.9,-2,.1,.8,-.4,1.2,-.3,.7,.05,-1.6];x2=[math.sin(3*i)+v*v/3 for i,v in enumerate(z)];y=[math.cos(1.7*i)+.4*v for i,v in enumerate(z)]
        r=lab([["one",[[z,x2],y,.3]]])[0];self.assertTrue(r["first"])
        for k,v in dict(best=.5238011396250923,nested=.5238011396250923,truth=1.0138668148028989,none=1.1022841625924829).items():self.assertAlmostEqual(r[k],v,10)
    def test_lab_against_independent_simulation(self):
        for a,want in (((50,10,0),(.965,1.098,1.088,1.019)),((50,50,.5),(1.027,1.228,1.161,1.275))):   # NumPy, 250 datasets, SE up to 0.021
            r=lab([["analyze",[*a,7,1000]]])[0]
            for k,w,tol in zip(("best","nested","truth","none"),want,(.055,.075,.045,.01)):self.assertLess(abs(r[k]-w),tol,(a,k,r))
    def test_published_lab_numbers(self):
        d,o,m,e=lab([["analyze",x] for x in ([50,50,0,149],[50,1,0,149],[50,200,0,149],[50,50,.5,149])]);f=lambda v:f"{v:.3f}"
        got=[f(d["best"]),f(d["nested"]),f(d["truth"]),f(d["none"]),f(o["best"]),f(o["truth"]),f(m["best"]),f(m["truth"]),f(e["best"]),f(e["truth"]),f(e["none"]),f"{100*e['first']:.0f}%"]
        self.assertEqual(got,["0.945","1.202","1.144","1.021","1.044","1.040","0.886","1.194","1.046","1.163","1.274","69%"]);self.assertEqual(o["best"],o["nested"])
        for p in ("","/ar"):t=text(page(p+BLOCK[3]));[self.assertIn(x,t) for x in got]
    def test_limits_and_source(self):
        bad=[[45,10,0,1],[10,10,0,1],[210,10,0,1],[50,0,0,1],[50,201,0,1],[50,10,-.1,1],[50,10,1.1,1],[50,10,0,0],[50,10,0,1.5],[None,10,0,1]];self.assertEqual(lab([["analyze",b] for b in bad]),[None]*len(bad))
        src=raw("js/nested-cv-lab.js");[self.assertNotIn(w,src) for w in ("innerHTML","fetch(","localStorage","Math.random")]
        for p in ("","/ar"):
            t=page(p+BLOCK[3]);self.assertEqual(dict(re.findall(r'id="esa-nest-(n|m|effect|seed)"[^>]*? value="([^"]*)"',t)),{"n":"50","m":"50","effect":"0","seed":"149"});self.assertEqual(t.count("{% include lab-noscript.html %}"),1)
    def test_block_is_linked(self):
        for p in ("","/ar"):self.assertEqual(page(p+"/machine-learning/").count('href="%s%s"'%(p,CV)),2);self.assertIn('href="%s%s"'%(p,CV),page(p+"/machine-learning/evaluation-metrics/mae-and-rmse/"));self.assertIn('href="%s%s"'%(p,BLOCK[3]),page(p+MF+"train-vs-test/"))

class CaseStudy(unittest.TestCase):
    D=ROOT/"modeling/case-study"
    @classmethod
    def setUpClass(cls):
        r=list(csv.DictReader((cls.D/"adelie-sex.csv").read_text(encoding="utf-8").splitlines()));cls.all=r;r=[x for x in r if x["sex"]]
        cls.r=r;cls.y=[int(x["sex"]=="male") for x in r];cls.X=[[1,float(x["length_mm"])-39,float(x["depth_mm"])-18,float(x["mass_g"])/100-37] for x in r];cls.id=[x["year"]+x["nest"] for x in r]
    @staticmethod
    def fit(X,y):
        b=[0]*len(X[0]);q=range(len(b))
        for _ in range(40):
            p=[1/(1+math.exp(-sum(u*v for u,v in zip(r,b)))) for r in X]
            H=[[sum(w*(1-w)*r[i]*r[j] for r,w in zip(X,p)) for j in q] for i in q];s=solve(H,[sum(r[i]*(v-w) for r,v,w in zip(X,y,p)) for i in q]);b=[u+v for u,v in zip(b,s)]
            if max(map(abs,s))<1e-10:break
        return b,[math.sqrt(solve(H,[float(i==j) for i in q])[j]) for j in q]
    prob=staticmethod(lambda r,b:1/(1+math.exp(-sum(u*v for u,v in zip(r,b)))))
    def test_model_and_cross_validation(self):
        X,y=self.X,self.y;b,se=self.fit(X,y);z=1.959964
        self.assertEqual([(f"{math.exp(v):.2f}",f"{math.exp(v-z*s):.2f}",f"{math.exp(v+z*s):.2f}") for v,s in zip(b[1:],se[1:])],[("2.32","1.45","3.69"),("3.69","1.61","8.47"),("2.18","1.48","3.21")])
        p=[self.prob(r,b) for r in X];odd=max((i for i in range(len(y)) if not y[i]),key=lambda i:p[i]);self.assertEqual((f"{p[odd]:.3f}",self.r[odd]["nest"],self.r[odd]["year"],self.r[odd]["depth_mm"]),("0.996","N61","2009","20.7"));self.assertEqual(f"{self.prob([1,0,.5,0],b):.2f}","0.66")
        new=[0]*len(y)
        for k in dict.fromkeys(self.id):
            t=[i for i in range(len(y)) if self.id[i]!=k];c,_=self.fit([X[i] for i in t],[y[i] for i in t])
            for i in range(len(y)):
                if self.id[i]==k:new[i]=self.prob(X[i],c)
        def score(q,y):
            m,f=[a for a,v in zip(q,y) if v],[a for a,v in zip(q,y) if not v];return [f"{v:.3f}" for v in (sum((a>.5)==v for a,v in zip(q,y))/len(y),sum((a>g)+.5*(a==g) for a in m for g in f)/len(m)/len(f),sum((a-v)**2 for a,v in zip(q,y))/len(y))]
        self.assertEqual((score(p,y),score(new,y),sum((a>.5)==v for a,v in zip(new,y))),(["0.918","0.980","0.052"],["0.911","0.973","0.060"],133))
        sure=[i for i in range(len(y)) if new[i]<.1 or new[i]>.9];self.assertEqual((len(sure),sum((new[i]>.5)!=y[i] for i in sure)),(113,2))
        d={};[d.setdefault(k,{}).__setitem__(v,a) for k,v,a in zip(self.id,y,new)];two=[v for v in d.values() if len(v)==2];self.assertEqual((len(d),len(two),sum(v[1]>v[0] for v in two)),(74,72,72))
        t=[i for i in range(len(y)) if i!=odd];c,_=self.fit([X[i] for i in t],[y[i] for i in t]);self.assertEqual([f"{math.exp(v):.2f}" for v in c[1:]],["3.20","7.65","2.77"])
        t=[i for i in range(len(y)) if self.r[i]["year"]<"2009"];l=[i for i in range(len(y)) if self.r[i]["year"]=="2009"];c,_=self.fit([X[i] for i in t],[y[i] for i in t]);q=[self.prob(X[i],c) for i in l];self.assertEqual((score(q,[y[i] for i in l]),len(l),sum((a>.5)==y[i] for a,i in zip(q,l))),(["0.865","0.972","0.092"],52,45))
        n,k=146,133;w=z*math.sqrt(k/n*(1-k/n)/n+z*z/4/n/n)/(1+z*z/n);m=(k/n+z*z/2/n)/(1+z*z/n);self.assertEqual((f"{m-w:.1%}",f"{m+w:.1%}"),("85.4%","94.7%"))
    def test_data_agree_with_the_first_case_study(self):
        first=list(csv.DictReader(raw("applied-statistics/case-study/adelie-pairs.csv").splitlines()));key=lambda r:(r["year"],r["island"],r["nest"],r["sex"],r["mass_g"]);self.assertEqual(sorted(map(key,first)),sorted(map(key,self.all)));self.assertEqual((len(self.all),len(self.r)),(152,146))
    def test_code_comes_from_the_scripts(self):
        for f,cls in (("case-study.R","r"),("case-study.py","python")):
            src=(self.D/f).read_text(encoding="utf-8");want=[l for l in src.splitlines() if l.strip() and not re.match(r"#",l)]
            for p in ("","/ar"):self.assertEqual([l for b in blocks(page(p+CASE),cls) for l in b.splitlines() if l.strip()],want,p+f)
        compile(src,f,"exec");self.assertEqual(blocks(page(CASE),"clab-output"),blocks(page("/ar"+CASE),"clab-output"));self.assertEqual(len(blocks(page(CASE),"clab-output")),12)
    def test_figure(self):
        for p in ("","/ar"):s=page(p+CASE);s=s[s.index("<svg"):s.index("</svg>")];self.assertEqual((s.count('fill-opacity=".75"'),s.count("<rect")),(73,74))   # one more square in the key
    def test_links(self):
        for p in ("","/ar"):
            for u in ("/modeling/",BLOCK[2],BLOCK[3],LP+"advanced/" if p else None):
                if u:self.assertIn('href="%s%s"'%(p,CASE),page(p+u))
        self.assertIn('href="%s"'%CASE,raw("learning-paths/advanced.md"))

class Bilingual(unittest.TestCase):
    PAGES=BLOCK+[CASE]
    def test_parity(self):
        for u in self.PAGES:
            en,r=main(page(u)),page("/ar"+u);ar=main(r);balanced(self,r,"/ar"+u);balanced(self,page(u),u)
            for tag in ("h1","h2","h3","p","li","tr","th","td","input","button","label","svg","caption","pre","strong","details"):self.assertEqual(len(re.findall("<%s[ >]"%tag,en)),len(re.findall("<%s[ >]"%tag,ar)),(u,tag))
            self.assertEqual(nums(en),nums(ar),u);self.assertEqual(tex(en),tex(ar),u)
            for bad in ("localStorage","[[","{{","~/","عبارة عن"):self.assertNotIn(bad,re.sub(r"<pre.*?</pre>","",r,flags=re.S),u)
            self.assertFalse(re.findall(r'aria-label="[^"\u0600-\u06ff]*"',r),u);ids=lambda t:re.findall(r'\bid="([^"]+)"',t);self.assertEqual(ids(en),ids(ar),u);self.assertEqual(len(ids(en)),len(set(ids(en))))
    def test_no_english_sentences_remain(self):
        for u in self.PAGES+list(PATHS.values()):
            t=re.sub(r'<a [^>]*lang="en".*?</a>|<(\w+)[^>]* dir="ltr"[^>]*>.*?</\1>|<pre.*?</pre>',"",page("/ar"+u),flags=re.S);t=re.sub(r'\b[a-z-]+="[^"\u0600-\u06ff]*"',"",re.sub(r"^---.*?^---|\\\[.*?\\\]|\{%.*?%\}|<script.*?</script>|<!--.*?-->","",t,flags=re.S|re.M))
            self.assertEqual(re.findall(r"[A-Za-z]{3,} [A-Za-z]{2,}",re.sub(r"</?[a-z0-9]+|\bdownload\b|>"," ",t)),[],u)
    def test_pairs_and_links(self):
        index=page("/ar/");rows=pairs(ROOT);self.assertEqual(len(rows),len({r[0] for r in rows}));paired={r[1] for r in rows}
        for u in self.PAGES+list(PATHS.values()):
            en=raw("learning-paths/%s.md"%next(k for k,v in PATHS.items() if v==u)) if u in PATHS.values() else page(u);ar=page("/ar"+u)
            self.assertEqual(front(ar,"translation_pair"),front(en,"translation_pair"));self.assertIn((front(en,"translation_pair"),u,"/ar"+u),rows);self.assertEqual((front(ar,"lang"),front(ar,"permalink")),("ar","/ar"+u));self.assertEqual(index.count('href="/ar%s"'%u),1,u)
            for t in (en,ar):self.assertTrue(70<=len(front(t,"description"))<=200,u)
            self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,en);self.assertIn('href="%s" lang="en" dir="ltr">English version</a>'%u,ar)
            for h,rest,label in re.findall(r'<a\b[^>]*?href="(/(?!ar/)[^"]*)"([^>]*)>([^<]*)',ar):
                if h!=u and not re.search(r"\.(R|py|csv)$",h):self.assertNotIn(h,paired,u);self.assertIn('hreflang="en" lang="en" dir="ltr"',rest);self.assertIn("(English)",label)

class LearningPaths(unittest.TestCase):
    def test_parity(self):
        for k,u in PATHS.items():
            clean=lambda t:re.sub(r'<!--.*?-->|<p><a [^>]*lang="(?:ar|en)" dir="(?:rtl|ltr)">[^<]*</a></p>',"",t.split("---\n",2)[2],flags=re.S);en,ar=clean(raw("learning-paths/%s.md"%k)),clean(page("/ar"+u))
            for tag in ("h1","h2","h3","p","li","ul","section","div","a","strong"):self.assertEqual(len(re.findall("<%s[ >]"%tag,en)),len(re.findall("<%s[ >]"%tag,ar)),(u,tag))
            self.assertEqual([h.replace("/ar/","/",1) for h in re.findall(r'href="([^"]+)"',ar)],re.findall(r'href="([^"]+)"',en),u);self.assertEqual(nums(en),nums(ar),u)
    def test_lesson_counts(self):
        """The three published Machine Learning blocks have three lessons each."""
        ds=[d for d in (ROOT/"machine-learning").iterdir() if d.is_dir()];self.assertEqual(sorted(len([x for x in d.iterdir() if x.is_dir()]) for d in ds),[3,3,3])
        self.assertIn("Curriculum overview: three blocks are published, with 3 lessons each",raw("learning-paths/index.md"));self.assertIn("three blocks with 3 lessons each",raw("learning-paths/advanced.md"));self.assertIn("3 of 6 blocks available",page("/machine-learning/"));self.assertEqual(page("/machine-learning/").count("Coming soon"),3)

if __name__=="__main__":unittest.main()
