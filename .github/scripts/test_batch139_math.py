"""Batch #139: corrected Assumptions & Robustness lessons, Arabic Asymptotic Theory unit, software guide 2, printable summary of
confidence intervals, language links written from _data/translations.yml and breadcrumb data. Every number is recomputed here with
the standard library; quantiles of z and t and the simulation in the rank-test table come from SciPy 1.18.1 (seed 139)."""
import csv
import html
import math
import re
import subprocess
import unittest
from pathlib import Path
from statistics import mean,stdev,NormalDist
from esa_layout import layout_text,pairs

ROOT=Path(__file__).resolve().parents[2]
AS="/mathematical-statistics/asymptotic-theory/";RB="/inference/assumptions-robustness/";GD="/software/compare-two-groups/";CI="/inference/confidence-intervals/";SM=CI+"summary/"
UNIT=[AS]+[AS+s+"/" for s in ("modes-of-convergence-review","consistency-of-mle-idea","asymptotic-normality-of-mle","slutsky-theorem-and-continuous-mapping","delta-method")]
FIXED=[RB+s+"/" for s in ("independence-and-dependence","heteroscedasticity-variance-issues","checking-normality-what-and-why","outliers-and-influence","robust-alternatives-nonparametric","sensitivity-analysis-and-specification")]

def page(route):
    d=ROOT/route.strip("/")
    if route=="/foundations/statistical-thinking-vs-deterministic-thinking/":d=ROOT/"foundations/statistical-thinking"   # the folder differs from the address
    return next(p for p in (d/"index.md",d/"index.html") if p.is_file()).read_text(encoding="utf-8")
def text(t):
    t=re.sub(r"^---.*?^---","",t,count=1,flags=re.S|re.M);t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}"," ",t,flags=re.S)
    return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
def front(t,k):return re.search(r'^%s: "?(.*?)"?$'%k,t,re.M)[1]
def balanced(case,t,u):
    t=re.sub(r"<script.*?</script>|<style.*?</style>","",t,flags=re.S)
    for tag in ("div","p","ul","ol","li","table","tr","td","th","a","span","section","details","label","dl","dt","dd","strong"):case.assertEqual(len(re.findall(r"<%s[\s>]"%tag,t)),t.count("</%s>"%tag),(u,tag))
nums=lambda t:sorted(x.rstrip(".,") for x in re.findall(r"\d[\d,]*\.?\d*",re.sub(r"[₀-₉]","",text(t))))

