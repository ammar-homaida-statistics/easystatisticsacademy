"""Batch #107: two-proportion sample-size planner with exact power (English and Arabic), Arabic
sample-size lessons with their calculators, Arabic reporting lesson and links at 320/375 px."""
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
SSM="/inference/power-sample-size/sample-size-for-mean/"
SSP="/inference/power-sample-size/sample-size-for-proportion/"
REP="/inference/assumptions-robustness/reporting-assumptions-and-limitations/"
CURVE="/inference/power-sample-size/power-curve-and-tradeoffs/"

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser107(unittest.TestCase):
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

    def test_two_proportion_planner(self):
        for route,warn in ((SSP,"Warning"),("/ar"+SSP,"تحذير")):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit(route)
                    lab=self.page.locator("#esa-tpp-lab")
                    for k,v in (("raw","198.96"),("n","199"),("total","398"),("rawcc","218.51"),("ncc","219"),
                                ("powern","0.8088"),("powercc","0.8051"),("size","0.0485")):
                        expect(lab.locator("#esa-tpp-"+k)).to_have_text(v)
                    self.fit("#esa-tpp-lab",width)
                    lab.locator("#esa-tpp-p1").fill("0.5");lab.locator("#esa-tpp-p2").fill("0.6")
                    lab.locator("#esa-tpp-alpha").select_option("0.01");lab.locator("#esa-tpp-power").select_option("0.9")
                    expect(lab.locator("#esa-tpp-n")).to_have_text("735")
                    expect(lab.locator("#esa-tpp-powern")).to_have_text("0.8986")
                    expect(lab.locator("#esa-tpp-note")).to_contain_text(warn)
                    lab.locator("#esa-tpp-p2").fill("0.5")
                    expect(lab.locator("#esa-tpp-error")).to_be_visible()
                    expect(lab.locator("#esa-tpp-p2")).to_have_attribute("aria-invalid","true")
                    expect(lab.locator("#esa-tpp-results")).to_be_hidden()
                    lab.locator("#esa-tpp-reset").click()
                    expect(lab.locator("#esa-tpp-n")).to_have_text("199")
                    expect(lab.locator("#esa-tpp-error")).to_be_hidden()
                    self.fit("main",width)

    def test_arabic_calculators(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820})
                self.visit("/ar"+SSM)
                m=self.page.locator("#esa-mean-sample-calculator")
                expect(m.locator("#esa-mean-required")).to_have_text("97")
                expect(m.locator("#esa-mean-achieved")).to_have_text("3.9802")
                m.locator("#esa-mean-margin").fill("0")
                expect(m.locator("#esa-mean-error")).to_contain_text("يجب")
                m.locator("#esa-mean-reset").click()
                expect(m.locator("#esa-mean-required")).to_have_text("97")
                t=self.page.locator("#esa-tss-lab")
                expect(t.locator("#esa-tss-nt")).to_have_text("34")
                expect(t.locator("#esa-tss-note")).to_contain_text("تحذير")
                expect(t.locator("#esa-tss-chart title")).to_contain_text("القوة الدقيقة")
                self.fit("#esa-tss-lab",width);self.fit("#esa-mean-sample-calculator",width)
                self.fit("main",width)
                self.visit("/ar"+SSP)
                p=self.page.locator("#esa-proportion-calculator")
                expect(p.locator("#esa-sample-result")).to_have_text("1,068")
                p.locator("#esa-sample-conservative").uncheck();p.locator("#esa-sample-proportion").fill("0.4")
                expect(p.locator("#esa-sample-result")).to_have_text("1,025")
                p.locator("#esa-sample-proportion").fill("1")
                expect(p.locator("#esa-sample-error")).to_contain_text("أدخل")
                self.fit("#esa-proportion-calculator",width)

    def test_new_arabic_lessons_and_chain(self):
        for route,nav in (("/ar"+SSM,"/ar"+SSP),("/ar"+SSP,"/ar"+SSM),
                          ("/ar"+REP,"/ar/inference/assumptions-robustness/sensitivity-analysis-and-specification/")):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit(route)
                    expect(self.page.locator("html")).to_have_attribute("dir","rtl")
                    expect(self.page.locator('main .lesson-nav a[href="%s"]'%nav)).to_have_count(1)
                    group=self.page.locator('[role="group"][aria-label*="Language selection"]')
                    expect(group.locator('a[lang="en"]')).to_have_attribute("href",route[3:])
                    self.fit("main",width)
            self.visit(route[3:])
            expect(self.page.locator('main a[href="%s"]'%route).first).to_be_visible()
        self.visit("/ar"+CURVE)
        expect(self.page.locator('main .lesson-nav a[href="%s"]'%("/ar"+SSM))).to_have_count(1)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
