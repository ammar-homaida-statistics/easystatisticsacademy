"""Batch #160: corrected Mathematical Statistics lessons, Arabic regression Lessons 2.10 to 2.12 with their labs, Lesson 5.1 with the ridge
lab, Module 5 page, new glossary terms and the related-lessons block in two more sections; at 320 and 375 px."""
import argparse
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
MS="/mathematical-statistics/";M2="/courses/regression/module-2/";M5="/courses/regression/module-5/";L51=M5+"ridge-regression/"
LESSONS=[M2+s+"/" for s in ("interaction-terms","polynomial-terms-model-specification","case-study")]
CHANGED=[MS+s+"/" for s in ("alternative-estimation-methods/estimating-equations-preview","asymptotic-theory/asymptotic-normality-of-mle","fisher-information-and-efficiency/information-and-mle-connection-preview","likelihood-and-log-likelihood/probability-vs-likelihood","estimator-properties/efficiency-and-comparing-estimators","asymptotic-theory/delta-method")]
# Pages with long titles in the related-lessons block.
RELATED=["/modeling/assumptions/violations/","/modeling/assumptions/why-assumptions/","/modeling/extensions/link-functions/","/modeling/model-fit-comparison/train-vs-test/","/modeling/simple-linear-regression/least-squares/",MS+"alternative-estimation-methods/robustness-preview/",MS+"statistical-models/parameter-space-and-identifiability/"]
BOTH=CHANGED+LESSONS+RELATED+["/glossary/",M2,"/courses/regression/"]
OTHER=[L51,M5,"/courses/","/","/ar/","/courses/regression/module-3/multicollinearity/","/courses/regression/module-4/validation-on-new-data/","/ar"+M2+"categorical-predictors/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser160(unittest.TestCase):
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
        for u,want in ((CHANGED[0],"Take the expectation first, then the derivative."),("/ar"+CHANGED[0],"خذ التوقع أولًا ثم المشتقة."),(CHANGED[1],"needed for both points"),(CHANGED[2],"covers p in only 63.3% of samples"),("/ar"+CHANGED[2],"63.3%"),(CHANGED[3],"its total has no limit"),(CHANGED[4],"Smaller variance means greater precision."),(CHANGED[5],"four times the variance"),("/ar"+CHANGED[5],"أربعة أمثال تباين")):
            self.visit(u);self.assertIn(want," ".join(self.page.locator("main").inner_text().split()),u)
    def test_arabic_lessons(self):
        q=self.page
        for u,n in zip(LESSONS,(130,150,45)):
            self.visit(u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="/ar%s"]'%u).count(),1)
            self.visit("/ar"+u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="%s"]'%u).count(),1);self.assertGreater(q.locator("main mjx-container").count(),n,u);self.assertEqual(q.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
            self.assertTrue(all(d=="ltr" for d in q.locator("main mjx-container").evaluate_all("e=>e.map(x=>getComputedStyle(x).direction)")),u);self.assertNotIn("\\(",q.locator("main").inner_text())
            for img in q.locator("main img").evaluate_all("e=>e.map(x=>x.getAttribute('src'))"):self.assertEqual(self.ctx.request.get(self.origin+img).status,200,img)
            q.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})");self.assertTrue(q.locator('main [style*="white-space:nowrap"]').evaluate_all("e=>e.every(x=>x.getBoundingClientRect().width<=300)"))
    def test_two_labs_in_arabic(self):
        q=self.page;cells=lambda s:q.locator(s+" td").all_inner_texts();got={}
        for p in ("","/ar"):
            self.visit(p+LESSONS[0]);a=cells("#esa-refc-table");q.locator("#esa-refc-ref").select_option("Japan");q.locator("#esa-refc-light").click();b=cells("#esa-refc-table");t=q.locator("#esa-refc-lab").inner_text();q.locator("#esa-refc-center").fill("9");bad=q.locator("#esa-refc-status").inner_text();self.assertEqual(q.locator("#esa-refc-table > *, #esa-refc-chart > *").count(),0)
            self.visit(p+LESSONS[1]);c=[x for i,x in enumerate(cells("#esa-poly-table")) if i!=5];q.locator("#esa-poly-edge").click();q.locator("#esa-poly-five").click();d=[x for i,x in enumerate(cells("#esa-poly-table")) if i!=5];u=q.locator("#esa-poly-lab").inner_text();q.locator("#esa-poly-hp").fill("5");bad+=q.locator("#esa-poly-status").inner_text();got[p]=(a,b,c,d);texts=(t,u,bad)
        self.assertEqual(got[""],got["/ar"]);self.assertEqual(got[""][0][9:12],["11.11","3.57","0.002"]);self.assertEqual(got[""][3][4],"58.0")
        for x in texts:self.assertNotRegex(re.sub(r"SSE|AIC|Auto MPG|Quinlan|\(1993\), CC BY 4\.0","",x),r"[A-Za-z]{3,}")
        self.assertIn("أدخل مركزًا",texts[2]);self.assertIn("أدخل درجة",texts[2])
    def test_ridge_lab(self):
        q=self.page;self.visit(L51);st=q.locator("#esa-rchoice-status");cells=lambda:q.locator("#esa-rchoice-table td").all_inner_texts()
        c=cells();self.assertEqual((c[1],c[3],c[4],c[5]),("40.22","13.41","0.313","9.90"));self.assertTrue(17<float(c[7])<19);expect(st).to_contain_text("Every k up to 0.625 is better");self.assertEqual(q.locator("#esa-rchoice-chart polyline").count(),3);self.fit(320)
        q.locator("#esa-rchoice-where").select_option("weak");q.locator("#esa-rchoice-g").fill("20");q.locator("#esa-rchoice-g").press("Tab");self.assertEqual(cells()[3],"110");q.locator("#esa-rchoice-p").fill("2");q.locator("#esa-rchoice-p").press("Tab");c=cells();self.assertEqual(c[1],"10.53");self.assertGreater(float(c[7]),float(c[1]))
        q.locator("#esa-rchoice-rho").fill("1");q.locator("#esa-rchoice-rho").press("Tab");expect(st).to_contain_text("Enter 2 to 10 predictors");self.assertEqual(q.locator("#esa-rchoice-table > *, #esa-rchoice-chart > *").count(),0);q.locator("#esa-rchoice-reset").click();self.assertEqual(cells()[1],"40.22");first=cells()[7];q.locator("#esa-rchoice-new").click();self.assertNotEqual(cells()[7],first)
    def test_ridge_lesson(self):
        q=self.page;self.visit(L51);self.assertGreater(q.locator("main mjx-container").count(),100);self.assertNotIn("\\(",q.locator("main").inner_text())
        for u in ("/images/courses/regression/lesson-5-1-fig1.png","/courses/regression/code/lesson-5-1.py","/courses/regression/code/lesson-5-1.R"):self.assertEqual(self.ctx.request.get(self.origin+u).status,200,u)
        self.visit(M5);q.locator("main").get_by_role("link",name="Open lesson").click();q.wait_for_load_state();expect(q.locator("main h1")).to_contain_text("Ridge Regression")
    def test_glossary_and_related(self):
        q=self.page
        for p,word,title in (("","breakdown","Related lessons in other sections"),("/ar","نقطة الانهيار","دروس مرتبطة في أقسام أخرى")):
            self.visit(p+"/glossary/");q.locator("#esa-gloss input").first.fill(word);expect(q.locator("#breakdown-point")).to_be_visible();self.assertLess(q.locator("#esa-gloss dl > div:visible").count(),4)
            for u in RELATED:
                self.visit(p+u);n=q.get_by_role("navigation",name=title);expect(n).to_be_visible();expect(n.get_by_role("link")).to_have_count(2);x=n.get_by_role("link").all_inner_texts();self.assertNotEqual(x[0],x[1])

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
