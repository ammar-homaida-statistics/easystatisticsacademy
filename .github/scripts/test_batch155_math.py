"""Batch #155: corrections in six Inference lessons (EN + AR), Arabic regression Lessons 1.4 to 1.6, Code Lab group 10 (debugging, EN + AR),
self-checks for Distributions and LLN & CLT, structured data for the course pages and the glossary.
Published numbers are recomputed here with the standard library; simulated values (Tukey 20.1% and 1.3%, Games-Howell 4.9%, 200,000 runs per row)
were computed with NumPy/SciPy and are checked here with a small simulation of the pairwise statistics only for direction."""
import ast
import html
import math
import re
import unittest
from statistics import NormalDist
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced
from test_batch152_math import no_english

raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
CT="/inference/classical-tests/";IR="/inference/interpretation-reporting/";PW="/inference/power-sample-size/software-and-power-analysis/";M1="/courses/regression/module-1/"
LESSONS=("ols-properties","interpreting-coefficients","goodness-of-fit");CL="/code-lab/intermediate/debugging/";EX=("reading-errors","silent-errors","minimal-example")
PHI=NormalDist().cdf
def simpson(f,a,b,n=4000):
    h=(b-a)/n;return h/3*sum(f(a+i*h)*(1 if i in (0,n) else 4 if i%2 else 2) for i in range(n+1))
f_tail_2=lambda f,d:(1+2*f/d)**(-d/2)   # exact upper tail of F with 2 and d degrees of freedom

class Corrections(unittest.TestCase):
    CASES=[(CT+"one-way-anova-f-test/",("much larger than within-group variation","a ratio of variances."),("its variance is σ²/n","p = 0.0004","p = 0.079","p = 0.019"),("أكبر بكثير من التباين داخلها",),("σ²/n","p = 0.0004","p = 0.079","p = 0.019")),
        (CT+"post-hoc-tests-and-multiple-comparisons-preview/",("typically require stronger error control",),("Games–Howell","20.1%","1.3%","4.9%","use m = 6"),("إلى ضبط أشد للخطأ",),("غيمز–هاول","20.1%","1.3%","4.9%","m = 6")),
        (IR+"p-values-what-they-mean/",("oversimplifies",),("assuming the null hypothesis and all other assumptions of the test are true","This statement is also wrong"),("تبسيطًا مخلًّا",),("بافتراض صحة الفرضية الصفرية وسائر افتراضات الاختبار","هذه العبارة خاطئة أيضًا")),
        (IR+"interpreting-confidence-intervals/",("(0.01, 0.02)","less uncertainty about the parameter"),("nothing about bias","in 90% of samples with n = 100","51%","Trial A: (0.1, 0.4) mmHg"),("(0.01, 0.02)","عدم يقين أقل"),("لا تقول شيئًا عن التحيز","90%","51%","(0.1, 0.4) mmHg")),
        (IR+"interpreting-effect-sizes/",("indicate weak relationships",),("weak linear relationship","y = x²"),("تدل على علاقات ضعيفة",),("علاقة خطية ضعيفة","y = x²")),
        (PW,(),("A small pilot study is a weak source","In 13% of pilots","only 67%","(37%)"),(),("الدراسة الاستطلاعية الصغيرة مصدر ضعيف","13%","67%","37%"))]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for v,b,g in ((u,bad,good),("/ar"+u,abad,agood)):
                t=text(page(v));[self.assertNotIn(x,t,v) for x in b];[self.assertIn(x,t,v) for x in g];balanced(self,page(v),v)
    def test_f_values(self):
        self.assertEqual((f"{f_tail_2(8,597):.4f}",f"{f_tail_2(.4,27):.2f}",f"{f_tail_2(4,6):.3f}",f"{f_tail_2(4,297):.3f}"),("0.0004","0.67","0.079","0.019"));m=(0,.2,.4);self.assertAlmostEqual(sum((x-.2)**2 for x in m)/2,.04)
    def test_biased_sample(self):
        """Exact coverage of the usual interval for p = 0.50 when samples come from a population share of 0.53."""
        for n,want in ((100,"90"),(1000,"51"),(10000,"0")):
            lp=lambda k:math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)+k*math.log(.53)+(n-k)*math.log(.47)
            c=sum(math.exp(lp(k)) for k in range(1,n) if abs(k/n-.5)<=1.959964*math.sqrt(k/n*(1-k/n)/n));self.assertEqual(f"{100*c:.0f}",want)
    def test_pilot(self):
        """Pilot with 10 per group and d = 0.5: sign and median from the noncentral t distribution (18 df), planning with the normal formula."""
        nc=.5*math.sqrt(5);dens=lambda v:math.exp(8*math.log(v)-v/2-9*math.log(2)-math.lgamma(9)) if v>0 else 0.
        P=lambda d:simpson(lambda v:PHI(d*math.sqrt(5)*math.sqrt(v/18)-nc)*dens(v),0,90,3000);neg=P(0);self.assertEqual(f"{100*neg:.0f}","13")
        lo,hi=.1,2.
        for _ in range(40):
            mid=(lo+hi)/2;lo,hi=(mid,hi) if P(mid)<neg+(1-neg)/2 else (lo,mid)
        n=math.ceil(2*(2.801585/lo)**2);self.assertEqual(n,47);self.assertAlmostEqual(PHI(.5*math.sqrt(n/2)-1.9861),.67,delta=.008)
        self.assertEqual(math.ceil(2*(2.801585/.5)**2)+1,64);self.assertAlmostEqual((1-P(.72325))/(1-neg),.37,delta=.005)
    def test_zero_correlation(self):
        x=range(-5,6);self.assertEqual(sum(a*(a*a-10) for a in x),0)
    def test_reference(self):
        for p in ("","/ar"):self.assertIn("Journal of Educational Statistics, 1(2), 113–125",text(page(p+self.CASES[1][0])))

