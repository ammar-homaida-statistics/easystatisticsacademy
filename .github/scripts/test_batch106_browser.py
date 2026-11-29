"""Batch #106: exact t-test sample-size planner, Arabic paired-CI and power-curve labs, and
new Arabic lessons and links at 320/375 px."""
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
PAIR="/inference/confidence-intervals/ci-for-paired-mean-difference/"
MIST="/inference/confidence-intervals/common-mistakes-and-interpretation/"
MIND="/inference/assumptions-robustness/assumptions-vs-robustness-mindset/"
CURVE="/inference/power-sample-size/power-curve-and-tradeoffs/"

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser106(unittest.TestCase):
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

    def test_sample_size_planner(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820})
                self.visit(SSM)
                lab=self.page.locator("#esa-tss-lab")
                for k,v in (("nt","34"),("nz","32"),("ng","34"),("raw","31.396"),("critical","2.0345"),("powert","0.8078"),("below","0.7954"),("powerz","0.7823")):
                    expect(lab.locator("#esa-tss-"+k)).to_have_text(v)
                expect(lab.locator("#esa-tss-note")).to_contain_text("Warning")
                self.assertEqual(lab.locator("#esa-tss-chart polyline").count(),2)
                self.fit("#esa-tss-lab",width)
                lab.locator("#esa-tss-sides").select_option("1")
                expect(lab.locator("#esa-tss-nt")).to_have_text("27")
                lab.locator("#esa-tss-sides").select_option("2");lab.locator("#esa-tss-power").select_option("0.9")
                lab.locator("#esa-tss-d").fill("0.2")
                expect(lab.locator("#esa-tss-nt")).to_have_text("265")
                lab.locator("#esa-tss-d").fill("0.01")
                expect(lab.locator("#esa-tss-error")).to_be_visible()
                expect(lab.locator("#esa-tss-d")).to_have_attribute("aria-invalid","true")
                expect(lab.locator("#esa-tss-results")).to_be_hidden()
                expect(lab.locator("#esa-tss-chart")).to_be_hidden()
                lab.locator("#esa-tss-reset").click()
                expect(lab.locator("#esa-tss-nt")).to_have_text("34")
                self.fit("main",width)

    def test_arabic_paired_labs(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820})
                self.visit("/ar"+PAIR)
                lab=self.page.locator("#esa-paired-ci-lab")
                expect(lab.locator("#esa-pci-lower")).to_have_text("2.05393")
                expect(lab.locator("#esa-pci-upper")).to_have_text("6.34607")
                expect(lab.locator("#esa-pci-zero")).to_contain_text("الصفر خارج")
                expect(lab.locator("#esa-pci-chart title")).to_have_text("فترة الثقة لمتوسط الفروق الزوجية")
                lab.locator("#esa-pci-sd").fill("0")
                expect(lab.locator("#esa-pci-error")).to_contain_text("أدخل")
                lab.locator("#esa-pci-reset").click()
                expect(lab.locator("#esa-pci-error")).to_be_hidden()
                self.fit("#esa-paired-ci-lab",width)
                d=self.page.locator("#esa-ci-design-explorer")
                expect(d.locator("#esa-ci-se-ratio")).to_have_text("0.5477")
                d.locator("#esa-ci-rho").evaluate("e=>{e.value='-0.5';e.dispatchEvent(new Event('input'))}")
                expect(d.locator("#esa-ci-se-ratio")).to_have_text("1.2247")
                expect(d.locator("#esa-ci-design-interpretation")).to_contain_text("السالب")
                self.fit("main",width)
        self.visit(PAIR)
        expect(self.page.locator("#esa-pci-zero")).to_contain_text("Zero lies outside")

    def test_arabic_power_curve_lab(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820})
                self.visit("/ar"+CURVE)
                lab=self.page.locator("#esa-power-curve-lab")
                expect(lab.locator("#esa-pcurve-power")).to_have_text("0.88538")
                expect(lab.locator("#esa-pcurve-critical")).to_have_text("1.95996")
                expect(lab.locator("#esa-pcurve-chart text").filter(has_text="قدرة 80%")).to_have_count(1)
                lab.locator("#esa-pcurve-n").fill("1")
                expect(lab.locator("#esa-pcurve-error")).to_contain_text("أدخل")
                expect(lab.locator("#esa-pcurve-chart")).to_be_hidden()
                lab.locator("#esa-pcurve-reset").click()
                expect(lab.locator("#esa-pcurve-power")).to_have_text("0.88538")
                self.fit("main",width)
        self.visit(CURVE)
        expect(self.page.locator("#esa-pcurve-chart text").filter(has_text="80% power")).to_have_count(1)

    def test_new_arabic_lessons_and_chain(self):
        for route,nav in (("/ar"+PAIR,"/ar/inference/confidence-intervals/width-and-precision-what-controls/"),
                          ("/ar"+MIST,"/ar/inference/hypothesis-testing/what-is-a-hypothesis-test/"),
                          ("/ar"+MIND,"/ar/inference/assumptions-robustness/model-assumptions-vs-design-assumptions/"),
                          ("/ar"+CURVE,"/ar/inference/power-sample-size/effect-size-and-practical-importance/")):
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
        for src,target in (("/ar/inference/confidence-intervals/ci-for-difference-of-proportions/","/ar"+PAIR),
                           ("/ar/inference/confidence-intervals/width-and-precision-what-controls/","/ar"+MIST),
                           ("/ar/inference/assumptions-robustness/model-assumptions-vs-design-assumptions/","/ar"+MIND),
                           ("/ar/inference/power-sample-size/effect-size-and-practical-importance/","/ar"+CURVE)):
            self.visit(src)
            self.assertGreaterEqual(self.page.locator('main .lesson-nav a[href="%s"]'%target).count(),1,src)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
