"""Batch #150: corrected statements in Modeling (EN + AR), first Arabic Code Lab pages, regression lesson 4.2 (cross-validation) with scripts and
the fold-choice lab, twelve glossary terms, Arabic footer and header links.
The left-out errors of the lab are compared here with frozen NumPy refits. The scripts were run in R 4.3.3 and Python, and the limit
t^2 > 1 + 1/lambda was checked by simulation (see the pull request)."""
import html
import json
import math
import re
import subprocess
import unittest
from statistics import NormalDist
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums
from test_batch140_math import main,tex

raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
MR="/modeling/multiple-regression/";DG="/modeling/diagnostics/";EX="/modeling/extensions/";ML="/machine-learning/"
CL="/code-lab/beginner/vectors-and-arrays/";EXS=("recycling-and-broadcasting","missing-values","comparing-decimals")
LESSON="courses/regression/module-4/cross-validation/index.html"
def lab(calls):
    code=("global.window={};global.document={getElementById:()=>null};(0,eval)(require('fs').readFileSync(process.argv[1],'utf8'));const L=window.esaFolds;"
          "console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([f,a])=>L[f](...a))));")
    return json.loads(subprocess.run(["node","-e",code,str(ROOT/"js/fold-choice-lab.js"),json.dumps(calls)],check=True,capture_output=True,text=True).stdout)

class Corrections(unittest.TestCase):
    CASES=[(MR+"why-multiple/",("assumes that a single predictor","often improves interpretation"),("does not assume that this predictor explains most","removes this distortion"),("يحمل معلومات كافية",),("ولا يفترض أن هذا المتنبئ","يزيل هذا التشويه")),
        (MR+"adjusted-effects/",("Adjustment improves interpretation","only part of the overall relationship","often more informative than unadjusted"),("as in a partial derivative","Adjustment changes the question"),("يحسّن التعديل التفسير","جزءًا فقط من العلاقة الكلية"),("كما في المشتقة الجزئية","يغيّر التعديل السؤال")),
        (DG+"residuals/",("Are relatively small","small, pattern-free residuals"),("even the correct model has large residuals","depends on the noise in the outcome"),("صغيرة نسبيًا","بواقيَ صغيرة بلا نمط"),("كانت بواقي النموذج الصحيح نفسه كبيرة","فيعتمد على الضجيج في النتيجة")),
        (DG+"heteroscedasticity/",("residual variance is not constant","Constant residual variance","Heteroscedasticity means residual variance"),("the error variance is not constant","σ²(1 − h)"),("أن تباين البواقي ليس ثابتًا","ثبات تباين البواقي"),("أن تباين الأخطاء ليس ثابتًا","σ²(1 − h)")),
        (DG+"residual-plots/",("continues until the model adequately","This type of pattern generally"),("changes the meaning of the final p-values","shows no sign of a wrong form"),("إلى أن يمثّل النموذج البيانات",),("يغيّر معنى القيم الاحتمالية","لا يُظهر علامة على شكل خاطئ"))]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for v,b,g in ((u,bad,good),("/ar"+u,abad,agood)):
                t=text(page(v));[self.assertNotIn(x,t,v) for x in b];[self.assertIn(x,t,v) for x in g];balanced(self,page(v),v)
    def test_bridge_leads_to_machine_learning(self):
        for p in ("","/ar"):
            t=page(p+EX+"bridge-to-machine-learning/");[self.assertIn('href="%s%s%s/"'%(p,ML,b),t) for b in ("split-and-leakage","evaluation-metrics","cross-validation")];balanced(self,t,p)

