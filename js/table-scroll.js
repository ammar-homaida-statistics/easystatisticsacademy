/* Batch #137: keyboard access to tables that scroll sideways.
   A scroll container that cannot receive focus cannot be scrolled with the keyboard in every browser (WCAG 2.1.1).
   Only containers that really overflow get a tab stop, and it is removed again when the table fits.
   Containers with a tabindex written in the page are left alone. */
(function(){
"use strict";
const main=document.getElementById("main-content");
if(!main||typeof window.ResizeObserver!=="function")return;
const AR=document.documentElement.lang==="ar",ours=new Set();
const boxes=()=>[...main.querySelectorAll(".table-wrap,table")].filter(e=>ours.has(e)||!e.hasAttribute("tabindex"));
const clean=s=>s.replace(/\\[()]/g,"").replace(/\s+/g," ").trim();
/* Caption of the table, otherwise the nearest heading before it. */
function name(e){
 const caption=e.querySelector("caption");if(caption&&clean(caption.textContent))return clean(caption.textContent);
 let last=null;for(const h of main.querySelectorAll("h1,h2,h3,h4")){if(h.compareDocumentPosition(e)&Node.DOCUMENT_POSITION_FOLLOWING)last=h;else break;}
 return last?clean(last.textContent):"";
}
function overflows(e){
 if(e.scrollWidth<=e.clientWidth+1||!e.clientWidth)return false;
 const o=getComputedStyle(e).overflowX;return o==="auto"||o==="scroll";
}
function update(e){
 if(overflows(e)){
  if(ours.has(e))return;
  ours.add(e);e.tabIndex=0;
  const label=name(e)+(AR?" (جدول قابل للتمرير)":" (scrollable table)");
  /* A table keeps its own role; a plain box needs one for its name. */
  if(e.tagName!=="TABLE"&&!e.hasAttribute("role")){e.setAttribute("role","region");e.dataset.scrollRole="1";}
  if(!e.hasAttribute("aria-label")&&!e.hasAttribute("aria-labelledby")){e.setAttribute("aria-label",label.trim());e.dataset.scrollLabel="1";}
 }else if(ours.has(e)&&document.activeElement!==e){
  ours.delete(e);e.removeAttribute("tabindex");
  if(e.dataset.scrollRole){e.removeAttribute("role");delete e.dataset.scrollRole;}
  if(e.dataset.scrollLabel){e.removeAttribute("aria-label");delete e.dataset.scrollLabel;}
 }
}
let waiting=false;
function all(){if(waiting)return;waiting=true;requestAnimationFrame(()=>{waiting=false;boxes().forEach(update);});}
const watch=new ResizeObserver(all);
boxes().forEach(e=>{watch.observe(e);for(const c of e.children)watch.observe(c);});
window.addEventListener("load",all);
all();
})();
