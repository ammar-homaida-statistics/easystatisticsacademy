"""Batch #156: corrections in seven Power and Probability lessons (EN + AR) and in regression Lessons 1.7 to 1.9, Arabic Lessons 1.7 to 1.9,
software guide 6 (multiple regression, EN + AR), printable Probability summary (EN + AR), captions for all Inference tables.
Published numbers are recomputed with the standard library. The output blocks of guide 6 come from R 4.3.3 and statsmodels 0.15.0."""
import csv
import html
import math
import re
import unittest
from statistics import NormalDist
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums
from test_batch152_math import no_english

raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
PW="/inference/power-sample-size/";SD="/probability/sampling-distributions/";M1="/courses/regression/module-1/";G6="/software/multiple-linear-regression/";PS="/probability/summary/";TREE="/probability/conditional/tree-diagrams/"
LESSONS=("inference","confidence-and-prediction-intervals","case-study")
N=NormalDist();PHI=N.cdf;z=N.inv_cdf
def simpson(f,a,b,n=2000):
    h=(b-a)/n;return h/3*sum(f(a+i*h)*(1 if i in (0,n) else 4 if i%2 else 2) for i in range(n+1))
def s_density(df):
    """Density of S/sigma, where S squared has df degrees of freedom."""
    c=math.log(2)+df/2*math.log(df/2)-math.lgamma(df/2);return lambda s:math.exp(c+(df-1)*math.log(s)-df*s*s/2) if s>0 else 0.
def reject(crit,df,nc):
    g=s_density(df);return simpson(lambda s:(PHI(nc-crit*s)+PHI(-crit*s-nc))*g(s),0,2.5)
def t_crit(df,p=.975):
    lo,hi=0,20
    for _ in range(50):
        m=(lo+hi)/2;lo,hi=(m,hi) if reject(m,df,0)>2*(1-p) else (lo,m)
    return lo
f_tail_2=lambda f,d:(1+2*f/d)**(-d/2)
def per_group(a,b):
    m=(a+b)/2;return math.ceil((z(.975)*math.sqrt(2*m*(1-m))+z(.8)*math.sqrt(a*(1-a)+b*(1-b)))**2/(a-b)**2)

