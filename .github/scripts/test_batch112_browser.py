"""Batch #112: the residual-plot pattern explorer, the Arabic train/test and overfitting
explorers against their English pages, five new Arabic lessons and their chains, and the
uncertainty-reporting and IQR fixes at 320/375 px."""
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
RR=B6+"reporting-results-clear-language/"
TF=B6+"tables-figures-and-visual-communication/"
MF="/modeling/model-fit-comparison/"
TT=MF+"train-vs-test/"
OV=MF+"overfitting/"
R2=MF+"r-squared/"
VAR="/descriptive/spread/variance/"
IQR="/descriptive/spread/interquartile-range/"
RP="/modeling/diagnostics/residual-plots/"

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser112(unittest.TestCase):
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

    def test_residual_pattern_explorer(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820})
                self.visit(RP)
                lab=self.page.locator("#esa-rp-lab")
                expect(lab.locator("#esa-rp-status")).to_contain_text("Updated: Linear (assumptions hold), n = 60")
                expect(lab.locator("#esa-rp-status")).to_contain_text("ŷ = 2.006 + 0.535x")
                expect(lab.locator("#esa-rp-stats tr")).to_have_count(6)
                expect(lab.locator("#esa-rp-stats tr").nth(5).locator("td")).to_have_text("0.656")
                expect(lab.locator("#esa-rp-bins tr")).to_have_count(5)
                expect(lab.locator("#esa-rp-chart circle")).to_have_count(60)
                lab.locator("#esa-rp-scenario").select_option("funnel")
                expect(lab.locator("#esa-rp-status")).to_contain_text("LM = 15.032, p < 0.001")
                expect(lab.locator("#esa-rp-bins tr").nth(4).locator("td").nth(3)).to_have_text("3.405")
                lab.locator("#esa-rp-scenario").select_option("curved")
                expect(lab.locator("#esa-rp-bins tr").nth(0).locator("td").nth(2)).to_have_text("1.337")
                lab.locator("#esa-rp-n").fill("19");lab.locator("#esa-rp-run").click()
                expect(lab.locator("#esa-rp-status")).to_have_text("Enter a whole-number n from 20 to 500 and a whole-number seed from 1 to 999999.")
                expect(lab.locator("#esa-rp-chart circle")).to_have_count(0)
                lab.locator("#esa-rp-n").fill("");lab.locator("#esa-rp-run").click()
                expect(lab.locator("#esa-rp-status")).to_contain_text("Enter a whole-number")
                lab.locator("#esa-rp-reset").click()
                expect(lab.locator("#esa-rp-status")).to_contain_text("ŷ = 2.006 + 0.535x")
                lab.locator("#esa-rp-new").click()
                expect(self.page.locator("#esa-rp-seed")).to_have_value("115")
                lab.locator("#esa-rp-n").fill("500");lab.locator("#esa-rp-run").click()
                expect(lab.locator("#esa-rp-chart circle")).to_have_count(500)
                lab.locator("#esa-rp-run").focus();self.page.keyboard.press("Enter")
                expect(self.page.locator("main")).to_contain_text("Every fit, test statistic and p-value was checked")
                self.fit("#esa-rp-lab",width);self.fit("main",width)

    def test_arabic_train_test_matches_english(self):
        cells={}
        for route in (TT,"/ar"+TT):
            self.visit(route)
            expect(self.page.locator("#esa-tt-table tr")).to_have_count(9)
            cells[route]=[[c.inner_text().split(" ★")[0] for c in r.locator("td").all()] for r in self.page.locator("#esa-tt-table tr").all()]
            cells[route]+=[[c.inner_text() for c in r.locator("td").all()] for r in self.page.locator("#esa-tt-var tr").all()]
        self.assertEqual(cells[TT],cells["/ar"+TT]);self.assertEqual(len(cells[TT]),18)
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820})
                self.visit("/ar"+TT)
                expect(self.page.locator("html")).to_have_attribute("dir","rtl")
                expect(self.page.locator("html")).to_have_attribute("lang","ar")
                lab=self.page.locator("#esa-tt-lab")
                expect(lab.locator("#esa-tt-status")).to_contain_text("تم التحديث")
                expect(lab.locator("#esa-tt-status")).to_contain_text("ويختار التحقق المتقاطع الدرجة 3")
                lab.locator("#esa-tt-n").fill("5");lab.locator("#esa-tt-run").click()
                expect(lab.locator("#esa-tt-status")).to_contain_text("أدخل n عددًا صحيحًا")
                lab.locator("#esa-tt-reset").click()
                expect(lab.locator("#esa-tt-table tr")).to_have_count(9)
                self.fit("#esa-tt-lab",width);self.fit("main",width)

    def test_arabic_overfitting_explorer_matches_english(self):
        out={}
        for route in (OV,"/ar"+OV):
            self.visit(route)
            vals=[]
            for d in ("0","3","5","6"):
                self.page.locator("#esa-overfit-degree").select_option(d)
                vals.append(re.findall(r"\d\.\d{5}",self.page.locator("#esa-overfit-status").inner_text()))
            out[route]=vals
        self.assertEqual(out[OV],out["/ar"+OV])
        self.assertEqual(out[OV][0][0],"0.22750");self.assertEqual(out[OV][1][1],"0.04688");self.assertEqual(out[OV][2][1],"0.10251");self.assertEqual(out[OV][3][0],"0.00185")
        self.visit("/ar"+OV)
        expect(self.page.locator("#esa-overfit-status")).to_contain_text("متوسط مربعات خطأ الاختبار")
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820})
            self.visit("/ar"+OV);self.fit("#esa-overfit-lab",width);self.fit("main",width)

    def test_new_arabic_lessons_and_chain(self):
        cases=((TT,("/modeling/model-fit-comparison/underfitting/","/modeling/model-fit-comparison/model-comparison/")),
               (R2,("/modeling/model-fit-comparison/what-is-model-fit/","/ar"+MF+"adjusted-r-squared/")),
               (MF+"adjusted-r-squared/",("/ar"+R2,"/ar"+OV)),
               (OV,("/ar"+MF+"adjusted-r-squared/","/modeling/model-fit-comparison/underfitting/")),
               (IQR,("/descriptive/spread/range/","/ar"+VAR)),
               (VAR,("/ar"+IQR,"/ar/descriptive/spread/standard-deviation/")))
        for en,navs in cases:
            for width in (320,375):
                with self.subTest(route=en,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit("/ar"+en)
                    expect(self.page.locator("html")).to_have_attribute("dir","rtl")
                    expect(self.page.locator("html")).to_have_attribute("lang","ar")
                    for nav in navs:expect(self.page.locator('main .lesson-nav a[href="%s"]'%nav)).to_have_count(1)
                    group=self.page.locator('[role="group"][aria-label*="Language selection"]')
                    expect(group.locator('a[lang="en"]')).to_have_attribute("href",en)
                    self.fit("main",width)
            self.visit(en)
            expect(self.page.locator('main a[href="/ar%s"][hreflang="ar"]'%en)).to_have_count(1)
        self.visit("/ar/descriptive/spread/standard-deviation/")
        expect(self.page.locator('main .lesson-nav a[href="/ar%s"]'%VAR)).to_have_count(1)
        self.visit("/ar"+IQR)
        expect(self.page.locator("main")).to_contain_text("ووسيطه ما زال 16.5")
        self.visit("/ar"+R2)
        expect(self.page.locator('main a[href="/ar/modeling/model-fit-comparison/adjusted-r-squared/#esa-mfp-lab"]')).to_have_count(1)

    def test_changed_english_and_reporting_pages_fit(self):
        for route,text in ((TF,"Overlap Is Not a Significance Test"),("/ar"+TF,"التداخل ليس اختبار دلالة"),
                           (RR,"95% CI 1.1 to 6.9"),("/ar"+RR,"من 1.1 إلى 6.9"),
                           (IQR,"Q1 and Q3 do not move, so the IQR stays at 5."),(R2,"In least-squares fitting"),
                           (VAR,"Variance"),(TT,"Generalization Gap")):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit(route)
                    expect(self.page.locator("main")).to_contain_text(text)
                    self.fit("main",width)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
