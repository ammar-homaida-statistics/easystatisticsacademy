"""Batch #155: corrected Inference lessons, Arabic regression Lessons 1.4 to 1.6, debugging exercises, self-checks for two Probability blocks,
structured data; at 320 and 375 px."""
import argparse
import json
import re
import threading
import unittest
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ap=argparse.ArgumentParser()
ap.add_argument("--site",type=Path,default=Path("_site"))
args,_=ap.parse_known_args()
CT="/inference/classical-tests/";IR="/inference/interpretation-reporting/";M1="/courses/regression/module-1/";CL="/code-lab/intermediate/"
FIXED=[CT+s+"/" for s in ("one-way-anova-f-test","post-hoc-tests-and-multiple-comparisons-preview")]+[IR+s+"/" for s in ("p-values-what-they-mean","interpreting-confidence-intervals","interpreting-effect-sizes")]+["/inference/power-sample-size/software-and-power-analysis/"]
COURSE=[M1+s+"/" for s in ("ols-properties","interpreting-coefficients","goodness-of-fit")]
DEBUG=[CL+"debugging/"+s+"/" for s in ("reading-errors","silent-errors","minimal-example")]
QUIZ={"/probability/distributions/":("esa-dist-check","bcacba"),"/probability/lln-clt/":("esa-lln-check","cabcab")}
BOTH=FIXED+COURSE+DEBUG+list(QUIZ)+[CL,"/code-lab/","/glossary/","/courses/regression/",M1]
OTHER=["/courses/","/courses/regression/module-2/","/courses/regression/module-3/","/courses/regression/module-4/","/","/ar/",CL+"linear-algebra/centring-and-scaling/","/ar"+CL+"linear-algebra/centring-and-scaling/","/ar"+M1+"ordinary-least-squares/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser155(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server=ThreadingHTTPServer(("127.0.0.1",0),partial(Quiet,directory=str(args.site.resolve())))
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True);cls.thread.start()
        cls.origin="http://127.0.0.1:"+str(cls.server.server_port)
        cls.pw=sync_playwright().start()
        cls.browser=cls.pw.chromium.launch(headless=True)
    @classmethod
    def tearDownClass(cls):
        cls.browser.close();cls.pw.stop();cls.server.shutdown();cls.server.server_close();cls.thread.join()
    def setUp(self):
        self.ctx=self.browser.new_context(viewport={"width":320,"height":820})
        self.ctx.route("https://**",lambda route:route.fulfill(status=200,body=""))
        self.page=self.ctx.new_page();self.errors=[]
        self.page.on("pageerror",lambda e:self.errors.append(str(e)))
    def tearDown(self):
        self.assertFalse(self.errors,self.errors)
        self.ctx.close()
    def visit(self,route):
        self.page.goto(self.origin+route,wait_until="networkidle")
        self.page.evaluate("async()=>{if(window.MathJax&&window.MathJax.startup)await window.MathJax.startup.promise}")
    def fit(self,width):
        """The main column and the page are not wider than the screen. A failure names the elements outside."""
        r=self.page.locator("main").evaluate("""(m,w)=>({left:m.getBoundingClientRect().left,right:m.getBoundingClientRect().right,extra:m.scrollWidth-m.clientWidth,doc:document.documentElement.scrollWidth,
            wide:[...m.querySelectorAll('*')].filter(e=>{const b=e.getBoundingClientRect();return b.right>w+1||b.left<-1}).slice(0,12).map(e=>e.tagName+'.'+String(e.className.baseVal??e.className).slice(0,30)+' '+Math.round(e.getBoundingClientRect().left)+' '+Math.round(e.getBoundingClientRect().right)+' '+(e.textContent||'').trim().slice(0,40))})""",width)
        self.assertGreaterEqual(r["left"],-2,r);self.assertLessEqual(r["right"],width+2,r);self.assertLessEqual(r["extra"],2,r);self.assertLessEqual(r["doc"],width+1,r)
    def check(self,route):
        self.page.set_viewport_size({"width":320,"height":820});self.visit(route)
        self.page.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})")
        expect(self.page.locator("main h1")).to_be_visible();self.assertEqual(self.page.locator("main mjx-merror").count(),0)
        for width in (320,375):self.page.set_viewport_size({"width":width,"height":820});self.fit(width)
    def test_pages_fit(self):
        for u in BOTH:
            for p in ("","/ar"):
                with self.subTest(route=p+u):
                    self.check(p+u);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar" if p else "en")
                    if p:expect(root).to_have_attribute("dir","rtl")
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_corrected_sentences(self):
        for u,want in ((FIXED[0],"No fixed value of F counts as large"),(FIXED[1],"When the Variances Differ: Games–Howell"),(FIXED[2],"all other assumptions of the test"),(FIXED[3],"Trial A: (0.1, 0.4) mmHg"),(FIXED[4],"weak linear relationship"),(FIXED[5],"A small pilot study is a weak source"),("/ar"+FIXED[1],"عندما تختلف التباينات: غيمز–هاول"),("/ar"+FIXED[3],"لا تقول شيئًا عن التحيز"),("/ar"+FIXED[5],"الدراسة الاستطلاعية الصغيرة مصدر ضعيف")):
            self.visit(u);self.assertIn(want," ".join(self.page.locator("main").inner_text().split()))
        for p in ("","/ar"):self.visit(p+FIXED[1]);self.assertEqual(self.page.locator("main mjx-merror").count(),0);self.assertGreater(self.page.locator("main mjx-container").count(),6)
    def test_arabic_lessons(self):
        q=self.page
        for u in COURSE:
            self.visit(u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="/ar%s"]'%u).count(),1);self.assertEqual(q.locator('main a[href="/ar%s"]'%u).count(),1)
            self.visit("/ar"+u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="%s"]'%u).count(),1);self.assertGreater(q.locator("main mjx-container").count(),60,u);self.assertEqual(q.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
            self.assertTrue(all(d=="ltr" for d in q.locator("main mjx-container").evaluate_all("e=>e.map(x=>getComputedStyle(x).direction)")),u)
            for img in q.locator("main img").evaluate_all("e=>e.map(x=>x.getAttribute('src'))"):self.assertEqual(self.ctx.request.get(self.origin+img).status,200,img)
            self.assertTrue(q.locator('main [style*="white-space:nowrap"]').evaluate_all("e=>e.every(x=>x.scrollWidth<=300)"))
    def test_exercises(self):
        q=self.page
        for u in DEBUG:
            for p in ("","/ar"):
                self.visit(p+u);self.assertEqual(q.locator("main .clab-tabs [role=tab]").count(),6);q.locator("main .clab-solution > summary").click();q.locator("main .clab-solution [role=tab]").nth(0).click();expect(q.locator('main .clab-solution [data-lang="r"] pre').first).to_be_visible()
                q.locator("main .clab-solution [role=tab]").nth(1).click();expect(q.locator('main .clab-solution [data-lang="py"] pre').first).to_be_visible();self.fit(320)
    def test_self_checks(self):
        for u,(pid,ans) in QUIZ.items():
            for p,right,wrong,score in (("","Correct.","Not quite.","6 correct"),("/ar","صحيح.","ليس تمامًا.","6")):
                self.visit(p+u);f=self.page.locator("#%s fieldset"%pid);self.assertEqual(f.count(),6)
                for i,a in enumerate(ans):
                    q=f.nth(i);bad="abc".replace(a,"")[0];q.locator('input[value="%s"]'%bad).check();expect(q.locator(".esa-check-feedback")).to_contain_text(wrong)
                    q.locator('input[value="%s"]'%a).check();expect(q.locator(".esa-check-feedback")).to_contain_text(right);self.assertTrue(q.locator(".esa-check-feedback a").get_attribute("href").startswith(p+u))
                expect(self.page.locator("#%s .esa-check-score"%pid)).to_contain_text(score);self.fit(320)
                self.page.locator("#%s .esa-check-reset"%pid).click();self.assertEqual(self.page.locator("#%s input:checked"%pid).count(),0)
    def data(self,route):
        t=(args.site/route.strip("/")/"index.html").read_text(encoding="utf-8");return [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S)]
    def test_structured_data(self):
        for u,want in (("/courses/","Course overview"),)+tuple(("/courses/regression/module-%d/"%k,"Unit overview") for k in (1,2,3,4)):self.assertEqual([d["learningResourceType"] for d in self.data(u) if d["@type"]=="LearningResource"],[want],u)
        for p,lang in (("","en"),("/ar","ar")):
            c=[d for d in self.data(p+"/courses/regression/") if d["@type"]=="Course"];self.assertEqual(len(c),1);self.assertEqual((c[0]["inLanguage"],c[0]["url"],c[0]["provider"]["name"]),(lang,"https://easystatisticsacademy.com"+p+"/courses/regression/","EasyStatisticsAcademy"))
            g=[d for d in self.data(p+"/glossary/") if d["@type"]=="DefinedTermSet"];self.assertEqual(len(g),1);T=g[0]["hasDefinedTerm"];self.assertEqual(len(T),139);self.assertTrue(all(x["name"] and "<" not in x["name"] for x in T))
            self.visit(p+"/glossary/");self.assertEqual([x["url"].split("#")[1] for x in T],self.page.locator("#esa-gloss dl > div").evaluate_all("e=>e.map(x=>x.id)"))
        self.assertFalse([d for d in self.data(COURSE[0]) if d["@type"] in ("Course","DefinedTermSet")])

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
