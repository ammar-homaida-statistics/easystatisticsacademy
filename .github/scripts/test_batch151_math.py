"""Batch #151: a single $ is no longer a formula delimiter, corrected statements in seven Modeling lessons (EN + AR), Arabic Code Lab groups 2
and 3, Code Lab group 9 (linear algebra for regression), self-check questions on three Modeling hubs, one search index per language.
Condition numbers and least-squares examples are recomputed here with exact fractions; the R and Python programs of group 9 were run in
R 4.3.3 and NumPy 2.5.3, and the simulation in the Independence lesson used 100,000 NumPy samples (see the pull request)."""
import html
import math
import random
import re
import unittest
from fractions import Fraction as F
from statistics import mean
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums
from test_batch140_math import main

raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
AS="/modeling/assumptions/";SL="/modeling/simple-linear-regression/";CL="/code-lab/beginner/";LA="/code-lab/intermediate/linear-algebra/"
NEW=[CL+"data-types/"+s+"/" for s in ("factors-and-categories","text-to-numbers","logical-values")]+[CL+"data-frames/"+s+"/" for s in ("filtering-rows-with-missing-values","grouped-summaries","joining-tables")]
G9=[LA+s+"/" for s in ("normal-equations-or-qr","redundant-columns","centring-and-scaling")]
QUIZ={"/modeling/foundations/":("esa-mfound-check","bcacba"),SL:("esa-slr-check","cabacb"),AS:("esa-assump-check","bacbac")}

def solve(A,b):
    """Exact solution of a small linear system."""
    n=len(b);m=[[F(v) for v in r]+[F(v)] for r,v in zip(A,b)]
    for i in range(n):
        p=next(r for r in range(i,n) if m[r][i]);m[i],m[p]=m[p],m[i];m[i]=[v/m[i][i] for v in m[i]]
        for r in range(n):
            if r!=i:m[r]=[a-m[r][i]*c for a,c in zip(m[r],m[i])]
    return [r[n] for r in m]
gram=lambda X:[[sum(F(r[i])*r[j] for r in X) for j in range(len(X[0]))] for i in range(len(X[0]))]
def ols(X,y):return solve(gram(X),[sum(F(r[i])*v for r,v in zip(X,y)) for i in range(len(X[0]))])
def cond(X):
    """Ratio of the largest to the smallest singular value: power and inverse iteration on the exact X'X."""
    G=gram(X);out=[]
    for step in (lambda v:[sum(g*F(w) for g,w in zip(r,v)) for r in G],lambda v:solve(G,v)):
        v=[1.0,.7,.4]
        for _ in range(60):
            w=[float(z) for z in step(v)];s=math.sqrt(sum(z*z for z in w));v=[z/s for z in w]
        out.append(s)
    return math.sqrt(out[0]*out[1])

class Prices(unittest.TestCase):
    def test_single_dollar_is_not_a_delimiter(self):
        l=raw("_layouts/default.html");self.assertIn(r"inlineMath: [['\\(', '\\)']],",l);self.assertNotIn("['$', '$']",l);self.assertNotIn("hasDollarMath",l);self.assertIn(r"displayMath: [['$$', '$$'], ['\\[', '\\]']]",l)
    def test_no_page_writes_a_formula_between_single_dollars(self):
        for f in [*ROOT.rglob("*.md"),*ROOT.rglob("*.html")]:
            rel=f.relative_to(ROOT).as_posix()
            if rel.startswith(("_",".","js/","node_modules","vendor")) or not raw(rel).startswith("---"):continue
            t=re.sub(r"<(script|style|pre|code)\b.*?</\1>|\\\[.*?\\\]|\\\(.*?\\\)|\$\$.*?\$\$","",raw(rel),flags=re.S)
            for m in re.findall(r"(?<!\\)\$[^$<\n]{1,80}\$",t):self.assertRegex(m,r"^\$\d[\d,.]*\D",(rel,m))   # every "$" starts an amount