class Corrections(unittest.TestCase):
    CASES=[(PW+"sample-size-for-mean/",(),("For one sample or for pairs only.","64 per group, 128 observations in total","the power is only 53%"),(),("لعيّنة واحدة أو للأزواج فقط.","العدد 64 لكل مجموعة","53%")),
        (PW+"sample-size-for-proportion/",(),("163,095 from a baseline of 1%","9,806 from 50%","±6 percentage points"),(),("163,095 عند نسبة أساسية 1%","9,806 عند 50%","±6")),
        (SD+"t-distribution-and-t-test/",("perfect agreement","sample mean is much larger","sample mean is much smaller"),("the sample mean equals the hypothesized mean","A large t does not mean a large difference"),("تطابق تام","أكبر بكثير","أصغر بكثير"),("متوسط العيّنة يساوي المتوسط المفترض","لا تعني قيمة t الكبيرة فرقًا كبيرًا")),
        (SD+"z-statistic-and-ci/",("To compare results fairly",),("not the size of the difference","do not show which effect is larger"),("للمقارنة العادلة",),("لا حجم الفرق","أي الأثرين أكبر")),
        (SD+"f-distribution-and-anova-preview/",("Are these differences meaningful","ANOVA answers that question"),("large enough to matter in practice","p = 0.079 with 2 and 6"),("هل لهذه الفروق معنى","يجيب تحليل التباين عن هذا السؤال"),("أهمية عملية","p = 0.079")),
        ("/probability/lln-clt/inference-bridge/",("ensures that sample statistics move toward truth",),("does not repair a biased one","averages and proportions from random samples"),("يضمن قانون الأعداد الكبيرة",),("لا تصلح عيّنة متحيزة","متوسطات العيّنات العشوائية")),
        (TREE,(),("0.0724 + 0.0724 = 0.1448","1 − 0.8507 = 0.1493"),(),("0.0724 + 0.0724 = 0.1448","1 − 0.8507 = 0.1493"))]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for v,b,g in ((u,bad,good),("/ar"+u,abad,agood)):
                t=text(page(v));[self.assertNotIn(x,t,v) for x in b];[self.assertIn(x,t,v) for x in g];balanced(self,page(v),v)
    def test_two_groups(self):
        self.assertEqual(f"{2*(z(.975)+z(.8))**2/.25:.1f}","62.8")
        pw=lambda n,df,nc:reject(t_crit(df),df,nc)
        self.assertTrue(pw(63,124,.5*math.sqrt(31.5))<.8<=pw(64,126,.5*math.sqrt(32)));self.assertTrue(pw(33,32,.5*math.sqrt(33))<.8<=pw(34,33,.5*math.sqrt(34)))
        self.assertEqual(f"{100*pw(34,66,.5*math.sqrt(17)):.0f}","53")
    def test_proportions(self):
        self.assertEqual([per_group(p,1.1*p) for p in (.01,.1,.5)],[163095,14751,1565]);self.assertEqual([per_group(p,p+.02) for p in (.01,.1,.5)],[769,3841,9806])
        for a,b in ((.5,.5),(.52,.48)):self.assertEqual(f"{196*math.sqrt((a+b-(a-b)**2)/1068):.1f}","6.0")
    def test_t_and_f(self):
        self.assertAlmostEqual(.1*math.sqrt(2500),5);self.assertAlmostEqual(.5*math.sqrt(16),2);self.assertEqual([f"{f_tail_2(4,d):.3f}" for d in (6,27,297)],["0.079","0.030","0.019"])
    def test_tree(self):
        p=[4*3,4*48,48*4,48*47];self.assertEqual(sum(p),52*51);self.assertEqual([f"{x/2652:.4f}" for x in p],["0.0045","0.0724","0.0724","0.8507"]);self.assertEqual((f"{(p[1]+p[2])/2652:.4f}",f"{1-p[3]/2652:.4f}"),("0.1448","0.1493"))
        e,a=page(TREE),page("/ar"+TREE);self.assertEqual(re.findall(r"<td[^>]*>([\d./ ×]+)</td>",e),re.findall(r"<td[^>]*>([\d./ ×]+)</td>",a))
        self.assertEqual(sorted(re.findall(r'id="(esa-tree[^"]*)"',e)),sorted(re.findall(r'id="(esa-tree[^"]*)"',a)));[self.assertEqual(t.count('src="/js/conditional-tree-explorer.js"'),1) for t in (e,a)]
    def test_formula_delimiters_are_not_doubled(self):
        """A doubled backslash before a bracket shows the formula as raw code. "\\\\(" inside a cases environment is a line break."""
        for f in list(ROOT.rglob("*.md"))+list(ROOT.rglob("*.html")):
            if not {"_site","_layouts","vendor",".git","node_modules"}&set(f.relative_to(ROOT).parts):self.assertNotIn("\\\\[",f.read_text(encoding="utf-8"),f)

