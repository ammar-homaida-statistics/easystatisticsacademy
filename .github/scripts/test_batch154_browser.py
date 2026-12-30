"""Batch #154: corrected Confidence Intervals and Hypothesis Testing lessons, Arabic regression course, Lesson 4.3 with the degree lab,
glossary, script version of all page scripts; at 320 and 375 px."""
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
HT="/inference/hypothesis-testing/";CI="/inference/confidence-intervals/";RC="/courses/regression/";M1=RC+"module-1/";LAB=RC+"module-4/bias-variance-tradeoff/"
FIXED=[HT+s+"/" for s in ("practical-significance","ci-and-test-connection","what-is-a-hypothesis-test","null-and-alternative","test-statistic-standardization")]+[CI+s+"/" for s in ("ci-for-paired-mean-difference","ci-for-mean-sigma-unknown-t","common-mistakes-and-interpretation")]+["/inference/power-sample-size/effect-size-and-practical-importance/"]
COURSE=[RC,M1]+[M1+s+"/" for s in ("what-is-regression","correlation-vs-regression","ordinary-least-squares")]
BOTH=FIXED+COURSE+["/glossary/"]
OTHER=[LAB,RC+"module-4/",RC+"module-4/cross-validation/","/courses/","/","/ar/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser154(unittest.TestCase):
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
        for u,want in ((FIXED[0],"symptom score from 0 to 100"),(FIXED[2],"Bias or a wrong assumption"),(FIXED[4],"Chi-square and F statistics"),(FIXED[5],"regression to the mean"),(FIXED[6],"40% of samples"),(FIXED[7],"p = 0.006"),("/ar"+FIXED[2],"تحيز أو افتراض خاطئ"),("/ar"+FIXED[5],"88%"),("/ar"+FIXED[0],"دليلًا على وجود أثر")):
            self.visit(u);self.assertIn(want," ".join(self.page.locator("main").inner_text().split()))
    def test_arabic_course(self):
        for u in COURSE:
            self.visit("/ar"+u);q=self.page;self.assertGreaterEqual(q.locator('header [role="group"] a[href="%s"]'%u).count(),1);self.assertEqual(q.locator('main a[href="%s"]'%u).count(),1)
            self.visit(u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="/ar%s"]'%u).count(),1);self.assertEqual(q.locator('main a[href="/ar%s"]'%u).count(),1)
        for u in COURSE[2:]:
            self.visit("/ar"+u);n=q.locator("main mjx-container").count();self.assertGreater(n,60,u);self.assertEqual(q.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
            self.assertTrue(all(d=="ltr" for d in q.locator("main mjx-container").evaluate_all("e=>e.map(x=>getComputedStyle(x).direction)")),u)
            for img in q.locator("main img").evaluate_all("e=>e.map(x=>x.getAttribute('src'))"):self.assertEqual(self.ctx.request.get(self.origin+img).status,200,img)
            self.assertTrue(q.locator('main [style*="white-space:nowrap"]').evaluate_all("e=>e.every(x=>x.scrollWidth<=300)"))
    def test_lab(self):
        self.visit(LAB);q=self.page;st=q.locator("#esa-degree-status");rows=q.locator("#esa-degree-table tr");get=lambda i,c:rows.nth(i).locator("td").nth(c)
        expect(rows).to_have_count(9);expect(st).to_contain_text("squared bias 0.268, variance 0.067, sum 0.334");expect(rows.nth(3)).to_contain_text("(best)");expect(get(3,2)).to_have_text("0.140")
        self.assertEqual(q.locator("#esa-degree-lines path").count(),17);self.assertGreaterEqual(q.locator("#esa-degree-bars rect").count(),19)
        def put(i,v):q.locator("#esa-degree-"+i).fill(v);q.locator("#esa-degree-"+i).dispatch_event("change")
        put("n","300");expect(rows.nth(4)).to_contain_text("(best)");expect(get(1,2)).to_have_text("0.226");q.locator("#esa-degree-reset").click()
        put("s","3");expect(rows.nth(1)).to_contain_text("(best)");expect(get(1,2)).to_have_text("0.868");q.locator("#esa-degree-reset").click()
        q.locator("#esa-degree-curve").select_option("line");expect(rows.nth(1)).to_contain_text("(best)");expect(get(8,2)).to_have_text("0.300");q.locator("#esa-degree-curve").select_option("wave");expect(get(2,2)).to_have_text("0.844");self.fit(320)
        put("d","9");expect(rows).to_have_count(0);expect(st).to_contain_text("degree from 0 to 8");self.assertEqual(q.locator("#esa-degree-lines path").count(),0)
        q.locator("#esa-degree-reset").click();expect(q.locator("#esa-degree-curve")).to_have_value("bend");q.locator("#esa-degree-new").click();expect(q.locator("#esa-degree-seed")).to_have_value("155");expect(get(3,2)).to_have_text("0.140")
        for f in (RC+"code/lesson-4-3.R",RC+"code/lesson-4-3.py","/images/courses/regression/lesson-4-3-fig1.png"):self.assertEqual(self.ctx.request.get(self.origin+f).status,200,f)
    def test_script_versions(self):
        """Every page script is requested with the version, and it still runs."""
        seen=[];self.page.on("response",lambda r:seen.append((r.url[len(self.origin):],r.status)) if "/js/" in r.url and "/vendor/" not in r.url else None)
        for u in (LAB,"/ar/inference/power-sample-size/","/descriptive/visualization/boxplots/","/ar"+FIXED[0]):self.visit(u)
        self.assertTrue(all(re.search(r"\.js\?v=[0-9a-f]{8}$",u) and s==200 for u,s in seen),seen);self.assertIn("/js/degree-tradeoff-lab.js"," ".join(u for u,_ in seen))
        for f in args.site.rglob("*.html"):self.assertNotRegex(f.read_text(encoding="utf-8"),r'<script[^>]*src="/js/(?!vendor/)[^"?]+"',f)
    def test_new_glossary_terms(self):
        for p in ("","/ar"):
            self.visit(p+"/glossary/#test-statistic");expect(self.page.locator("#test-statistic")).to_be_visible();self.page.locator("#esa-gloss-q").fill("skill" if not p else "المهارة");expect(self.page.locator("#esa-gloss dl > div:visible")).to_have_count(1)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
