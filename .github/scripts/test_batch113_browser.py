"""Batch #113: the bias-variance explorer in English and Arabic, the new Arabic Modeling and
spread lessons with their chains, and the rebuilt Arabic bootstrap page at 320/375 px."""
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
MF="/modeling/model-fit-comparison/"
SP="/descriptive/spread/"
UF=MF+"underfitting/"
AB=MF+"aic-bic/"
BOOT="/inference/assumptions-robustness/bootstrap-as-robust-tool/"

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser113(unittest.TestCase):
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

    def table(self):
        return [[c.strip() for c in r] for r in self.page.locator("#esa-bv-table tr").evaluate_all("rs=>rs.map(r=>[...r.cells].map(c=>c.textContent))")]

    def test_bias_variance_explorer_en_ar(self):
        tables={}
        for route,updated,best in ((UF,"The expected prediction error is smallest at degree 3 (0.1080).","★ best"),
                                   ("/ar"+UF,"أصغر خطأ تنبؤ متوقع عند الدرجة 3 (القيمة 0.1080).","★ الأفضل")):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit(route)
                    lab=self.page.locator("#esa-bv-lab")
                    expect(lab.locator("#esa-bv-status")).to_contain_text(updated)
                    rows=self.table()
                    self.assertEqual(len(rows),9)
                    self.assertEqual(rows[0][:5],["0","0.5126","0.0030","0.0900","0.6056"])
                    self.assertEqual(rows[3][:5],["3","0.0057","0.0123","0.0900","0.1080 "+best])
                    self.assertEqual(rows[3][5:],["0.0060","0.0125"])
                    self.assertEqual(sum(best in c for r in rows for c in r),1)
                    expect(lab.locator("#esa-bv-chart polyline")).to_have_count(3)
                    expect(lab.locator("#esa-bv-chart circle")).to_have_count(10)
                    self.fit("#esa-bv-lab",width);self.fit("main",width)
                    tables[route]=[[c.split(" ")[0] for c in r] for r in rows]
            if route.startswith("/ar"):
                expect(self.page.locator("html")).to_have_attribute("dir","rtl")
                expect(self.page.locator("#esa-bv-lab")).to_have_attribute("data-locale","ar")
        self.assertEqual(tables[UF],tables["/ar"+UF])
        # Invalid input clears the output; reset restores the defaults.
        self.visit(UF)
        self.page.locator("#esa-bv-n").fill("10");self.page.locator("#esa-bv-run").click()
        expect(self.page.locator("#esa-bv-status")).to_contain_text("Enter a whole-number n from 20 to 200")
        expect(self.page.locator("#esa-bv-table tr")).to_have_count(0)
        self.page.locator("#esa-bv-reset").click()
        expect(self.page.locator("#esa-bv-status")).to_contain_text("degree 3 (0.1080)")
        self.page.locator("#esa-bv-new").click()
        expect(self.page.locator("#esa-bv-seed")).to_have_value("112")
        expect(self.page.locator("#esa-bv-table tr")).to_have_count(9)
        # Keyboard: the Calculate button is reachable and works with Enter.
        self.page.locator("#esa-bv-seed").fill("111");self.page.locator("#esa-bv-run").focus();self.page.keyboard.press("Enter")
        expect(self.page.locator("#esa-bv-status")).to_contain_text("degree 3 (0.1080)")
        # A design with very large variance at high degree is clipped with an arrow, not drawn off the chart.
        self.page.locator("#esa-bv-seed").fill("113");self.page.locator("#esa-bv-run").click()
        expect(self.page.locator("#esa-bv-chart text", has_text="↑")).not_to_have_count(0)

    def test_new_arabic_lessons_and_chains(self):
        cases=((UF,("/ar"+MF+"overfitting/","/ar"+MF+"train-vs-test/")),
               (AB,("/ar"+MF+"model-comparison/","/ar"+MF+"model-selection-thinking/")),
               (SP+"what-is-variability/",("/ar/descriptive/center/reporting-center-properly/","/ar"+SP+"range/")),
               (SP+"range/",("/ar"+SP+"what-is-variability/","/ar"+SP+"interquartile-range/")),
               (SP+"reporting-spread-properly/",("/ar"+SP+"coefficient-of-variation/","/ar/descriptive/shape/")),  # Arabic hub since Batch #118
               (MF+"train-vs-test/",("/ar"+UF,"/ar"+MF+"model-comparison/")),
               (MF+"overfitting/",("/ar"+MF+"adjusted-r-squared/","/ar"+UF)),
               (SP+"interquartile-range/",("/ar"+SP+"range/","/ar"+SP+"variance/")))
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
        self.visit("/ar"+SP+"coefficient-of-variation/")
        expect(self.page.locator('main .lesson-nav a[href="/ar%sreporting-spread-properly/"]'%SP)).to_have_count(1)
        self.visit("/ar"+AB)
        expect(self.page.locator("main")).to_contain_text("بمعيار BIC يُفضَّل النموذج B")
        self.visit(AB)
        expect(self.page.locator("main")).to_contain_text("Score = Lack of Fit + Complexity Penalty")
        self.visit("/ar"+SP+"range/")
        expect(self.page.locator("main")).to_contain_text("المدى ليس مقاومًا للقيم المتطرفة")

    def test_rebuilt_arabic_bootstrap(self):
        out={}
        for route in (BOOT,"/ar"+BOOT):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit(route)
                    expect(self.page.locator("#esa-boot-plot rect")).to_have_count(20)
                    out[route]=re.findall(r"-?\d+\.\d{4}",self.page.locator("#esa-boot-stats").inner_text())
                    self.fit("#esa-bootstrap-lab",width);self.fit("main",width)
        self.assertEqual(out[BOOT],out["/ar"+BOOT]);self.assertIn("7.3333",out[BOOT])
        self.visit("/ar"+BOOT)
        expect(self.page.locator("main h1")).to_have_text("بوتستراب أداة حصينة")
        expect(self.page.locator('main .lesson-nav a[href="/ar/inference/assumptions-robustness/sensitivity-analysis-and-specification/"]')).to_have_count(1)
        expect(self.page.locator("main")).to_contain_text("تعيد طريقة بوتستراب المعاينة من البيانات التي لديك")
        self.page.locator("#esa-boot-data").fill("2, x");self.page.locator("#esa-boot-run").click()
        expect(self.page.locator("#esa-boot-status")).to_contain_text("أدخل من 2 إلى 200 قيمة عددية منتهية")

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
