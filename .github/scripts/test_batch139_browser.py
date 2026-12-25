"""Batch #139: Arabic Asymptotic Theory with both labs, corrected Assumptions & Robustness lessons, software guide 2, printable summary,
and the language links, breadcrumb data and sharing image of every built page; at 320 and 375 px."""
import argparse
import json
import re
import threading
import unittest
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
from esa_layout import pairs

ap=argparse.ArgumentParser()
ap.add_argument("--site",type=Path,default=Path("_site"))
args,_=ap.parse_known_args()
ROOT=Path(__file__).resolve().parents[2];HOST="https://easystatisticsacademy.com"
AS="/mathematical-statistics/asymptotic-theory/";RB="/inference/assumptions-robustness/";GD="/software/compare-two-groups/";CI="/inference/confidence-intervals/";SM=CI+"summary/"
UNIT=[AS]+[AS+s+"/" for s in ("modes-of-convergence-review","consistency-of-mle-idea","asymptotic-normality-of-mle","slutsky-theorem-and-continuous-mapping","delta-method")]
FIXED=[RB+s+"/" for s in ("independence-and-dependence","heteroscedasticity-variance-issues","checking-normality-what-and-why","outliers-and-influence","robust-alternatives-nonparametric","sensitivity-analysis-and-specification")]
OTHER=["/software/","/software/import-to-description/","/ar/software/import-to-description/",CI,"/ar"+CI,"/ar/","/learning-paths/intermediate/","/ar/mathematical-statistics/fisher-information-and-efficiency/",
       "/ar/mathematical-statistics/fisher-information-and-efficiency/information-and-mle-connection-preview/","/ar/probability/lln-clt/convergence-intuition/","/ar/mathematical-statistics/statistical-models/parameter-space-and-identifiability/"]

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass

class Browser139(unittest.TestCase):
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

    def test_unit_fits_in_both_languages(self):
        for u in UNIT:
            for p in ("","/ar"):
                with self.subTest(route=p+u):self.check(p+u)
            root=self.page.locator("html");expect(root).to_have_attribute("lang","ar");expect(root).to_have_attribute("dir","rtl")
    def test_corrected_lessons_fit(self):
        for u in FIXED:
            for p in ("","/ar"):
                with self.subTest(route=p+u):self.check(p+u)
    def test_other_changed_pages_fit(self):
        for u in OTHER:
            with self.subTest(route=u):self.check(u)
    def test_arabic_convergence_lab(self):
        self.visit("/ar"+UNIT[1]);s=self.page.locator("#esa-modes-status");expect(s).to_contain_text("0.9901");expect(s).to_contain_text("لا يوجد تقارب شبه مؤكد")
        self.page.locator("#esa-modes-rule").select_option("2");expect(s).to_contain_text("شبه مؤكد");expect(s).not_to_contain_text("لا يوجد");self.change("#esa-modes-m","1");expect(s).to_contain_text("أدخل زمن بداية")
    def test_delta_lab_in_both_languages(self):
        for p,zero,bad in (("","The first derivative is zero","Enter a mean"),("/ar","المشتقة الأولى تساوي صفرًا","أدخل متوسطًا")):
            with self.subTest(page=p):
                self.visit(p+UNIT[5]);s=self.page.locator("#esa-delta-status");expect(s).to_contain_text(zero);expect(self.page.locator("#esa-delta-exact")).to_have_text("0.005")
                self.page.locator("#esa-delta-transform").select_option("exponential");expect(self.page.locator("#esa-delta-exact")).to_have_text("0.05389982");expect(self.page.locator("#esa-delta-approx")).to_have_text("0.05")
                self.change("#esa-delta-n","1");expect(s).to_contain_text(bad);expect(self.page.locator("#esa-delta-exact")).to_have_text("—")
    def test_guide(self):
        for p in ("","/ar"):
            for width in (320,375):
                with self.subTest(page=p,width=width):
                    self.check(p+GD,True);self.page.set_viewport_size({"width":width,"height":820});expect(self.page.locator("main svg circle")).to_have_count(19);self.fit("main svg",width)
                    box=self.page.locator(".clab-tabs").first;tabs=box.locator('[role="tab"]');expect(tabs).to_have_count(2);tabs.nth(1).click();expect(box.locator(".clab-panel").nth(1)).to_be_visible();expect(box.locator(".clab-panel").nth(0)).to_be_hidden()
        for f in ("study-habits-clean.csv","compare-two-groups.R","compare-two-groups.py"):self.assertEqual(self.ctx.request.get(self.origin+GD+f).status,200)
    def test_summary(self):
        for p in ("","/ar"):
            with self.subTest(page=p):
                self.check(p+SM);expect(self.page.locator("main .esa-ci-cards .card")).to_have_count(6);b=self.page.locator("#esa-print-summary");expect(b).to_be_visible()
                self.page.evaluate("()=>{window.print=()=>{window.printed=(window.printed||0)+1}}");b.focus();self.page.keyboard.press("Enter");self.assertEqual(self.page.evaluate("()=>window.printed"),1)
                self.page.emulate_media(media="print");expect(b).to_be_hidden();expect(self.page.locator(".esa-ci-cards")).to_be_visible();self.page.emulate_media(media="screen")
    def test_head_of_every_page(self):
        rows=pairs(ROOT);want={}
        for _,en,ar in rows:want[en]=want[ar]=(en,ar,en)
        seen=crumbs=0
        for f in args.site.rglob("index.html"):
            route="/"+f.parent.relative_to(args.site).as_posix().strip(".")+"/";route=route.replace("//","/");t=f.read_text(encoding="utf-8")
            if "</head>" not in t:continue
            seen+=1;links=re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"',t);self.assertEqual(links,[(k,HOST+u) for k,u in zip(("en","ar","x-default"),want[route])] if route in want else [],route)
            self.assertEqual(t.count('property="og:image" content="%s/images/brand/social-card.png"'%HOST),1,route)
            for d in map(json.loads,re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S)):
                if d["@type"]=="LearningResource":self.assertEqual(d["learningResourceType"],"Unit overview" if re.search("-(hub|section)$",next(i for i,e,a in rows if route in (e,a))) else "Lesson") if route in want else None
                if d["@type"]!="BreadcrumbList":continue
                crumbs+=1;items=d["itemListElement"];self.assertEqual([i["position"] for i in items],list(range(1,len(items)+1)),route);self.assertEqual(items[-1]["item"],HOST+route);self.assertGreaterEqual(len(items),2,route)
                for i in items:self.assertTrue(i["name"]);self.assertTrue((args.site/i["item"][len(HOST)+1:]/"index.html").is_file(),(route,i))
        self.assertGreaterEqual(seen,len(want));self.assertGreaterEqual(crumbs,seen-3)
        self.assertTrue((args.site/"images/brand/social-card.png").is_file())

if __name__=="__main__":
    import sys
    unittest.main(argv=[sys.argv[0]])