class Robustness(unittest.TestCase):
    def test_wrong_statements_are_gone(self):
        for u,bad,good in ((FIXED[0],("does not change what we expect about the other","does not directly determine","Effective sample size decreases","move in opposite directions"),("an effective sample size of about 296","An unchanged mean is not enough","negative dependence can increase it")),
            (FIXED[1],("do not always bias",),("alone do not bias sample means or least-squares regression coefficients",)),
            (FIXED[2],("Residuals (errors)","Residuals within groups"),("Lilliefors correction","The errors, not the outcome or the predictors")),
            (FIXED[3],("located far beyond the whiskers",),("cannot exceed (n − 1)/√n","z = 1.788")),
            (FIXED[4],("skewness, unequal variances, or other",),("Rank tests do not repair unequal variances","13.3%")),
            (FIXED[5],(),("the models answer different questions",))):
            t=text(page(u));[self.assertNotIn(x,t,u) for x in bad];[self.assertIn(x,t,u) for x in good]
        for u,bad,good in ((FIXED[0],("لا تغيّر توقعنا للأخرى","ينخفض حجم العيّنة الفعّال","اتجاهين متعاكسين"),("نحو 296","والاعتماد السالب قد يزيده")),(FIXED[1],("لا تؤدي التباينات غير المتساوية دائمًا",),("لا تسبب التباينات غير المتساوية وحدها تحيّزًا",)),
            (FIXED[2],("البواقي داخل المجموعات",),("الأخطاء، لا المتغير التابع",)),(FIXED[3],("الواقعة بعيدًا خارج",),("من أقرب ربيع",)),(FIXED[4],("أو تباينات غير متساوية",),("13.3%",)),(FIXED[5],(),("فالنموذجان يجيبان عن سؤالين مختلفين",))):
            t=text(page("/ar"+u));[self.assertNotIn(x,t,u) for x in bad];[self.assertIn(x,t,u) for x in good]
        for u in FIXED:
            for p in ("","/ar"):balanced(self,page(p+u),p+u);self.assertNotIn("[[",page(p+u))
    def test_numbers(self):
        neff=lambda n,r:n/(1+2*sum((1-k/n)*r**k for k in range(1,n)));self.assertEqual((round(neff(100,-.5)),f"{neff(100,.5):.1f}"),(296,"33.8"))
        x=[-1,0,1];self.assertEqual(sum(a*a**2 for a in x),0)  # X and X^2 are uncorrelated
        v=[5,6,7,8,100];self.assertEqual((f"{(100-mean(v))/stdev(v):.3f}",f"{4/math.sqrt(5):.3f}"),("1.788","1.789"))
    def test_rank_table(self):
        want=[["40, 10","1, 1","4.8%","5.2%"],["40, 10","1, 3","13.3%","5.1%"],["10, 40","1, 3","0.9%","5.0%"]]
        for p in ("","/ar"):
            t=page(p+FIXED[4]);b=t[t.index("13.3%")-900:t.index("0.9%")+200];r=[[re.sub("<[^>]+>","",c) for c in re.findall(r"<td>(.*?)</td>",x)] for x in re.findall(r"<tr>(.*?)</tr>",b)];self.assertEqual([x for x in r if len(x)==4],want)
        # Independent check of the direction: large-sample variance of the Mann-Whitney U over its null variance (normal, equal means).
        def ratio(n1,n2,s1,s2,steps=4000):
            N=NormalDist();g=lambda a,b:sum(N.cdf(a/b*N.inv_cdf((i+.5)/steps))**2 for i in range(steps))/steps-.25
            return ((n2-1)*g(s1,s2)+(n1-1)*g(s2,s1)+.25)*12/(n1+n2+1)
        for a,want in (((40,10,1,1),4.8),((40,10,1,3),13.3),((10,40,1,3),.9)):
            size=200*NormalDist().cdf(-1.959964/math.sqrt(ratio(*a)));self.assertLess(abs(size-want),1.6,(a,size))

