"""Batch #161: corrections in Machine Learning, Method Selection and Study Design lessons (EN + AR), Arabic Module 3 page and regression Lessons
3.1 to 3.3 with js/assumption-violation-lab.js now bilingual, Code Lab group 12 (reproducible workflows, EN + AR), self-checks on three Applied
Statistics hubs (EN + AR), captions for every table in Probability and Modeling. Output blocks of group 12: R 4.3.3 and Python with NumPy 2.5."""
import hashlib
import html
import itertools
import math
import random
import re
import unittest
from statistics import NormalDist
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced
from test_batch152_math import no_english

raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
M3="/courses/regression/module-3/";AP="/applied-statistics/";AD="/code-lab/advanced/";KF="/machine-learning/cross-validation/k-fold-cross-validation/"
LESSONS=("assumptions-and-violations","residuals-leverage-hat-matrix","influential-cases")
G12=[AD+"reproducibility/"+s+"/" for s in ("one-clean-run","independent-random-streams","detect-changes")]
PHI=NormalDist().cdf

def solve(M,b):
    n=len(b);A=[r[:]+[v] for r,v in zip(M,b)]
    for i in range(n):
        j=max(range(i,n),key=lambda r:abs(A[r][i]));A[i],A[j]=A[j],A[i]
        for r in range(n):
            if r!=i:q=A[r][i]/A[i][i];A[r]=[x-q*y for x,y in zip(A[r],A[i])]
    return [A[i][n]/A[i][i] for i in range(n)]
def fit(x,y,d):
    X=[[v**k for k in range(d+1)] for v in x];return solve([[sum(r[i]*r[j] for r in X) for j in range(d+1)] for i in range(d+1)],[sum(r[i]*v for r,v in zip(X,y)) for i in range(d+1)])
def cv5(y,d):
    e=0
    for f in range(5):
        keep=[i for i in range(10) if i%5!=f];b=fit([i-4.5 for i in keep],[y[i] for i in keep],d);e+=sum((y[i]-sum(c*(i-4.5)**k for k,c in enumerate(b)))**2 for i in range(10) if i%5==f)
    return e/10

