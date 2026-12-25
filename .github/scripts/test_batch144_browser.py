"""Batch #144: Arabic Effect Sizes & Interpretation unit with the bilingual interval lab, software guide 3, corrected lessons, search results in
the language of the page first, and the planning file that is no longer published; at 320 and 375 px."""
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
EF="/applied-statistics/effect-sizes/";CI=EF+"confidence-intervals-in-interpretation/";G3="/software/two-categorical-variables/"
UNIT=[EF]+[EF+s+"/" for s in ("what-is-effect-size","statistical-vs-practical-significance","direction-and-strength","confidence-intervals-in-interpretation","common-interpretation-mistakes")]
FIXED=["/probability/expectation-variance/","/probability/expectation-variance/correlation/","/probability/expectation-variance/covariance/","/inference/interpretation-reporting/interpreting-effect-sizes/","/inference/power-sample-size/effect-size-and-practical-importance/"]
OTHER=["/software/","/software/compare-two-groups/","/ar/software/compare-two-groups/","/ar/","/ar/applied-statistics/","/ar/applied-statistics/assumptions/","/ar/applied-statistics/assumptions/checking/","/ar/applied-statistics/case-study/","/learning-paths/beginner/","/learning-paths/intermediate/","/code-lab/beginner/describing-data/quantiles-and-quartiles/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser144(unittest.TestCase):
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

    def test_pages_fit_in_both_languages(self):
        for u in UNIT+[G3]+FIXED:
            for p in ("","/ar"):
                with self.subTest(route=p+u):self.check(p+u,True)
            root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_arabic_interval_lab(self):
        self.visit("/ar"+CI);at=lambda i:self.page.locator("#esa-effect-"+i);cells=lambda:self.page.locator("#esa-effect-table td").all_inner_texts()
        clean=lambda:[re.sub("[\u2066-\u2069]","",x) for x in cells()]
        self.assertEqual(clean(),["0.03 إلى 7.97","0.68 إلى 7.32","0.048","0.40"]);expect(at("status")).to_contain_text("حجمه غير محسوم")
        at("large").focus();self.page.keyboard.press("Enter");expect(at("status")).to_contain_text("كبير بما يكفي");self.assertEqual(clean()[0],"2.03 إلى 5.97")
        at("small").click();expect(at("status")).to_contain_text("أصغر من أن يهمّ");at("wide").click();expect(at("status")).to_contain_text("غير حاسم");self.assertEqual(clean()[0],"−10.79 إلى 26.79")
        for sel,v in (("diff","0.5"),("sd","10"),("n","2000"),("margin","2")):self.change("#esa-effect-"+sel,v)
        self.assertEqual(clean()[1],"−0.02 إلى 1.02");expect(at("status")).to_contain_text("وليس مجرد غياب للدلالة")
        self.change("#esa-effect-n","1");expect(at("status")).to_contain_text("أدخل فرقًا");self.assertEqual(clean(),[]);at("reset").click();self.assertEqual(clean()[2],"0.048")
        for w in (320,375):self.page.set_viewport_size({"width":w,"height":820});self.fit("#esa-effect-lab",w)
    def test_guide_tabs_and_files(self):
        for p in ("","/ar"):
            self.visit(p+G3);tabs=self.page.locator('main [role="tab"]');self.assertGreaterEqual(tabs.count(),10);tabs.nth(1).click()
            expect(self.page.locator('main .clab-panel[data-lang="py"]').first).to_be_visible();expect(self.page.locator('main .clab-panel[data-lang="r"]').first).to_be_hidden()
            bars=self.page.locator('main svg[role="img"] rect').evaluate_all("e=>e.map(x=>+x.getAttribute('width'))");self.assertAlmostEqual(bars[1]/bars[0],(44/70)/.82,3)
        for f in ("mentoring.csv","two-categorical-variables.R","two-categorical-variables.py"):self.assertEqual(self.ctx.request.get(self.origin+G3+f).status,200)
    def test_search_prefers_the_language_of_the_page(self):
        def results(route,q):
            self.visit(route);self.page.set_viewport_size({"width":1100,"height":820});box=self.page.locator("#site-search");box.fill(q);expect(self.page.locator("#search-results a").first).to_be_visible()
            return self.page.locator("#search-results a").evaluate_all("e=>e.map(x=>x.getAttribute('href'))")
        for q in ("Bonferroni","SciPy"):                                          # found in the text of pages in both languages
            en=results("/software/",q);ar=results("/ar/",q);self.assertFalse(en[0].startswith("/ar/"),(q,en));self.assertTrue(ar[0].startswith("/ar/"),(q,ar))
    def test_planning_file_is_gone(self):
        self.assertFalse(list(args.site.glob("site-structure*")));self.assertNotIn("site-structure",(args.site/"sitemap.xml").read_text(encoding="utf-8"));self.assertNotIn("site-structure",(args.site/"search.json").read_text(encoding="utf-8"))

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
