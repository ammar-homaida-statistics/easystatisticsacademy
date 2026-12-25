"""Batch #141: correlated-errors lab and lesson 3.5, visible keyboard focus, corrected lessons and the Arabic Applied Statistics
pages; at 320 and 375 px."""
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
ROOT=Path(__file__).resolve().parents[2]
AS="/applied-statistics/";MS=AS+"method-selection/";UNIT=[AS,MS]+[MS+s+"/" for s in ("research-questions","variable-types","comparisons-vs-relationships","common-tests","decision-framework")]
L35="/courses/regression/module-3/correlated-errors/"
C="/inference/confidence-intervals/";W="/inference/power-sample-size/"
BOTH=[C+"ci-for-proportion/",C+"conditions-normality-clt-independence/",W+"precision-vs-detectability/",W+"power-curve-and-tradeoffs/",W+"what-is-statistical-power/","/probability/conditional/bayes-theorem/"]
OTHER=["/","/courses/regression/","/courses/regression/module-3/","/courses/regression/module-3/unequal-variances/","/ar/","/ar/applied-statistics/case-study/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser141(unittest.TestCase):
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

    def change(self,sel,value):
        self.page.locator(sel).fill(value);self.page.locator(sel).press("Tab")
    def rendered(self):
        self.page.evaluate("async()=>{if(window.MathJax&&window.MathJax.startup)await window.MathJax.startup.promise}")
    def check(self,route,open_details=False):
        self.page.set_viewport_size({"width":320,"height":820});self.visit(route);self.rendered()
        if open_details:self.page.evaluate("()=>document.querySelectorAll('main details').forEach(d=>{d.open=true})")
        expect(self.page.locator("main h1")).to_be_visible()
        for width in (320,375):self.page.set_viewport_size({"width":width,"height":820});self.fit("main",width)

    def test_new_pages_fit_in_both_languages(self):
        for u in UNIT:
            for p in ("","/ar"):
                with self.subTest(route=p+u):self.check(p+u)
            root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
        with self.subTest(route=L35):self.check(L35,True)
    def test_changed_pages_fit(self):
        for u in [p+u for u in BOTH for p in ("","/ar")]+OTHER:
            with self.subTest(route=u):self.check(u)
    def test_correlated_errors_lab(self):
        self.visit(L35);s=self.page.locator("#esa-corr-status");cells=self.page.locator("#esa-corr-table td")
        expect(s).to_contain_text("2.00 times the usual standard error, which is too small.");expect(cells).to_have_text(["0.586","66.9%","0.586","79.5%","0.525","95.5%","0.548","86.8%"])
        expect(self.page.locator("#esa-corr-chart polyline")).to_have_count(1);expect(self.page.locator("#esa-corr-chart")).to_have_attribute("aria-label",re.compile("At 0.6 the ratio is 2.00"))
        self.page.locator("#esa-corr-design").select_option("turns");expect(s).to_contain_text("too large.");expect(cells.nth(1)).to_have_text("99.9%")
        self.change("#esa-corr-r","0");expect(s).to_contain_text("almost the same");self.change("#esa-corr-r","-0.9");expect(s).to_contain_text("too small.")
        self.change("#esa-corr-n","41");expect(s).to_contain_text("even number");expect(cells).to_have_count(0);expect(self.page.locator("#esa-corr-chart polyline")).to_have_count(0)
        self.page.locator("#esa-corr-reset").focus();self.page.keyboard.press("Enter");expect(cells.first).to_have_text("0.586");self.page.locator("#esa-corr-new").click();expect(self.page.locator("#esa-corr-seed")).to_have_value("142")
        for v in ("200","10"):self.change("#esa-corr-n",v);self.fit("#esa-corr-lab",320)
        for f in ("lesson-3-5.R","lesson-3-5.py"):self.assertEqual(self.ctx.request.get(self.origin+"/courses/regression/code/"+f).status,200)
        self.assertTrue(self.page.locator(".esa-figure img").evaluate("async e=>{e.loading='eager';await e.decode();return e.naturalWidth===Number(e.getAttribute('width'))&&e.naturalHeight===Number(e.getAttribute('height'))}"))
    def test_keyboard_focus_is_visible(self):
        """Every stop of the first 30 Tab presses has a solid outline with a contrast of at least 3:1 to the page behind it."""
        self.page.set_viewport_size({"width":1280,"height":900})
        for route in (UNIT[2],"/ar"+UNIT[2],BOTH[0],"/glossary/"):
            self.visit(route);kinds=set()
            for _ in range(30):
                self.page.keyboard.press("Tab")
                r=self.page.evaluate("""()=>{const e=document.activeElement;if(!e||e===document.body)return null;const c=getComputedStyle(e),p=x=>(x.match(/[\\d.]+/g)||[]).map(Number);
                  let b=e.parentElement,bg=[255,255,255];while(b){const q=p(getComputedStyle(b).backgroundColor);if(q.length===3||q[3]===1){bg=q.slice(0,3);break;}b=b.parentElement;}
                  const L=v=>{const f=v.slice(0,3).map(x=>{x/=255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4;});return .2126*f[0]+.7152*f[1]+.0722*f[2];},o=p(c.outlineColor),l=[L(o),L(bg)].sort((x,y)=>y-x);
                  return {tag:e.tagName,cls:String(e.className),text:(e.textContent||e.id).trim().slice(0,30),style:c.outlineStyle,width:parseFloat(c.outlineWidth),alpha:o.length>3?o[3]:1,ratio:(l[0]+.05)/(l[1]+.05),bg};}""")
                if not r:break
                if "skip-link" in r["cls"]:continue
                kinds.add(r["tag"]);self.assertEqual(r["style"],"solid",(route,r));self.assertGreaterEqual(r["width"],2,(route,r));self.assertEqual(r["alpha"],1,(route,r));self.assertGreaterEqual(r["ratio"],3,(route,r))
            self.assertTrue({"A","INPUT"}<=kinds,(route,kinds))

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
