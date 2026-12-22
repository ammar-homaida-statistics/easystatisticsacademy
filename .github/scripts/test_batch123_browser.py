"""Batch #123: logistic fitting explorer, the three labs shared by both languages (logistic curve, least squares, residuals),
corrected English pages, the complete Arabic Simple Linear Regression unit with its hub, and four Arabic Extensions lessons,
at 320 and 375 px."""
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
SL="/modeling/simple-linear-regression/"
EX="/modeling/extensions/"
SIMPLE=("what-is-regression","regression-equation","slope","intercept","residuals","least-squares","r-squared","correlation-vs-regression","prediction")
EXT=("why-extensions","logistic-regression","probability-vs-logit","odds")
NEW=[SL]+[SL+s+"/" for s in SIMPLE[4:8]]+[EX+s+"/" for s in EXT]
CORRECTED=["/modeling/foundations/parameters/","/modeling/diagnostics/residuals/","/ar/modeling/diagnostics/residuals/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser123(unittest.TestCase):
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
    def widest(self,selector):
        """Elements and text that end to the right of the box, widest first, plus the font in use."""
        found=self.page.locator(selector).evaluate("""m=>{const R=m.getBoundingClientRect().left+m.clientWidth,o=[];
            for(const e of m.querySelectorAll('*')){const c=getComputedStyle(e),r=e.getBoundingClientRect();
              if(r.right>R+1||(e.scrollWidth>e.clientWidth+1&&e.clientWidth&&c.overflowX==='visible'))
                o.push([Math.round(r.right-R),Math.round(r.width),e.scrollWidth,e.tagName+'#'+e.id+'.'+String(e.className.baseVal??e.className).slice(0,30),(e.textContent||'').trim().slice(0,50),c.whiteSpace]);}
            const w=document.createTreeWalker(m,4);let n;while(n=w.nextNode()){const g=document.createRange();g.selectNodeContents(n);
              const x=Math.max(0,...[...g.getClientRects()].map(c=>c.right))-R;if(x>1)o.push([Math.round(x),'text',n.parentElement.tagName,n.nodeValue.trim().slice(0,60)]);}
            return o.sort((a,b)=>b[0]-a[0]).slice(0,14);}""")
        cdp=self.ctx.new_cdp_session(self.page);cdp.send("DOM.enable");cdp.send("CSS.enable")
        root=cdp.send("DOM.getDocument")["root"]["nodeId"]
        node=cdp.send("DOM.querySelector",{"nodeId":root,"selector":"main p"})["nodeId"]
        return {"font":[f["familyName"] for f in cdp.send("CSS.getPlatformFontsForNode",{"nodeId":node})["fonts"]],"found":found}

    def fit(self,selector,width):
        rect=self.page.locator(selector).evaluate("""e=>({left:e.getBoundingClientRect().left,right:e.getBoundingClientRect().right,scroll:e.scrollWidth,client:e.clientWidth})""")
        self.assertGreaterEqual(rect["left"],-2,rect)
        self.assertLessEqual(rect["right"],width+2,rect)
        if rect["scroll"]-rect["client"]>2:rect["wide"]=self.widest(selector)  # name the cause in the failure message
        self.assertLessEqual(rect["scroll"]-rect["client"],2,rect)
        doc=self.page.evaluate("()=>document.documentElement.scrollWidth")
        wide=self.page.evaluate("""w=>[...document.querySelectorAll('body *')].filter(e=>{if(e.getBoundingClientRect().right<=w+1)return false;
            for(let a=e.parentElement;a&&a!==document.body;a=a.parentElement){const o=getComputedStyle(a).overflowX;
              if(o!=="visible"&&o!=="clip"&&a.getBoundingClientRect().right<=w+1)return false;}return true;})
          .slice(0,12).map(e=>e.tagName+'#'+e.id+'.'+String(e.className).slice(0,40)+' r='+Math.round(e.getBoundingClientRect().right)+' '+(e.textContent||'').trim().slice(0,50))""",width)
        self.assertLessEqual(doc,width+1,{"outside":wide})
    def rows(self,sel):
        return [[c.strip() for c in r] for r in self.page.locator(sel+" tr").evaluate_all("rs=>rs.map(r=>[...r.cells].map(c=>c.textContent))")]

    def change(self,sel,value):
        self.page.locator(sel).fill(value);self.page.locator(sel).press("Tab")
    def test_logistic_fit_explorer(self):
        for route,passed,yours,cut in ((EX+"logistic-regression/","practically at the maximum","Your curve has log-likelihood −4.925","One cut point separates"),
                                       ("/ar"+EX+"logistic-regression/","أكبر قيمة ممكنة تقريبًا","لوغاريتم الإمكان لمنحناك \u2066−4.925\u2069","توجد نقطة قطع واحدة")):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route);status=self.page.locator("#esa-fit-status")
                    col=lambda k:[r[k] for r in self.rows("#esa-fit-table")];paths=self.page.locator("#esa-fit-chart path")
                    self.assertEqual(col(1),["−2.000","0.500","1.649","—","−4.925"]);self.assertEqual(col(2),["−3.722","0.677","1.967","0.398","−4.335"])
                    expect(status).to_contain_text(yours);self.assertEqual(paths.count(),2);self.assertEqual(self.page.locator("#esa-fit-chart circle").count(),10);self.fit("main",width)
                    self.page.locator("#esa-fit-use").focus();self.page.keyboard.press("Enter");expect(self.page.locator("#esa-fit-b0")).to_have_value("-3.722");expect(status).to_contain_text(passed)
                    self.page.locator("#esa-fit-separate").click();expect(status).to_contain_text(cut);self.assertEqual(col(1)[4],"−1.590");self.assertEqual(paths.count(),1);expect(self.page.locator("#esa-fit-use")).to_be_disabled()
                    self.change("#esa-fit-b0","-11");self.change("#esa-fit-b1","2");self.assertEqual(col(1)[4],"−0.739");self.fit("#esa-fit-lab",width)
                    self.change("#esa-fit-b1","21");self.assertEqual(self.page.locator("#esa-fit-table tr").count(),0);self.assertEqual(paths.count(),0)
                    self.page.locator("#esa-fit-reset").click();self.page.locator("#esa-fit-y4").focus();self.page.keyboard.press("Space");self.assertNotEqual(col(2)[1],"0.677");self.assertEqual(paths.count(),2)

    def test_localized_shared_labs(self):
        """The Arabic page shows the same numbers as the English page, with Arabic messages."""
        v=lambda *ids:[self.page.locator(i).inner_text() for i in ids]
        got=[]
        for a in ("","/ar"):
            self.visit(a+EX+"logistic-regression/");got.append(v("#esa-logistic-eta","#esa-logistic-prob","#esa-logistic-odds","#esa-logistic-or"))
            self.page.locator("#esa-logistic-b1").fill("");expect(self.page.locator("#esa-logistic-error")).to_contain_text("عتبة" if a else "threshold");self.page.locator("#esa-logistic-reset").click()
            expect(self.page.locator("#esa-logistic-class")).to_have_text("1 (إيجابي)" if a else "1 (positive)")
            self.visit(a+SL+"least-squares/");got[-1]+=v("#esa-ols-b0","#esa-ols-b1","#esa-ols-rss","#esa-ols-alt-rss","#esa-ols-r2","#esa-ols-res1")
            self.page.locator("#esa-ols-y1").fill("");expect(self.page.locator("#esa-ols-error")).to_contain_text("أدخل قيمًا" if a else "finite values")
            self.page.locator("#esa-ols-reset").click();expect(self.page.locator("#esa-ols-rss")).to_have_text("2.4000")
            self.visit(a+SL+"residuals/");got[-1]+=v("#esa-residual-intercept","#esa-residual-slope","#esa-residual-sse","#esa-residual-r2","#esa-residual-table");expect(self.page.locator("#esa-residual-interpretation")).to_contain_text("مربعات البواقي" if a else "squared vertical residuals")
            self.page.locator("#esa-residual-y").fill("1");expect(self.page.locator("#esa-residual-error")).to_contain_text("أدخل قائمتين" if a else "matching lists")
            self.visit(a+SL+"r-squared/");got[-1]+=[c for r in self.rows("#esa-rng-table") for c in r[1:]]
        self.assertEqual(got[0],got[1]);self.assertEqual(got[0][:2],["0.000000","0.500000"]);self.assertEqual(got[0][4:6],["2.2000","0.6000"])

    def test_corrected_pages_fit(self):
        for route in CORRECTED:
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route);self.fit("main",width)

    def test_arabic_pages(self):
        for base,chain in ((SL,SIMPLE),(EX,EXT)):
            a="/ar"+base
            for prev,cur in zip(chain,chain[1:]):
                self.visit(a+cur+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,prev))).to_have_count(1)
                self.visit(a+prev+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,cur))).to_have_count(1)
        self.visit("/ar"+SL);expect(self.page.locator("#lessons .lesson-card")).to_have_count(9)
        for route in (SL+"what-is-regression/","/modeling/multiple-regression/"):
            self.visit("/ar"+route);expect(self.page.locator('main .lesson-nav a[href="/ar%s"]'%SL)).to_have_count(1)
        for en in NEW:
            for width in (320,375):
                with self.subTest(route=en,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit("/ar"+en)
                    expect(self.page.locator("html")).to_have_attribute("dir","rtl");expect(self.page.locator("html")).to_have_attribute("lang","ar")
                    expect(self.page.locator('[role="group"][aria-label*="Language selection"] a[lang="en"]')).to_have_attribute("href",en)
                    self.assertEqual(self.page.locator('link[rel="alternate"][hreflang="ar"]').get_attribute("href"),"https://easystatisticsacademy.com/ar"+en)
                    self.fit("main",width)
                    self.visit(en);self.fit("main",width);expect(self.page.locator('main a[href="/ar%s"]'%en).first).to_be_visible()

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