class Corrections(unittest.TestCase):
    CASES=[(AS+"independence/",("observations are not systematically related to one another","residuals or observations are correlated","do not provide redundant"),("concerns the errors of the model","An autocorrelated outcome alone does not","0.63","95.0%"),("أن المشاهدات لا ترتبط بعضها ببعض","ترتبط البواقي أو المشاهدات بقيمها","ألا تقدّم المشاهدات"),("يتعلق افتراض الاستقلال بأخطاء النموذج","في النتيجة وحدها فلا يخالفه","0.63","95.0%")),
        (AS+"outliers/",("may substantially change the estimated regression line","Extremely large"),("moves up by 2.73","from 4 to 5.36","√8 = 2.83"),("قد تغيّر هذه النقطة وحدها","والقيم المطلقة الكبيرة جدًا"),("بمقدار 2.73","من 4 إلى 5.36","√8 = 2.83")),
        (AS+"normality/",("less sensitive to normality violations",),("The predicted value itself does not need normal errors","at every sample size"),("أقل حساسية غالبًا",),("لا تحتاج إلى أخطاء طبيعية","عند كل حجم عيّنة")),
        (AS+"homoscedasticity/",("concerns the spread of residuals",),("concerns the spread of the errors",),("بانتشار البواقي",),("بانتشار الأخطاء",)),
        (SL+"r-squared/",("Predictions are perfect","means perfect explanation"),("The fitted values equal the observed values","0.50 with 3 points, 0.25 with 5 and 0.11 with 10"),("التنبؤات تامة؛","تعني تفسير كل التغير"),("القيم الملائَمة تساوي","0.50 مع 3 نقاط، و0.25 مع 5، و0.11 مع 10")),
        (SL+"slope/",("changing the predictor does not change the expected outcome",),("the best line has slope 0","a curved one is still possible"),("لا يغير تغير المتنبئ النتيجة",),("يكون ميل أفضل خط 0","قد توجد علاقة منحنية")),
        (SL+"residuals/",("already be capturing most",),("1/11 = 9%","10/11 = 91%"),("قد التقط معظم الإشارة المتاحة",),("1/11 = 9%","10/11 = 91%"))]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for v,b,g in ((u,bad,good),("/ar"+u,abad,agood)):
                t=text(page(v));[self.assertNotIn(x,t,v) for x in b];[self.assertIn(x,t,v) for x in g];balanced(self,page(v),v);self.assertNotIn("[[",page(v))
    def test_outlier_example(self):
        X=[[1,x] for x in range(1,12)]
        for at,want in ((6,(F(580,11),F(4))),(11,None)):
            y=[50+4*x+(30 if x==at else 0) for x in range(1,12)];b=ols(X,y)
            if want:self.assertEqual(tuple(b),want);self.assertEqual(f"{float(b[0])-50:.2f}","2.73")
            else:self.assertEqual(f"{float(b[1]):.2f}","5.36")
        r=random.Random(151)
        for big in (0,1e3,1e9):                                                  # |r_i| <= sqrt(n - p) for residuals divided by their own standard errors
            y=[r.gauss(0,1)+(big if i==4 else 0) for i in range(10)];xb=4.5;S=82.5;b=sum((i-xb)*v for i,v in enumerate(y))/S;a=mean(y)-b*xb;e=[v-a-b*i for i,v in enumerate(y)];s=math.sqrt(sum(v*v for v in e)/8)
            self.assertLessEqual(max(abs(v)/s/math.sqrt(1-.1-(i-xb)**2/S) for i,v in enumerate(e)),math.sqrt(8)+1e-6)
        self.assertEqual(f"{math.sqrt(8):.2f}","2.83")
    def test_trend_with_independent_errors(self):
        r=random.Random(151);n=50;x=[i-24.5 for i in range(n)];S=sum(v*v for v in x);cover=0;ac=[];R=3000
        for _ in range(R):
            y=[.1*v+r.gauss(0,1) for v in x];m=mean(y);d=[v-m for v in y];b=sum(p*q for p,q in zip(x,d))/S;T=sum(v*v for v in d);s=math.sqrt((T-b*b*S)/(n-2));cover+=abs(b-.1)<=2.0106*s/math.sqrt(S);ac.append(sum(p*q for p,q in zip(d,d[1:]))/T)
        self.assertLess(abs(mean(ac)-.63),.01);self.assertLess(abs(cover/R-.95),.013)
    def test_r_squared_slope_and_missing_predictor(self):
        r=random.Random(7);c=lambda n:mean((lambda a,b:(sum((p-mean(a))*(q-mean(b)) for p,q in zip(a,b)))**2/sum((p-mean(a))**2 for p in a)/sum((q-mean(b))**2 for q in b))([r.gauss(0,1) for _ in range(n)],[r.gauss(0,1) for _ in range(n)]) for _ in range(6000))
        self.assertEqual([f"{1/(n-1):.2f}" for n in (3,5,10)],["0.50","0.25","0.11"]);[self.assertLess(abs(c(n)-1/(n-1)),.02) for n in (3,5,10)]
        z=[F(i,10) for i in range(-10,11)];self.assertEqual(ols([[1,v] for v in z],[v*v for v in z])[1],0);self.assertEqual((f"{1/11:.0%}",f"{10/11:.0%}"),("9%","91%"))