class ArabicLessons(unittest.TestCase):
    def both(self):
        for l in LESSONS:yield l,raw(M1[1:]+l+"/index.html"),raw("ar"+M1+l+"/index.html")
    def test_pairs_and_links(self):
        rows=pairs(ROOT);home=page("/ar/");hub=page("/ar"+M1)
        for l,e,a in self.both():
            u=M1+l+"/";self.assertIn(("course-"+l,u,"/ar"+u),rows);self.assertEqual((front(e,"translation_pair"),front(a,"translation_pair")),("course-"+l,)*2);self.assertEqual((front(a,"lang"),front(a,"permalink")),("ar","/ar"+u));self.assertTrue(70<=len(front(a,"description"))<=200)
            self.assertEqual((e.count('href="/ar%s"'%u),home.count('href="/ar%s"'%u),hub.count('href="/ar%s"'%u)),(1,1,1),l);self.assertIn('href="%s" lang="en" dir="ltr">English version'%u,a);balanced(self,e,u);balanced(self,a,"/ar"+u)
        self.assertNotIn("بالإنجليزية فقط",hub);self.assertNotIn('hreflang="en"',hub);self.assertIn("مكتملة بالعربية والإنجليزية (9 دروس)",page("/ar/courses/regression/"));self.assertIn('href="/ar%sinference/">التالي'%M1,raw("ar"+M1+"goodness-of-fit/index.html"))
    def test_same_structure_formulas_and_code(self):
        clean=lambda t:re.sub(r'<p><a [^>]*>(?:النسخة العربية|English version)</a></p>',"",t);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S)
        for l,e,a in self.both():
            e,a=clean(e),clean(a);self.assertEqual(pre(e),pre(a),l);rx=r'<span class="math (?:inline|display)">(.*?)</span>';self.assertEqual(sorted(re.findall(rx,e,re.S)),sorted(re.findall(rx,a,re.S)),l)
            for tag in ("h1","h2","h3","h4","p","ul","ol","li","table","tr","th","td","details","summary","strong","em","figure","img","section","figcaption"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),(l,tag))
            self.assertEqual(re.findall(r'\bid="([^"]+)"',e),re.findall(r'\bid="([^"]+)"',a));self.assertEqual(sorted(re.findall(r"<code[^>]*>([^<]*)</code>",e)),sorted(re.findall(r"<code[^>]*>([^<]*)</code>",a)),l)
            cells=lambda t:[x for x in re.findall(r"<td>([^<]*)</td>",re.sub(r'<td><span dir="ltr"[^>]*>([^<]*)</span></td>',r"<td>\1</td>",t)) if re.fullmatch(r"[\d.,–−+()/ -]+",x)];self.assertEqual(cells(e),cells(a),l)
    def test_language_and_links(self):
        known={r[2] for r in pairs(ROOT)}
        for l,_,a in self.both():
            self.assertEqual([x for x in no_english(a) if x not in ("Auto MPG",)],[],l);body=re.sub(r"<pre.*?</pre>|<style.*?</style>|<span class=\"math.*?</span>|<code.*?</code>","",a,flags=re.S);self.assertNotRegex(body,r"\[\[|\]\]|\{\d+\}|عبار(?:ة|ات) عن");self.assertNotIn("<code>",re.sub(r"<pre.*?</pre>","",a,flags=re.S))
            self.assertIn('.esa-course-lesson mjx-container,.esa-course-lesson .esa-long-math{direction:ltr',a);self.assertFalse(re.findall(r'(?:aria-label|alt)="[^"\u0600-\u06ff]*"',a))
            for attrs,h in re.findall(r'<a ((?:[^>]*?)href="(/[^"#]+)[^>]*)>',a):
                if h.startswith("/ar/"):self.assertIn(h,known,l)
                elif "/code/" not in h:self.assertRegex(attrs,r'(?:hreflang|lang)="en"',(l,h))
    def test_corrected_statements(self):
        e,a=(raw(p+M1[1:]+"inference/index.html") for p in ("","ar/"));t=t_crit(23,.95);self.assertEqual((f"{-9.2990-t*1.0707:.3f}",f"{-9.2990+t*1.0707:.3f}"),("-11.134","-7.464"));self.assertTrue(-11.134<-7.7<-7.464)
        self.assertNotIn("the 90% interval does not",e);self.assertIn("Both intervals contain",e);self.assertIn("وتحتوي الفترتان كلتاهما",a);t=t_crit(23,.9);[self.assertIn(r"(-10.712, -7.886)",x) for x in (e,a)];self.assertEqual((f"{-9.2990-t*1.0707:.3f}",f"{-9.2990+t*1.0707:.3f}"),("-10.712","-7.886"))
        self.assertIn("about twice as wide at 5.0 as at 3.0 (8.1 vs 4.3 units)",raw(M1[1:]+LESSONS[1]+"/index.html"));self.assertAlmostEqual((10.96-2.86)/(27.65-23.37),1.9,delta=.05)
        self.assertNotIn("the only evidence about A1",raw(M1[1:]+"case-study/index.html"))

def solve(A,b):
    n=len(b);M=[r[:]+[v] for r,v in zip(A,b)]
    for i in range(n):
        p=max(range(i,n),key=lambda r:abs(M[r][i]));M[i],M[p]=M[p],M[i]
        for r in range(n):
            if r!=i:k=M[r][i]/M[i][i];M[r]=[x-k*y for x,y in zip(M[r],M[i])]
    return [M[i][n]/M[i][i] for i in range(n)]
class OLS:
    def __init__(s,X,y):
        s.X,s.n,s.p=X,len(y),len(X[0]);s.A=[[sum(r[i]*r[j] for r in X) for j in range(s.p)] for i in range(s.p)]
        s.b=solve(s.A,[sum(r[i]*v for r,v in zip(X,y)) for i in range(s.p)]);s.e=[v-sum(c*x for c,x in zip(s.b,r)) for r,v in zip(X,y)];s.sse=sum(x*x for x in s.e);s.s=math.sqrt(s.sse/(s.n-s.p))
    def h(s,x):return sum(a*b for a,b in zip(x,solve(s.A,x)))
    def se(s,j):return s.s*math.sqrt(s.h([float(i==j) for i in range(s.p)]))

