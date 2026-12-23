"""Batch #129: likelihood explorer, finished Likelihood, MLE and Statistical Models lessons, regression lessons 2.2-2.6 with
every solution open, the Arabic Visualization unit with its labs, and the changed Foundations and Arabic pages, at 320 and 375 px."""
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
MS="/mathematical-statistics/";LIK=MS+"likelihood-and-log-likelihood/probability-vs-likelihood/"
LESSONS=[MS+u+"/" for u in ("likelihood-and-log-likelihood/likelihood-and-log-likelihood","maximum-likelihood-estimation/definition-of-mle","maximum-likelihood-estimation/finding-mle-by-optimization",
         "maximum-likelihood-estimation/mle-examples-bernoulli-poisson-normal","statistical-models/what-is-a-statistical-model","statistical-models/parameter-space-and-identifiability",
         "statistical-models/iid-and-modeling-assumptions","statistical-models/examples-of-parametric-models","statistical-models/likelihood-preview-why-models-matter")]
COURSE=["/courses/regression/module-2/"+u+"/" for u in ("matrix-formulation","least-squares-matrix-form","ols-estimator-properties","interpreting-coefficients-multiple","inference-coefficients")]
VIS="/descriptive/visualization/"
UNIT=[VIS]+[VIS+u+"/" for u in ("why-visualization-matters","matching-graph-to-variable-type","bar-charts","pie-charts","histograms","density-curves","boxplots","scatterplots","time-series-line-charts","misleading-graphs","choosing-the-right-graph")]
CHANGED=["/foundations/%s/"%u for u in ("measurement-scales","populations","sampling-variability","parameters-vs-statistics","surveys","experiments","bias","missing-data","why-probability-is-needed","how-all-of-this-fits-together")]
CHANGED+=["/ar/"+u+"/" for u in ("inference/classical-tests/one-sample-t-test-for-mean","inference/classical-tests/one-sample-z-test-for-mean","inference/classical-tests/paired-t-test","probability/conditional/multiplication-rule",
          "probability/distributions/geometric-distribution","probability/distributions/normal-distribution","probability/random-variables/cumulative-distribution-function")]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser129(unittest.TestCase):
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

    def test_likelihood_explorer(self):
        for width in (320,375):
            self.page.set_viewport_size({"width":width,"height":820});self.visit(LIK);self.rendered();get=lambda k:self.page.locator("#esa-lik-"+k);values=lambda:[r[1] for r in self.rows("#esa-lik-table")]
            self.assertEqual(values(),["0.1172","0.4392","−6.931","8.00"]);expect(get("status")).to_contain_text("area under the likelihood is 0.0909. The MLE is 0.700.");self.fit("main",width)
            self.assertEqual((self.page.locator("#esa-lik-prob rect").count(),self.page.locator('#esa-lik-prob rect[fill="#b45309"]').get_attribute("data-count")),(11,"7"))
            self.page.locator("#esa-lik-p").fill("0.7");self.assertEqual(values(),["0.2668","1.0000","−6.109","0.00"]);expect(get("value")).to_have_text("0.70")
            get("reset").click();self.change("#esa-lik-n","100");self.change("#esa-lik-x","70");self.assertEqual(values()[1],"0.0003");expect(get("status")).to_contain_text("The MLE is 0.700.")
            get("reset").click();self.change("#esa-lik-x","0");expect(get("status")).to_contain_text("It lies on the boundary, where the score is −10, not 0")
            get("reset").click();get("p").focus();self.page.keyboard.press("Home");self.assertEqual(values(),["0.0000","0.0000","−∞","not defined"]);self.page.keyboard.press("ArrowRight");expect(get("value")).to_have_text("0.01")
            for k,bad in (("n","0"),("n","201"),("x","11"),("x","2.5"),("x","")):
                get("reset").click();self.change("#esa-lik-"+k,bad);expect(get("status")).to_contain_text("Enter a whole number of trials");self.assertEqual(self.page.locator("#esa-lik-prob > *, #esa-lik-curve > *, #esa-lik-table > *").count(),0)
            get("reset").focus();self.page.keyboard.press("Enter");expect(get("n")).to_have_value("10");self.fit("#esa-lik-lab",width)

    def test_lessons_fit(self):
        for route in LESSONS+CHANGED+UNIT:
            with self.subTest(route=route):
                self.check(route)
                if route in LESSONS:expect(self.page.locator("main")).not_to_contain_text("Under Construction")
    def test_regression_lessons_with_open_solutions(self):
        for route in COURSE:
            with self.subTest(route=route):
                self.check(route,True);box=self.page.locator(".esa-long-math").first;self.assertEqual(box.evaluate("e=>getComputedStyle(e).display"),"block")
                self.page.set_viewport_size({"width":1100,"height":820});self.assertEqual(box.evaluate("e=>getComputedStyle(e).display"),"inline")

    def test_arabic_unit(self):
        for en in UNIT:
            with self.subTest(route=en):
                self.check("/ar"+en);root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
                for lang,u in (("en",en),("ar","/ar"+en)):expect(self.page.locator('link[rel="alternate"][hreflang="%s"]'%lang)).to_have_attribute("href","https://easystatisticsacademy.com"+u)
                expect(self.page.locator('link[rel="canonical"]')).to_have_attribute("href","https://easystatisticsacademy.com/ar"+en)

    def test_labs_agree_in_both_languages(self):
        self.page.set_viewport_size({"width":320,"height":820});text=lambda s:self.page.locator(s).text_content().replace("\u2066","").replace("\u2069","").replace("−","-")
        for slug in ("histograms","boxplots","scatterplots","misleading-graphs"):
            seen=[]
            for prefix in ("","/ar"):
                self.visit(prefix+VIS+slug+"/");o=[]
                if slug=="histograms":
                    self.change("#esa-histogram-bins","4");o=[text("#esa-histogram-width"),self.rows("#esa-histogram-frequency-table")];self.change("#esa-histogram-bins","1");o+=[text("#esa-histogram-n")];msg=text("#esa-histogram-error")
                    self.page.locator("#esa-histogram-reset").click();o+=[text("#esa-histogram-n")]
                elif slug=="boxplots":
                    self.page.locator("#esa-boxplot-extreme").click();o=[text("#esa-boxplot-"+k) for k in ("n","q1","q3","iqr","fences","whiskers","outliers")]
                    self.page.locator("#esa-boxplot-method").select_option("hinges");o+=[text("#esa-boxplot-q1"),text("#esa-boxplot-q3")];self.change("#esa-boxplot-data","1, 2");msg=text("#esa-boxplot-error");self.page.locator("#esa-boxplot-reset").click()
                    self.assertEqual(text("#esa-boxplot-outliers"),"لا توجد" if prefix else "none")
                elif slug=="scatterplots":
                    o=[text("#esa-scatter-"+k) for k in ("base-r","new-r","change-r")];self.change("#esa-scatter-outlier-x","30");msg=text("#esa-scatter-error");self.page.locator("#esa-scatter-reset").click();o+=[text("#esa-scatter-new-r")]
                else:
                    o=[text("#esa-axis-"+k) for k in ("difference","relative","apparent")];self.change("#esa-axis-baseline","96");msg=text("#esa-axis-error");self.page.locator("#esa-axis-reset").click();o+=[text("#esa-axis-apparent")]
                self.assertRegex(msg,"أدخل" if prefix else "Enter|Provide");seen.append(o);self.fit("main",320)
            self.assertEqual(seen[0],seen[1],slug)
            if slug=="boxplots":self.assertEqual(seen[0][:7],["10","8","17","9","-5.5 / 30.5","5 / 20","120"])
            if slug=="misleading-graphs":self.assertEqual(seen[0],["5","5.26%","2.00×","2.00×"])
        self.visit("/ar"+VIS+"density-curves/");self.assertRegex(text("#esa-kde-status"),"تم التحديث: عرض النطاق 4.22")

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
