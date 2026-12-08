"""Batch #114: the robust-center explorer on Trimmed Mean and Winsorized Mean, the eight new
Arabic Center and Model Fit lessons with their chains, and the corrected English pages at 320/375 px."""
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
C="/descriptive/center/"
MF="/modeling/model-fit-comparison/"
TM=C+"trimmed-mean/"
WM=C+"winsorized-mean/"
NEW=(C+"what-is-center/",C+"arithmetic-mean/",C+"median/",C+"mode/",C+"reporting-center-properly/",
     MF+"what-is-model-fit/",MF+"model-comparison/",MF+"model-selection-thinking/")

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser114(unittest.TestCase):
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

    def test_robust_center_explorer(self):
        for route in (TM,WM):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit(route)
                    expect(self.page.locator("#esa-rc-status")).to_have_text("Calculation complete.")
                    self.assertEqual(self.rows("#esa-rc-table"),[["Mean","25.0000"],["Median","13.0000"],["Trimmed mean","13.0000"],["Winsorized mean","13.0000"]])
                    expect(self.page.locator("#esa-rc-k")).to_contain_text("= 1 value(s) handled in each tail")
                    expect(self.page.locator("#esa-rc-chart circle")).to_have_count(7)
                    expect(self.page.locator('#esa-rc-chart circle[fill="#ffffff"]')).to_have_count(2)
                    expect(self.page.locator("#esa-rc-simstatus")).to_contain_text("2000 samples")
                    sim=self.rows("#esa-rc-simtable")
                    self.assertEqual([r[2] for r in sim],["0.739","0.305","0.277","0.285"])
                    self.assertEqual([r[3] for r in sim],["1.00","5.87","7.12","6.74"])
                    # The lab must fit; the rest of these pages has long display formulas that are
                    # only laid out once MathJax renders, which the test environment does not load.
                    self.fit("#esa-rc-lab",width)
        # Keyboard: change the trim level to 10% (nothing removed for n = 7) and recalculate.
        self.page.locator("#esa-rc-trim").focus();self.page.locator("#esa-rc-trim").select_option("0.1")
        expect(self.page.locator("#esa-rc-k")).to_contain_text("Nothing is removed")
        self.assertEqual(self.rows("#esa-rc-table")[2],["Trimmed mean","25.0000"])
        # Pure normal data: the mean is the most precise.
        self.page.locator("#esa-rc-trim").select_option("0.2")
        self.page.locator("#esa-rc-eps").select_option("0");self.page.locator("#esa-rc-simrun").focus();self.page.keyboard.press("Enter")
        self.assertEqual([r[2] for r in self.rows("#esa-rc-simtable")],["0.224","0.275","0.240","0.236"])
        # Validation and reset.
        self.page.locator("#esa-rc-data").fill("1, 2");self.page.locator("#esa-rc-run").click()
        expect(self.page.locator("#esa-rc-status")).to_have_text("Enter 3 to 200 values.")
        expect(self.page.locator("#esa-rc-table tr")).to_have_count(0)
        self.page.locator("#esa-rc-n").fill("4");self.page.locator("#esa-rc-simrun").click()
        expect(self.page.locator("#esa-rc-simstatus")).to_contain_text("from 5 to 100")
        self.page.locator("#esa-rc-reset").click()
        expect(self.page.locator("#esa-rc-data")).to_have_value("10, 11, 12, 13, 14, 15, 100")
        self.assertEqual(self.rows("#esa-rc-table")[2],["Trimmed mean","13.0000"])

    def test_arabic_mode_of_the_lab(self):
        self.visit(TM)
        self.page.evaluate("""()=>{const r=document.getElementById('esa-rc-lab');r.dataset.locale='ar';
            const s=document.createElement('script');s.src='/js/robust-center-lab.js?ar';document.body.appendChild(s);}""")
        expect(self.page.locator("#esa-rc-status")).to_have_text("اكتمل الحساب.")
        self.assertEqual(self.rows("#esa-rc-table")[2],["المتوسط المشذَّب","13.0000"])

    def test_new_arabic_lessons_and_chains(self):
        for en in NEW:
            for width in (320,375):
                with self.subTest(route=en,width=width):
                    self.page.set_viewport_size({"width":width,"height":820})
                    self.visit("/ar"+en)
                    expect(self.page.locator("html")).to_have_attribute("dir","rtl")
                    expect(self.page.locator("html")).to_have_attribute("lang","ar")
                    expect(self.page.locator("main h1")).to_have_count(1)
                    group=self.page.locator('[role="group"][aria-label*="Language selection"]')
                    expect(group.locator('a[lang="en"]')).to_have_attribute("href",en)
                    self.fit("main",width)
            self.visit(en)
            expect(self.page.locator('main a[href="/ar%s"][hreflang="ar"]'%en)).to_have_count(1)
        chain=((C+"what-is-center/",C+"arithmetic-mean/"),(C+"arithmetic-mean/",C+"median/"),(C+"median/",C+"mode/"),
               (C+"mode/",C+"mean-vs-median/"),(MF+"train-vs-test/",MF+"model-comparison/"),
               (MF+"model-comparison/",MF+"aic-bic/"),(MF+"aic-bic/",MF+"model-selection-thinking/"),
               (MF+"what-is-model-fit/",MF+"r-squared/"),(C+"reporting-center-properly/","/descriptive/spread/what-is-variability/"))
        for cur,nxt in chain:
            with self.subTest(chain=cur):
                self.visit("/ar"+cur)
                expect(self.page.locator('main .lesson-nav a[href="/ar%s"]'%nxt)).to_have_count(1)
        self.visit("/ar"+C+"what-is-center/")
        expect(self.page.locator("main")).to_contain_text("لا يوجد منوال ذو معنى")
        self.visit("/ar"+MF+"model-comparison/")
        expect(self.page.locator("main")).to_contain_text("لا تؤدي إضافة المتنبئات إلى إنقاص R² أبدًا")

    def test_corrected_english_pages(self):
        for route,text in ((TM,"which SciPy rounds down to 1, so the result is 13."),(TM,"A trimmed mean is not an estimate of the population mean"),
                           (C+"median/","At least half of the observations are less than or equal to the median"),
                           (C+"center-for-ordinal-data/","report that the median lies between Fair and Good"),
                           (C+"mean-vs-median/","These relationships are guides, not a test of distribution shape."),
                           (C+"weighted-mean/","the weighted mean is the same, 77"),
                           ("/inference/assumptions-robustness/bootstrap-as-robust-tool/","about 87% of the time"),
                           ("/ar/inference/assumptions-robustness/bootstrap-as-robust-tool/","العيّنات الصغيرة"),
                           ("/probability/sampling-distributions/chi-square-and-variance/","Then the sum of their squares follows a chi-square distribution")):
            with self.subTest(route=route):
                self.visit(route);expect(self.page.locator("main")).to_contain_text(text)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
