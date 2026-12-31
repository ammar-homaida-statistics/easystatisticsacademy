"""Batch #151: prices stay text and formulas still render, Arabic Code Lab groups 2 and 3, Code Lab group 9, self-checks on three Modeling hubs,
one search index per language, Arabic Code Lab tab; at 320 and 375 px."""
import argparse
import json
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
AS="/modeling/assumptions/";SL="/modeling/simple-linear-regression/";CL="/code-lab/beginner/";LA="/code-lab/intermediate/linear-algebra/"
NEW=[CL+"data-types/"+s+"/" for s in ("factors-and-categories","text-to-numbers","logical-values")]+[CL+"data-frames/"+s+"/" for s in ("filtering-rows-with-missing-values","grouped-summaries","joining-tables")]
G9=[LA+s+"/" for s in ("normal-equations-or-qr","redundant-columns","centring-and-scaling")]
QUIZ={"/modeling/foundations/":("esa-mfound-check","bcacba"),SL:("esa-slr-check","cabacb"),AS:("esa-assump-check","bacbac")}
BOTH=NEW+list(QUIZ)+["/code-lab/"]+[AS+s+"/" for s in ("independence","outliers","normality","homoscedasticity")]+[SL+s+"/" for s in ("r-squared","slope","residuals")]
PRICES={"/descriptive/center/mean-vs-median/":"$30,000, $35,000, $40,000, $45,000, $500,000","/descriptive/shape/shape-in-reporting/":"(IQR $27,000; quartiles $44,000 and $71,000)","/descriptive/spread/reporting-spread-properly/":"was $58,000 (quartiles: $44,000–$71,000; IQR = $27,000)",
    "/inference/foundations/point-vs-interval-estimation/":"$125 (95% CI: $118 to $132)","/probability/random-variables/expectation/":"Actual payout = $0 or $100","/probability/random-variables/variance-and-standard-deviation/":"returns either $0 or $200"}