class Lesson(unittest.TestCase):
    def test_code_comes_from_the_scripts(self):
        t=raw(LESSON)
        for f,cls in (("lesson-4-2.R","r"),("lesson-4-2.py","python")):
            src=raw("courses/regression/code/"+f);blocks=[html.unescape(b) for b in re.findall(r'<pre class="%s"><code>(.*?)</code></pre>'%cls,t,re.S)];self.assertEqual(len(blocks),3)
            parts=[p.strip("\n") for p in re.split(r"# --- Section 5\.\d: .*? ---\n",src)[1:]];self.assertEqual(blocks,parts,f)
        compile(src,f,"exec")
    def test_published_results(self):
        t=raw(LESSON);out="\n".join(html.unescape(o) for o in re.findall(r'<pre class="esa-output"><code>(.*?)</code></pre>',t,re.S));body=text(t)
        for x in ("0.3330  w hp year disp cyl acc origin","different winners in 20 random splits: 5","0.0052, standard error 0.0083","0.3330, error of the whole recipe 0.3490","single cars 0.3383, whole makers 0.3475, next year 0.2692","single cars 0.3330, whole makers 0.3552, next year 0.3047","one year ahead: 212"):self.assertIn(x,out)
        for x in ("0.349","4.8% more","five different models","30 makers","47 others"):self.assertIn(x,body)
        self.assertEqual((f"{.3490/.3330-1:.1%}",f"{1-.3126/.3289:.1%}",f"{.005238/.338284:.1%}"),("4.8%","5.0%","1.5%"))
    def test_limits_table(self):
        t=text(raw(LESSON));N=NormalDist()
        for lam,lim,p in ((1,"1.41","15.7%"),(.9,"1.45","14.6%"),(.5,"1.73","8.3%"),(.2,"2.45","1.4%")):
            c=math.sqrt(1+1/lam);self.assertEqual((f"{c:.2f}",f"{2*N.cdf(-c):.1%}"),(lim,p));self.assertRegex(t,re.escape(lim)+r"\s+"+re.escape(p))
        self.assertAlmostEqual(2/math.pi*math.atan(1/math.sqrt(3)),1/3,12)
        for K,p in ((10,"18.0%"),(5,"20.8%")):   # large samples, one split: sum over folds of b^2/K - 2 b S_f with b from the other folds
            import random
            r=random.Random(K);n=40000;keep=0
            for _ in range(n):
                s=[r.gauss(0,1) for _ in range(K)];T=sum(s);keep+=sum(((T-v)/(K-1))**2-2*v*(T-v)/(K-1) for v in s)<0
            self.assertLess(abs(keep/n-float(p[:-1])/100),.009);self.assertIn(p,t)
    def test_mean_of_leave_one_out(self):
        n,k=392,9;self.assertEqual([f"{v:.3f}" for v in (1-k/n,1+k/n,1/(1-k/n))],["0.977","1.023","1.023"]);self.assertEqual([f"{v:.2f}" for v in (1-6/20,1+6/20,1/(1-6/20))],["0.70","1.30","1.43"])
    def test_links_and_page(self):
        t=raw(LESSON);u="/courses/regression/module-4/cross-validation/"
        for f in ("courses/regression/module-4/index.md","courses/regression/module-4/selection-criteria/index.html","index.html"):self.assertIn('href="%s"'%u,raw(f),f)
        self.assertEqual(t.count("{% include lab-noscript.html %}"),1);self.assertNotIn("$$",t);self.assertNotRegex(re.sub(r"<pre.*?</pre>|\{%.*?%\}","",t,flags=re.S),r"\$[^<]")
        ids=re.findall(r'\bid="([^"]+)"',t);self.assertEqual(len(ids),len(set(ids)));self.assertEqual(re.findall(r'href="#([^"]+)"',t),re.findall(r'<h2 [^>]*id="([^"]+)"',t));self.assertTrue((ROOT/"images/courses/regression/lesson-4-2-fig1.png").is_file())
        for tag in ("div","p","ul","ol","li","table","tr","td","th","details","span"):self.assertEqual(len(re.findall("<%s[ >]"%tag,t)),t.count("</%s>"%tag),tag)

