"""Batch #145: Arabic Common Mistakes unit, Machine Learning block 3 with the bilingual threshold lab, self-check questions for the Center,
Spread and Shape hubs, corrected Descriptive lessons and search titles; at 320 and 375 px."""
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
D="/descriptive/";CM="/applied-statistics/common-mistakes/";ML="/machine-learning/evaluation-metrics/";LAB=ML+"roc-auc-and-thresholds/"
UNIT=[CM]+[CM+s+"/" for s in ("choosing-the-wrong-statistical-test","misinterpreting-p-values","multiple-comparisons-problem","misinterpreting-non-significant-results","overinterpretation-of-results")]
BLOCK=[ML]+[ML+s+"/" for s in ("confusion-matrix","roc-auc-and-thresholds","mae-and-rmse")]
FIXED=[D+s+"/" for s in ("center","spread","shape","spread/standard-deviation","spread/range","spread/coefficient-of-variation","center/trimmed-mean","center/reporting-center-properly","center/mean-vs-median")]+["/probability/random-variables/variance-and-standard-deviation/"]
OTHER=["/machine-learning/","/learning-paths/advanced/","/machine-learning/split-and-leakage/preprocessing-inside-the-split/","/ar/machine-learning/split-and-leakage/preprocessing-inside-the-split/","/ar/","/ar/applied-statistics/","/ar/applied-statistics/effect-sizes/","/ar/applied-statistics/effect-sizes/common-interpretation-mistakes/"]
QUIZ={D+"center/":("esa-center-check","acbacb"),D+"spread/":("esa-spread-check","bcabac"),D+"shape/":("esa-shape-check","bcabca")}

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser145(unittest.TestCase):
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
        for u in UNIT+BLOCK+FIXED:
            for p in ("","/ar"):
                with self.subTest(route=p+u):self.check(p+u,True)
            root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_threshold_lab(self):
        for p,cost,cheap,wrong in (("","The cheapest threshold is 1.36","about as low as it can be","Enter a separation"),("/ar","العتبة الأقل كلفة هي","أدنى مستوى لها تقريبًا","أدخل فرقًا")):
            self.visit(p+LAB);at=lambda i:self.page.locator("#esa-thr-"+i);cells=lambda:self.page.locator("#esa-thr-table td").all_inner_texts();counts=lambda:[at(k).inner_text() for k in ("tp","fn","fp","tn")]
            self.assertEqual(cells(),["80.0%","90.0%","29.6%","89.5%","95.0%","195.5"]);self.assertEqual(counts(),["400","100","953","8,547"]);expect(at("status")).to_contain_text(cost);expect(at("status")).to_contain_text("0.933")
            self.change("#esa-thr-prev","1");self.assertEqual(cells()[2],"7.5%");expect(at("status")).to_contain_text("0.933")
            at("reset").click();self.change("#esa-thr-cost","50");at("best").focus();self.page.keyboard.press("Enter");self.assertEqual(at("t").input_value(),"0.60");self.assertEqual(cells()[0],"93.6%");expect(at("status")).to_contain_text(cheap)
            self.change("#esa-thr-cost","1");at("best").click();self.assertEqual((at("t").input_value(),cells()[3],cells()[0]),("2.45","96.2%","37.1%"))
            pt=self.page.locator("#esa-thr-chart circle");self.assertEqual(pt.count(),1);self.assertAlmostEqual(float(pt.get_attribute("cy")),10+(1-.3707)*220,delta=.2)
            for bad in ("","-9","9.5"):self.change("#esa-thr-t",bad);expect(at("status")).to_contain_text(wrong);self.assertEqual(cells(),[]);self.assertEqual(counts(),["—"]*4)
            at("reset").click();self.assertEqual(cells()[0],"80.0%")
            for w in (320,375):self.page.set_viewport_size({"width":w,"height":820});self.fit("#esa-thr-lab",w)
    def test_self_checks(self):
        for u,(pid,key) in QUIZ.items():
            for p,right,wrong,score in (("","Correct.","Not quite.","Answered 6 of 6, 6 correct."),("/ar","صحيح.","ليس تمامًا.","أجبت عن 6 من 6، والصحيح منها 6.")):
                self.visit(p+u);f=self.page.locator("#%s fieldset"%pid);self.assertEqual(f.count(),6)
                for i,a in enumerate(key):
                    q=f.nth(i);q.locator('input[value="%s"]'%("a" if a!="a" else "b")).check();expect(q.locator(".esa-check-feedback")).to_contain_text(wrong)
                    q.locator('input[value="%s"]'%a).check();expect(q.locator(".esa-check-feedback")).to_contain_text(right);self.assertTrue(q.locator(".esa-check-feedback a").get_attribute("href").startswith(p+u))
                expect(self.page.locator("#%s .esa-check-score"%pid)).to_have_text(score);self.fit("#"+pid,320)
                self.page.locator("#%s .esa-check-reset"%pid).click();expect(self.page.locator("#%s input:checked"%pid)).to_have_count(0)
    def test_code_tabs_and_files(self):
        for p in ("","/ar"):
            self.visit(p+ML+"mae-and-rmse/");tabs=self.page.locator('main [role="tab"]');self.assertEqual(tabs.count(),2);tabs.nth(1).click()
            expect(self.page.locator('main .clab-panel[data-lang="py"]')).to_be_visible();expect(self.page.locator('main .clab-panel[data-lang="r"]')).to_be_hidden()
        for f in ("metrics.R","metrics.py"):self.assertEqual(self.ctx.request.get(self.origin+ML+"mae-and-rmse/"+f).status,200)
    def test_search_titles_keep_the_headings(self):
        for u,t,h in ((D+"center/mode/","Mode in Statistics: Definition and Examples","Mode"),("/ar"+D+"spread/range/","المدى في الإحصاء: الصيغة والحدود","المدى")):
            self.visit(u);self.assertEqual(self.page.title(),t+" | EasyStatisticsAcademy");expect(self.page.locator("main h1")).to_have_text(h)

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
