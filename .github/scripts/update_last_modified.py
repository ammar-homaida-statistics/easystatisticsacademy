"""Write _data/last_modified.json: the date of the last change to the visible text of every published page. The sitemap reads it.

Run it from a full clone at the end of a batch, before the commit:  python .github/scripts/update_last_modified.py
Changes to markup, scripts, styles, attributes, links or front matter do not count. Only title, description and visible text do.
A page whose text differs from HEAD gets today's date (UTC). Pages without a known change get the date of the oldest commit that has them."""
import datetime
import html
import json
import re
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
SKIP={".git",".github","_site","_layouts","_includes","_data","node_modules"}

def visible(raw):
    m=re.match(r"---\s*\n(.*?)\n---\s*\n",raw,re.S);front=m[1] if m else "";body=raw[m.end():] if m else raw
    keep=re.findall(r"^(?:title|description):.*$",front,re.M)
    body=re.sub(r"<(script|style|noscript)\b.*?</\1>|<!--.*?-->|\{%.*?%\}|<a\b[^>]*class=\"btn.*?</a>"," ",body,flags=re.S)
    return re.sub(r"[\s\"']+"," "," ".join(keep)+" "+html.unescape(re.sub(r"<[^>]*>"," ",body))).strip()

def pages():
    excluded=set(re.findall(r"^  - (\S+\.md)$",(ROOT/"_config.yml").read_text(encoding="utf-8"),re.M))|{"README.md"}
    for f in sorted([*ROOT.rglob("*.md"),*ROOT.rglob("*.html")]):
        if SKIP&set(f.relative_to(ROOT).parts):continue
        raw=f.read_text(encoding="utf-8")
        if not raw.startswith("---"):                                 # GitHub Pages also publishes Markdown files without front matter
            if f.suffix==".md" and f.name not in excluded:yield f.relative_to(ROOT).as_posix(),raw
            continue
        if re.search(r"^permalink:|^layout: default",raw.split("\n---",1)[0],re.M):yield f.relative_to(ROOT).as_posix(),raw

def git(*a):return subprocess.run(["git","-C",str(ROOT),*a],capture_output=True,check=True).stdout.decode("utf-8","replace")

def main():
    if git("rev-parse","--is-shallow-repository").strip()=="true":raise SystemExit("A full clone is needed: git fetch --unshallow")
    today=datetime.datetime.now(datetime.timezone.utc).date().isoformat();out={}
    history={};date=None                                              # path -> [(commit, date)], newest first
    for line in git("-c","core.quotepath=off","log","--format=@%H %cd","--date=format-local:%Y-%m-%d","--name-only","--no-renames").splitlines():
        if line.startswith("@"):commit,date=line[1:].split()
        elif line:history.setdefault(line,[]).append((commit,date))
    cat=subprocess.Popen(["git","-C",str(ROOT),"cat-file","--batch"],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    def blob(commit,path):
        cat.stdin.write(f"{commit}:{path}\n".encode());cat.stdin.flush();head=cat.stdout.readline().split()
        if head[-1]==b"missing":return None
        data=cat.stdout.read(int(head[2]));cat.stdout.read(1);return data.decode("utf-8","replace")
    for path,raw in pages():
        now=visible(raw);log=history.get(path,[]);day=today
        for commit,date in log:                                       # go back while the text stays the same
            old=blob(commit,path)
            if old is None or visible(old)!=now:break
            day=date
        out[path]=day
    cat.stdin.close();cat.wait()
    (ROOT/"_data/last_modified.json").write_text(json.dumps(out,indent=0,ensure_ascii=False)+"\n",encoding="utf-8")
    print(len(out),"pages,",sum(d==today for d in out.values()),"dated today")

if __name__=="__main__":main()
