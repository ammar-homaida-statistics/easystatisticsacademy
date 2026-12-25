"""Batch #144: corrected statements (correlation, covariance, expectation, effect sizes; EN + AR), Arabic Effect Sizes & Interpretation unit,
software guide 3 (two categorical variables), search order by language, header cells with a scope, contrast of the Code Lab stars and the
planning file that is no longer published. Closed forms are recomputed with the standard library; exact p-values were compared with
R 4.3.3 and SciPy 1.18.1. The exaggeration figures come from 3,000,000 simulated studies in NumPy (see TestCorrections)."""
import csv
import html
import json
import math
import random
import re
import subprocess
import unittest
from statistics import NormalDist
from esa_layout import pairs
from test_batch139_math import ROOT,page,text,front,balanced,nums
from test_batch140_math import main
from update_last_modified import pages

PV="/probability/expectation-variance/";EF="/applied-statistics/effect-sizes/";G3="/software/two-categorical-variables/";IE="/inference/interpretation-reporting/interpreting-effect-sizes/";PI="/inference/power-sample-size/effect-size-and-practical-importance/"
UNIT=[EF]+[EF+s+"/" for s in ("what-is-effect-size","statistical-vs-practical-significance","direction-and-strength","confidence-intervals-in-interpretation","common-interpretation-mistakes")]
N=NormalDist();chi1=lambda x:math.erfc(math.sqrt(x/2))                    # upper tail of chi-square with 1 df
norm=lambda t:re.sub("نقطتين|نقطتان"," 2 ",t.replace("نقطة واحدة"," 1 "))   # number words that Arabic needs for 1 and 2 points

class Corrections(unittest.TestCase):
    CASES=[(PV+"correlation/",("interpreted consistently across",),("does not change when the units","the correlation is only 0.55","only when the spread of the variables is similar"),("يمكن تفسيره بالطريقة نفسها",),("0.55","متقاربًا")),
        (PV,("typical behavior",),("Expectation is the long-run average","expectation 3.5"),("السلوك النموذجي",),("المتوسط على المدى الطويل","3.5")),
        (PV+"covariance/",(),("random variables with finite means are independent",),(),("ومتوسطاهما منتهيين",)),
        (IE,("allow comparison across studies",),("only when their populations have a similar spread","d = 0.80 where it is 5"),("تتيح أحجام الأثر المعيارية المقارنة",),("d = 0.80","متقاربًا")),
        (PI,("allows comparisons across studies",),("populations have a similar spread",),("يسمح بالمقارنة بين الدراسات",),("تتقارب مجتمعاتها",)),
        (EF+"common-interpretation-mistakes/",("about 0.68",),("the observed d is on average about 0.71 in absolute value",),(),("نحو 0.71",))]
    def test_statements(self):
        for u,bad,good,abad,agood in self.CASES:
            for v,b,g in ((u,bad,good),("/ar"+u,abad,agood)):
                t=text(page(v));[self.assertNotIn(x,t,v) for x in b];[self.assertIn(x,t,v) for x in g];balanced(self,page(v),v)
    def test_correlation_depends_on_the_spread(self):
        rho=lambda s:.8*s/math.sqrt((.8*s)**2+.6**2);self.assertEqual((f"{rho(1):.2f}",f"{rho(.5):.2f}"),("0.80","0.55"))
    def test_exaggeration(self):
        # NumPy, 3,000,000 studies, d = 0.2, n = 25: power 0.1066, mean |observed d| given significance 0.7130, mean |difference|/sigma 0.6811.
        r=random.Random(144);n,df,c,h=25,48,2.0106,math.sqrt(2/25);k=[]
        for _ in range(150000):
            d=r.gauss(.2,h)/math.sqrt(r.gammavariate(df/2,2)/df)
            if abs(d)/h>c:k.append(d)
        self.assertAlmostEqual(len(k)/150000,.1066,delta=.004);self.assertAlmostEqual(sum(map(abs,k))/len(k),.713,delta=.006);self.assertAlmostEqual(sum(d<0 for d in k)/len(k),.037,delta=.007)