class Corrections(unittest.TestCase):
    SD=AP+"study-design/";MS=AP+"method-selection/"
    CASES=[(SD+"sampling-representativeness/",("Random selection protects against",),("does not protect against nonresponse","63% on average"),("يحمي الاختيار العشوائي من الفروق",),("لا يحمي من عدم الاستجابة","63% في المتوسط")),
        (SD+"bias-confounding/",("inaccurately or inconsistently",),("have a random error, not a bias","shrinks to 0.5","the odds ratio is 2.18"),("غير دقيق أو غير متسق",),("خطأ عشوائي لا تحيز","إلى 0.5 في المتوسط","2.18")),
        (MS+"variable-types/",("Arithmetic operations on these values are meaningful",),("Ratios need a true zero",),("للعمليات الحسابية على هذه القيم معنى",),("صفر حقيقي",)),
        (MS+"decision-framework/",("analytical goals, and assumptions. This framework",),("Check whether the observations are independent, paired, or clustered.","the structure of the data, and assumptions"),(),("مستقلة أم مزدوجة أم عنقودية","وبنية البيانات والافتراضات")),
        (MS+"common-tests/",(),("the usual standard errors of ordinary regression",),(),("والأخطاء المعيارية المعتادة للانحدار العادي",)),
        (KF,("makes the predictions worse",),("Cross-validation prefers the parabola","In 20% of them"),("يجعل التنبؤات أسوأ",),("يفضّل القطع المكافئ","وفي 20% منها"))]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for v,b,g in ((u,bad,good),("/ar"+u,abad,agood)):
                t=text(page(v));[self.assertNotIn(x,t,v) for x in b];[self.assertIn(x,t,v) for x in g];balanced(self,page(v),v)
    def test_departments(self):
        n,p=(.7,.2,.1),(.4,.7,.8);self.assertAlmostEqual(sum(a*b for a,b in zip(n,p)),.5);self.assertEqual(f"{100*sum(p)/3:.0f}","63")
    def test_matching(self):
        """Exact case-control expectations: confounder 50%, exposure 10% or 80%, OR 3 for the exposure and 4 for the confounder, baseline odds 0.01."""
        J={}
        for c,e in itertools.product((0,1),repeat=2):
            o=.01*(4 if c else 1)*(3 if e else 1);w=.5*((.1,.8)[c] if e else 1-(.1,.8)[c]);J[c,e]=(w*o/(1+o),w/(1+o))
        D=sum(v[0] for v in J.values());case=(J[0,1][0]+J[1,1][0])/D;share=[(J[c,0][0]+J[c,1][0])/D for c in (0,1)];ctl=sum(share[c]*J[c,1][1]/(J[c,0][1]+J[c,1][1]) for c in (0,1));odds=lambda q:q/(1-q)
        self.assertEqual(f"{odds(case)/odds(ctl):.2f}","2.18")
        for c in (0,1):self.assertAlmostEqual(J[c,1][0]*J[c,0][1]/(J[c,0][0]*J[c,1][1]),3)
    def test_attenuation(self):
        r=random.Random(161);x=[r.gauss(0,1) for _ in range(40000)];w=[v+r.gauss(0,1) for v in x];y=[v+r.gauss(0,1) for v in x];self.assertAlmostEqual(sum(a*b for a,b in zip(w,y))/sum(a*a for a in w),.5,delta=.02)
    def test_cubic_wins_by_chance(self):
        """200,000 runs in NumPy gave 20.2%; here 4000 runs."""
        x=[i-4.5 for i in range(10)];y=[2.1,3.9,5.2,7.4,7.9,9.6,9.8,11.4,11.1,12.0];self.assertEqual([f"{cv5(y,d):.3f}" for d in (1,2,3)],["0.819","0.194","0.329"])
        b=fit(x,y,2);m=[sum(c*v**k for k,c in enumerate(b)) for v in x];s=math.sqrt(sum((a-c)**2 for a,c in zip(y,m))/7);self.assertEqual(f"{s:.3f}","0.385");r=random.Random(161);n=0
        for _ in range(4000):z=[v+r.gauss(0,s) for v in m];n+=cv5(z,3)<cv5(z,2)
        self.assertAlmostEqual(n/4000,.202,delta=.025)
    def test_less_than_signs(self):
        for f in (ROOT/"ar").rglob("*"):
            if f.suffix in (".md",".html"):self.assertFalse(re.findall(r"<td>(?:&lt;|<) ?[\d.]+</td>",f.read_text(encoding="utf-8")),f)

