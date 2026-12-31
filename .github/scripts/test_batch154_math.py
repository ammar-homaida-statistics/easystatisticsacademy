"""Batch #154: corrections in Confidence Intervals and Hypothesis Testing (EN + AR), Arabic regression course (home, Module 1 page, Lessons 1.1 to
1.3), regression Lesson 4.3 (bias-variance tradeoff) with scripts, figure and lab, 12 glossary terms, one version for all page scripts.
Published numbers are recomputed here with the standard library. Lesson 4.3 was run in R and Python; the lab agrees with NumPy to 1e-14."""
import hashlib
import html
import json
import math
import re
import subprocess
import unittest
from statistics import NormalDist
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced
from test_batch140_math import main
from test_batch152_math import no_english

raw=lambda f:(ROOT/f).read_text(encoding="utf-8")
HT="/inference/hypothesis-testing/";CI="/inference/confidence-intervals/";RC="/courses/regression/";M1=RC+"module-1/"
LESSON="courses/regression/module-4/bias-variance-tradeoff/index.html"
PAGES={RC:("regression-course-section","index.md"),M1:("regression-module-1-hub","index.md"),**{M1+s+"/":("course-"+s,"index.html") for s in ("what-is-regression","correlation-vs-regression","ordinary-least-squares")}}
N=NormalDist();PHI=N.cdf
def simpson(f,a,b,n=4000):
    h=(b-a)/n;return h/3*sum(f(a+i*h)*(1 if i in (0,n) else 4 if i%2 else 2) for i in range(n+1))
def t_tail(t,df):
    c=math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi);return .5-simpson(lambda x:c*(1+x*x/df)**(-(df+1)/2),0,t)

class Corrections(unittest.TestCase):
    CASES=[(HT+"practical-significance/",("effect is detectable","all plausible effects are very small"),("provide evidence of an effect","symptom score from 0 to 100","below the 5 points"),("قابلًا للكشف","قابل للكشف","جميع الآثار المعقولة صغيرة جدًا"),("دليلًا على وجود أثر","النقاط الخمس")),
        (HT+"ci-and-test-connection/",("effect is detectable",),("provide evidence of an effect",),("قابلًا للكشف",),("دليلًا على وجود أثر",)),
        ("/inference/power-sample-size/effect-size-and-practical-importance/",("effect is detectable",),("provide evidence of an effect",),("قابلًا للاكتشاف",),("دليلًا على وجود أثر",)),
        (HT+"what-is-a-hypothesis-test/",("two explanations","Two Possible"),("three explanations","Bias or a wrong assumption","52%"),("تفسيران","دليلًا لصالح الثاني"),("ثلاثة تفسيرات","تحيز أو افتراض خاطئ","52%")),
        (HT+"null-and-alternative/",("meaningful effect or difference",),("too small to matter in practice",),("أثر أو فرق ذي معنى",),("أصغر من أن يهمّ",)),
        (HT+"test-statistic-standardization/",("Most test statistics","Nearly every classical"),("Chi-square and F statistics","0.088","0.028"),("معظم إحصائيات الاختبار",),("كاي تربيع وF","0.088","0.028")),
        (CI+"ci-for-paired-mean-difference/",("treatment tends to reduce",),("regression to the mean","5.7 lower","88%"),(),("الانحدار نحو المتوسط","5.7","88%")),
        (CI+"ci-for-mean-sigma-unknown-t/",("generally wider","usually wider","Usually wider"),("For the same standard error","5.88","40% of samples"),(),("40%","4%")),
        (CI+"common-mistakes-and-interpretation/",(),("(0.23, 5.77)","p = 0.006","smallest difference that matters"),(),("(0.23,","0.006"))]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for v,b,g in ((u,bad,good),("/ar"+u,abad,agood)):
                t=text(page(v));[self.assertNotIn(x,t,v) for x in b];[self.assertIn(x,t,v) for x in g];balanced(self,page(v),v)
    def test_biased_scale(self):
        power=lambda n:PHI(-1.959964-2*math.sqrt(n)/6)+PHI(-1.959964+2*math.sqrt(n)/6);self.assertEqual(f"{100*power(36):.0f}","52");self.assertGreater(power(400),.9999)
    def test_regression_to_the_mean(self):
        """First reading 140 or more; mean 130, SD 12 between patients and 8 within. Mean change, and the share of studies with 36 pairs in which the
        95% t interval excludes zero (normal approximation of the noncentral t; the page value comes from a simulation of 20,000 studies)."""
        s=math.hypot(12,8);z=10/s;m=N.pdf(z)/(1-PHI(z));r=64/s**2;self.assertEqual(f"{r*s*m:.1f}","5.7")
        var=64+144*64/s**2+(r*s)**2*(1+z*m-m*m);d=r*s*m/math.sqrt(var/36);self.assertAlmostEqual(PHI(d-2.0301),.88,delta=.02)
    def test_width_of_t_intervals(self):
        """P(s < sigma z/t) for n = 25 by integrating the chi-square density, and the mean of s / sigma."""
        df,z,t=24,1.959964,2.063899;dens=lambda x:math.exp((df/2-1)*math.log(x)-x/2-df/2*math.log(2)-math.lgamma(df/2)) if x>0 else 0.
        self.assertEqual(f"{100*simpson(dens,0,df*(z/t)**2):.0f}","40");c4=math.sqrt(2/df)*math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2));self.assertEqual(f"{100*(t*c4/z-1):.0f}","4");self.assertEqual(f"{3*1.96:.2f}","5.88")
    def test_statistics_and_overlap(self):
        self.assertEqual((f"{2*t_tail(2.5,3):.3f}",f"{2*(1-PHI(2.2)):.3f}"),("0.088","0.028"));self.assertEqual((f"{3-1.96*2**.5:.2f}",f"{3+1.96*2**.5:.2f}",f"{2*(1-PHI(2*1.959964/2**.5)):.3f}"),("0.23","5.77","0.006"))