class Lab(unittest.TestCase):
    N=14;K=4
    def data(self):
        X=[];y=[]
        for i in range(self.N):
            r=[1]+[math.sin((i+1)*(j+1)*1.3+j) for j in range(6)];X+=r;y.append(.5*r[1]+.3*r[2]+math.cos(2.1*i)*.7)
        return X,y,[i%self.K for i in range(self.N)]
    @staticmethod
    def solve(a,b):
        n=len(b);m=[r[:]+[v] for r,v in zip(a,b)]
        for i in range(n):
            p=max(range(i,n),key=lambda r:abs(m[r][i]));m[i],m[p]=m[p],m[i]
            for r in range(n):
                if r!=i:
                    f=m[r][i]/m[i][i];m[r]=[x-f*z for x,z in zip(m[r],m[i])]
        return [m[i][n]/m[i][i] for i in range(n)]
    def test_every_fold_is_refitted(self):
        X,y,fold=self.data();rows=[X[i*7:i*7+7] for i in range(self.N)];beta=[0,.5,.3,0,0,0,0]
        def fit(idx,m):return self.solve([[sum(rows[i][a]*rows[i][b] for i in idx) for b in range(m+1)] for a in range(m+1)],[sum(rows[i][a]*y[i] for i in idx) for a in range(m+1)])
        got,risk=lab([["cv",[X,y,fold]],["risk",[X,y,beta]]])
        for m in range(7):
            e=0
            for f in range(self.K):
                b=fit([i for i in range(self.N) if fold[i]!=f],m);e+=sum((y[i]-sum(v*w for v,w in zip(b,rows[i])))**2 for i in range(self.N) if fold[i]==f)
            self.assertAlmostEqual(got[m],e/self.N,8);b=fit(range(self.N),m)+[0]*(6-m);self.assertAlmostEqual(risk[m],1+sum((v-w)**2 for v,w in zip(b,beta)),8)
    def test_published_lab_numbers(self):
        a=lab([["analyze",x] for x in ([100,0,2,150],[100,0,10,150],[300,0,2,150],[40,.2,2,150])]);t=text(raw(LESSON));k=("loo","once","many")
        got=[[f"{100*q['share'][m][q['truth']]:.1f}%" for m in k] for q in a];self.assertEqual(got,[["66.0%","50.0%","74.0%"],["66.0%","63.5%","67.7%"],["71.2%","56.7%","85.0%"],["27.8%","18.5%","19.8%"]])
        for row in got:[self.assertIn(x,t) for x in row if x!="18.5%"]
    def test_against_independent_simulation(self):
        """NumPy program with 3000 studies: shares of the true model 69.7, 50.1, 76.4% and errors 1.049, 1.057, 1.046."""
        q=lab([["analyze",[100,0,2,7]]])[0]
        for m,s,e in (("loo",.697,1.049),("once",.501,1.057),("many",.764,1.046)):self.assertLess(abs(q["share"][m][2]-s),.09);self.assertLess(abs(q["error"][m]-e),.01)
    def test_limits_and_source(self):
        bad=[[29,0,2,1],[301,0,2,1],[100,-.1,2,1],[100,1.1,2,1],[100,0,1,1],[100,0,11,1],[100,0,2.5,1],[100,0,2,0],[None,0,2,1]];self.assertEqual(lab([["analyze",b] for b in bad]),[None]*len(bad))
        src=raw("js/fold-choice-lab.js");[self.assertNotIn(w,src) for w in ("innerHTML","fetch(","localStorage","Math.random")]
        self.assertEqual(dict(re.findall(r'id="esa-fold-(n|b|k|seed)"[^>]*? value="([^"]*)"',raw(LESSON))),{"n":"100","b":"0","k":"2","seed":"150"})