class ArabicCodeLab(unittest.TestCase):
    EN=staticmethod(lambda u:raw(u.strip("/")+"/index.html"))
    def test_same_content(self):
        for u in NEW:
            e,a=self.EN(u),page("/ar"+u);balanced(self,a,u);self.assertEqual(re.findall(r"<pre.*?</pre>",e,re.S),re.findall(r"<pre.*?</pre>",a,re.S),u)
            for tag in ("h1","h2","ol","ul","li","p","details","strong","em"):self.assertEqual(len(re.findall("<%s[ >]"%tag,main(e))),len(re.findall("<%s[ >]"%tag,main(a))),(u,tag))
            code=lambda t:sorted(re.findall(r"<code[^>]*>(.*?)</code>",re.sub(r"<pre.*?</pre>","",t,flags=re.S)));self.assertEqual(code(e),code(a),u)
            self.assertEqual(re.findall(r'\bid="([^"]+)"',main(e)),re.findall(r'\bid="([^"]+)"',main(a)));self.assertFalse(re.findall(r'aria-label="[^"\u0600-\u06ff]*"',a));self.assertNotRegex(re.sub(r"<pre.*?</pre>","",a,flags=re.S),r"<code>")
    def test_no_english_sentences_remain(self):
        for u in NEW:
            t=re.sub(r'<a [^>]*lang="en".*?</a>|<(\w+)[^>]* dir="ltr"[^>]*>.*?</\1>|<pre.*?</pre>',"",page("/ar"+u),flags=re.S);t=re.sub(r'\b[a-z-]+="[^"\u0600-\u06ff]*"',"",re.sub(r"^---.*?^---|\{%.*?%\}|<script.*?</script>|<!--.*?-->","",t,flags=re.S|re.M))
            self.assertEqual(re.findall(r"[A-Za-z]{3,} [A-Za-z]{2,}",re.sub(r"</?[a-z0-9]+|>"," ",t)),[],u);self.assertNotRegex(t,r"\[\[|@S|عبارة عن")
    def test_pairs_links_and_order(self):
        rows=pairs(ROOT);index=page("/ar/");home=page("/ar/code-lab/");paired={r[1] for r in rows};chain=[CL+"vectors-and-arrays/comparing-decimals/"]+NEW
        for u in NEW:
            e,a=self.EN(u),page("/ar"+u);self.assertEqual(front(a,"translation_pair"),front(e,"translation_pair"));self.assertIn((front(e,"translation_pair"),u,"/ar"+u),rows);self.assertEqual(index.count('href="/ar%s"'%u),1);self.assertIn('href="/ar%s"'%u,home)
            self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,e);self.assertEqual(e.count("<noscript>"),1);self.assertEqual(a.count("<noscript>"),1)
            for h,rest,label in re.findall(r'<a\b[^>]*?href="(/(?!ar/)[^"]*)"([^>]*)>([^<]*)',a):
                if h!=u:self.assertNotIn(h,paired,u);self.assertIn('hreflang="en" lang="en" dir="ltr"',rest);self.assertIn("(English)",label)
        for a,b in zip(chain,chain[1:]):self.assertIn('<a class="btn" href="/ar%s">'%b,page("/ar"+a));self.assertIn('<a class="btn btn-outline" href="/ar%s">'%a,page("/ar"+b))
        for t in (home,index,*(page("/ar"+u) for u in NEW)):self.assertNotRegex(t,r'href="/code-lab/beginner/data-(types|frames)/[^"]*"(?! lang="en" dir="ltr">English version)')
    def test_header_tab(self):
        h=raw("_includes/header.html");self.assertIn('<a href="{% if esa_ar %}/ar{% endif %}/code-lab/"',h);self.assertIn("page.url == '/ar/code-lab/'",h);self.assertNotIn('<a href="/code-lab/"',h)