class EffectSizes(unittest.TestCase):
    def test_structure_and_numbers(self):
        for u in UNIT:
            en,raw=main(page(u)),page("/ar"+u);ar=main(raw);en=re.sub(r'<section[^>]*id="continue-reading.*?</section>',"",en,flags=re.S);balanced(self,raw,"/ar"+u);balanced(self,page(u),u)
            for tag in ("h1","h2","h3","p","li","tr","th","td","ul","table","caption","strong","section","input","button","svg"):self.assertEqual(len(re.findall(r"<%s[ >]"%tag,en)),len(re.findall(r"<%s[ >]"%tag,ar)),(u,tag))
            self.assertEqual(sorted(nums(en)),sorted(nums(norm(ar))),u);self.assertEqual(re.findall(r"\\\[.*?\\\]",en,re.S),re.findall(r"\\\[.*?\\\]",ar,re.S),u)
            for bad in ("localStorage","[[","عبارة عن","حجوم"," | "," || "):self.assertNotIn(bad,raw,u)
    def test_no_english_sentences_remain(self):
        for u in UNIT:
            t=re.sub(r'<a [^>]*lang="en".*?</a>|<span dir="ltr">[A-Z].*?</span>',"",page("/ar"+u),flags=re.S);t=re.sub(r'\b[a-z-]+="[^"\u0600-\u06ff]*"',"",re.sub(r"^---.*?^---|\\\[.*?\\\]|\{%.*?%\}|<script.*?</script>","",t,flags=re.S|re.M))
            self.assertEqual(re.findall(r"[A-Za-z]{3,} [A-Za-z]{2,}",re.sub(r"</?[a-z0-9]+|>"," ",t)),[],u)
    def test_pairs_and_links(self):
        index=page("/ar/");rows=pairs(ROOT);self.assertEqual(len(rows),len({r[0] for r in rows}));paired={r[1] for r in rows}
        for u in UNIT+[G3]:
            en,ar=page(u),page("/ar"+u);self.assertEqual(front(ar,"translation_pair"),front(en,"translation_pair"));self.assertIn((front(en,"translation_pair"),u,"/ar"+u),rows)
            self.assertEqual((front(ar,"lang"),front(ar,"permalink")),("ar","/ar"+u));self.assertEqual(index.count('href="/ar%s"'%u),1,u)
            for t in (en,ar):self.assertTrue(70<=len(front(t,"description"))<=200,u)
            self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,en);self.assertIn('<a href="%s" lang="en" dir="ltr">English version</a>'%u,ar)
            for h,rest,label in re.findall(r'<a\b[^>]*?href="(/(?!ar/)[^"]*)"([^>]*)>([^<]*)',ar):
                if h!=u and not re.search(r"\.(csv|R|py)$",h):self.assertNotIn(h,paired,u);self.assertIn('hreflang="en" lang="en" dir="ltr"',rest);self.assertIn("(English)",label)
        for f in (ROOT/"ar").rglob("index.md"):
            for h in re.findall(r'<a [^>]*href="((?:%s|%s)[^".]*)"[^>]*>(?!English version)'%(EF,G3),f.read_text(encoding="utf-8")):self.fail((f,h))
    def test_worked_numbers(self):
        two=lambda z:2*N.cdf(-abs(z));t=text(page("/ar"+EF+"confidence-intervals-in-interpretation/"))
        s=math.sqrt(1/30-1/200+1/20-1/200);lo,hi=1.5*math.exp(-1.96*s),1.5*math.exp(1.96*s);self.assertEqual((f"{lo:.2f}",f"{hi:.2f}",f"{1.5/lo:.2f}"),("0.88","2.55","1.70"))
        self.assertEqual((f"{3/math.sqrt(2):.2f}",f"{two(3/math.sqrt(2)):.3f}"),("2.12","0.034"))
        for x in ("0.88","2.55","1.70","2.12","0.034"):self.assertIn(x,t)
        self.assertEqual((f"{two(15/math.sqrt(200)):.2f}",f"{two(2.5):.3f}",f"{two(1):.2f}",f"{100*N.cdf(.4/math.sqrt(2)):.0f}"),("0.29","0.012","0.32","61"))
        z=math.atanh(.3);self.assertEqual((f"{math.tanh(z-1.96/math.sqrt(47)):.2f}",f"{math.tanh(z+1.96/math.sqrt(47)):.2f}"),("0.02","0.53"))
        o=lambda a,b:a/(1-a)/(b/(1-b));self.assertEqual([f"{o(*x):.2f}" for x in ((.015,.01),(.15,.1),(.6,.4))],["1.51","1.59","2.25"])