class CodeLab(unittest.TestCase):
    EN=staticmethod(lambda s:raw(CL.strip("/")+"/"+s+"/index.html"))
    def test_exercises_have_the_same_content(self):
        for s in EXS:
            e,a=self.EN(s),page("/ar"+CL+s+"/");balanced(self,a,s);self.assertEqual(re.findall(r"<pre.*?</pre>",e,re.S),re.findall(r"<pre.*?</pre>",a,re.S),s)
            for tag in ("h1","h2","ol","ul","li","p","details","strong","em"):self.assertEqual(len(re.findall("<%s[ >]"%tag,main(e))),len(re.findall("<%s[ >]"%tag,main(a))),(s,tag))
            code=lambda t:sorted(re.findall(r"<code[^>]*>(.*?)</code>",re.sub(r"<pre.*?</pre>","",t,flags=re.S)));self.assertEqual(code(e),code(a),s)
            self.assertEqual(re.findall(r'\bid="([^"]+)"',main(e)),re.findall(r'\bid="([^"]+)"',main(a)));self.assertFalse(re.findall(r'aria-label="[^"\u0600-\u06ff]*"',a))
    def test_home_page(self):
        e,a=page("/code-lab/"),page("/ar/code-lab/");balanced(self,a,"home");cut=lambda t:re.sub(r'<!-- ARABIC EXERCISES -->.*?(?=<!-- LEVELS -->)',"",t,flags=re.S)
        for tag in ("h1","h2","h3","section","p"):self.assertEqual(len(re.findall("<%s[ >]"%tag,main(e))),len(re.findall("<%s[ >]"%tag,main(cut(a)))),tag)
        for s in EXS:self.assertIn('href="/ar%s%s/"'%(CL,s),a)
        n=len(list((ROOT/"code-lab/beginner").glob("*/*/index.html")));m=len(list((ROOT/"ar/code-lab/beginner").glob("*/*/index.md")));self.assertEqual(n,m);self.assertIn("متاح · %d تمرينًا (كلها بالعربية)"%n,a)  # complete since #152
    def test_no_english_sentences_remain(self):
        for u in ["/ar/code-lab/"]+["/ar"+CL+s+"/" for s in EXS]:
            t=re.sub(r'<a [^>]*lang="en".*?</a>|<(\w+)[^>]* dir="ltr"[^>]*>.*?</\1>|<pre.*?</pre>',"",page(u),flags=re.S);t=re.sub(r'\b[a-z-]+="[^"\u0600-\u06ff]*"',"",re.sub(r"^---.*?^---|\{%.*?%\}|<script.*?</script>|<!--.*?-->","",t,flags=re.S|re.M))
            self.assertEqual(re.findall(r"[A-Za-z]{3,} [A-Za-z]{2,}",re.sub(r"</?[a-z0-9]+|>"," ",t)),[],u);self.assertNotRegex(t,r"\[\[|@@|عبارة عن")
    def test_pairs_and_links(self):
        rows=pairs(ROOT);self.assertEqual(len(rows),len({r[0] for r in rows}));index=page("/ar/");paired={r[1] for r in rows}
        for u,e in [("/code-lab/",page("/code-lab/"))]+[(CL+s+"/",self.EN(s)) for s in EXS]:
            a=page("/ar"+u);self.assertEqual(front(a,"translation_pair"),front(e,"translation_pair"));self.assertIn((front(e,"translation_pair"),u,"/ar"+u),rows);self.assertEqual(index.count('href="/ar%s"'%u),1)
            self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,e);self.assertIn('href="%s" lang="en" dir="ltr">English version</a>'%u,a)
            for h,rest,label in re.findall(r'<a\b[^>]*?href="(/(?!ar/)[^"]*)"([^>]*)>([^<]*)',a):
                if h!=u:self.assertNotIn(h,paired,u);self.assertIn('hreflang="en" lang="en" dir="ltr"',rest);self.assertIn("(English)",label)
        for f in (ROOT/"ar").rglob("index.md"):self.assertNotRegex(re.sub(r'<a [^>]*>English version</a>',"",f.read_text(encoding="utf-8")),r'href="/code-lab/"',f)

class Shared(unittest.TestCase):
    TERMS=("variance-inflation-factor","dummy-variable","mediator","collider","link-function","overdispersion","robust-standard-error","underfitting","adjusted-r-squared","aic","bic","cross-validation")
    def test_glossary(self):
        for p in ("","/ar"):
            t=page(p+"/glossary/");[self.assertEqual(t.count('<div id="%s">'%i),1,i) for i in self.TERMS];self.assertEqual(len(re.findall(r'<div id="[a-z0-9-]+"><dt>',t)),139);self.assertNotRegex(text(t),r"\b103\b")
    def test_arabic_footer_and_header(self):
        f=raw("_includes/footer.html");l=raw("_layouts/default.html");h=raw("_includes/header.html")
        for en,ar in (("Educational content","محتوى تعليمي"),("Social media","وسائل التواصل"),("YouTube (opens","يوتيوب"),("LinkedIn (opens","لينكدإن"),("Facebook (opens","فيسبوك")):self.assertRegex(f,r'\{%% if page\.lang == "ar" %%\}%s[^{]*\{%% else %%\}%s'%(ar,re.escape(en)))
        self.assertIn('{% if page.lang == "ar" %}العودة إلى أعلى الصفحة{% else %}Back to top{% endif %}',l)
        for s in ("","beginner/","intermediate/","advanced/"):self.assertEqual(h.count('href="{%% if esa_ar %%}/ar{%% endif %%}/learning-paths/%s"'%s),1);self.assertIn("page.url == '/ar/learning-paths/%s'"%s,h)
        self.assertEqual(h.count('hreflang="en">'),2+h.count('hreflang="en">English'))  # Courses and About; Code Lab has an Arabic page (batch #151)

if __name__=="__main__":unittest.main()