class ArabicCourse(unittest.TestCase):
    def both(self):
        for u,(k,f) in PAGES.items():yield u,k,raw(u.strip("/")+"/"+f),raw("ar"+u.rstrip("/")+"/"+f)
    def test_pairs_and_front_matter(self):
        rows=pairs(ROOT)
        for u,k,e,a in self.both():
            self.assertIn((k,u,"/ar"+u),rows);self.assertEqual((front(e,"translation_pair"),front(a,"translation_pair")),(k,k));self.assertEqual((front(a,"lang"),front(a,"permalink")),("ar","/ar"+u));self.assertTrue(70<=len(front(a,"description"))<=200,u)
            self.assertEqual((e.count('href="/ar%s"'%u),page("/ar/").count('href="/ar%s"'%u)),(1,1),u);self.assertIn('href="%s" lang="en" dir="ltr">English version'%u,a);balanced(self,e,u);balanced(self,a,"/ar"+u)
    def test_same_structure_formulas_and_code(self):
        clean=lambda t:re.sub(r'<p><a [^>]*>(?:النسخة العربية|English version)</a></p>',"",t)
        for u,_,e,a in self.both():
            e,a=clean(e),clean(a);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S);self.assertEqual(pre(e),pre(a),u)
            for rx in (r'<span class="math (?:inline|display)">(.*?)</span>',):self.assertEqual(sorted(re.findall(rx,e,re.S)),sorted(re.findall(rx,a,re.S)),u)
            for tag in ("h1","h2","h3","h4","p","ul","ol","li","table","tr","th","td","details","summary","strong","em","figure","img","section","figcaption"):self.assertEqual(len(re.findall("<%s[ >]"%tag,e)),len(re.findall("<%s[ >]"%tag,a)),(u,tag))
            self.assertEqual(re.findall(r'\bid="([^"]+)"',e),re.findall(r'\bid="([^"]+)"',a));self.assertEqual(sorted(re.findall(r"<code[^>]*>([^<]*)</code>",e)),sorted(re.findall(r"<code[^>]*>([^<]*)</code>",a)),u)
            cells=lambda t:[x for x in re.findall(r"<td>([^<]*)</td>",t) if re.fullmatch(r"[\d.,–−-]+",x)];self.assertEqual(cells(e),cells(a),u)
    def test_language(self):
        for u,_,_,a in self.both():
            left=[x for x in no_english(a) if x!="Auto MPG"];self.assertEqual(left,[],u);t=re.sub(r"<pre.*?</pre>","",a,flags=re.S);self.assertNotIn("<code>",t);self.assertNotRegex(re.sub(r"<code.*?</code>|<span class=\"math.*?</span>|<style.*?</style>","",t,flags=re.S),r"\[\[|\]\]|\{\d+\}|عبار(?:ة|ات) عن")
            self.assertFalse(re.findall(r'(?:aria-label|alt)="[^"\u0600-\u06ff]*"',a));self.assertNotRegex(a,"[\U0001F1E6-\U0001F1FF]")
    def test_links(self):
        known={"/ar"+u for u in PAGES}|{"/ar/modeling/",*("/ar"+M1+s+"/" for s in ("ols-properties","interpreting-coefficients","goodness-of-fit","inference","confidence-and-prediction-intervals","case-study"))}|{"/ar/courses/regression/module-2/","/ar/courses/regression/module-3/"}
        for u,_,_,a in self.both():
            for attrs,h in re.findall(r'<a ((?:[^>]*?)href="(/[^"#]+)[^>]*)>',a):
                if h.startswith("/ar/"):self.assertIn(h,known,u)
                elif "/code/" not in h:self.assertRegex(attrs,r'(?:hreflang|lang)="en"',(u,h))