class ArabicLessons(unittest.TestCase):
    def both(self):
        for l in LESSONS:yield l,raw(M1[1:]+l+"/index.html"),raw("ar"+M1+l+"/index.html")
    def test_pairs_and_front_matter(self):
        rows=pairs(ROOT);home=page("/ar/");hub=page("/ar"+M1)
        for l,e,a in self.both():
            u=M1+l+"/";self.assertIn(("course-"+l,u,"/ar"+u),rows);self.assertEqual((front(e,"translation_pair"),front(a,"translation_pair")),("course-"+l,)*2);self.assertEqual((front(a,"lang"),front(a,"permalink")),("ar","/ar"+u));self.assertTrue(70<=len(front(a,"description"))<=200)
            self.assertEqual((e.count('href="/ar%s"'%u),home.count('href="/ar%s"'%u),hub.count('href="/ar%s"'%u)),(1,1,1),l);self.assertNotIn('href="%s"'%u,hub);self.assertIn('href="%s" lang="en" dir="ltr">English version'%u,a);balanced(self,e,u);balanced(self,a,"/ar"+u)
        self.assertIn("مكتملة بالعربية والإنجليزية (9 دروس)",page("/ar/courses/regression/"))
    def test_same_structure_formulas_and_code(self):
        clean=lambda t:re.sub(r'<p><a [^>]*>(?:النسخة العربية|English version)</a></p>',"",t);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S)
        for l,e,a in self.both():
            e,a=clean(e),clean(a);self.assertEqual(pre(e),pre(a),l);rx=r'<span class="math (?:inline|display)">(.*?)</span>';self.assertEqual(sorted(re.findall(rx,e,re.S)),sorted(re.findall(rx,a,re.S)),l)
            for tag in ("h1","h2","h3","h4","p","ul","ol","li","table","tr","th","td","details","summary","strong","em","figure","img","section","figcaption"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),(l,tag))
            self.assertEqual(re.findall(r'\bid="([^"]+)"',e),re.findall(r'\bid="([^"]+)"',a));self.assertEqual(sorted(re.findall(r"<code[^>]*>([^<]*)</code>",e)),sorted(re.findall(r"<code[^>]*>([^<]*)</code>",a)),l)
            cells=lambda t:[x for x in re.findall(r"<td>([^<]*)</td>",re.sub(r'<td><span dir="ltr"[^>]*>([^<]*)</span></td>',r"<td>\1</td>",t)) if re.fullmatch(r"[\d.,–−-]+",x)];self.assertEqual(cells(e),cells(a),l)
    def test_language_and_links(self):
        known={"/ar"+M1+s+"/" for s in LESSONS+("what-is-regression","correlation-vs-regression","ordinary-least-squares","inference")}|{"/ar"+M1}
        for l,_,a in self.both():
            self.assertEqual([x for x in no_english(a) if x not in ("Auto MPG","L/100 km")],[],l);body=re.sub(r"<pre.*?</pre>|<style.*?</style>|<span class=\"math.*?</span>|<code.*?</code>","",a,flags=re.S);self.assertNotRegex(body,r"\[\[|\]\]|\{\d+\}|عبار(?:ة|ات) عن");self.assertNotIn("<code>",re.sub(r"<pre.*?</pre>","",a,flags=re.S))
            self.assertFalse(re.findall(r'(?:aria-label|alt)="[^"\u0600-\u06ff]*"',a))
            for attrs,h in re.findall(r'<a ((?:[^>]*?)href="(/[^"#]+)[^>]*)>',a):
                if h.startswith("/ar/"):self.assertIn(h,known,l)
                elif "/code/" not in h:self.assertRegex(attrs,r'(?:hreflang|lang)="en"',(l,h))
    def test_anscombe_statement(self):self.assertNotIn("share every summary statistic",raw(M1[1:]+"goodness-of-fit/index.html"))