class ArabicLessons(unittest.TestCase):
    def both(self):
        for l in LESSONS:yield l,raw(M3[1:]+l+"/index.html"),raw("ar"+M3+l+"/index.html")
    def test_pairs_and_links(self):
        rows=pairs(ROOT);home=page("/ar/");hub=page("/ar"+M3);chain=["/ar/courses/regression/module-2/case-study/",*("/ar"+M3+l+"/" for l in LESSONS)]
        for a,b in zip(chain,chain[1:]):self.assertRegex(page(a),'<a class="btn" href="%s">'%b);self.assertIn('<a class="btn btn-outline" href="%s">→'%a,page(b))
        self.assertNotIn("بالإنجليزية)</a>",page(chain[0])[page(chain[0]).index('class="lesson-nav"'):])
        for l,e,a in self.both():
            u=M3+l+"/";i="course-"+l;self.assertIn((i,u,"/ar"+u),rows);self.assertEqual((front(e,"translation_pair"),front(a,"translation_pair")),(i,i));self.assertEqual((front(a,"lang"),front(a,"permalink")),("ar","/ar"+u));self.assertTrue(70<=len(front(a,"description"))<=200)
            self.assertEqual((e.count('href="/ar%s"'%u),home.count('href="/ar%s"'%u)),(1,1),l);self.assertIn('href="%s" lang="en" dir="ltr">English version'%u,a);self.assertIn('href="/ar%s"'%u,hub);balanced(self,e,u);balanced(self,a,"/ar"+u)
    def test_module_page(self):
        e,a=page(M3),page("/ar"+M3);self.assertIn(("regression-module-3-hub",M3,"/ar"+M3),pairs(ROOT));self.assertEqual(e.count('<div class="card">'),a.count('<div class="card">'));self.assertEqual((a.count("الحالة: متاح</p>"),a.count("الحالة: متاح بالإنجليزية</p>")),(3,3));self.assertIn('href="/ar%s"'%M3,e);self.assertIn('href="/ar%s"'%M3,page("/ar/"))
        for s in ("unequal-variances","correlated-errors","multicollinearity"):self.assertIn('href="%s%s/" hreflang="en"'%(M3,s),a)
        c=page("/ar/courses/regression/");self.assertIn('href="/ar%s"'%M3,c);self.assertIn("3 دروس متاحة بالعربية من أصل 6",c);balanced(self,a,M3)
    def test_same_structure_formulas_and_code(self):
        clean=lambda t:re.sub(r'<p><a [^>]*>(?:النسخة العربية|English version)</a></p>',"",t);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S);rx=r'<span class="math (?:inline|display)">(.*?)</span>'
        for l,e,a in self.both():
            e,a=clean(e),clean(a);self.assertEqual(pre(e),pre(a),l);self.assertEqual(sorted(re.findall(rx,e,re.S)),sorted(re.findall(rx,a,re.S)),l)
            for tag in ("h1","h2","h3","h4","p","ul","ol","li","table","tr","th","td","details","summary","strong","em","figure","img","section","figcaption","input","select","option","button","caption"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),(l,tag))
            self.assertEqual(re.findall(r'\bid="([^"]+)"',e),re.findall(r'\bid="([^"]+)"',a));self.assertEqual(sorted(re.findall(r"<code[^>]*>([^<]*)</code>",e)),sorted(re.findall(r"<code[^>]*>([^<]*)</code>",a)),l)
            cells=lambda t:[x for x in re.findall(r"<td>([^<]*)</td>",re.sub(r'<td><span dir="ltr"[^>]*>([^<]*)</span></td>',r"<td>\1</td>",t)) if re.fullmatch(r"(?:&lt; )?[\d.,–−+()/ -]+",x)];self.assertEqual(cells(e),cells(a),l)
    def test_numbers_in_prose(self):
        strip=lambda t:re.sub(r'<pre.*?</pre>|<style.*?</style>|<script.*?</script>|<span class="math.*?</span>',"",re.sub(r"^---.*?\n---","",t,count=1,flags=re.S),flags=re.S)
        num=lambda t:{x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",re.sub("<[^>]+>"," ",strip(t)))}
        for l,e,a in self.both():self.assertEqual(num(e),num(a),l)
    def test_language_and_links(self):
        known={r[2] for r in pairs(ROOT)};english={r[1] for r in pairs(ROOT)}
        for l,_,a in self.both():
            self.assertEqual([x for x in no_english(a) if x not in ("Auto MPG","DFBETAS","DFFITS","PRESS","RESET","Buick Estate","Oldsmobile Omega","Pontiac Grand")],[],l);body=re.sub(r"<pre.*?</pre>|<style.*?</style>|<span class=\"math.*?</span>|<code.*?</code>","",a,flags=re.S);self.assertNotRegex(body,r"\[\[|\]\]|\{\d+\}|</s>|عبار(?:ة|ات) عن");self.assertNotIn("<code>",re.sub(r"<pre.*?</pre>","",a,flags=re.S))
            self.assertIn('.esa-course-lesson mjx-container,.esa-course-lesson .esa-long-math{direction:ltr',a);self.assertFalse(re.findall(r'(?:aria-label|alt)="[^"\u0600-\u06ff]*"',a))
            for attrs,h in re.findall(r'<a ((?:[^>]*?)href="(/[^"#]+)[^>]*)>',a):
                if h.startswith("/ar/"):self.assertIn(h,known,l)
                elif "/code/" not in h:
                    self.assertRegex(attrs,r'(?:hreflang|lang)="en"',(l,h))
                    if h!=M3+l+"/":self.assertNotIn(h,english,l)
    def test_lab_is_bilingual(self):
        u=M3+LESSONS[0]+"/index.html";self.assertIn('root.dataset.locale==="ar"',raw("js/assumption-violation-lab.js"));self.assertIn('id="esa-viol-lab" data-locale="ar"',raw("ar"+u));self.assertNotIn("data-locale",raw(u[1:]))

class Workflows(unittest.TestCase):
    def test_pages(self):
        chain=[AD+"resampling/cluster-bootstrap/"]+G12+[AD];rows=pairs(ROOT);pre=lambda t:[x.replace(' dir="ltr"',"") for x in re.findall(r"<pre.*?</pre>",t,re.S)]
        for a,b in zip(chain,chain[1:]):
            for p in ("","/ar"):self.assertIn('<a class="btn" href="%s%s">'%(p,b),page(p+a))
        for a,b in zip(chain,chain[1:-1]):
            for p in ("","/ar"):self.assertIn('<a class="btn btn-outline" href="%s%s">'%(p,a),page(p+b))
        for u in G12:
            e,a=page(u),page("/ar"+u);self.assertIn(("codelab-"+u.split("/")[-2],u,"/ar"+u),rows);self.assertEqual(pre(e),pre(a));self.assertEqual(len(pre(e)),10);self.assertEqual([x for x in no_english(a) if x not in ("NumPy","Python","pandas","Windows")],[],u)
            for tag in ("h1","h2","p","li","ol","ul","details","summary","strong","div"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),(u,tag))
            for t,p in ((e,""),(a,"/ar")):
                balanced(self,t,p+u);self.assertEqual((t.count("{% raw %}"),t.count("<noscript>")),(1,1));self.assertTrue(70<=len(front(t,"description"))<=200);self.assertEqual(re.findall(r'href="#([^"]+)"',t),re.findall(r'<h2 id="([^"]+)"',t));self.assertIn('href="%s%s"'%(p,u),page(p+AD))
            self.assertIn('href="%s"'%u,raw("index.html"));self.assertIn('href="/ar%s"'%u,page("/ar/"));self.assertIn('href="/ar%s"'%u,page("/ar/code-lab/"));self.assertNotIn("<code>",re.sub(r"<pre.*?</pre>","",a,flags=re.S))
            for c in re.findall(r'<pre class="python"><code>(.*?)</code></pre>',e,re.S):compile(html.unescape(c),u,"exec")
    def test_cleaning(self):
        rows=[r.split(",") for r in re.search(r'text = """id,unit,temp,time\n(.*?)"""',html.unescape(page(G12[0])),re.S)[1].splitlines()];seen=[];use=[];log=dict(copy=0,time=0,temp=0)
        for r in rows:
            if r in seen:log["copy"]+=1
            elif r[3]=="-1":log["time"]+=1
            elif not r[2]:log["temp"]+=1
            else:use.append(((float(r[2])-32)/1.8 if r[1]=="F" else float(r[2]),float(r[3])))
            seen.append(r)
        self.assertEqual((len(rows),log,len(use)),(9,dict(copy=1,time=1,temp=1),6));mx,my=(sum(v)/6 for v in zip(*use));self.assertEqual(f"{sum((x-mx)*(y-my) for x,y in use)/sum((x-mx)**2 for x,_ in use):.2f}","11.34")
        self.assertEqual([f"{((v-32)/1.8-32)/1.8:.1f}" for v in (68,77,86)],["-6.7","-3.9","-1.1"])
    def test_coverage(self):
        """Independent simulation, 20,000 samples per size; the published long-run values come from 200,000 samples in NumPy."""
        r=random.Random(161)
        for n,t,want in ((10,2.262157,.900),(20,2.093024,.919),(40,2.022691,.932)):
            hit=0
            for _ in range(20000):
                x=[r.expovariate(1) for _ in range(n)];m=sum(x)/n;s=math.sqrt(sum((v-m)**2 for v in x)/(n-1));hit+=abs(m-1)<=t*s/math.sqrt(n)
            self.assertAlmostEqual(hit/20000,want,delta=.009)
        t=page(G12[1]);out=[html.unescape(x) for x in re.findall(r'<pre class="clab-output"><code>(.*?)</code></pre>',t,re.S)];self.assertEqual([f"{100*math.sqrt(p*(1-p)/2000):.1f}" for p in (.900,.919,.932)],["0.7","0.6","0.6"])
        for o in out[2:]:
            for v,p in zip(re.findall(r"0\.\d+",o),(.900,.919,.932)):self.assertLess(abs(float(v)-p),3*math.sqrt(p*(1-p)/2000))
    def test_fingerprints(self):
        f=lambda q,d:hashlib.md5((q+"\n4.1\n5.3\n6.%d\n7.7\n8.4\n"%d).encode()).hexdigest();self.assertEqual([sum(a!=b for a,b in zip(f(q,2),f(q,3))) for q in ('"x"',"x")],[29,30]);self.assertEqual(f"{100*(1-math.sqrt(4/5)):.0f}","11")
        self.assertFalse(abs(float("nan")-1)<=1e-8)