def lab(calls):
    code=("global.window={};global.document={getElementById:()=>null};(0,eval)(require('fs').readFileSync(process.argv[1],'utf8'));const L=window.esaDegree;"
          "console.log(JSON.stringify(JSON.parse(process.argv[2]).map(a=>L.analyze(...a))));")
    return json.loads(subprocess.run(["node","-e",code,str(ROOT/"js/degree-tradeoff-lab.js"),json.dumps(calls)],check=True,capture_output=True,text=True).stdout)
def gram(x,k):
    """Orthonormal polynomial columns by Gram-Schmidt, twice."""
    q=[]
    for j in range(k):
        v=[1.]*len(x) if j==0 else [a*b for a,b in zip(x,q[-1])]
        for _ in range(2):
            for u in q:c=sum(a*b for a,b in zip(u,v));v=[a-c*b for a,b in zip(v,u)]
        r=math.sqrt(sum(a*a for a in v));q.append([a/r for a in v])
    return q

class Lesson43(unittest.TestCase):
    def test_code_comes_from_the_scripts(self):
        t=raw(LESSON)
        for ext,cls in (("R","r"),("py","python")):
            s=raw("courses/regression/code/lesson-4-3."+ext);blocks=[html.unescape(b) for b in re.findall(r'<pre class="%s"><code>(.*?)</code></pre>'%cls,t,re.S)];self.assertEqual(len(blocks),4);rest=s
            for b in blocks:self.assertEqual(rest.count(b),1);rest=rest.replace(b,"")
            self.assertEqual([l for l in rest.splitlines() if l.strip() and not l.startswith("#")],[])
            if ext=="py":compile(s,"lesson","exec")
    def test_page(self):
        t=raw(LESSON);u="/"+LESSON[:-10];balanced(self,t,u);self.assertEqual(front(t,"permalink"),u);self.assertTrue(70<=len(front(t,"description"))<=200);self.assertNotIn("translation_pair",t)
        for f in ("courses/regression/module-4/index.md","courses/regression/module-4/cross-validation/index.html","index.html"):self.assertIn('href="%s"'%u,raw(f),f)
        self.assertEqual((t.count("{% include lab-noscript.html %}"),t.count('src="/js/degree-tradeoff-lab.js"')),(1,1));ids=re.findall(r'\bid="([^"]+)"',t);self.assertEqual(len(ids),len(set(ids)))
        self.assertEqual(re.findall(r'href="#([^"]+)"',t),re.findall(r'<h2 [^>]*id="([^"]+)"',t));self.assertTrue((ROOT/"images/courses/regression/lesson-4-3-fig1.png").is_file());self.assertNotRegex(re.sub(r"<pre.*?</pre>","",t,flags=re.S),r"\$")
        self.assertIn("4 of 4 lessons available",raw("courses/regression/index.md"))
    def table(self):
        o=html.unescape(re.findall(r'<pre class="esa-output"><code>(.*?)</code></pre>',raw(LESSON),re.S)[0]);return [list(map(float,l.split())) for l in o.splitlines() if re.match(r"\d +\d",l)]
    def test_printed_table_follows_the_theorem(self):
        T=self.table();self.assertEqual(len(T),9);s2=4.509005511825889**2
        for i,n in enumerate((14,56,392)):
            for r in T:self.assertAlmostEqual(r[2+3*i],s2*(r[0]+1)/n,delta=.00051);self.assertAlmostEqual(r[1+3*i]+r[2+3*i],r[3+3*i],delta=.0011)
            self.assertEqual(min(T,key=lambda r:r[3+3*i])[0],(2,3,4)[i])
        t=text(raw(LESSON));[self.assertIn(f"{T[d][c]:.3f}",t) for d,c in ((2,1),(2,2),(2,3),(3,4),(3,5),(3,6),(4,7),(4,8),(4,9))];self.assertEqual((f"{s2:.2f}",f"{s2/.970:.2f}"),("20.33","20.96"))
    def test_shrinkage_example(self):
        f=lambda c:(1-c)**2+c*c*.5;c=1/1.5;self.assertAlmostEqual(c,2/3);self.assertEqual((f"{f(1):.2f}",f"{f(c):.2f}"),("0.50","0.33"));self.assertAlmostEqual(f(1/3),.5);self.assertLess(f(.34),.5);self.assertGreater(f(.33),.5)
    def test_lab_is_exact(self):
        F={"line":lambda x:2*x,"bend":lambda x:3/(x+1.5),"wave":lambda x:2*math.sin(3*x)};C=[[c,n,s,d,154] for c in F for n,s,d in ((30,1,1),(10,2,8),(300,1,3),(400,.1,0))]
        for (c,n,s,d,_),q in zip(C,lab(C)):
            x=[-1+2*i/(n-1) for i in range(n)];rest=[F[c](v) for v in x]
            for k,u in enumerate(gram(x,9)):
                p=sum(a*b for a,b in zip(u,rest));rest=[a-p*b for a,b in zip(rest,u)];b,v=sum(a*a for a in rest)/n,s*s*(k+1)/n;r=q["rows"][k]
                for got,want in ((r["bias"],b),(r["variance"],v),(r["sum"],b+v),(r["train"],b+s*s*(1-(k+1)/n))):self.assertAlmostEqual(got,want,places=10)
            self.assertLess(abs(q["sim"]["variance"]/q["rows"][d]["variance"]-1),.06);self.assertLess(q["sim"]["bias"]-q["rows"][d]["bias"],.01*s*s);self.assertEqual((len(q["fits"]),len(q["grid"])),(15,61))
        self.assertEqual(lab([["bend",9,1,1,1],["bend",401,1,1,1],["bend",30,0,1,1],["bend",30,1,9,1],["bend",30,1,1.5,1],["toString",30,1,1,1],["bend",30,1,1,0]]),[None]*7)
    def test_published_lab_numbers(self):
        a,b,c,d,w=lab([["bend",30,1,1,154],["bend",300,1,1,154],["bend",30,3,1,154],["line",30,1,1,154],["wave",30,1,1,154]]);q=lambda r,k="sum":f"{r[k]:.3f}";t=text(raw(LESSON))
        got=[q(a["rows"][1],"bias"),q(a["rows"][1],"variance"),q(a["rows"][1]),q(a["rows"][2]),q(a["rows"][3]),q(b["rows"][1]),q(c["rows"][1]),q(c["rows"][2]),q(d["rows"][1]),q(d["rows"][8]),q(w["rows"][1],"bias"),q(w["rows"][1]),q(w["rows"][2]),q(w["rows"][3])]
        self.assertEqual(got,["0.268","0.067","0.334","0.143","0.140","0.226","0.868","0.943","0.067","0.300","0.744","0.811","0.844","0.148"]);[self.assertIn(x,t) for x in got];self.assertEqual([x["best"] for x in (a,b,c,d,w)],[3,4,1,1,3])