class Guide6(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT/G6[1:]/"tours.csv").open(encoding="utf-8") as f:cls.rows=list(csv.DictReader(f))
        d=[(float(r["distance_km"]),int(r["parcels"]),float(r["traffic"]=="rush"),float(r["minutes"])) for r in cls.rows if r["minutes"]];cls.d=d;cls.y=[r[3] for r in d]
        cls.fit=OLS([[1.,*r[:3]] for r in d],cls.y);cls.simple=OLS([[1.,r[0]] for r in d],cls.y)
    def test_model(self):
        f=self.fit;self.assertEqual((len(self.rows),f.n),(80,78));self.assertEqual([f"{b:.3f}" for b in f.b],["8.269","2.152","1.872","6.739"]);self.assertEqual([f"{f.se(j):.3f}" for j in range(4)],["1.463","0.177","0.255","1.172"]);self.assertEqual(f"{f.s:.3f}","5.019")
        t=t_crit(74);self.assertEqual([(f"{f.b[j]-t*f.se(j):.2f}",f"{f.b[j]+t*f.se(j):.2f}") for j in range(4)],[("5.35","11.19"),("1.80","2.51"),("1.36","2.38"),("4.40","9.07")])
        m=sum(self.y)/78;self.assertEqual(f"{1-f.s**2/(sum((v-m)**2 for v in self.y)/77):.3f}","0.907")
        x=[1.,10.,6.,1.];c=sum(a*b for a,b in zip(f.b,x));w=t*f.s*math.sqrt(f.h(x));v=t*f.s*math.sqrt(1+f.h(x));self.assertEqual([f"{q:.1f}" for q in (c,c-w,c+w,c-v,c+v)],["47.8","45.9","49.6","37.6","57.9"])
        r=[e/f.s/math.sqrt(1-f.h(x)) for e,x in zip(f.e,f.X)];self.assertEqual((f"{min(r):.2f}",f"{max(r):.2f}"),("-2.28","2.47"))
    def test_comparison(self):
        f,s=self.fit,self.simple;self.assertEqual(f"{s.b[1]:.2f}","3.21");self.assertEqual(f"{(s.sse-f.sse)/2/f.s**2:.2f}","45.38");X=[[1.,r[0]] for r in self.d];a,b=OLS(X,[r[1] for r in self.d]).b[1],OLS(X,[r[2] for r in self.d]).b[1]
        self.assertEqual((f"{a:.3f}",f"{b:.4f}"),("0.487","0.0223"));self.assertAlmostEqual(f.b[1]+f.b[2]*a+f.b[3]*b,s.b[1],places=9);self.assertEqual((f"{f.b[2]*a:.2f}",f"{f.b[3]*b:.2f}"),("0.91","0.15"))
        o=OLS([[1.,r[1],r[2]] for r in self.d],[r[0] for r in self.d]);m=sum(r[0] for r in self.d)/78;self.assertEqual(f"{sum((r[0]-m)**2 for r in self.d)/o.sse:.2f}","2.01")
    def test_questions(self):
        b=self.fit.b;self.assertEqual((f"{b[0]+b[3]:.2f}",f"{5*b[1]:.1f}",f"{5*b[2]:.1f}",f"{b[0]+20*b[1]+b[2]:.1f}"),("15.01","10.8","9.4","53.2"));self.assertEqual((max(r[0] for r in self.d if r[1]==1),max(r[0] for r in self.d)),(4.4,21.4))
    def test_pages(self):
        e,a=page(G6),page("/ar"+G6);self.assertIn(("software-multiple-linear-regression",G6,"/ar"+G6),pairs(ROOT));pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S);self.assertEqual(pre(e),pre(a));self.assertEqual(len(pre(e)),24)
        for tag in ("h1","h2","p","li","ul","details","table","th","td","code","strong","circle"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),tag)
        for x in ("R","py"):
            s=raw(G6[1:]+"multiple-linear-regression."+x);parts=[p.strip() for p in re.split(r"(?m)^## Step \d.*\n",s)[1:]];c={"R":"r","py":"python"}[x];self.assertEqual([html.unescape(p) for p in re.findall(r'<pre class="%s" tabindex="0"><code>(.*?)</code></pre>'%c,e,re.S)],parts);self.assertEqual(len(parts),6)
        self.assertEqual(no_english(a),[]);self.assertEqual(e.count("<circle"),78);[balanced(self,t,G6) for t in (e,a)]
        for p in ("","/ar"):self.assertEqual(page(p+"/software/").count('href="%s%s"'%(p,G6)),2);self.assertIn('href="%s%s"'%(p,G6),page(p+"/software/compare-several-groups/"))

