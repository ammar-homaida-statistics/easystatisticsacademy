"""Batch #124: smaller-model explorer, overdispersion explorer in Arabic, corrected English pages, and the complete Arabic
Modeling Foundations and Extensions units with their hubs, at 320 and 375 px."""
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
FD="/modeling/foundations/"
EX="/modeling/extensions/"
FOUND=("what-is-a-model","variables","signal-noise","parameters","prediction-vs-explanation")
EXT=("why-extensions","logistic-regression","probability-vs-logit","odds","interpreting-logistic-coefficients","glm","link-functions","comparing-linear-and-logistic","bridge-to-machine-learning")
NEW=[FD]+[FD+s+"/" for s in FOUND]+[EX]+[EX+s+"/" for s in EXT[4:]]
CORRECTED=["/modeling/assumptions/robustness/","/ar/modeling/assumptions/robustness/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser124(unittest.TestCase):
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
    def test_smaller_model_explorer(self):
        for route,small,full,bad in ((FD+"prediction-vs-explanation/","the smaller model predicts better","the full model predicts better","Enter β₂"),
                                     ("/ar"+FD+"prediction-vs-explanation/","النموذج الأصغر يتنبأ أفضل","النموذج الكامل يتنبأ أفضل","أدخل β₂")):
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route);status=self.page.locator("#esa-small-status")
                    rows=self.rows("#esa-small-table");self.assertEqual([r[1:] for r in rows],[["1.03","1.39"],["4.600","4.490"],["4.621","4.507"]])
                    expect(status).to_contain_text(small);expect(status).to_contain_text("0.75");self.fit("main",width)
                    self.assertEqual(self.page.locator("#esa-small-chart [data-series]").count(),2);self.assertEqual(self.page.locator("#esa-small-chart circle").count(),2)
                    self.change("#esa-small-n","100");expect(status).to_contain_text(full);self.assertEqual(self.rows("#esa-small-table")[1][1:],["4.120","4.170"])
                    self.change("#esa-small-rho","0.96");expect(status).to_contain_text(bad);self.assertEqual(self.page.locator("#esa-small-table tr").count(),0);self.assertEqual(self.page.locator("#esa-small-chart > *").count(),0)
                    self.page.locator("#esa-small-reset").focus();self.page.keyboard.press("Enter");expect(status).to_contain_text(small);expect(self.page.locator("#esa-small-n")).to_have_value("20")
                    self.page.locator("#esa-small-new").click();expect(self.page.locator("#esa-small-seed")).to_have_value("125");self.assertEqual(self.rows("#esa-small-table")[1][1:],["4.600","4.490"])
                    self.change("#esa-small-beta","2");self.change("#esa-small-rho","0");self.change("#esa-small-n","200");self.fit("#esa-small-lab",width)
                    box=self.page.locator("#esa-small-chart").bounding_box()
                    for c in self.page.locator("#esa-small-chart circle").all():
                        b=c.bounding_box();self.assertGreaterEqual(b["y"],box["y"]-1);self.assertLessEqual(b["y"]+b["height"],box["y"]+box["height"]+1)

    def test_overdispersion_in_arabic(self):
        got=[]
        for a in ("","/ar"):
            self.visit(a+EX+"glm/");got.append([r[1:] for r in self.rows("#esa-over-table")]);status=self.page.locator("#esa-over-status")
            expect(status).to_contain_text("تحوي فترات بواسون" if a else "the Poisson intervals contain");self.change("#esa-over-n","5");expect(status).to_contain_text("أدخل متوسطًا" if a else "Enter a mean")
        self.assertEqual(got[0],got[1]);self.assertEqual(got[0][0],["84.4%","95.7%"])

    def test_corrected_pages_fit(self):
        for route in CORRECTED:
            for width in (320,375):
                with self.subTest(route=route,width=width):
                    self.page.set_viewport_size({"width":width,"height":820});self.visit(route);self.fit("main",width)

    def test_arabic_pages(self):
        for base,chain in ((FD,FOUND),(EX,EXT)):
            a="/ar"+base
            for prev,cur in zip(chain,chain[1:]):
                self.visit(a+cur+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,prev))).to_have_count(1)
                self.visit(a+prev+"/");expect(self.page.locator('main .lesson-nav a[href="%s%s/"]'%(a,cur))).to_have_count(1)
        for base,n,links in ((FD,5,(FD+"what-is-a-model/","/modeling/simple-linear-regression/")),(EX,9,(EX+"why-extensions/","/modeling/model-fit-comparison/model-selection-thinking/"))):
            self.visit("/ar"+base);expect(self.page.locator("#lessons .lesson-card")).to_have_count(n)
            for route in links:
                self.visit("/ar"+route);expect(self.page.locator('main .lesson-nav a[href="/ar%s"]'%base)).to_have_count(1)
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
