"""Batch #115: weighted-mean explorer (EN + AR), the robust-center explorer on the new Arabic Trimmed and
Winsorized Mean pages, the new Arabic Ordinal page, the Arabic Center chain, and mobile-safe formulas."""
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
W=C+"weighted-mean/"
TM=C+"trimmed-mean/"
WIN=C+"winsorized-mean/"
ORD=C+"center-for-ordinal-data/"

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser115(unittest.TestCase):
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

    def test_weighted_mean_explorer(self):
        for route,label,word in ((W,"Weighted mean","Frequency weights"),("/ar"+W,"المتوسط المرجّح","أوزان التكرار")):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route)
                    lab=self.page.locator("#esa-wm-lab")
                    r=self.rows("#esa-wm-table")
                    self.assertEqual(r[0],[label,"11.850"]);self.assertEqual(r[4][1],"0.646")
                    expect(lab.locator("#esa-wm-note")).to_contain_text(word)
                    self.assertEqual(lab.locator("#esa-wm-chart circle").count(),8)
                    self.fit("#esa-wm-lab",width)
                    lab.locator("#esa-wm-type").select_option("prec")
                    self.assertEqual(self.rows("#esa-wm-table")[4][1],"0.224")
                    lab.locator("#esa-wm-type").select_option("survey")
                    vals=[x[1] for x in self.rows("#esa-wm-table")]
                    self.assertEqual(vals[4:],["6.06","0.926","[10.034, 13.666]","0.646","0.70"])
                    self.fit("#esa-wm-lab",width)
                    lab.locator("#esa-wm-type").select_option("freq")
                    lab.locator("#esa-wm-w").fill("1.5, 1, 4, 1, 2, 5, 1, 3");lab.locator("#esa-wm-run").click()
                    expect(lab.locator("#esa-wm-w")).to_have_attribute("aria-invalid","true")
                    self.assertEqual(lab.locator("#esa-wm-table tr").count(),0)
                    expect(lab.locator("#esa-wm-chart")).to_be_hidden()
                    lab.locator("#esa-wm-reset").focus();self.page.keyboard.press("Enter")
                    expect(lab.locator("#esa-wm-w")).to_have_attribute("aria-invalid","false")
                    self.assertEqual(self.rows("#esa-wm-table")[0][1],"11.850")

    def test_arabic_robust_center_pages(self):
        for route in ("/ar"+TM,"/ar"+WIN):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route)
                    expect(self.page.locator("html")).to_have_attribute("dir","rtl")
                    r=self.rows("#esa-rc-table")
                    self.assertEqual([x[0] for x in r],["المتوسط الحسابي","الوسيط","المتوسط المشذَّب","المتوسط المُونْسَر"])
                    self.assertEqual([x[1] for x in r],["25.0000","13.0000","13.0000","13.0000"])
                    expect(self.page.locator("#esa-rc-k")).to_contain_text("⌊7 × 0.2⌋ = 1")
                    self.fit("#esa-rc-lab",width)

    def test_arabic_chain_and_new_pages_fit(self):
        a="/ar"+C
        chain=["mean-vs-median","weighted-mean","trimmed-mean","winsorized-mean","center-for-ordinal-data","reporting-center-properly"]
        for prev,cur in zip(chain,chain[1:]):
            with self.subTest(link=cur):
                self.visit(a+cur+"/")
                expect(self.page.locator('main a[href="%s%s/"]'%(a,prev)).first).to_be_attached()
                self.visit(a+prev+"/")
                expect(self.page.locator('main a[href="%s%s/"]'%(a,cur)).first).to_be_attached()
        for route in ("/ar"+ORD,):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route)
                    expect(self.page.locator("main")).to_contain_text("بين «مقبول» و«جيد»")
                    self.fit("main",width)
        for en in (W,TM,WIN,ORD):
            with self.subTest(english=en):
                self.visit(en)
                expect(self.page.locator('main a[href="/ar%s"]'%en).first).to_be_visible()

    def test_mobile_safe_formulas(self):
        for route,text in ((TM,"The five remaining values add up to 11 + 12 + 13 + 14 + 15 = 65"),
                           (WIN,"The winsorized values add up to 11 + 11 + 12 + 13 + 14 + 15 + 15 = 91"),
                           (WIN,"a mean of 21.4"),
                           ("/probability/sampling-distributions/chi-square-and-variance/","when the observations are independent and come from a normal population")):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route)
                    expect(self.page.locator("main")).to_contain_text(text)
                    for box in self.page.locator("main .formula-box").all():
                        self.assertLessEqual(box.evaluate("e=>e.scrollWidth-e.clientWidth"),2)
                    self.assertLessEqual(self.page.evaluate("()=>document.documentElement.scrollWidth"),width+1)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