class Guide3(unittest.TestCase):
    def test_data_and_statistics(self):
        rows=list(csv.DictReader((ROOT/(G3.strip("/")+"/mentoring.csv")).read_text(encoding="utf-8").splitlines()));self.assertEqual(len(rows),124);self.assertEqual([int(r["id"]) for r in rows],list(range(1,125)))
        c=lambda p,v:sum(r["program"]==p and r["passed"]==v for r in rows);T=[c(p,v) for p in ("mentoring","regular") for v in ("yes","no","")];self.assertEqual(T,[41,9,1,44,26,3])
        def test(a,b,c,d,yates=0):
            n=a+b+c+d;return n*(abs(a*d-b*c)-yates*n/2)**2/((a+b)*(c+d)*(a+c)*(b+d))
        x=test(41,9,44,26);y=test(41,9,44,26,1);self.assertEqual((f"{x:.4f}",f"{chi1(x):.5f}",f"{y:.2f}",f"{chi1(y):.3f}"),("5.1734","0.02294","4.29","0.038"))
        w=test(41,10,47,26);self.assertEqual((f"{chi1(w):.3f}",f"{100*41/51:.1f}",f"{100*47/73:.1f}",f"{100*(41/51-47/73):.1f}"),("0.053","80.4","64.4","16.0"))
        z=N.inv_cdf(.975)
        def wilson(k,n):p=k/n;m=(p+z*z/2/n)/(1+z*z/n);h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n);return m-h,m+h
        p,q=41/50,44/70;(a,b),(c_,d)=wilson(41,50),wilson(44,70);self.assertEqual([f"{100*v:.1f}" for v in (p,q,p-q,p-q-math.hypot(p-a,d-q),p-q+math.hypot(b-p,q-c_))],["82.0","62.9","19.1","2.7","33.5"])
        s=z*math.sqrt(p*(1-p)/50+q*(1-q)/70);self.assertEqual((f"{100*(p-q-s):.1f}",f"{100*(p-q+s):.1f}"),("3.6","34.7"))
        s=z*math.sqrt(1/41-1/50+1/44-1/70);self.assertEqual([f"{v:.2f}" for v in (p/q,p/q*math.exp(-s),p/q*math.exp(s),41/9/(44/26),(1-p)/(1-q))],["1.30","1.04","1.63","2.69","0.48"])
        h=lambda k:math.comb(50,k)*math.comb(70,85-k)/math.comb(120,85);f=sum(h(k) for k in range(15,51) if h(k)<=h(41)*(1+1e-9));self.assertEqual(f"{f:.5f}","0.02613")   # Fisher, two-sided
        self.assertEqual((f"{50*35/120:.2f}",f"{100*41/85:.1f}"),("14.58","48.2"))
        for u in (G3,"/ar"+G3):
            t=text(page(u))
            for x in ("82.0%","62.9%","19.1","33.5","34.7","1.30","1.63","14.58","48.2%","0.026","4.29","0.038","2.69","2.67","0.48","80.4%","64.4%","16.0","0.053"):self.assertIn(x,t,u)
    def test_code_matches_the_scripts(self):
        en,ar=page(G3),page("/ar"+G3);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S);self.assertEqual(pre(en),pre(ar));self.assertEqual(len(pre(en)),20)
        for cls,ext in (("r","R"),("python","py")):
            src=(ROOT/(G3.strip("/")+"/two-categorical-variables."+ext)).read_text(encoding="utf-8");left=src
            for x in [html.unescape(b) for b in re.findall(r'<pre class="%s" tabindex="0"><code>(.*?)</code></pre>'%cls,en,re.S)]:self.assertIn(x,src);left=left.replace(x,"")
            self.assertEqual([l for l in left.splitlines() if l.strip() and not l.startswith("#")],[])
            if ext=="py":compile(src,"guide3.py","exec")
    def test_parity_and_links(self):
        en,ar=main(page(G3)),main(page("/ar"+G3))
        for tag in ("h2","p","li","tr","th","td","details","strong"):self.assertEqual(len(re.findall(r"<%s[ >]"%tag,en)),len(re.findall(r"<%s[ >]"%tag,ar)),tag)
        strip=lambda t:re.sub(r"<pre.*?</pre>|<noscript>.*?</noscript>","",t,flags=re.S);self.assertEqual(nums(strip(page(G3))),nums(strip(page("/ar"+G3))))
        for u in (G3,"/ar"+G3):t=page(u);balanced(self,t,u);ids=re.findall(r'\bid="([^"]+)"',t);self.assertEqual(len(ids),len(set(ids)));[self.assertIn(a,ids) for a in re.findall(r'href="#([^"]+)"',t)]
        self.assertEqual(page("/software/").count('href="%s"'%G3),2);self.assertEqual(page("/software/").count("3 guides available"),2)
        for p in ("","/ar"):self.assertIn('href="%s%s"'%(p,G3),page(p+"/software/compare-two-groups/"))