class Guide(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rows=[r for r in csv.DictReader((ROOT/GD.strip("/")/"study-habits-clean.csv").read_text(encoding="utf-8").splitlines())];cls.rows=rows
        cls.g={m:[int(r["score"]) for r in rows if r["mode"]==m and r["score"] not in ("","NA")] for m in ("campus","online")}
    def test_results(self):
        a,b=self.g["campus"],self.g["online"];self.assertEqual((len(self.rows),len(a),len(b),min(a),max(a),min(b),max(b)),(20,9,10,65,90,55,83))
        va,vb=stdev(a)**2/9,stdev(b)**2/10;d=mean(a)-mean(b);se=math.sqrt(va+vb);df=(va+vb)**2/(va**2/8+vb**2/9);self.assertEqual((f"{d:.1f}",f"{d/se:.4f}",f"{df:.3f}"),("8.8","2.2708","16.990"))
        c=2.109984;self.assertEqual((f"{d-c*se:.2f}",f"{d+c*se:.1f}"),("0.62","17.0"));sp=math.sqrt((8*stdev(a)**2+9*stdev(b)**2)/17);self.assertEqual((f"{sp:.2f}",f"{d/sp:.2f}",f"{d/sp*(1-3/(4*19-9)):.2f}"),("8.50","1.04","0.99"))
        t=d/sp/math.sqrt(1/9+1/10);self.assertEqual(f"{t:.2f}","2.25");self.assertEqual([f"{d+s*2.109816*sp*math.sqrt(1/9+1/10):.1f}" for s in (-1,1)],["0.6","17.0"])
        self.assertEqual((f"{stdev(a):.1f}",f"{stdev(b):.1f}"),("7.9","9.0"));self.assertEqual(sum(65<=x<=83 for x in a+b),13)
    def test_clean_file_is_the_result_of_guide_1(self):
        seen,out=set(),[]
        for r in csv.DictReader((ROOT/"software/import-to-description/study-habits.csv").read_text(encoding="utf-8").splitlines()):
            k=(r["id"],r["mode"].strip().lower(),"" if r["hours"]=="-99" else r["hours"],r["score"])
            if k not in seen:seen.add(k);out.append(k)
        self.assertEqual(out,[(r["id"],r["mode"],r["hours"].replace("NA",""),r["score"].replace("NA","")) for r in self.rows])
    def test_pages(self):
        en,ar=page(GD),page("/ar"+GD);pre=lambda t:re.findall(r"<pre.*?</pre>",t,re.S);self.assertEqual(pre(en),pre(ar));self.assertEqual(len(pre(en)),20)
        for cls,f in (("r","compare-two-groups.R"),("python","compare-two-groups.py")):
            src=(ROOT/GD.strip("/")/f).read_text(encoding="utf-8")
            for b in re.findall(r'<pre class="%s" tabindex="0"><code>(.*?)</code></pre>'%cls,en,re.S):self.assertIn(html.unescape(b),src)
        for t,u in ((en,GD),(ar,"/ar"+GD)):
            balanced(self,t,u);self.assertTrue(70<=len(front(t,"description"))<=200)
            for x in ("t(16.99) = 2.27","p = 0.036","equal_var=False"):self.assertIn(x,text(t))
        strip=lambda t:re.sub(r"<pre.*?</pre>","",t,flags=re.S);self.assertEqual(nums(strip(en)),nums(strip(ar)))
        for tag in ("h2","p","li","tr","td","th","details","circle","line"):self.assertEqual(en.count("<"+tag),ar.count("<"+tag),tag)
        ys=[round(50+(220-float(y))/4.5) for y in re.findall(r'<circle cx="\d+" cy="([\d.]+)"',en)];self.assertEqual(ys,sorted(self.g["campus"])+sorted(self.g["online"]))
        self.assertNotIn("<code>",re.sub(r"<pre.*?</pre>","",ar,flags=re.S))
        self.assertEqual(page("/software/").count('href="%s"'%GD),2);self.assertEqual(page("/ar/").count('href="/ar%s"'%GD),1)

class Summary(unittest.TestCase):
    Z=NormalDist().inv_cdf(.975)
    def test_examples(self):
        def ci(e,c,s,k=2):return [f"{e:.{k}f}",f"{c*s:.{k}f}",f"{e-c*s:.{k}f}",f"{e+c*s:.{k}f}"]
        z=self.Z;self.assertEqual(ci(50,z,12/6)[1:],["3.92","46.08","53.92"]);self.assertEqual(ci(80,2.063899,15/5)[1:],["6.19","73.81","86.19"]);self.assertEqual(ci(-4.5,2.030108,8/6)[1:],["2.71","-7.21","-1.79"])
        a,b=100/40,144/35;self.assertEqual(ci(6,1.996298,math.sqrt(a+b))[1:],["5.13","0.87","11.13"]);self.assertEqual(f"{(a+b)**2/(a*a/39+b*b/34):.1f}","66.5")
        self.assertEqual(ci(.62,z,math.sqrt(.62*.38/500),3)[1:],["0.043","0.577","0.663"]);self.assertEqual(ci(.1,z,math.sqrt(.4*.6/600+.3*.7/600),3)[1:],["0.054","0.046","0.154"])
        def wilson(x,n):p=x/n;d=1+z*z/n;m=(p+z*z/2/n)/d;h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d;return m-h,m+h
        self.assertEqual([f"{v:.3f}" for v in wilson(310,500)],["0.577","0.661"]);(l1,u1),(l2,u2)=wilson(240,600),wilson(180,600)
        self.assertEqual([f"{.1-math.hypot(.4-l1,u2-.3):.3f}",f"{.1+math.hypot(u1-.4,.3-l2):.3f}"],["0.046","0.153"]);self.assertEqual(round(100*(NormalDist().inv_cdf(.995)/z-1)),31)
        t=text(page(SM))
        for x in ("46.08 to 53.92","73.81 to 86.19","−7.21 to −1.79","0.87 to 11.13","0.577 to 0.663. Wilson: 0.577 to 0.661","0.046 to 0.154. Newcombe: 0.046 to 0.153","31% wider"):self.assertIn(x,t)
    def test_critical_values(self):
        def tcdf(x,df,n=4000):  # Simpson's rule on the t density
            c=math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi);h=x/n;f=lambda u:c*(1+u*u/df)**(-(df+1)/2);return .5+h/3*(f(0)+f(x)+4*sum(f((2*i+1)*h) for i in range(n//2))+2*sum(f(2*i*h) for i in range(1,n//2)))
        for p in ("","/ar"):
            t=re.sub("<span[^>]*>|</span>","",page(p+SM));rows=re.findall(r'<tr><th scope="row">([^<]*)</th><td>([\d.]+)</td><td>([\d.]+)</td><td>([\d.]+)</td></tr>',t);self.assertEqual(len(rows),6)
            for name,*v in rows:
                for q,x in zip((.95,.975,.995),map(float,v)):
                    f=NormalDist().cdf if name=="z" else (lambda u:tcdf(u,int(name.split("=")[1])));self.assertLess(f(x-.0006),q,(name,x));self.assertGreater(f(x+.0006),q,(name,x))
    def test_parity_and_links(self):
        en,ar=page(SM),page("/ar"+SM);self.assertEqual(nums(en),nums(ar));tex=lambda t:re.findall(r"\\\[(.*?)\\\]",t,re.S);self.assertEqual(tex(en),tex(ar));self.assertEqual(len(tex(en)),7)
        for t,u in ((en,SM),(ar,"/ar"+SM)):
            balanced(self,t,u);self.assertTrue(70<=len(front(t,"description"))<=200)
            for h in re.findall(r'href="(/[^"#]+/)"',t):self.assertTrue(any((ROOT/h.strip("/")/f).is_file() for f in ("index.md","index.html")),h)
        for p in ("","/ar"):self.assertIn('href="%s%s"'%(p,SM),page(p+CI))

class Arabic(unittest.TestCase):
    def main(self,t):
        t=re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->|\{%.*?%\}","",t,flags=re.S);m=re.search(r'<div id="continue-reading',t);depth=0
        if m:
            for x in re.finditer(r"<div\b|</div>",t[m.start():]):
                depth+=1 if x[0]!="</div>" else -1
                if not depth:t=t[:m.start()]+t[m.start()+x.end():];break
        return re.sub(r'<p><a href="[^"]*" (?:lang="ar"|lang="en")[^>]*>[^<]*</a></p>',"",t[t.index("<section"):])
    def test_structure_numbers_and_formulas(self):
        for u in UNIT:
            en,raw=self.main(page(u)),page("/ar"+u);ar=self.main(raw);balanced(self,raw,"/ar"+u)
            for tag in ("h1","h2","h3","p","li","tr","th","td","option","input","button","label","svg","dt","dd"):self.assertEqual(len(re.findall("<%s[ >]"%tag,en)),len(re.findall("<%s[ >]"%tag,ar)),(u,tag))
            self.assertEqual(nums(en),nums(ar),u);tex=lambda t:sorted(re.sub(r"\s","",x) for g in re.findall(r"\\\[(.*?)\\\]|\\\((.*?)\\\)",t,re.S) for x in g if x);self.assertEqual(tex(en),tex(ar),u)
            self.assertNotRegex("".join(tex(raw)),"[\u0600-\u06ff]")
            for bad in ("localStorage","[[","[~","عبارة عن"):self.assertNotIn(bad,raw)
            self.assertEqual(raw.count('lang="ar" dir="rtl"'),0,u);bare=re.sub(r'<span dir="ltr".*?</span>|<select id="esa-modes-rule" dir="ltr".*?</select>|\\\[.*?\\\]|\\\(.*?\\\)|<script.*?</script>|<style.*?</style>',"",raw,flags=re.S);self.assertNotRegex(bare,r"(?<![\w/])1/[nmθλ]|√")  # "1/n" is shown as "n/1" in right-to-left text
            self.assertFalse(re.findall(r'aria-label="[^"\u0600-\u06ff]*"',raw),u)
    def test_pairs_and_links(self):
        index=page("/ar/")
        for u in UNIT:
            en,ar=page(u),page("/ar"+u);self.assertEqual(front(ar,"translation_pair"),front(en,"translation_pair"));self.assertIn((front(en,"translation_pair"),u,"/ar"+u),pairs(ROOT));self.assertEqual((front(ar,"lang"),front(ar,"permalink")),("ar","/ar"+u))
            self.assertTrue(70<=len(front(ar,"description"))<=200,u);self.assertEqual(index.count('href="/ar%s"'%u),1,u);self.assertIn('href="/ar%s" lang="ar" dir="rtl">'%u,en)
            for h,rest in re.findall(r'href="(/(?!ar/)[^"]*/)"([^>]*)>',ar):
                if h!=u:self.assertIn('lang="en" dir="ltr"',rest,(u,h));self.assertFalse((ROOT/"ar"/h.strip("/")/"index.md").is_file(),(u,h))
        order=[index.index('href="/ar%s"'%u) for u in UNIT];self.assertEqual(order,sorted(order))
        for p in (ROOT/"ar").rglob("index.md"):
            t=p.read_text(encoding="utf-8")
            for h in re.findall(r'<a [^>]*href="(%s[^"]*)"[^>]*>(?!English version)'%AS,t):self.fail((p,h))
    def test_delta_lab_messages(self):
        js=(ROOT/"js/delta-method-normal-explorer.js").read_text(encoding="utf-8");self.assertIn('dataset.locale==="ar"',js)
        for k in ("invalid","zero","note"):self.assertEqual(len(re.findall(r"^    %s:"%k,js,re.M)),2,k)
        subprocess.run(["node","--check",str(ROOT/"js/delta-method-normal-explorer.js")],check=True)

class Layout(unittest.TestCase):
    def test_language_links_come_from_the_data_file(self):
        raw=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");self.assertNotIn("page.translation_pair ==",raw);self.assertEqual(raw.count('hreflang="'),3)
        rows=pairs(ROOT);data=(ROOT/"_data/translations.yml").read_text(encoding="utf-8");self.assertEqual(len(rows),data.count("- id: "));self.assertEqual(len({r[0] for r in rows}),len(rows))
        at={}  # by permalink, because one folder name differs from its address
        for f in {*ROOT.rglob("index.*"),*(ROOT/"learning-paths").glob("*.md")}:
            s=f.read_text(encoding="utf-8");m=re.match(r"---\n(.*?)\n---",s,re.S)
            if m and "translation_pair:" in m[1]:at[re.search(r"^permalink: (\S+)",m[1],re.M)[1]]=re.search(r"^translation_pair: (\S+)",m[1],re.M)[1]
        for i,en,ar in rows:self.assertEqual(ar,"/ar"+en,i);self.assertEqual((at[en],at[ar]),(i,i))
        self.assertEqual(len(at),2*len(rows))
        self.assertEqual(layout_text(ROOT).count("page.translation_pair =="),len(rows))
    def test_sharing_image(self):
        raw=(ROOT/"_layouts/default.html").read_text(encoding="utf-8");self.assertIn('property="og:image" content="{{ site.url }}/images/brand/social-card.png"',raw);b=(ROOT/"images/brand/social-card.png").read_bytes()
        self.assertEqual((int.from_bytes(b[16:20],"big"),int.from_bytes(b[20:24],"big")),(1200,630));self.assertIn('{% include schema-breadcrumb.html %}',raw);self.assertLess(len(b),200000)

if __name__=="__main__":unittest.main()