class LinearAlgebra(unittest.TestCase):
    Y=range(1980,2021)
    def test_condition_numbers(self):
        k=[cond(X) for X in ([[1,x,x*x] for x in self.Y],[[1,x-2000,(x-2000)**2] for x in self.Y],[[1,F(x-2000,10),F(x-2000,10)**2] for x in self.Y])]
        self.assertEqual([f"{v:.3g}" for v in k],["1.28e+11","282","3.32"]);t=text(page(G9[2]));[self.assertIn(w,t) for w in ("[1] 1.28e+11 [1] 282 [1] 3.32","1.28e+11 282 3.32")]
        self.assertEqual(round(math.log10(k[0])),11);self.assertAlmostEqual(math.log10(k[0]**2),22,delta=.3);self.assertEqual(round(k[2]**2),11)
    def test_coefficients_and_conversion(self):
        y=[1+x+x*x for x in self.Y];self.assertEqual(ols([[1,x,x*x] for x in self.Y],y),[1,1,1]);g=ols([[1,F(x-2000,10),F(x-2000,10)**2] for x in self.Y],y);self.assertEqual(g,[4002001,40010,100])
        m=2000;b2=g[2]/100;b1=g[1]/10-2*m*b2;self.assertEqual((g[0]-m*g[1]/10+m*m*b2,b1,b2),(1,1,1));t=text(page(G9[2]));[self.assertIn(w,t) for w in ("4002001 40010 100","4002001.0, 40010.0, 100.0","4002001, 40010 and 100")]
        c=[x-2000 for x in self.Y];self.assertEqual(sum(v**3 for v in c),0)                       # symmetric years: centred x and its square are uncorrelated
    def test_redundant_columns(self):
        """Minimum-norm solution: a + b = 12 and a + c = 22 with a = b + c."""
        a=F(34,3);b,c=12-a,22-a;self.assertEqual(a,b+c);self.assertEqual([f"{float(v):.3f}" for v in (a,b,c)],["11.333","0.667","10.667"]);self.assertEqual(c-b,10)
        for d in (F(1,100),F(-1,100)):self.assertGreater((a+d)**2+(b-d)**2+(c-d)**2,a*a+b*b+c*c)
        t=text(page(G9[1]));[self.assertIn(w,t) for w in ("[11.333 0.667 10.667]","22 -10 NA","[12. 12. 12. 22. 22. 22.]","True 10.0")]
    def test_pages(self):
        chain=["/code-lab/intermediate/testing/reference-check/"]+G9+["/code-lab/intermediate/debugging/reading-errors/"]
        for u in G9:
            t=page(u);balanced(self,t,u);self.assertEqual(t.count("{% raw %}"),1);self.assertEqual(t.count("<noscript>"),1);self.assertTrue(70<=len(front(t,"description"))<=200);self.assertEqual(re.findall(r'href="#([^"]+)"',t),re.findall(r'<h2 id="([^"]+)"',t))
            for c in re.findall(r'<pre class="python"><code>(.*?)</code></pre>',t,re.S):compile(html.unescape(c),u,"exec")
            sol=t[t.index('id="solution"'):t.index('id="check"')];self.assertEqual(sol.count('class="clab-output"'),2)
            for f in ("code-lab/intermediate/index.md","index.html"):self.assertIn('href="%s"'%u,raw(f))
        for a,b in zip(chain,chain[1:]):self.assertIn('<a class="btn" href="%s">'%b,page(a))
        for a,b in zip(chain,chain[1:-1]):self.assertIn('<a class="btn btn-outline" href="%s">'%a,page(b))
        n=len(list((ROOT/"code-lab/intermediate").glob("*/*/index.html")));self.assertIn("Status: Available · %d exercises"%n,page("/code-lab/"));self.assertIn("متاح · %d تمرينًا"%n,page("/ar/code-lab/"))

