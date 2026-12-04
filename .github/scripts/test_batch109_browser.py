"""Batch #109: effect-size explorer, the Arabic multiple-testing lab, the restored Block 6 lessons
and three new Arabic lessons with their links at 320/375 px."""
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
MT=B6+"multiple-testing-and-false-positives/"
PV=B6+"p-values-what-they-mean/"
CI=B6+"interpreting-confidence-intervals/"
SP=B6+"statistical-vs-practical-significance/"
TF=B6+"tables-figures-and-visual-communication/"
SOFT="/ar/inference/power-sample-size/software-and-power-analysis/"

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser109(unittest.TestCase):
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

    def test_effect_size_explorer(self):
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820})
                self.visit(ES)
                lab=self.page.locator("#esa-es-lab")
                expect(lab.locator("#esa-es-p")).to_have_text("0.0089")
                expect(lab.locator("#esa-es-ci")).to_have_text("(0.150, 1.046)")
                expect(lab.locator("#esa-es-t")).to_have_text("2.683 (df = 78)")
                expect(lab.locator("#esa-es-g")).to_contain_text("0.594")
                expect(lab.locator("#esa-es-ladder tr")).to_have_count(6)
                expect(lab.locator("#esa-es-ladder tr").first.locator("td").nth(1)).to_have_text("0.1964")
                expect(lab.locator("#esa-es-ladder th[scope=row]")).to_have_count(6)
                lab.locator("#esa-es-n").fill("1");lab.locator("#esa-es-run").focus();self.page.keyboard.press("Enter")
                expect(lab.locator("#esa-es-status")).to_contain_text("whole number n from 2 to 5000")
                expect(lab.locator("#esa-es-ci")).to_have_text("—")
                expect(lab.locator("#esa-es-ladder tr")).to_have_count(0)
                lab.locator("#esa-es-n").fill("10");lab.locator("#esa-es-d").fill("0.8");lab.locator("#esa-es-run").click()
                expect(lab.locator("#esa-es-ci")).to_have_text("(-0.124, 1.704)")
                expect(lab.locator("#esa-es-p")).to_have_text("0.0905")
                lab.locator("#esa-es-reset").click()
                expect(lab.locator("#esa-es-ci")).to_have_text("(0.150, 1.046)")
                h1=self.page.locator("main h1").bounding_box();box=lab.bounding_box()
                self.assertLess(h1["y"],box["y"])
                self.fit("#esa-es-lab",width);self.fit("main",width)

    def test_arabic_multiple_testing_lab_matches_english(self):
        values={}
        for route in (MT,"/ar"+MT):
            self.visit(route)
            values[route]=[self.page.locator(s).inner_text() for s in ("#esa-mt-bonf-cut","#esa-mt-bh-rank","#esa-mt-bh-cut","#esa-mt-fwer")]
            values[route]+= [self.page.locator("#esa-mt-table tr td:nth-child(3)").all_inner_texts()]
        self.assertEqual(values[MT],values["/ar"+MT])
        self.assertEqual(values[MT][:4],["0.005000","2","0.007417","0.401263"])
        for width in (320,375):
            with self.subTest(width=width):
                self.page.set_viewport_size({"width":width,"height":820})
                self.visit("/ar"+MT)
                expect(self.page.locator("html")).to_have_attribute("dir","rtl")
                lab=self.page.locator("#esa-mt-lab")
                expect(lab.locator("#esa-mt-summary tr").first.locator("td").first).to_have_text("دون تعديل")
                expect(lab.locator("#esa-mt-summary tr").nth(2).locator("td").first).to_have_text("بنيامين–هوخبرغ")
                expect(lab.locator("#esa-mt-status")).to_contain_text("اكتملت المحاكاة")
                self.assertGreater(lab.locator("#esa-mt-table td",has_text="عدم رفض").count(),0)
                lab.locator("#esa-mt-seed").fill("-1");lab.locator("#esa-mt-run").click()
                expect(lab.locator("#esa-mt-status")).to_contain_text("بذرة عشوائية صحيحة")
                lab.locator("#esa-mt-reset").click()
                expect(lab.locator("#esa-mt-bh-cut")).to_have_text("0.007417")
                self.fit("#esa-mt-lab",width);self.fit("main",width)

    def test_new_arabic_lessons_and_chain(self):
        # Batch #110 translated SP and ES, and Batch #111 the reporting lesson, so the Arabic chain links to their Arabic versions.
        for route,navs in (("/ar"+PV,(SOFT,"/ar"+SP)),("/ar"+CI,("/ar"+SP,"/ar"+ES)),("/ar"+MT,("/ar"+ES,"/ar"+B6+"reporting-results-clear-language/")),
                           (SOFT,("/ar/inference/power-sample-size/underpowered-studies/","/ar"+PV))):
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
            if route!=SOFT:
                self.visit(route[3:])
                expect(self.page.locator('main a[href="%s"][hreflang="ar"]'%route)).to_have_count(1)

    def test_restored_english_lessons_fit(self):
        for route,text in ((MT,"union (Boole) bound"),(ES,"Hedges' g corrects this bias"),(SP,"(−1.4, 17.4) mmHg"),(TF,"A = 7.2, B = 6.5, C = 8.1")):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit(route)
                    expect(self.page.locator("main")).to_contain_text(text)
                    self.fit("main",width)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