class Debugging(unittest.TestCase):
    def both(self):
        for s in EX:yield s,raw(CL[1:]+s+"/index.html"),raw("ar"+CL+s+"/index.md")
    def test_pairs_links_and_code(self):
        rows=pairs(ROOT);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S)
        for s,e,a in self.both():
            u=CL+s+"/";self.assertIn(("codelab-"+s,u,"/ar"+u),rows);balanced(self,e,u);balanced(self,a,"/ar"+u);self.assertEqual(pre(e),pre(a));self.assertEqual(len(pre(e)),10);self.assertEqual(re.findall(r'\bid="([^"]+)"',e),re.findall(r'\bid="([^"]+)"',a))
            for tag in ("p","li","h2","details","code","strong","a"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),(s,tag))
            self.assertEqual(no_english(a),[],s)
            for f,t in (("code-lab/intermediate/index.md",u),("index.html",u),("ar/code-lab/intermediate/index.md","/ar"+u),("ar/code-lab/index.md","/ar"+u),("ar/index.md","/ar"+u)):self.assertIn('href="%s"'%t,raw(f),f)
            for b in re.findall(r'<pre class="python"><code>(.*?)</code></pre>',e,re.S):ast.parse(html.unescape(b))
        self.assertIn("12 exercises",raw("code-lab/index.md"));self.assertIn("12 تمرينًا",raw("ar/code-lab/index.md"))
    def test_numbers(self):
        x=[12.1,9.8,11.4,10.6];m=sum(x)/4;h=3.182446*math.sqrt(sum((v-m)**2 for v in x)/3)/2;self.assertEqual((f"{m-h:.2f}",f"{m+h:.2f}"),("9.39","12.56"))
        self.assertEqual((f"{3/math.sqrt(3*4+2*4/5):.3f}",f"{3/math.sqrt((3*16+2*4)/5):.3f}",f"{3/math.sqrt((2*16+2*4)/4):.3f}"),("0.813","0.896","0.949"));self.assertAlmostEqual(3*4+2*4/5,13.6)
    def test_shrink(self):
        time=[3*i for i in range(1,1001)];time[617]=time[616];calls=0
        def fails(r):
            nonlocal calls;calls+=1;return any(time[a]==time[b] for a,b in zip(r,r[1:]))
        rows=list(range(1000));size=500
        while size>=1:
            s=0
            while s<len(rows):
                rest=rows[:s]+rows[s+size:]
                if fails(rest):rows=rest
                else:s+=size
            size//=2
        c=[sum(1+k%4 for k in range(1,i+2)) for i in rows];self.assertEqual((rows,calls,time[616],c),([616,617],23,1851,[1542,1545]))

class SelfChecks(unittest.TestCase):
    CASES=(("/probability/distributions/","esa-dist-check","bcacba"),("/probability/lln-clt/","esa-lln-check","cabcab"))
    def test_questions(self):
        for u,pid,ans in self.CASES:
            for p in ("","/ar"):
                t=page(p+u);balanced(self,t,p+u);q=t[t.index('id="%s" data-self-check'%pid):];q=q[:q.index("</section>")];f=re.findall(r'<fieldset data-answer="(\w)" data-lesson="([^"]+)" data-title="([^"]+)">(.*?)</fieldset>',q,re.S)
                self.assertEqual("".join(x[0] for x in f),ans);self.assertEqual(t.count('src="/js/self-check.js"'),1)
                for _,l,title,body in f:
                    self.assertTrue(l.startswith(p+u));self.assertEqual(re.sub(r"<[^>]+>","",re.search(r"<h1[^>]*>(.*?)</h1>",page(l),re.S)[1]).strip(),title);self.assertEqual(len(re.findall(r'data-why="[^"]{8,}"',body)),3)
                w={"":("first","second","third"),"/ar":("الأول","الثاني","الثالث")}[p];self.assertEqual([w.index(x) for x in re.findall("|".join(w),re.search(r'<p class="esa-noscript".*?</p>',q)[0])],["abc".index(x) for x in ans])
    def test_answers(self):
        e=math.exp;self.assertEqual((f"{4/10*3/9:.3f}",f"{e(-3):.3f}",f"{3*e(-3):.3f}",f"{e(-1):.3f}",f"{e(-2):.3f}",f"{e(.5):.2f}"),("0.133","0.050","0.149","0.368","0.135","1.65"))
        self.assertEqual((f"{1-PHI(1.9):.4f}",f"{1-PHI(2):.4f}",f"{sum(math.comb(100,k) for k in range(60,101))/2**100:.4f}",f"{100*math.comb(10000,5000)/2**10000:.1f}",f"{math.sqrt(2*10000/math.pi):.0f}"),("0.0287","0.0228","0.0284","0.8","80"))

class StructuredData(unittest.TestCase):
    def test_front_matter_and_layout(self):
        for f,t in (("courses/index.md","Course overview"),)+tuple(("courses/regression/module-%d/index.md"%k,"Unit overview") for k in (4,5)):self.assertEqual((front(raw(f),"learning_resource"),front(raw(f),"resource_type")),("true",t),f)
        for f,t in (("courses/regression/index.md","course"),("ar/courses/regression/index.md","course"),("glossary/index.md","glossary"),("ar/glossary/index.md","glossary")):self.assertEqual(front(raw(f),"structured_data"),t,f)
        l=raw("_layouts/default.html");[self.assertEqual(l.count(x),1) for x in ("{% include schema-course.html %}","{% include schema-glossary.html %}")]

if __name__=="__main__":unittest.main()
