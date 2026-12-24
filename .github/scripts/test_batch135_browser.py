"""Batch #135: pairing, quantile and assumption labs, the Arabic Welch simulation, regression lessons 3.1 and 3.2, corrected pages,
Arabic Mathematical Statistics lessons and Arabic section pages, at 320 and 375 px."""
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
CT="/inference/classical-tests/";RV="/probability/random-variables/";MS="/mathematical-statistics/";CR="/courses/regression/module-3/"
ST=MS+"statistical-models/";LI=MS+"likelihood-and-log-likelihood/"
ARABIC=[ST+s for s in ("","what-is-a-statistical-model/","parameter-space-and-identifiability/","iid-and-modeling-assumptions/","examples-of-parametric-models/","likelihood-preview-why-models-matter/")]
ARABIC+=[LI+s for s in ("","probability-vs-likelihood/","likelihood-and-log-likelihood/","score-function/","observed-vs-expected-information/","regularity-conditions-preview/")]
ARABIC+=["/probability/","/inference/","/modeling/","/descriptive/","/foundations/",CT+"welch-pooled-monte-carlo/"]
FIXED=[CT+s+"/" for s in ("paired-t-test","post-hoc-tests-and-multiple-comparisons-preview","one-way-anova-f-test","decision-framework-and-assumptions","cohens-kappa")]+[RV+s+"/" for s in ("continuous-random-variables","cumulative-distribution-function","expectation")]
OTHER=[CT+"welch-pooled-monte-carlo/",CR,"/courses/regression/","/courses/","/","/ar/","/ar"+CT,"/ar"+CT+"two-sample-t-test-independent/","/ar/foundations/what-comes-next-descriptive-statistics/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser135(unittest.TestCase):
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

    def test_pairing_lab(self):
        for prefix,good,poor,bad in (("","more precise","does not help","Enter a whole number of pairs"),("/ar","أدق","لا يفيد الازدواج","أدخل عدد أزواج")):
            for width in (320,375):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(prefix+CT+"paired-t-test/");self.rendered();get=lambda k:self.page.locator("#esa-pair-"+k);rows=lambda:[r[1:] for r in self.rows("#esa-pair-table")]
                self.assertEqual(rows(),[["2.236","4.082"],["11","22"],["2.201","2.074"],["4.92","8.47"],["68.6%","29.0%"]]);expect(get("status")).to_contain_text(good);self.fit("#esa-pair-lab",width);self.assertEqual(self.page.locator("#esa-pair-chart [data-line]").count(),2)
                get("zero").click();self.assertEqual(rows()[4],["26.9%","29.0%"]);expect(get("status")).to_contain_text(poor);get("negative").click();self.assertEqual(rows()[4],["19.5%","29.0%"])
                for k,v in (("n","2"),("n","4.5"),("rho","1"),("sd","0"),("effect","")):
                    get("reset").click();self.change("#esa-pair-"+k,v);expect(get("status")).to_contain_text(bad);self.assertEqual(self.page.locator("#esa-pair-table > *, #esa-pair-chart > *").count(),0)
                get("reset").focus();self.page.keyboard.press("Enter");expect(get("n")).to_have_value("12")

    def test_quantile_lab(self):
        for prefix,smooth,jump,bad in (("","continuous at","jumps at 0","Choose a distribution"),("/ar","متصلة عند","قفزة عند","اختر توزيعًا")):
            for width in (320,375):
                self.page.set_viewport_size({"width":width,"height":820});self.visit(prefix+RV+"cumulative-distribution-function/");self.rendered();get=lambda k:self.page.locator("#esa-quant-"+k);col=lambda:[r[1] for r in self.rows("#esa-quant-table")]
                self.assertEqual(col(),["0.300","0.300","0.000","1.682","0.500","3.500","3.474","0.310"]);expect(get("status")).to_contain_text(smooth);self.fit("#esa-quant-lab",width)
                get("low").click();self.assertEqual(col()[3:5],["0.000","0.300"]);expect(get("status")).to_contain_text(jump)
                get("dist").select_option("die");self.change("#esa-quant-x","3");self.change("#esa-quant-u","0.51");self.assertEqual(col()[:5],["0.500","0.167","0.333","4.000","0.667"]);self.assertEqual(self.page.locator("#esa-quant-chart [data-jump]").count(),12);self.fit("#esa-quant-lab",width)
                get("dist").select_option("wait");self.change("#esa-quant-u","0.9");self.assertEqual(col()[3],"11.513")
                for k,v in (("u","0"),("u","1"),("x",""),("seed","1.5")):
                    get("reset").click();self.change("#esa-quant-"+k,v);expect(get("status")).to_contain_text(bad);self.assertEqual(self.page.locator("#esa-quant-table > *, #esa-quant-chart > *").count(),0)
                get("reset").focus();self.page.keyboard.press("Enter");expect(get("dist")).to_have_value("mixed")

    def test_violation_lab(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(CR+"assumptions-and-violations/");self.rendered();get=lambda k:self.page.locator("#esa-viol-"+k);rows=lambda:[r[1:] for r in self.rows("#esa-viol-table")]
            r=rows();self.assertEqual([v[:3] for v in r],[["0.000","0.283","0.267"],["0.000","0.407","0.310"],["0.000","1.634","1.045"]]);expect(get("status")).to_contain_text("more than 1.5 points for: mean, new case");self.fit("#esa-viol-lab",width)
            get("kind").select_option("serial");self.assertEqual(rows()[0][1:3],["0.585","0.235"]);self.assertLess(float(rows()[0][3].strip("%")),60);get("kind").select_option("curve");self.assertEqual(rows()[1][0],"−1.039")
            get("kind").select_option("none");expect(get("status")).to_contain_text("All three intervals");self.assertEqual(self.page.locator("#esa-viol-chart [data-bar]").count(),3)
            for k,v in (("strength","1.2"),("n","9"),("n",""),("x0","2"),("seed","0")):
                get("reset").click();self.change("#esa-viol-"+k,v);expect(get("status")).to_contain_text("Enter a strength");self.assertEqual(self.page.locator("#esa-viol-table > *, #esa-viol-chart > *").count(),0)
            get("reset").click();get("new").click();expect(get("seed")).to_have_value("136");get("reset").focus();self.page.keyboard.press("Enter");expect(get("seed")).to_have_value("135")

    def test_welch_simulation(self):
        seen=[]
        for prefix,done,bad,cell in (("","Completed 300","Enter valid bounded values","MC SE"),("/ar","اكتمل","أدخل قيمًا صالحة","الخطأ المعياري للمحاكاة")):
            self.visit(prefix+CT+"welch-pooled-monte-carlo/");self.rendered();get=lambda k:self.page.locator("#esa-sim-"+k);expect(get("status")).to_contain_text(done);expect(get("nullWelch")).to_contain_text(cell)
            seen.append([re.findall(r"[\d.]+",get(k).text_content()) for k in ("nullWelch","nullPooled","altWelch","altPooled")]);self.fit("#esa-t89-simulation",320)
            self.change("#esa-sim-n1","4");get("run").click();expect(get("status")).to_contain_text(bad);expect(get("results")).to_be_hidden();get("reset").click();expect(get("n1")).to_have_value("12")
        self.assertEqual(seen[0],seen[1])

    def test_arabic_likelihood_explorer(self):
        self.visit("/ar"+LI+"probability-vs-likelihood/");self.rendered();col=lambda:[r[1] for r in self.rows("#esa-lik-table")];expect(self.page.locator("#esa-lik-table")).to_contain_text("الدرجة")
        first=col();self.visit(LI+"probability-vs-likelihood/");self.assertEqual(first,col())

    def test_arabic_code_is_left_aligned(self):
        self.visit("/ar/descriptive/data-variables/");self.visit("/ar/descriptive/center/trimmed-mean/")
        for pre in self.page.locator("main pre").all():self.assertEqual(pre.evaluate("e=>[getComputedStyle(e).direction,getComputedStyle(e).textAlign]"),["ltr","left"])

    def test_changed_pages_fit(self):
        for route in FIXED+["/ar"+r for r in FIXED]+OTHER:
            with self.subTest(route=route):self.check(route)
    def test_course_pages_fit(self):
        for route in (CR+"assumptions-and-violations/",CR+"residuals-leverage-hat-matrix/"):
            with self.subTest(route=route):self.check(route,True)
    def test_new_arabic_pages(self):
        for en in ARABIC:
            with self.subTest(route=en):
                self.check("/ar"+en);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
                for lang,u in (("en",en),("ar","/ar"+en)):expect(self.page.locator('link[rel="alternate"][hreflang="%s"]'%lang)).to_have_attribute("href","https://easystatisticsacademy.com"+u)
                expect(self.page.locator('link[rel="canonical"]')).to_have_attribute("href","https://easystatisticsacademy.com/ar"+en);expect(self.page.locator('main a[lang="en"]').first).to_have_attribute("href",en)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
