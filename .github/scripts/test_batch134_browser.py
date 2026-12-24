"""Batch #134: beta shape, random assignment and polynomial labs, regression lessons 2.11 and 2.12, corrected pages, eleven Arabic
Foundations lessons and nine Arabic unit hubs with their tools, at 320 and 375 px."""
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
FN="/foundations/";CR="/courses/regression/module-2/";DI="/probability/distributions/";CI="/inference/confidence-intervals/";POLY=CR+"polynomial-terms-model-specification/"
FND=[FN+s+"/" for s in ("samples","parameters-vs-statistics","surveys","observational-studies","experiments","bias","outliers-conceptual-introduction","descriptive-statistics-conceptual-overview","inferential-statistics-conceptual-overview","why-probability-is-needed","how-all-of-this-fits-together")]
HUBS=["/probability/conditional/","/probability/random-variables/",DI,CI]+["/inference/%s/"%s for s in ("hypothesis-testing","power-sample-size","interpretation-reporting","assumptions-robustness")]+["/modeling/model-fit-comparison/"]
CHANGED=[DI+s+"/" for s in ("beta-distribution","hypergeometric-distribution","exponential-distribution")]+["/ar"+DI+"beta-distribution/","/probability/conditional/base-rate-neglect-and-fallacies/",CR,CR+"interaction-terms/","/courses/regression/","/courses/","/","/ar/","/ar/foundations/sampling-variability/","/ar/foundations/missing-data/","/ar/modeling/model-fit-comparison/what-is-model-fit/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser134(unittest.TestCase):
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

    def test_beta_lab(self):
        for prefix,one,free,bad in (("","One peak, with the longer tail on the right.","unbounded near 0","Enter α and β"),("/ar","قمة واحدة، والذيل الأطول نحو اليمين.","بلا حد قرب الصفر","أدخل قيمتين")):
            for width in (320,375):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(prefix+DI+"beta-distribution/");self.rendered();get=lambda k:self.page.locator("#esa-beta-"+k);col=lambda:[r[1] for r in self.rows("#esa-beta-table")]
                self.assertEqual(col(),["0.286","0.160","0.200","0.8906","0.1094"]);expect(get("status")).to_have_text(one);self.fit("#esa-beta-lab",width)
                get("j").click();expect(get("status")).to_contain_text(free);self.assertEqual((col()[0],col()[3]),("0.143","0.9502"));get("u").click();self.assertEqual(col()[3],"0.5000");get("peak").click();self.assertEqual(col()[2],"0.500");self.fit("#esa-beta-lab",width)
                for k,v in (("a","0"),("b","201"),("c","2"),("a","")):
                    get("reset").click();self.change("#esa-beta-"+k,v);expect(get("status")).to_contain_text(bad);self.assertEqual(self.page.locator("#esa-beta-table > *, #esa-beta-chart > *").count(),0)
                get("reset").focus();self.page.keyboard.press("Enter");expect(get("a")).to_have_value("2")

    def test_assignment_lab(self):
        seen=[]
        for prefix,bad in (("","Enter an even number"),("/ar","أدخل عددًا زوجيًا")):
            for width in (320,375):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(prefix+FN+"experiments/");self.rendered();get=lambda k:self.page.locator("#esa-assign-"+k);r=[v[1:] for v in self.rows("#esa-assign-table")]
                self.assertEqual((r[3],r[4],r[5]),(["2.0","8.0"],["2.2","2.0"],["63.5%","100.0%"]));self.fit("#esa-assign-lab",width);seen.append(r);self.assertGreater(self.page.locator("#esa-assign-chart [data-bar]").count(),20)
                self.change("#esa-assign-n","41");expect(get("status")).to_contain_text(bad);self.assertEqual(self.page.locator("#esa-assign-table > *, #esa-assign-chart > *").count(),0)
                get("large").click();r=[v[1:] for v in self.rows("#esa-assign-table")];self.assertEqual(r[3],["2.0","8.0"]);self.assertLess(float(r[4][0]),.6);self.assertLess(float(r[5][0].strip("%")),2);self.fit("#esa-assign-lab",width)
                get("new").click();expect(get("seed")).to_have_value("135");get("reset").focus();self.page.keyboard.press("Enter");expect(get("n")).to_have_value("40");expect(get("seed")).to_have_value("134")
        self.assertTrue(all(r==seen[0] for r in seen))

    def test_polynomial_lab(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(POLY);self.rendered();get=lambda k:self.page.locator("#esa-poly-"+k);col=lambda:[r[1] for r in self.rows("#esa-poly-table")]
            self.assertEqual(col(),["7442.0","2274.4","10.08","< 0.001","22.6","22.1 to 23.1","−22.0"]);expect(get("status")).to_contain_text("inside the data");self.assertEqual(self.page.locator("#esa-poly-chart circle").count(),393);self.fit("#esa-poly-lab",width)
            get("edge").click();self.assertEqual(col()[4],"18.9");expect(get("status")).to_contain_text("extrapolation");get("five").click();self.assertEqual(col()[3:6],["0.002","58.0","20.1 to 95.9"]);self.fit("#esa-poly-lab",width)
            for k,v in (("degree","9"),("degree","2.5"),("hp","20"),("hp","")):
                get("reset").click();self.change("#esa-poly-"+k,v);expect(get("status")).to_contain_text("Enter a degree");self.assertEqual(self.page.locator("#esa-poly-table > *, #esa-poly-chart > *").count(),0)
            get("reset").focus();self.page.keyboard.press("Enter");expect(get("degree")).to_have_value("2")

    def test_arabic_distribution_guide(self):
        self.visit("/ar"+DI);select=self.page.locator("#esa-distribution-scenario");link=self.page.locator("#esa-distribution-lesson-link");expect(link).to_be_hidden();seen=set()
        values=[v for v in select.locator("option").evaluate_all("o=>o.map(e=>e.value)") if v];self.assertEqual(len(values),12)
        for v in values:
            select.select_option(v);expect(link).to_be_visible();self.assertEqual(link.get_attribute("href"),"/ar%s%s-distribution/"%(DI,v));seen.add(self.page.locator("#esa-distribution-parameters").text_content());self.fit("#esa-distribution-guide",320)
        self.assertEqual(len(seen),12)

    def test_arabic_interval_tools(self):
        self.visit("/ar"+CI);q=self.page.locator("#esa-ci-self-check fieldset");expect(q).to_have_count(6)
        for i in range(6):
            f=q.nth(i);right=f.get_attribute("data-answer")
            for o in f.locator("input").all():o.check();expect(f.locator(".esa-check-feedback")).to_contain_text("صحيح. " if o.get_attribute("value")==right else "ليس تمامًا. ")
        s=lambda k,v:self.page.locator("#esa-ci-"+k).select_option(v)
        for goal,design,sigma,slug in (("mean","one","known","ci-for-mean-sigma-known-z"),("mean","one","unknown","ci-for-mean-sigma-unknown-t"),("mean","independent",None,"ci-for-difference-of-means-independent"),("mean","paired",None,"ci-for-paired-mean-difference"),("proportion","one",None,"ci-for-proportion"),("proportion","independent",None,"ci-for-difference-of-proportions"),("proportion","paired",None,None)):
            s("goal",goal);s("design",design)
            if sigma:s("known-sigma",sigma)
            a=self.page.locator("#esa-ci-method-link-wrapper a");expect(a).to_have_count(1 if slug else 0)
            if slug:self.assertEqual(a.get_attribute("href"),"/ar%s%s/"%(CI,slug))
        self.fit("main",320)

    def test_english_pages_fit(self):
        for route in FND+HUBS+CHANGED:
            with self.subTest(route=route):self.check(route)
    def test_course_pages_fit(self):
        for route in (POLY,CR+"case-study/"):
            with self.subTest(route=route):self.check(route,True)
    def test_arabic_pages(self):
        for en in FND+HUBS:
            with self.subTest(route=en):
                self.check("/ar"+en);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
                for lang,u in (("en",en),("ar","/ar"+en)):expect(self.page.locator('link[rel="alternate"][hreflang="%s"]'%lang)).to_have_attribute("href","https://easystatisticsacademy.com"+u)
                expect(self.page.locator('link[rel="canonical"]')).to_have_attribute("href","https://easystatisticsacademy.com/ar"+en);expect(self.page.locator('main a[lang="en"]').first).to_have_attribute("href",en)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
