"""Batch #138: search index loaded on first use, bilingual case study, Code Lab group 6, corrected Method Selection lessons and the
Arabic Fisher Information unit, at 320 and 375 px."""
import argparse
import json
import threading
import unittest
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ap=argparse.ArgumentParser()
ap.add_argument("--site",type=Path,default=Path("_site"))
args,_=ap.parse_known_args()
FI="/mathematical-statistics/fisher-information-and-efficiency/";MS="/applied-statistics/method-selection/";CS="/applied-statistics/case-study/";CL="/code-lab/beginner/"
UNIT=[FI+s for s in ("","fisher-information-definition/","efficiency-and-achieving-the-bound/","information-additivity-and-iid/","information-and-mle-connection-preview/")]
LABS=[CL+"functions-and-loops/"+s+"/" for s in ("first-function","loops-and-empty-input","loop-or-vectorised")]
METHOD=[MS+s+"/" for s in ("research-questions","variable-types","comparisons-vs-relationships","common-tests","decision-framework")]
OTHER=["/","/applied-statistics/","/code-lab/",CL,CL+"first-plots/bar-chart-order/","/ar/","/ar/mathematical-statistics/estimator-properties/","/ar/mathematical-statistics/estimator-properties/sufficiency-preview/","/ar"+FI+"cramer-rao-lower-bound/"]
INDEX=json.dumps([{"title":"Variance","url":"/descriptive/spread/variance/","content":"Variance of a sample"}])

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser138(unittest.TestCase):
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
    def rendered(self):
        self.page.evaluate("async()=>{if(window.MathJax&&window.MathJax.startup)await window.MathJax.startup.promise}")
    def check(self,route,open_details=False):
        self.page.set_viewport_size({"width":320,"height":820});self.visit(route);self.rendered()
        if open_details:self.page.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})")
        expect(self.page.locator("main h1")).to_be_visible()
        for width in (320,375):self.page.set_viewport_size({"width":width,"height":820});self.fit("main",width)

    def test_search_index_is_loaded_on_first_use(self):
        for route,word,loading in (("/","variance","Loading search…"),("/ar/","variance","جارٍ تحميل البحث…")):
            with self.subTest(route=route):
                calls=[];self.page.route("**/search.json",lambda r:calls.append(r));self.visit(route);self.page.wait_for_timeout(300);self.assertEqual(calls,[])
                box=self.page.locator("#site-search");status=self.page.locator("#search-status");links=self.page.locator("#search-results a")
                box.focus();self.page.wait_for_timeout(200);self.assertEqual(len(calls),1);expect(self.page.locator("#search-results")).to_be_hidden()
                box.fill(word);expect(status).to_have_text(loading);n=2 if route=="/ar/" else 1;self.assertEqual(len(calls),n)   # one index per language (batch #151): Latin letters on an Arabic page need both
                for r in calls:r.fulfill(status=200,content_type="application/json",body=INDEX if r.request.url.endswith("/en/search.json") else "[]")
                expect(links).to_have_count(1)
                self.page.locator("main h1").click();box.focus();expect(links).to_have_count(1);self.assertEqual(len(calls),n);self.page.unroute("**/search.json")
    def test_search_can_retry_after_an_error(self):
        state={"ok":False};self.page.route("**/search.json",lambda r:r.fulfill(status=200 if state["ok"] else 503,content_type="application/json",body=INDEX));self.visit("/")
        box=self.page.locator("#site-search");box.fill("variance");expect(self.page.locator("#search-status")).to_contain_text("temporarily unavailable")
        state["ok"]=True;self.page.locator("main h1").click();box.focus();expect(self.page.locator("#search-results a")).to_have_count(1)
    def test_case_study(self):
        for prefix,r_tab in (("",0),("/ar",0)):
            for width in (320,375):
                with self.subTest(prefix=prefix,width=width):
                    self.check(prefix+CS,True);self.page.set_viewport_size({"width":width,"height":820});expect(self.page.locator("main svg rect")).to_have_count(9);self.fit("main svg",width)
                    tabs=self.page.locator(".clab-tabs").first.locator('[role="tab"]');expect(tabs).to_have_count(2);tabs.nth(1).click();expect(self.page.locator(".clab-tabs").first.locator(".clab-panel").nth(1)).to_be_visible()
        for name in ("adelie-pairs.csv","case-study.R","case-study.py"):self.assertEqual(self.ctx.request.get(self.origin+CS+name).status,200)
    def test_changed_pages_fit(self):
        for route in LABS+METHOD+UNIT+OTHER:
            with self.subTest(route=route):self.check(route,route in LABS)
    def test_arabic_pages(self):
        for en in UNIT+[CS]:
            with self.subTest(route=en):
                self.check("/ar"+en);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
                for lang,u in (("en",en),("ar","/ar"+en)):expect(self.page.locator('link[rel="alternate"][hreflang="%s"]'%lang)).to_have_attribute("href","https://easystatisticsacademy.com"+u)
                expect(self.page.locator('link[rel="canonical"]')).to_have_attribute("href","https://easystatisticsacademy.com/ar"+en);expect(self.page.locator('main a[lang="en"]').first).to_have_attribute("href",en)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