class SelfChecks(unittest.TestCase):
    def test_structure_keys_and_parity(self):
        for u,(pid,key) in QUIZ.items():
            opts=[]
            for p in ("","/ar"):
                t=page(p+u);balanced(self,t,p+u);self.assertEqual(t.count("/js/self-check.js"),1);q=t[t.index('id="%s"'%pid):t.index('<script src="/js/self-check.js"')];self.assertNotRegex(q,r"\$|\[\[")
                S=re.findall(r'<fieldset data-answer="(.)" data-lesson="([^"]+)" data-title="([^"]+)">(.*?)</fieldset>',q,re.S);self.assertEqual("".join(f[0] for f in S),key);opts.append([f[1][len(p):] for f in S])
                for _,l,title,body in S:
                    self.assertTrue(l.startswith(p+u));h=re.sub(r"<[^>]+>","",re.search(r"<h1[^>]*>(.*?)</h1>",page(l),re.S)[1]);self.assertEqual(html.unescape(title)," ".join(h.split()))
                    self.assertEqual(re.findall(r'value="(.)"',body),list("abc"));self.assertTrue(all(len(w)>15 for w in re.findall(r'data-why="([^"]+)"',body)))
                note=re.search(r"<noscript>(.*?)</noscript>",q,re.S)[1];W=("first","second","third") if not p else ("الأول","الثاني","الثالث");self.assertEqual([W.index(x) for x in re.findall("|".join(W),note)],["abc".index(a) for a in key]);self.assertEqual(q.count("\u2066"),q.count("\u2069"))
            self.assertEqual(*opts)
    def test_answers(self):
        self.assertEqual((f"{10*math.sqrt(1+1/400):.2f}",10/math.sqrt(400),60*.1),("10.01",.5,6));self.assertAlmostEqual(.775**2/.6,1,delta=.002);self.assertEqual(f"{1/.6:.3f}","1.667")
        w=lambda n,c:c*math.sqrt(1+1/n);self.assertTrue(.93<w(5000,1.9604)/w(50,2.0106)<1)                             # prediction interval at the mean of x

class Search(unittest.TestCase):
    def test_one_index_per_language(self):
        for f,l in (("search.json","nil"),("en/search.json",'"en"'),("ar/search.json",'"ar"')):
            t=raw(f);self.assertIn("{%% assign index_lang = %s %%}{%% include search-index.json %%}"%l,t);self.assertIn("layout: null",t)
        s=raw("js/search.js");self.assertEqual(s.count("fetch("),1);self.assertNotIn('"/search.json"',s);self.assertEqual(s.count('"/en/search.json"'),1);self.assertEqual(s.count('"/ar/search.json"'),1)

if __name__=="__main__":unittest.main()