OTHER=["/","/ar/","/code-lab/intermediate/","/code-lab/intermediate/testing/reference-check/","/ar/code-lab/beginner/vectors-and-arrays/comparing-decimals/"]+list(PRICES)

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser151(unittest.TestCase):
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
        for u in G9:
            with self.subTest(route=u):self.check(u,True)
        for u in BOTH:
            for p in ("","/ar"):
                with self.subTest(route=p+u):self.check(p+u,True)
            root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_prices_are_text_and_formulas_render(self):
        for u,want in PRICES.items():
            with self.subTest(route=u):
                self.visit(u);self.rendered();self.assertIn(want," ".join(self.page.locator("main").inner_text().split()))
        for u in ("/probability/random-variables/expectation/","/descriptive/center/arithmetic-mean/","/courses/regression/module-1/ols-properties/"):
            self.visit(u);self.rendered();self.assertGreater(self.page.locator("main mjx-container").count(),0,u);self.assertEqual(self.page.locator("main mjx-merror").count(),0,u);self.assertNotRegex(self.page.locator("main").inner_text(),r"\$\$|\\\\\(|\\\\\[")
        self.visit("/descriptive/spread/reporting-spread-properly/");self.assertEqual(self.page.locator('script[src*="mathjax"]').count(),0)   # no formula on the page, so no library
    def test_code_lab_tabs(self):
        for u in ["/ar"+u for u in NEW]+G9:
            self.visit(u);self.assertEqual(self.page.locator(".clab-tabs.is-enhanced").count(),3);tabs=self.page.locator('main [role="tab"]');self.assertEqual(tabs.count(),6);tabs.nth(1).click()
            expect(self.page.locator('main .clab-panel[data-lang="py"]').first).to_be_visible();expect(self.page.locator('main .clab-panel[data-lang="r"]').first).to_be_hidden()
            self.assertEqual(self.page.locator("main pre code").first.evaluate("e=>getComputedStyle(e).direction"),"ltr")
        for u in NEW:
            for p,other in (("","/ar"+u),("/ar",u)):self.visit(p+u);self.assertGreaterEqual(self.page.locator('header [role="group"] a[href="%s"]'%other).count(),1);self.assertEqual(self.page.locator('main a[href="%s"]'%other).count(),1)
    def test_header_tab(self):
        self.visit("/ar/code-lab/");expect(self.page.locator('#site-primary-nav a[aria-current="page"]')).to_have_attribute("href","/ar/code-lab/")
        self.visit("/ar/glossary/");self.assertEqual(self.page.locator('#site-primary-nav a[href="/ar/code-lab/"]').count(),1);self.visit("/glossary/");self.assertEqual(self.page.locator('#site-primary-nav a[href="/code-lab/"]').count(),1)
    def test_self_checks(self):
        for u,(pid,key) in QUIZ.items():
            for p,right,wrong,score in (("","Correct.","Not quite.","Answered 6 of 6, 5 correct."),("/ar","صحيح.","ليس تمامًا.","أجبت عن 6 من 6، والصحيح منها 5.")):
                self.visit(p+u);f=self.page.locator("#%s fieldset"%pid);self.assertEqual(f.count(),6)
                for i,a in enumerate(key):
                    q=f.nth(i);bad=i==0;pick="abc"["abc".index(a)-1] if bad else a
                    q.locator('input[value="%s"]'%pick).check();expect(q.locator(".esa-check-feedback")).to_contain_text(wrong if bad else right);self.assertTrue(q.locator(".esa-check-feedback a").get_attribute("href").startswith(p+u))
                expect(self.page.locator("#%s .esa-check-score"%pid)).to_have_text(score);self.fit("#"+pid,320)
                self.page.locator("#%s .esa-check-reset"%pid).click();expect(self.page.locator("#%s input:checked"%pid)).to_have_count(0)
    def test_search_indexes(self):
        load=lambda f:json.loads((args.site/f).read_text(encoding="utf-8"));full,en,ar=load("search.json"),load("en/search.json"),load("ar/search.json");urls=lambda x:sorted(p["url"] for p in x)
        self.assertEqual(urls(en+ar),urls(full));self.assertTrue(all(p["url"].startswith("/ar/") for p in ar));self.assertFalse([p for p in en if p["url"].startswith("/ar/")]);self.assertGreater(min(len(en),len(ar)),400)
        E,A="/en/search.json","/ar/search.json";none=("No results found.","لم يُعثر على نتائج.")
        def run(route,steps):
            """Each step: query, indexes requested so far, language of every result (None: no result)."""
            seen=[];page=self.ctx.new_page();page.on("request",lambda r:seen.append(r.url[len(self.origin):]) if r.url.endswith("search.json") else None);page.goto(self.origin+route,wait_until="networkidle");self.assertEqual(seen,[])
            box=page.locator("#site-search");links=page.locator("#search-results a")
            for q,files,lang in steps:
                box.fill(q);status=page.locator("#search-status")
                if lang is None:expect(status).to_have_text(none[route=="/ar/"])
                else:
                    expect(status).to_have_text(re.compile(r"\d"));hrefs=links.evaluate_all("e=>e.map(x=>x.getAttribute('href'))");self.assertTrue(hrefs)
                    if lang!="both":self.assertTrue(all(h.startswith("/ar/")==(lang=="ar") for h in hrefs),(q,hrefs))
                self.assertEqual(sorted(seen),sorted(files),(route,q))
            page.close()
        run("/",[("variance",[E],"en"),("zzqqxx",[E,A],None)]);run("/",[("التباين",[E,A],"ar")])   # the English index is loaded when the field gets the focus
        run("/ar/",[("التباين",[A],"ar"),("variance",[E,A],"both"),("zzqqxx",[E,A],None)])
    def test_search_when_the_other_index_fails(self):
        self.page.route("**/ar/search.json",lambda r:r.fulfill(status=503,body=""));self.visit("/");box=self.page.locator("#site-search");box.fill("zzqqxx");expect(self.page.locator("#search-status")).to_have_text("No results found.");box.fill("variance");expect(self.page.locator("#search-results a").first).to_be_visible()

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
