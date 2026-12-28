"""Batch #147: Arabic Practice unit with the bilingual decision lab, Code Lab group 8, printable summary of power and sample size, corrected
lessons and exercises, and pages that gained a link; at 320 and 375 px."""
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
PR="/applied-statistics/practice/";SM="/inference/power-sample-size/summary/";TS="/code-lab/intermediate/testing/";M2="/courses/regression/module-2/";CB="/code-lab/beginner/"
UNIT=[PR]+[PR+s+"/" for s in ("from-results-to-decisions","practical-vs-statistical-significance","decisions-under-uncertainty","understanding-limitations","context-and-domain-knowledge")]
OPEN=[TS+s+"/" for s in ("known-answers","edge-cases","reference-check")]+[M2+s+"/" for s in ("matrix-formulation","interpreting-coefficients-multiple","inference-coefficients")]+[CB+s+"/" for s in ("describing-data/rounding-for-reports","vectors-and-arrays/missing-values","data-types/logical-values")]
OTHER=["/","/code-lab/","/code-lab/intermediate/","/code-lab/intermediate/simulation/monte-carlo-error/","/inference/power-sample-size/","/ar/inference/power-sample-size/","/glossary/","/ar/glossary/","/ar/","/ar/applied-statistics/","/ar/applied-statistics/reporting/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser147(unittest.TestCase):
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

    def test_pages_fit(self):
        for u in UNIT+[SM]:
            for p in ("","/ar"):
                with self.subTest(route=p+u):self.check(p+u,True)
            root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
        for u in OPEN:
            with self.subTest(route=u):self.check(u,True)
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_decision_lab(self):
        at=lambda i:self.page.locator("#esa-dec-"+i)
        for p,agree,differ,bad,net in (("","The two rules agree here.","The two rules disagree here.","Enter an estimate","Expected net benefit per person"),("/ar","القاعدتان متفقتان هنا.","القاعدتان مختلفتان هنا.","أدخل تقديرًا","صافي المنفعة المتوقع لكل شخص")):
            self.visit(p+UNIT[3]);rows=lambda:[r.split("\t") for r in self.page.locator("#esa-dec-table tr").all_inner_texts()]
            r=rows();self.assertEqual([x[1].strip() for x in r],["3.00","5.10","21.00","15.4%","1.65","0.013"]);self.assertEqual(r[2][0].strip(),net);expect(at("status")).to_contain_text(agree)
            at("notsig").click();self.assertEqual(rows()[2][1].strip(),"10.00");expect(at("status")).to_contain_text(differ);at("sig").focus();self.page.keyboard.press("Enter");self.assertEqual(rows()[2][1].strip(),"−20.00");expect(at("status")).to_contain_text(differ)
            at("reset").click();at("prior").select_option("skeptical");self.assertEqual([x[1].strip() for x in rows()[1:3]],["4.03","10.31"]);self.assertEqual(self.page.locator("#esa-dec-chart path").count(),2)
            for v in ("","5000"):self.change("#esa-dec-est",v);expect(at("status")).to_contain_text(bad);self.assertEqual(self.page.locator("#esa-dec-table tr").count(),0)
            if p:
                at("reset").click();shown=self.page.locator("#esa-dec-lab").inner_text()+self.page.locator("#esa-dec-chart").text_content();self.assertEqual(re.findall(r"[A-Za-z]{3,}",shown),[])
            for w in (320,375):self.page.set_viewport_size({"width":w,"height":820});self.fit("#esa-dec-lab",w)
    def test_exercise_tabs(self):
        for u in OPEN[:3]:
            self.visit(u);self.assertEqual(self.page.locator(".clab-tabs.is-enhanced").count(),3)
    def test_print_button(self):
        for p in ("","/ar"):
            self.visit(p+SM);expect(self.page.locator("#esa-print-summary")).to_be_visible();self.assertEqual(self.page.locator(".esa-pw-cards .card").count(),6)
            ctx=self.browser.new_context(java_script_enabled=False,viewport={"width":320,"height":820});q=ctx.new_page();q.goto(self.origin+p+SM);expect(q.locator("#esa-print-summary")).to_be_hidden();ctx.close()
    def test_glossary_finds_the_new_term(self):
        for p in ("","/ar"):self.visit(p+"/glossary/");self.page.locator("#esa-gloss-q").fill("e-value");expect(self.page.locator("#e-value")).to_be_visible()

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
