"""Batch #116: skewness explorer (EN + AR), five new Arabic Shape lessons and their chain, the rebuilt
Normal Distribution lesson, the Shape chain repair, Arabic Center and Spread hubs, at 320 and 375 px."""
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
SH="/descriptive/shape/"
SK=SH+"symmetry-and-skewness/"
LESSONS=("why-shape-matters","symmetry-and-skewness","skewness-and-center-choice","tails-outliers-and-extremes","normal-distribution-concept")

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser116(unittest.TestCase):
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
    def fit(self,selector,width):
        rect=self.page.locator(selector).evaluate("""e=>({left:e.getBoundingClientRect().left,right:e.getBoundingClientRect().right,scroll:e.scrollWidth,client:e.clientWidth})""")
        self.assertGreaterEqual(rect["left"],-2,rect)
        self.assertLessEqual(rect["right"],width+2,rect)
        self.assertLessEqual(rect["scroll"]-rect["client"],2,rect)
        doc=self.page.evaluate("()=>document.documentElement.scrollWidth")
        wide=self.page.evaluate("""w=>[...document.querySelectorAll('body *')].filter(e=>{if(e.getBoundingClientRect().right<=w+1)return false;
            for(let a=e.parentElement;a&&a!==document.body;a=a.parentElement){const o=getComputedStyle(a).overflowX;
              if(o!=="visible"&&o!=="clip"&&a.getBoundingClientRect().right<=w+1)return false;}return true;})
          .slice(0,12).map(e=>e.tagName+'#'+e.id+'.'+String(e.className).slice(0,40)+' r='+Math.round(e.getBoundingClientRect().right)+' '+(e.textContent||'').trim().slice(0,50))""",width)
        self.assertLessEqual(doc,width+1,{"outside":wide})
    def rows(self,sel):
        return [[c.strip() for c in r] for r in self.page.locator(sel+" tr").evaluate_all("rs=>rs.map(r=>[...r.cells].map(c=>c.textContent))")]

    def test_skewness_explorer(self):
        for route,label,dist in ((SK,"Adjusted coefficient G₁","Exponential (skewness 2)"),("/ar"+SK,"المعامل المعدَّل G₁","أسّي (الالتواء 2)")):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route)
                    lab=self.page.locator("#esa-sk-lab")
                    r=self.rows("#esa-sk-table")
                    self.assertEqual(r[0][1],"10");self.assertEqual(r[5],[label,"1.7053"])
                    self.assertEqual([x[1] for x in r[4:9]],["1.4381","1.7053","1.2278","0.6870","1.0122"])
                    self.assertEqual(lab.locator("#esa-sk-dist option:checked").inner_text().strip(),dist)
                    s=self.rows("#esa-sk-simtable")
                    self.assertEqual([x[1] for x in s],["1.297","1.405","1.201"])
                    self.assertEqual(s[1][2:4],["0.700","0.31 … 3.05"])
                    self.fit("#esa-sk-lab",width)
                    lab.locator("#esa-sk-dist").select_option("normal")
                    self.assertEqual(self.rows("#esa-sk-simtable")[1][2],"0.515")
                    lab.locator("#esa-sk-data").fill("4 4 4 4");lab.locator("#esa-sk-run").click()
                    self.assertEqual(lab.locator("#esa-sk-table tr").count(),0)
                    expect(lab.locator("#esa-sk-status")).not_to_be_empty()
                    lab.locator("#esa-sk-n").fill("3");lab.locator("#esa-sk-simrun").click()
                    self.assertEqual(lab.locator("#esa-sk-simtable tr").count(),0)
                    lab.locator("#esa-sk-reset").focus();self.page.keyboard.press("Enter")
                    self.assertEqual(self.rows("#esa-sk-table")[5][1],"1.7053")
                    self.fit("#esa-sk-lab",width)

    def test_arabic_shape_lessons_chain_and_fit(self):
        a="/ar"+SH
        for prev,cur in zip(LESSONS,LESSONS[1:]):
            with self.subTest(link=cur):
                self.visit(a+cur+"/")
                expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,prev))).to_have_count(1)
                self.visit(a+prev+"/")
                expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,cur))).to_have_count(1)
        for slug in LESSONS:
            for width in (320,375):
                with self.subTest(route=a+slug,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(a+slug+"/")
                    expect(self.page.locator("html")).to_have_attribute("dir","rtl")
                    expect(self.page.locator("html")).to_have_attribute("lang","ar")
                    group=self.page.locator('[role="group"][aria-label*="Language selection"]')
                    expect(group.locator('a[lang="en"]')).to_have_attribute("href",SH+slug+"/")
                    self.fit("main",width)
        self.visit(a+"normal-distribution-concept/")
        expect(self.page.locator('main .lesson-nav a[href="/ar/descriptive/shape/empirical-rule/"]')).to_have_count(1)  # Arabic since #117

    def test_english_shape_pages(self):
        for slug,text in (("skewness-and-center-choice","the mean is below the median"),("normal-distribution-concept","Normality should be checked, not assumed."),
                          ("empirical-rule","at least 75% of values lie within 2 standard deviations"),("z-scores","the |z| > 3 rule can never flag anything"),
                          ("tails-outliers-and-extremes","Next: The Normal Distribution")):
            for width in (320,375):
                with self.subTest(route=slug,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(SH+slug+"/")
                    expect(self.page.locator("main")).to_contain_text(text)
                    self.assertEqual(self.page.locator("main").get_by_text("Lesson Under Construction").count(),0)
                    self.fit("main",width)
        for slug in LESSONS:
            with self.subTest(english=slug):
                self.visit(SH+slug+"/")
                expect(self.page.locator('main a[href="/ar%s%s/"]'%(SH,slug)).first).to_be_visible()

    def test_arabic_hubs(self):
        for route,count,first,nxt in (("/ar/descriptive/center/",10,"/ar/descriptive/center/what-is-center/","/ar/descriptive/spread/"),
                                      ("/ar/descriptive/spread/",7,"/ar/descriptive/spread/what-is-variability/","/ar/descriptive/shape/why-shape-matters/")):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route)
                    expect(self.page.locator("html")).to_have_attribute("dir","rtl")
                    expect(self.page.locator("main .lesson-block-card")).to_have_count(count)
                    expect(self.page.locator("main .lesson-block-card h3 a").first).to_have_attribute("href",first)
                    expect(self.page.locator('main .callout a[href="%s"]'%nxt)).to_have_count(1)
                    self.fit("main",width)
        self.visit("/ar/descriptive/center/mean-vs-median/")
        expect(self.page.locator('main a[href="/ar/descriptive/center/"]')).to_have_count(2)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
