"""Batch #159: corrected Descriptive lessons, Arabic regression Lessons 2.7 to 2.9 with the partial F explorer, tables of the Arabic course,
software guide 7, summary of Descriptive Statistics (also as a printed page) and table captions; at 320 and 375 px."""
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
import re
C="/descriptive/center/";S="/descriptive/spread/";V="/descriptive/data-variables/";M1="/courses/regression/module-1/";M2="/courses/regression/module-2/";G7="/software/logistic-regression/";DS="/descriptive/summary/"
LESSONS=[M2+s+"/" for s in ("hypothesis-tests-model-comparison","anova-sums-of-squares","categorical-predictors")]
CHANGED=[C+"mode/",C+"trimmed-mean/",C+"what-is-center/",S+"coefficient-of-variation/",S+"range/",S+"reporting-spread-properly/",S+"standard-deviation/",V+"discrete-vs-continuous/",V+"data-structure-and-datasets/",V+"units-observations-and-variables/"]
CAPTIONS=["/descriptive/tabular-summaries/"+s+"/" for s in ("why-tables-come-first","cumulative-frequency","common-table-mistakes")]+["/descriptive/visualization/choosing-the-right-graph/","/foundations/datasets-as-structures/","/descriptive/shape/symmetry-and-skewness/"]
BOTH=CHANGED+LESSONS+[G7,DS,"/software/","/descriptive/",M2]+CAPTIONS
OTHER=["/ar"+M1+s+"/" for s in ("case-study","confidence-and-prediction-intervals","inference","interpreting-coefficients")]+["/ar"+M2+"from-one-to-many-predictors/","/ar/","/ar/courses/regression/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser159(unittest.TestCase):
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
        for u,want in ((C+"mode/","about 88% of samples"),("/ar"+C+"mode/","88% من العيّنات"),(C+"trimmed-mean/","the standard deviation is 64.7"),(S+"coefficient-of-variation/","the CV of height cubed is 14.1%"),("/ar"+S+"range/","4.50 مع 50 قطعة"),(V+"units-observations-and-variables/","recorded for one unit on one occasion")):
            self.visit(u);self.assertIn(want," ".join(self.page.locator("main").inner_text().split()))
    def test_arabic_lessons(self):
        q=self.page
        for u in LESSONS:
            self.visit(u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="/ar%s"]'%u).count(),1)
            self.visit("/ar"+u);self.assertGreaterEqual(q.locator('header [role="group"] a[href="%s"]'%u).count(),1);self.assertGreater(q.locator("main mjx-container").count(),80,u);self.assertEqual(q.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
            self.assertTrue(all(d=="ltr" for d in q.locator("main mjx-container").evaluate_all("e=>e.map(x=>getComputedStyle(x).direction)")),u);self.assertNotIn("\\(",q.locator("main").inner_text())
            for img in q.locator("main img").evaluate_all("e=>e.map(x=>x.getAttribute('src'))"):self.assertEqual(self.ctx.request.get(self.origin+img).status,200,img)
            q.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})");self.assertTrue(q.locator('main [style*="white-space:nowrap"]').evaluate_all("e=>e.every(x=>x.getBoundingClientRect().width<=300)"))
    def test_partial_f_explorer(self):
        q=self.page
        for p,first,border,bad in (("","does not reject","Adjusted R² rises","whole numbers"),("/ar","لا يرفض الاختبار","ويرتفع R² المعدَّل","أعدادًا صحيحة")):
            self.visit(p+LESSONS[0]);st=q.locator("#esa-pf-status");t=st.inner_text();self.assertIn("F = 0.394",t);self.assertIn("0.7572",t);self.assertIn(first,t);self.assertEqual(q.locator("#esa-pf-table tr").count(),3)
            q.locator("#esa-pf-cars").click();self.assertIn("F = 74.7",st.inner_text());q.locator("#esa-pf-border").click();self.assertIn("F = 1.895",st.inner_text());self.assertIn(border,st.inner_text());q.locator("#esa-pf-n").fill("2.5");self.assertIn(bad,st.inner_text());self.assertEqual(q.locator("#esa-pf-chart *").count(),0)
        self.assertNotRegex(re.sub(r"SST|SSE","",st.inner_text()),r"[A-Za-z]{3,}")
    def test_guide(self):
        q=self.page
        for p in ("","/ar"):
            self.visit(p+G7);self.assertEqual(q.locator("main .clab-tabs").count(),6);q.locator("main .clab-tabs [role=tab]").nth(1).click();expect(q.locator('main .clab-tabs [data-lang="py"] pre').first).to_be_visible();expect(q.locator('main .clab-tabs [data-lang="r"] pre').first).to_be_hidden()
            self.assertEqual(q.locator("main svg polyline").count(),2);self.assertEqual(q.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
            for h in q.locator("main a[download]").evaluate_all("e=>e.map(x=>x.getAttribute('href'))"):self.assertEqual(self.ctx.request.get(self.origin+h).status,200,h)
    def test_summary_prints_on_two_pages(self):
        for p in ("","/ar"):
            self.page.set_viewport_size({"width":1000,"height":900});self.visit(p+DS);expect(self.page.locator("#esa-print-summary")).to_be_visible();pdf=self.page.pdf(prefer_css_page_size=True);self.assertLessEqual(len(re.findall(rb"/Type\s*/Page[^s]",pdf)),2,p)
    def test_captions_are_visible(self):
        for u in CAPTIONS:
            for p in ("","/ar"):
                self.visit(p+u);self.page.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})");n=self.page.locator("main table").count();self.assertGreater(n,0);self.assertEqual(self.page.locator("main table > caption").count(),n,p+u);self.assertTrue(self.page.locator("main table > caption").evaluate_all("e=>e.every(x=>x.getBoundingClientRect().height>10)"))

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
