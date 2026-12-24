"""Batch #111: the train/test error explorer, the first Arabic Modeling lesson (adjusted R-squared
with the bilingual explorer), three new Arabic Block 6 lessons with their chain, and the restored
boxplot fences at 320/375 px."""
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
B6="/inference/interpretation-reporting/"
MT=B6+"multiple-testing-and-false-positives/"
RR=B6+"reporting-results-clear-language/"
TF=B6+"tables-figures-and-visual-communication/"
RC=B6+"reproducibility-and-analysis-checklist/"
ADJ="/modeling/model-fit-comparison/adjusted-r-squared/"
TT="/modeling/model-fit-comparison/train-vs-test/"

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser111(unittest.TestCase):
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

    def test_train_test_explorer(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820})
                self.visit(TT)
                lab=self.page.locator("#esa-tt-lab")
                rows=lab.locator("#esa-tt-table tr")
                expect(rows).to_have_count(9)
                expect(lab.locator("#esa-tt-table th[scope=row]")).to_have_count(9)
                expect(rows.nth(5).locator("td").nth(1)).to_have_text("0.0391 ★ best")
                expect(rows.nth(3).locator("td").nth(2)).to_have_text("0.0985 ★ best")
                expect(rows.nth(5).locator("td").nth(3)).to_have_text("0.1014 ★ best")
                expect(rows.nth(8).locator("td").nth(0)).to_have_text("0.0716")
                expect(lab.locator("#esa-tt-var tr")).to_have_count(9)
                expect(lab.locator("#esa-tt-var tr").nth(4).locator("td").nth(1)).to_have_text("55%")
                expect(lab.locator("#esa-tt-status")).to_contain_text("(22 training, 8 test)")
                expect(lab.locator("#esa-tt-status")).to_contain_text("picks degree 5, 5-fold cross-validation picks degree 3")
                self.assertEqual(lab.locator("#esa-tt-chart polyline").count(),4)
                lab.locator("#esa-tt-sigma").fill("5");lab.locator("#esa-tt-run").focus();self.page.keyboard.press("Enter")
                expect(lab.locator("#esa-tt-status")).to_contain_text("σ from 0.05 to 2")
                expect(rows).to_have_count(0)
                lab.locator("#esa-tt-reset").click()
                expect(rows).to_have_count(9)
                lab.locator("#esa-tt-new").click()
                expect(lab.locator("#esa-tt-split")).to_have_value("2")
                expect(rows).to_have_count(9)
                expect(lab.locator("#esa-tt-var tr").nth(4).locator("td").nth(1)).to_have_text("55%")  # same data, same 100 splits
                expect(self.page.locator("main")).to_contain_text("The Generalization Gap")
                self.fit("#esa-tt-lab",width);self.fit("main",width)

    def test_arabic_adjusted_r_squared_matches_english(self):
        cells={}
        for route in (ADJ,"/ar"+ADJ):
            self.visit(route)
            cells[route]=[[r.locator("th").inner_text()]+[r.locator("td").nth(i).inner_text().split(" ★")[0] for i in (1,2,3,4)]
                          for r in self.page.locator("#esa-mfp-table tr").all()]
            cells[route]+=[[r.locator("td").nth(i).inner_text().count("★") for i in (2,3,4)] for r in self.page.locator("#esa-mfp-table tr").all()]
        self.assertEqual(cells[ADJ],cells["/ar"+ADJ]);self.assertEqual(len(cells[ADJ]),22)
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820})
                self.visit("/ar"+ADJ)
                expect(self.page.locator("html")).to_have_attribute("dir","rtl")
                expect(self.page.locator("html")).to_have_attribute("lang","ar")
                lab=self.page.locator("#esa-mfp-lab")
                expect(lab.locator("#esa-mfp-status")).to_contain_text("تم التحديث")
                expect(lab.locator("#esa-mfp-status")).to_contain_text("يختار BIC النموذج ذا p = 1")
                expect(lab.locator("#esa-mfp-table tr").first.locator("td").nth(0)).to_have_text("x₁ فقط")
                lab.locator("#esa-mfp-n").fill("10");lab.locator("#esa-mfp-k").fill("20");lab.locator("#esa-mfp-run").click()
                expect(lab.locator("#esa-mfp-status")).to_contain_text("درجتا حرية")
                lab.locator("#esa-mfp-reset").click()
                expect(lab.locator("#esa-mfp-table tr")).to_have_count(11)
                expect(self.page.locator("main")).to_contain_text("حيث:")
                group=self.page.locator('[role="group"][aria-label*="Language selection"]')
                expect(group.locator('a[lang="en"]')).to_have_attribute("href",ADJ)
                self.fit("#esa-mfp-lab",width);self.fit("main",width)
        self.visit(ADJ)
        expect(self.page.locator('main a[href="/ar%s"][hreflang="ar"]'%ADJ)).to_have_count(1)

    def test_new_arabic_block6_lessons_and_chain(self):
        for route,navs in (("/ar"+MT,("/ar"+RR,)),("/ar"+RR,("/ar"+MT,"/ar"+TF)),("/ar"+TF,("/ar"+RR,"/ar"+RC)),
                           ("/ar"+RC,("/ar"+TF,"/ar/inference/assumptions-robustness/"))):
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
            if route!="/ar"+MT:
                self.visit(route[3:])
                expect(self.page.locator('main a[href="%s"][hreflang="ar"]'%route)).to_have_count(1)
        self.visit("/ar"+RR);expect(self.page.locator("main")).to_contain_text("(1.3, 7.1)")
        self.visit("/ar"+TF);expect(self.page.locator("main")).to_contain_text("C = 8.1")

    def test_descriptive_fixes(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820})
                self.visit("/descriptive/visualization/boxplots/")
                expect(self.page.locator("main")).to_contain_text("16 + 1.5 × 8.5 = 28.75")
                expect(self.page.locator("#esa-boxplot-fences")).to_have_text(re.compile(r"^[−-]5\.25 / 28\.75$"))
                self.fit("main",width)
                self.visit("/descriptive/tabular-summaries/grouped-frequency-tables/")
                expect(self.page.locator("main")).to_contain_text("width = 79.5 − 69.5 = 10")
                self.fit("main",width)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