class Shared(unittest.TestCase):
    TERMS=("alternative-hypothesis","test-statistic","critical-value","coverage","one-sided-test","minimum-important-difference","paired-data","regression-to-the-mean","bias-variance-tradeoff","one-standard-error-rule","baseline-model","skill-score")
    def test_glossary(self):
        for p in ("","/ar"):t=page(p+"/glossary/");[self.assertEqual(t.count('<div id="%s">'%i),1,i) for i in self.TERMS];self.assertNotRegex(text(t),r"\b115\b")
    def test_lab_script_version(self):
        """One version for the scripts of all pages. After a change in js/*.js write the new value into _layouts/default.html."""
        h=hashlib.sha256(b"".join(f.name.encode()+b"\0"+f.read_bytes()+b"\0" for f in sorted((ROOT/"js").glob("*.js")))).hexdigest()[:8];l=raw("_layouts/default.html")
        self.assertIn("assign lab_version = '.js?v=%s\"'"%h,l);self.assertIn("assign body = content | replace: '.js\"', lab_version",l);self.assertEqual((l.count("{{ body }}"),l.count("{{ content }}")),(2,0))
    def test_page_scripts_have_the_expected_form(self):
        """The layout replaces .js" in the page text, so nothing but script addresses may contain it."""
        for f in [p for p in ROOT.rglob("*") if p.suffix in (".md",".html") and p.relative_to(ROOT).parts[0] not in ("_layouts","_site","node_modules")]:
            t=f.read_text(encoding="utf-8");self.assertEqual(t.count('.js"'),len(re.findall(r'<script[^>]*\bsrc="/js/[a-z0-9-]+\.js"',t)),f)

if __name__=="__main__":unittest.main()
