"""Batch #156: corrected Power and Probability lessons, tree lab, Arabic regression Lessons 1.7 to 1.9, software guide 6, Probability summary,
table captions; at 320 and 375 px."""
import argparse
import threading
import unittest
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ap=argparse.ArgumentParser()
ap.add_argument("--site",type=Path,default=Path("_site"))
args,_=ap.parse_known_args()
PW="/inference/power-sample-size/";SD="/probability/sampling-distributions/";M1="/courses/regression/module-1/";G6="/software/multiple-linear-regression/";PS="/probability/summary/";TREE="/probability/conditional/tree-diagrams/"
FIXED=[PW+"sample-size-for-mean/",PW+"sample-size-for-proportion/",SD+"t-distribution-and-t-test/",SD+"z-statistic-and-ci/",SD+"f-distribution-and-anova-preview/","/probability/lln-clt/inference-bridge/",TREE]
COURSE=[M1+s+"/" for s in ("inference","confidence-and-prediction-intervals","case-study")]
CAPTIONS=["/inference/classical-tests/one-way-anova-f-test/","/inference/classical-tests/chi-square-homogeneity-test/","/inference/foundations/point-vs-interval-estimation/","/inference/hypothesis-testing/type1-type2-errors/","/inference/hypothesis-testing/one-sided-vs-two-sided/","/inference/interpretation-reporting/multiple-testing-and-false-positives/",PW+"power-curve-and-tradeoffs/","/inference/confidence-intervals/critical-values-z-and-t/"]
BOTH=FIXED+COURSE+CAPTIONS+[G6,PS,"/software/","/software/compare-several-groups/","/probability/","/courses/regression/",M1]
OTHER=["/courses/","/learning-paths/","/ar/","/ar/modeling/simple-linear-regression/prediction/","/ar"+M1+"goodness-of-fit/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser156(unittest.TestCase):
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
        for u,want in ((FIXED[0],"the power is only 53%"),(FIXED[1],"163,095 from a baseline of 1%"),(FIXED[2],"A large t does not mean a large difference"),(FIXED[3],"not the size of the difference"),(FIXED[4],"p = 0.079 with 2 and 6"),(FIXED[5],"does not repair a biased one"),("/ar"+FIXED[0],"لعيّنة واحدة أو للأزواج فقط."),("/ar"+FIXED[2],"لا تعني قيمة t الكبيرة فرقًا كبيرًا"),("/ar"+FIXED[5],"لا تصلح عيّنة متحيزة")):
            self.visit(u);self.assertIn(want," ".join(self.page.locator("main").inner_text().split()))
    def test_tree(self):
        q=self.page
        for p in ("","/ar"):
            self.visit(p+TREE);self.assertNotIn("\\[",q.locator("main").inner_text());self.assertGreaterEqual(q.locator("main mjx-container").count(),2 if not p else 4)
            expect(q.locator("#esa-tree-bayes")).to_have_text("0.7714");q.locator("#esa-tree-study").evaluate("e=>{e.value='0.5';e.dispatchEvent(new Event('input',{bubbles:true}))}");expect(q.locator("#esa-tree-total-pass")).to_have_text("0.6500");self.fit(320)
            q.locator("#esa-tree-reset").click();expect(q.locator("#esa-tree-total-pass")).to_have_text("0.7000")
    def test_arabic_lessons(self):
        q=self.page
        for u in COURSE:
            self.visit(u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="/ar%s"]'%u).count(),1);self.assertEqual(q.locator('main a[href="/ar%s"]'%u).count(),1)
            self.visit("/ar"+u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="%s"]'%u).count(),1);self.assertGreater(q.locator("main mjx-container").count(),20,u);self.assertEqual(q.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
            self.assertTrue(all(d=="ltr" for d in q.locator("main mjx-container").evaluate_all("e=>e.map(x=>getComputedStyle(x).direction)")),u)
            for img in q.locator("main img").evaluate_all("e=>e.map(x=>x.getAttribute('src'))"):self.assertEqual(self.ctx.request.get(self.origin+img).status,200,img)
            self.assertTrue(q.locator('main [style*="white-space:nowrap"]').evaluate_all("e=>e.every(x=>x.scrollWidth<=300)"))
    def test_guide(self):
        q=self.page
        for p in ("","/ar"):
            self.visit(p+G6);self.assertEqual(q.locator("main .clab-tabs [role=tab]").count(),12);q.locator("main .clab-tabs [role=tab]").nth(1).click();expect(q.locator('main .clab-tabs [data-lang="py"] pre').first).to_be_visible();self.assertEqual(q.locator("main svg circle").count(),78);self.fit(320)
            for h in q.locator("main a[download]").evaluate_all("e=>e.map(x=>x.getAttribute('href'))"):self.assertEqual(self.ctx.request.get(self.origin+h).status,200,h)
    def test_summary(self):
        q=self.page
        for p in ("","/ar"):
            self.visit(p+PS);self.assertEqual(q.locator("main mjx-container").count(),6);self.assertEqual(q.locator(".esa-pb-cards .card").count(),6);expect(q.locator("#esa-print-summary")).to_be_visible();self.assertEqual(q.locator("main table caption").count(),2)
        ctx=self.browser.new_context(java_script_enabled=False);n=ctx.new_page();n.goto(self.origin+PS);expect(n.locator("#esa-print-summary")).to_be_hidden();ctx.close()
    def test_captions(self):
        for u in CAPTIONS:
            for p in ("","/ar"):
                self.visit(p+u);self.assertTrue(self.page.locator("main table").evaluate_all("e=>e.length>0&&e.every(t=>(t.caption&&t.caption.textContent.trim())||t.getAttribute('aria-label'))"),p+u)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
