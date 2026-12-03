"""Batch #108: Type S / Type M explorer (English and Arabic), bilingual sensitivity lab, the corrected
English power lessons and four new Arabic lessons with their links at 320/375 px."""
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
PREC="/inference/power-sample-size/precision-vs-detectability/"
UND="/inference/power-sample-size/underpowered-studies/"
SOFT="/inference/power-sample-size/software-and-power-analysis/"
SENS="/inference/assumptions-robustness/sensitivity-analysis-and-specification/"
SSP="/inference/power-sample-size/sample-size-for-proportion/"
REP="/inference/assumptions-robustness/reporting-assumptions-and-limitations/"
BOOT="/inference/assumptions-robustness/bootstrap-as-robust-tool/"

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser108(unittest.TestCase):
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

    def test_type_sm_explorer(self):
        for route,word in ((UND,"power"),("/ar"+UND,"القوة")):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit(route)
                    lab=self.page.locator("#esa-tsm-lab")
                    for k,v in (("power","0.1701"),("types","0.0090"),("exag","2.49"),("nsim","20,000")):
                        expect(lab.locator("#esa-tsm-"+k)).to_have_text(v)
                    sim=float(lab.locator("#esa-tsm-simpower").inner_text())
                    self.assertLess(abs(sim-0.1701),0.012)
                    expect(lab.locator("#esa-tsm-note")).to_contain_text(word)
                    self.assertEqual(lab.locator("#esa-tsm-chart circle").count(),200)
                    expect(lab.locator("#esa-tsm-chart title")).to_have_count(1)
                    self.fit("#esa-tsm-lab",width)
                    lab.locator("#esa-tsm-d").fill("3")
                    expect(lab.locator("#esa-tsm-power")).to_have_text("0.8508")
                    expect(lab.locator("#esa-tsm-exag")).to_have_text("1.09")
                    lab.locator("#esa-tsm-alpha").select_option("0.01")
                    expect(lab.locator("#esa-tsm-power")).to_have_text("0.6643")
                    lab.locator("#esa-tsm-d").fill("30")
                    expect(lab.locator("#esa-tsm-error")).to_be_visible()
                    expect(lab.locator("#esa-tsm-d")).to_have_attribute("aria-invalid","true")
                    expect(lab.locator("#esa-tsm-results")).to_be_hidden()
                    expect(lab.locator("#esa-tsm-chart")).to_be_hidden()
                    lab.locator("#esa-tsm-reset").focus();lab.locator("#esa-tsm-reset").press("Enter")
                    expect(lab.locator("#esa-tsm-power")).to_have_text("0.1701")
                    expect(lab.locator("#esa-tsm-error")).to_be_hidden()
                    self.fit("main",width)

    def test_bilingual_sensitivity_lab(self):
        for route,label in ((SENS,"Mean"),("/ar"+SENS,"المتوسط")):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit(route)
                    lab=self.page.locator("#esa-sensitivity-lab")
                    expect(lab.locator("#esa-sens-median")).to_have_text("9.000")
                    expect(lab.locator("#esa-sens-trimmed")).to_have_text("8.778")
                    expect(lab.locator("#esa-sens-chart text").first).to_have_text(label)
                    lab.locator("#esa-sens-value").fill("-1000")
                    expect(lab.locator("#esa-sens-mean")).to_have_text("-83.182")
                    # Labels sit above their bars, so no marker covers a label.
                    boxes=self.page.evaluate("""()=>{const s=document.querySelector('#esa-sens-chart');
                        const t=[...s.querySelectorAll('text')].filter(e=>e.getAttribute('x')==='12').map(e=>e.getBBox());
                        const c=[...s.querySelectorAll('circle')].map(e=>e.getBBox());
                        return t.some(a=>c.some(b=>a.x<b.x+b.width&&b.x<a.x+a.width&&a.y<b.y+b.height&&b.y<a.y+a.height));}""")
                    self.assertFalse(boxes)
                    lab.locator("#esa-sens-value").fill("1001")
                    expect(lab.locator("#esa-sens-error")).to_be_visible()
                    lab.locator("#esa-sens-reset").click()
                    expect(lab.locator("#esa-sens-error")).to_be_hidden()
                    self.fit("#esa-sensitivity-lab",width);self.fit("main",width)
                    h1=self.page.locator("main h1").bounding_box();box=lab.bounding_box()
                    self.assertLess(h1["y"],box["y"])

    def test_new_arabic_lessons_and_chain(self):
        b="/ar/inference/power-sample-size/";a="/ar/inference/assumptions-robustness/"
        for route,navs in (("/ar"+PREC,("/ar"+SSP,"/ar"+UND)),("/ar"+UND,("/ar"+PREC,"/ar"+SOFT)),
                           ("/ar"+SOFT,("/ar"+UND,"/ar/inference/interpretation-reporting/p-values-what-they-mean/")),
                           ("/ar"+SENS,("/ar"+BOOT,"/ar"+REP))):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit(route)
                    expect(self.page.locator("html")).to_have_attribute("dir","rtl")
                    for nav in navs:expect(self.page.locator('main .lesson-nav a[href="%s"]'%nav)).to_have_count(1)
                    group=self.page.locator('[role="group"][aria-label*="Language selection"]')
                    expect(group.locator('a[lang="en"]')).to_have_attribute("href",route[3:])
                    self.fit("main",width)
            self.visit(route[3:])
            expect(self.page.locator('main a[href="%s"]'%route).first).to_be_visible()
        for route,nav in (("/ar"+SSP,"/ar"+PREC),("/ar"+REP,"/ar"+SENS)):
            with self.subTest(route=route):
                self.visit(route)
                expect(self.page.locator('main .lesson-nav a[href="%s"]'%nav)).to_have_count(1)

    def test_corrected_english_lessons_fit(self):
        for route in (PREC,SOFT):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit(route)
                    expect(self.page.locator("main h1")).to_be_visible()
                    expect(self.page.locator("main table caption").first).to_be_visible()
                    self.fit("main",width)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