class SelfChecks(unittest.TestCase):
    CASES=((AP+"common-mistakes/","esa-cm-check","bcacba"),(AP+"reporting/","esa-rep-check","cabacb"),(AP+"practice/","esa-pr-check","acbcab"))
    def test_questions(self):
        for u,pid,ans in self.CASES:
            for p in ("","/ar"):
                t=page(p+u);balanced(self,t,p+u);q=t[t.index('id="%s" data-self-check'%pid):];q=q[:q.index("</section>")];f=re.findall(r'<fieldset data-answer="(\w)" data-lesson="([^"]+)" data-title="([^"]+)">(.*?)</fieldset>',q,re.S)
                self.assertEqual("".join(x[0] for x in f),ans);self.assertEqual(t.count('src="/js/self-check.js"'),1);self.assertEqual({x[1] for x in f},{p+x for x in re.findall(r'<h3>\s*<a href="(?:/ar)?(%s[a-z-]+/)"'%u,t)},u)
                for _,l,title,body in f:
                    self.assertEqual(" ".join(re.sub(r"<[^>]+>","",re.search(r"<h1[^>]*>(.*?)</h1>",page(l),re.S)[1]).split()),html.unescape(title));self.assertEqual(len(re.findall(r'data-why="[^"]{8,}"',body)),3);self.assertEqual(re.findall(r'value="(\w)"',body),list("abc"))
                w={"":("first","second","third"),"/ar":("الأول","الثاني","الثالث")}[p];self.assertEqual([w.index(x) for x in re.findall("|".join(w),re.search(r'<p class="esa-noscript".*?</p>',q)[0])],["abc".index(x) for x in ans])
            dec=lambda p:sorted(re.findall(r"\d+\.\d+",page(p+u)[page(p+u).index('id="%s" data-self-check'%pid):].split("</section>")[0]));self.assertEqual(dec(""),dec("/ar"),u)
    def test_answers(self):
        self.assertEqual((40/200,f"{1-.95**10:.2f}",f"{100*(1-.05**(1/60)):.1f}",130+.6*20),(.2,"0.40","4.9",142));se=1.3*math.sqrt(2);self.assertEqual((f"{se:.2f}",f"{4/se:.2f}",f"{2*PHI(-4/se):.2f}",f"{20+1.96*1.3:.1f}",f"{24-1.96*1.3:.1f}"),("1.84","2.18","0.03","22.5","21.5"))
        self.assertEqual(((40/80)/(20/80),(40/40)/(20/60),12/math.sqrt(64),40/8,round(1/.01),1/4,(.9*.1)/(.9*.1+.1*.9)),(2,3,1.5,5,100,.25,.5));h=1.96*10*math.sqrt(2/20000);self.assertEqual((f"{.5-h:.1f}",f"{.5+h:.1f}"),("0.3","0.7"))

class Captions(unittest.TestCase):
    def test_every_table_has_a_caption(self):
        n=0
        for d in ("probability","modeling","ar/probability","ar/modeling"):
            for f in sorted((ROOT/d).rglob("*")):
                if f.suffix not in (".md",".html"):continue
                t=f.read_text(encoding="utf-8");c=[]
                for m in re.finditer(r"<table\b[^>]*>(.*?)</table>",t,re.S):
                    n+=1;q=re.search(r"<caption[^>]*>(.*?)</caption>",m[1],re.S);self.assertTrue(q,(f,m[0][:80]));self.assertRegex(m[1],r"^\s*<caption",f);c.append(re.sub("<[^>]+>","",q[1]).strip())
                self.assertTrue(all(c),f);self.assertEqual(len(set(c)),len(c),f)
                if d.startswith("ar/"):[self.assertRegex(x,"[\u0600-\u06ff]") for x in c]
        self.assertGreater(n,380)

if __name__=="__main__":unittest.main()