class SiteQuality(unittest.TestCase):
    def test_header_cells_have_a_scope(self):
        for path,raw in pages():
            for m in re.finditer(r"<th\b[^>]*>",re.sub(r"<script\b.*?</script>","",raw,flags=re.S)):self.assertRegex(m[0],r'scope="(col|row|colgroup|rowgroup)"',path)
    def test_star_contrast(self):
        c=re.search(r"\.clab-stars \{ color: #(\w{6})",(ROOT/"_includes/code-lab-styles.html").read_text(encoding="utf-8"))[1]
        def L(h):v=[int(h[i:i+2],16)/255 for i in (0,2,4)];v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v];return .2126*v[0]+.7152*v[1]+.0722*v[2]
        for b in ("ffffff","e8f7f5"):self.assertGreaterEqual((L(b)+.05)/(L(c)+.05),4.5)
    def test_planning_file_is_not_published(self):
        self.assertIn("  - site-structure.md\n",(ROOT/"_config.yml").read_text(encoding="utf-8")+"\n");self.assertNotIn("site-structure.md",json.loads((ROOT/"_data/last_modified.json").read_text(encoding="utf-8")));self.assertTrue((ROOT/"site-structure.md").exists())
    def test_search_order(self):
        s=(ROOT/"js/search.js").read_text(encoding="utf-8");m=re.search(r"\.sort\((\(a, b\) => [^)]*)\)\.slice",s)[1]
        r=json.loads(subprocess.run(["node","-e","const f=%s;console.log(JSON.stringify([[2,0],[1,1],[1,0],[0,1]].map(([rank,foreign])=>({rank,foreign})).sort(f).map(x=>[x.rank,x.foreign])))"%m],capture_output=True,text=True,check=True).stdout);self.assertEqual(r,[[0,1],[1,0],[1,1],[2,0]])

if __name__=="__main__":unittest.main()
