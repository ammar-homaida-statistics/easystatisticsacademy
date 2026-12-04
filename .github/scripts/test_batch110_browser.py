"""Batch #110: the model-fit penalty explorer, the bilingual effect-size explorer, the restored
Modeling lessons and two new Arabic Block 6 lessons with their links at 320/375 px."""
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
B6="/inference/interpretation-reporting/"
ES=B6+"interpreting-effect-sizes/"
SP=B6+"statistical-vs-practical-significance/"
PV=B6+"p-values-what-they-mean/"
CI=B6+"interpreting-confidence-intervals/"
MT=B6+"multiple-testing-and-false-positives/"
ADJ="/modeling/model-fit-comparison/adjusted-r-squared/"
# Prose (not TeX) added next to the restored formulas; MathJax renders the formulas in CI.
MODELING=(("/modeling/foundations/what-is-a-model/","collects everything that house size does not explain"),
          ("/modeling/simple-linear-regression/least-squares/","at least two different values"),
          ("/modeling/assumptions/linearity/","the mean of Y is a straight-line function of X"),
          ("/modeling/assumptions/homoscedasticity/","Residuals are our estimates of those errors"),
          ("/modeling/model-fit-comparison/r-squared/","Without an intercept, or on new data"),
          ("/modeling/model-fit-comparison/aic-bic/","k = 4, 6 and 12 parameters"),
          ("/modeling/extensions/glm/","not the individual observations"),
          ("/modeling/extensions/interpreting-logistic-coefficients/","holding the other predictors fixed"))

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser110(unittest.TestCase):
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

    def test_model_fit_penalty_explorer(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820})
                self.visit(ADJ)
                lab=self.page.locator("#esa-mfp-lab")
                rows=lab.locator("#esa-mfp-table tr")
                expect(rows).to_have_count(11)
                expect(lab.locator("#esa-mfp-table th[scope=row]")).to_have_count(11)
                expect(rows.first.locator("td").nth(1)).to_have_text("0.6590")
                expect(rows.last.locator("td").nth(1)).to_have_text("0.8325")
                expect(rows.nth(8).locator("td").nth(2)).to_contain_text("★")
                expect(rows.nth(8).locator("td").nth(3)).to_contain_text("★")
                expect(rows.first.locator("td").nth(4)).to_contain_text("★")
                expect(lab.locator("#esa-mfp-status")).to_contain_text("Adjusted R² picks p = 9, AIC picks p = 9, BIC picks p = 1")
                self.assertGreater(lab.locator("#esa-mfp-chart polyline").count(),1)
                lab.locator("#esa-mfp-n").fill("10");lab.locator("#esa-mfp-k").fill("20")
                lab.locator("#esa-mfp-run").focus();self.page.keyboard.press("Enter")
                expect(lab.locator("#esa-mfp-status")).to_contain_text("at least 2 residual degrees of freedom")
                expect(rows).to_have_count(0)
                lab.locator("#esa-mfp-reset").click()
                expect(rows).to_have_count(11)
                lab.locator("#esa-mfp-new").click()
                expect(lab.locator("#esa-mfp-seed")).to_have_value("111")
                expect(rows).to_have_count(11)
                h1=self.page.locator("main h1").bounding_box();box=lab.bounding_box()
                self.assertLess(h1["y"],box["y"])
                self.fit("#esa-mfp-lab",width);self.fit("main",width)

    def test_arabic_effect_size_lab_matches_english(self):
        values={}
        for route in (ES,"/ar"+ES):
            self.visit(route)
            values[route]=[self.page.locator(s).inner_text() for s in ("#esa-es-t","#esa-es-p","#esa-es-g","#esa-es-ci","#esa-es-approx","#esa-es-width")]
            values[route]+= [self.page.locator("#esa-es-ladder").inner_text()]
        self.assertEqual(values[ES],values["/ar"+ES])
        self.assertEqual(values[ES][1],"0.0089");self.assertEqual(values[ES][3],"(0.150, 1.046)")
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820})
                self.visit("/ar"+ES)
                expect(self.page.locator("html")).to_have_attribute("dir","rtl")
                lab=self.page.locator("#esa-es-lab")
                expect(lab.locator("#esa-es-status")).to_contain_text("تم التحديث")
                lab.locator("#esa-es-n").fill("1");lab.locator("#esa-es-run").click()
                expect(lab.locator("#esa-es-status")).to_contain_text("عددًا صحيحًا n من 2 إلى 5000")
                expect(lab.locator("#esa-es-ladder tr")).to_have_count(0)
                lab.locator("#esa-es-reset").click()
                expect(lab.locator("#esa-es-ci")).to_have_text("(0.150, 1.046)")
                self.fit("#esa-es-lab",width);self.fit("main",width)

    def test_new_arabic_lessons_and_chain(self):
        for route,navs in (("/ar"+SP,("/ar"+PV,"/ar"+CI)),("/ar"+ES,("/ar"+CI,"/ar"+MT))):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit(route)
                    expect(self.page.locator("html")).to_have_attribute("dir","rtl")
                    expect(self.page.locator("html")).to_have_attribute("lang","ar")
                    for nav in navs:expect(self.page.locator('main .lesson-nav a[href="%s"]'%nav)).to_have_count(1)
                    group=self.page.locator('[role="group"][aria-label*="Language selection"]')
                    expect(group.locator('a[lang="en"]')).to_have_attribute("href",route[3:])
                    self.fit("main",width)
            self.visit(route[3:])
            expect(self.page.locator('main a[href="%s"][hreflang="ar"]'%route)).to_have_count(1)
        self.visit("/ar"+SP)
        expect(self.page.locator("main")).to_contain_text("(−1.4, 17.4) mmHg")

    def test_restored_modeling_lessons_fit(self):
        for route,text in MODELING:
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit(route)
                    expect(self.page.locator("main")).to_contain_text(text)
                    self.fit("main",width)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