class Summary(unittest.TestCase):
    def test_numbers(self):
        self.assertEqual((f"{16/52:.3f}",f"{12/2652:.4f}",f"{.95*.01+.05*.99:.3f}",f"{.0095/.059:.3f}"),("0.308","0.0045","0.059","0.161"));self.assertEqual((f"{math.sqrt(37):.2f}",f"{math.sqrt(13):.2f}",f"{1-PHI(2/1.2):.4f}",f"{z(.975):.2f}"),("6.08","3.61","0.0478","1.96"))
        b=lambda k:math.comb(10,k)*.2**k*.8**(10-k);self.assertEqual((f"{b(3):.4f}",f"{sum(map(b,range(4))):.4f}",f"{math.exp(-4)*13:.4f}",.5**3),("0.2013","0.8791","0.2381",.125))
    def test_moments(self):
        """Mean and variance formulas of the discrete table and of beta, gamma and lognormal, by direct summation or integration."""
        def mv(p):m=sum(k*q for k,q in p);return m,sum((k-m)**2*q for k,q in p)
        same=lambda a,b:[self.assertAlmostEqual(x,y,places=6) for x,y in zip(a,b)]
        same(mv([(k,math.comb(8,k)*math.comb(12,6-k)/math.comb(20,6)) for k in range(7)]),(6*8/20,6*.4*.6*14/19));same(mv([(k,.3*.7**(k-1)) for k in range(1,400)]),(1/.3,.7/.09));same(mv([(k,math.comb(k-1,3)*.3**4*.7**(k-4)) for k in range(4,500)]),(4/.3,4*.7/.09));same(mv([(k,math.exp(k*math.log(4)-4-math.lgamma(k+1))) for k in range(100)]),(4,4))
        def cont(f,a,b):m=simpson(lambda x:x*f(x),a,b,20000);return m,simpson(lambda x:(x-m)**2*f(x),a,b,20000)
        same(cont(lambda x:12*x*(1-x)**2,0,1),(2/5,6/(25*6)));same(cont(lambda x:8*x*x*math.exp(-2*x)/2,0,40),(3/2,3/4))
        g=lambda k:simpson(lambda u:math.exp(k*(.2+.5*u))*math.exp(-u*u/2)/math.sqrt(2*math.pi),-12,14,20000);same((g(1),g(2)-g(1)**2),(math.exp(.2+.125),(math.exp(.25)-1)*math.exp(.4+.25)))
    def test_pages(self):
        e,a=page(PS),page("/ar"+PS);F=lambda t:re.findall(r"\\\[.*?\\\]",t,re.S);self.assertEqual(F(e),F(a));self.assertEqual(len(F(e)),6);self.assertIn(("probability-summary",PS,"/ar"+PS),pairs(ROOT));f=lambda t:re.findall(r'<td class="esa-pb-f"[^>]*>(.*?)</td>',t);self.assertEqual(f(e),f(a));self.assertEqual(len(f(e)),24)
        for tag in ("h2","h3","li","tr","th","td","p","pre"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),tag)
        known={x for r in pairs(ROOT) for x in r[1:]}
        for p,t in (("",e),("/ar",a)):
            balanced(self,t,p+PS);self.assertIn("#esa-print-summary[hidden]{display:none}",t);self.assertIn('href="%s%s"'%(p,PS),page(p+"/probability/"));self.assertTrue(70<=len(front(t,"description"))<=200);[self.assertIn(h,known) for h in re.findall(r'href="(/[^"]+)"',t)];self.assertEqual(len(set(re.findall(r'href="%s/probability/distributions/([^"]+)/"'%p,t))),12)
        self.assertEqual(no_english(a),[])

class Captions(unittest.TestCase):
    def test_every_inference_table_has_a_name(self):
        n=0
        for f in [*(ROOT/"inference").rglob("index.*"),*(ROOT/"ar/inference").rglob("index.*")]:
            for t in re.findall(r"<table\b.*?</table>",f.read_text(encoding="utf-8"),re.S):
                n+=1;c=re.search(r"<caption[^>]*>(.*?)</caption>",t,re.S);self.assertTrue(c and c[1].strip() or "aria-label" in re.match("<table[^>]*>",t)[0],(f,t[:200]))
                if c:self.assertRegex(t,r"^<table[^>]*>\s*<caption",f)
                if c and "ar/inference" in str(f):self.assertRegex(c[1],"[\u0600-\u06ff]")
        self.assertGreater(n,300)

if __name__=="__main__":unittest.main()
