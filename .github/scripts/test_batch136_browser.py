"""Batch #136: glossary filter, software guide, corrected Study Design lessons and the Arabic Maximum Likelihood unit, at 320 and 375 px."""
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
ML="/mathematical-statistics/maximum-likelihood-estimation/";GD="/software/import-to-description/";GL="/glossary/";SD="/applied-statistics/study-design/"
UNIT=[ML+s for s in ("","definition-of-mle/","finding-mle-by-optimization/","invariance-property-of-mle/","existence-and-uniqueness/","mle-examples-bernoulli-poisson-normal/")]
STUDY=[SD+s+"/" for s in ("experimental-vs-observational","common-designs","sampling-representativeness","bias-confounding","design-and-conclusions")]
OTHER=["/software/","/code-lab/","/learning-paths/","/learning-paths/beginner/","/learning-paths/intermediate/","/foundations/","/ar/foundations/","/ar/","/ar/mathematical-statistics/likelihood-and-log-likelihood/","/ar/mathematical-statistics/likelihood-and-log-likelihood/regularity-conditions-preview/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser136(unittest.TestCase):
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

    def test_glossary_filter(self):
        for prefix,cases,none,full in (("",(("cramer",["cramer-rao"]),("standard error",["standard-error","robust-standard-error","one-standard-error-rule"]),("المقدر",None)),"No term matches","127 terms shown"),
                                       ("/ar",(("الوسيط",None),("احصاءة",None),("boxplot",["boxplot"])),"لا يوجد مصطلح مطابق","127")):
            for width in (320,375):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(prefix+GL);q=self.page.locator("#esa-gloss-q");status=self.page.locator("#esa-gloss-status");shown=self.page.locator("#esa-gloss dl > div:visible")
                expect(shown).to_have_count(127);expect(status).to_contain_text(full);self.fit("#esa-gloss",width)
                for text,ids in cases:
                    q.fill(text);n=shown.count();self.assertTrue(0<n<15,(text,n));expect(status).to_contain_text(str(n))
                    if ids:self.assertEqual(shown.evaluate_all("e=>e.map(x=>x.id)"),ids)
                    self.assertEqual(self.page.locator("#esa-gloss [data-topic]:visible").count(),len(set(shown.evaluate_all("e=>e.map(x=>x.closest('[data-topic]').id)"))))
                q.fill("zzz");expect(shown).to_have_count(0);expect(status).to_contain_text(none);self.fit("#esa-gloss",width)
                reset=self.page.locator("#esa-gloss-reset");reset.focus();self.page.keyboard.press("Enter");expect(shown).to_have_count(127);expect(q).to_be_focused();expect(q).to_have_value("")
                self.page.locator("#esa-gloss-topic").select_option("theory");expect(shown).to_have_count(14)
                self.page.evaluate("()=>{location.hash='median'}");expect(self.page.locator("#median")).to_be_visible();expect(shown).to_have_count(127)
    def test_glossary_without_javascript(self):
        ctx=self.browser.new_context(java_script_enabled=False,viewport={"width":375,"height":820});page=ctx.new_page();page.goto(self.origin+GL)
        self.assertEqual(page.locator("#esa-gloss dl > div:visible").count(),127);expect(page.locator("#esa-gloss-controls")).to_be_hidden();ctx.close()
    def test_guide_tabs(self):
        for prefix in ("","/ar"):
            self.visit(prefix+GD);self.assertEqual(self.page.locator(".clab-tabs.is-enhanced").count(),6)
            tab=self.page.locator('.clab-tab[data-lang="py"]').first;tab.focus();self.page.keyboard.press("Enter");self.assertEqual(self.page.locator('.clab-panel[data-lang="py"]:visible').count(),6);self.assertEqual(self.page.locator('.clab-panel[data-lang="r"]:visible').count(),0)
            for pre in self.page.locator("main pre:visible").all():self.assertIn(pre.evaluate("e=>getComputedStyle(e).direction+' '+getComputedStyle(e).textAlign"),("ltr left","ltr start"))
            for f in ("study-habits.csv","import-to-description.R","import-to-description.py"):self.assertTrue((args.site/GD.strip("/")/f).is_file(),f);expect(self.page.locator('main a[href="%s%s"]'%(GD,f))).to_have_count(1)
            self.page.evaluate("()=>localStorage.clear()")
    def test_guide_fits(self):
        for prefix in ("","/ar"):
            for lang in ("r","py"):
                self.check(prefix+GD,True);self.page.locator('.clab-tab[data-lang="%s"]'%lang).first.click()
                for width in (320,375):self.page.set_viewport_size({"width":width,"height":820});self.fit("main",width)
    def test_study_design_with_blocked_storage(self):
        """Saving progress must not raise an error when storage is denied (tearDown checks page errors)."""
        self.page.add_init_script("Storage.prototype.setItem=()=>{throw new DOMException('denied','SecurityError')}")
        for route in STUDY:
            with self.subTest(route=route):self.visit(route);expect(self.page.locator("main h1")).to_be_visible()
    def test_changed_pages_fit(self):
        for route in STUDY+UNIT+OTHER:
            with self.subTest(route=route):self.check(route)
    def test_arabic_pages(self):
        for en in UNIT+[GD,GL]:
            with self.subTest(route=en):
                self.check("/ar"+en);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
                for lang,u in (("en",en),("ar","/ar"+en)):expect(self.page.locator('link[rel="alternate"][hreflang="%s"]'%lang)).to_have_attribute("href","https://easystatisticsacademy.com"+u)
                expect(self.page.locator('link[rel="canonical"]')).to_have_attribute("href","https://easystatisticsacademy.com/ar"+en);expect(self.page.locator('main a[lang="en"]').first).to_have_attribute("href",en)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
