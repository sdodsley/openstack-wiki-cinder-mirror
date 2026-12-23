"""Build a browsable static HTML site from the raw Wayback captures.

Usage: python -I build_site.py <archive-dir>
Reads  <archive-dir>/index/manifest*.tsv, raw/<safe key>/<ts>.html and files/
Writes <archive-dir>/docs/  (index.html, ci-systems.html, search.html, files.html,
       pages/<key>.html, history/<key>/<ts>.html, assets/, files/)
The page bodies are the wiki's own HTML, reduced to an allow-list of tags and attributes.
Standard library only. The docs/ folder is deleted and rebuilt on every run.
docs/ is the folder GitHub Pages serves; .nojekyll keeps folders such as pages/_oldstyle published.
"""
import datetime
import gzip
import hashlib
import html
import json
import os
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote, unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from convert import TreeBuilder, blocks, find, fmt_ts, safe_raw  # noqa: E402

WIKI = "https://wiki.openstack.org"
WB = "https://web.archive.org/web/2026/"
WB_IM = "https://web.archive.org/web/2026im_/"
REPO = "https://github.com/sdodsley/openstack-wiki-cinder-mirror"

ALLOWED = {"p", "br", "hr", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "li", "dl", "dt", "dd",
           "table", "thead", "tbody", "tfoot", "tr", "td", "th", "caption", "pre", "code", "tt", "kbd",
           "samp", "b", "strong", "i", "em", "u", "s", "strike", "del", "ins", "sub", "sup", "span",
           "div", "a", "img", "blockquote", "center", "small", "big", "abbr", "cite"}
VOID = {"br", "hr", "img"}
DROP = {"script", "style", "noscript", "head", "iframe", "object", "embed", "form", "input", "button",
        "select", "textarea", "svg", "math", "link", "meta", "base", "audio", "video", "source", "map",
        "area", "applet", "frame", "frameset", "title"}
DROP_IDS = {"catlinks", "siteSub", "contentSub", "jump-to-nav", "mw-navigation"}
DROP_CLASSES = {"mw-editsection", "editsection", "printfooter", "catlinks", "mw-jump"}
KEEP_CLASS = re.compile(r"^(wikitable|toc|toclevel-\d+|tocnumber|toctext|toctitle|mw-headline)$")
STYLE_PROPS = {"background-color", "background", "color", "text-align", "vertical-align", "font-weight",
               "font-style", "text-decoration", "white-space"}
SAFE_SCHEME = re.compile(r"^(https?|ftp|mailto|irc|ircs):", re.I)


def esc(s):
    return html.escape(str(s), quote=True)


def clean_style(value):
    keep = []
    for decl in value.split(";"):
        prop, _, val = decl.partition(":")
        prop, val = prop.strip().lower(), val.strip()
        if prop in STYLE_PROPS and val and re.fullmatch(r"[#\w\s.,%()\-]+", val) \
                and "url" not in val.lower() and "expression" not in val.lower():
            keep.append(f"{prop}:{val}")
    return ";".join(keep)


class Site:
    def __init__(self, arch):
        self.arch = arch
        self.site = arch / "docs"
        self.rel_of = {}     # manifest key -> relative output name
        self.relmap = {}     # normalised /wiki/ key -> rel
        self.oldmap = {}     # pre-2013 path -> rel
        self.local_files = set()

    def page_file(self, rel):
        return self.site / "pages" / (rel + ".html")

    def hist_file(self, rel, ts):
        return self.site / "history" / rel / (ts + ".html")

    @staticmethod
    def url(from_file, to_file):
        return quote(os.path.relpath(to_file, from_file.parent).replace("\\", "/"), safe="/~.-_")

    # ---- link and image rewriting -------------------------------------------------
    def resolve_href(self, href, ctx):
        href = (href or "").strip()
        if not href:
            return None, "none"
        if href.startswith("#"):
            return href, "anchor"
        m = re.match(r"(?:https?:)?//wiki\.openstack\.org(?::\d+)?(/.*)?$", href)
        if m:
            href = m.group(1) or "/"
        if href.startswith("//"):
            href = "https:" + href
        if href.startswith("/"):
            path, _, frag = href.partition("#")
            frag = "#" + frag if frag else ""
            if "redlink=1" in path:
                return None, "redlink"
            key = None
            if path.startswith("/wiki/"):
                key = unquote(path[6:].split("?")[0]).replace(" ", "_")
            else:
                m = re.match(r"/w/index\.php\?title=([^&]+)$", path)
                if m:
                    key = unquote(m.group(1)).replace(" ", "_")
            if key is not None:
                if key.startswith(("File:", "Image:", "Media:")):
                    name = key.split(":", 1)[1]
                    if name in self.local_files:
                        return self.url(ctx["file"], self.site / "files" / name), "local"
                rel = self.relmap.get(key)
                if rel:
                    if key == ctx["key"]:
                        return (frag, "anchor") if frag else (None, "self")
                    return self.url(ctx["file"], self.page_file(rel)) + frag, "local"
                return WB + WIKI + path + frag, "wayback"
            if path.startswith("/w/images/"):
                name = self.file_name(path)
                if name in self.local_files:
                    return self.url(ctx["file"], self.site / "files" / name), "local"
                return WB + WIKI + path, "wayback"
            if path.startswith("/w/"):
                return WB + WIKI + path + frag, "wayback"
            old = unquote(path[1:].split("?")[0])
            rel = self.oldmap.get(old) or self.relmap.get(old.replace(" ", "_"))
            if rel:
                if rel == ctx["rel"]:
                    return (frag, "anchor") if frag else (None, "self")
                return self.url(ctx["file"], self.page_file(rel)) + frag, "local"
            return WB + WIKI + path + frag, "wayback"
        if SAFE_SCHEME.match(href):
            return href, "external"
        return None, "none"

    @staticmethod
    def file_name(path):
        segs = unquote(path.split("?")[0]).split("/")
        if "thumb" in segs and len(segs) >= 2:
            return segs[-2]
        return segs[-1]

    def resolve_src(self, src, ctx):
        src = (src or "").strip()
        if not src or src.startswith("data:"):
            return None
        m = re.match(r"(?:https?:)?//wiki\.openstack\.org(?::\d+)?(/.*)$", src)
        if m:
            src = m.group(1)
        if src.startswith("//"):
            src = "https:" + src
        if src.startswith("/"):
            name = self.file_name(src)
            if name in self.local_files:
                return self.url(ctx["file"], self.site / "files" / name)
            return WB_IM + WIKI + src
        if re.match(r"^https?://", src, re.I):
            return WB_IM + src
        return None

    # ---- sanitising serialiser ----------------------------------------------------
    def ser(self, node, ctx, depth=0):
        out = []
        for c in node.children:
            if isinstance(c, str):
                out.append(html.escape(c, quote=False))
                continue
            t = c.tag
            if t in DROP or c.attrs.get("id") in DROP_IDS or (c.classes() & DROP_CLASSES):
                continue
            if t not in ALLOWED:
                out.append(self.ser(c, ctx, depth))
                continue
            attrs = []
            cid = c.attrs.get("id")
            if cid and re.fullmatch(r"[^\s\"'<>]+", cid) and not cid.startswith("wa-"):
                attrs.append(f'id="{esc(cid)}"')
            classes = [x for x in c.classes() if KEEP_CLASS.match(x)]
            style = clean_style(c.attrs.get("style") or "")
            if t == "a":
                href, kind = self.resolve_href(c.attrs.get("href"), ctx)
                inner = self.ser(c, ctx, depth)
                if not inner.strip():
                    if cid:
                        out.append(f'<span id="{esc(cid)}"></span>')
                    continue
                if href is None:
                    cls = ' class="wa-redlink" title="This page did not exist on the wiki"' if kind == "redlink" else ""
                    out.append(f"<span{cls}>{inner}</span>")
                    continue
                if kind == "wayback" and "<img" not in inner:
                    classes.append("wa-wb")
                    attrs.append('title="Not in this archive: opens the Wayback Machine"')
                elif kind == "external":
                    classes.append("wa-ext")
                    attrs.append('rel="noopener noreferrer"')
                attrs.append(f'href="{esc(href)}"')
            elif t == "img":
                src = self.resolve_src(c.attrs.get("src"), ctx)
                if not src:
                    continue
                attrs.append(f'src="{esc(src)}"')
                attrs.append(f'alt="{esc(c.attrs.get("alt") or "")}"')
                attrs.append('loading="lazy"')
                for dim in ("width", "height"):
                    v = c.attrs.get(dim) or ""
                    if v.isdigit():
                        attrs.append(f'{dim}="{v}"')
            elif t in ("td", "th"):
                for span in ("colspan", "rowspan"):
                    v = c.attrs.get(span) or ""
                    if v.isdigit():
                        attrs.append(f'{span}="{v}"')
            if t in ("td", "th", "tr", "table"):
                bg = c.attrs.get("bgcolor") or ""
                if re.fullmatch(r"#?[A-Za-z0-9]+", bg):
                    style = (style + ";" if style else "") + f"background-color:{bg}"
                al = (c.attrs.get("align") or "").lower()
                if al in ("left", "right", "center") and t != "table":
                    style = (style + ";" if style else "") + f"text-align:{al}"
            if classes:
                attrs.append(f'class="{esc(" ".join(classes))}"')
            if style:
                attrs.append(f'style="{esc(style)}"')
            a = (" " + " ".join(attrs)) if attrs else ""
            if t in VOID:
                out.append(f"<{t}{a}>")
            elif t == "table":
                inner = self.ser(c, ctx, depth + 1)
                tbl = f"<table{a}>{inner}</table>"
                out.append(f'<div class="wa-tablewrap">{tbl}</div>' if depth == 0 else tbl)
            else:
                out.append(f"<{t}{a}>{self.ser(c, ctx, depth)}</{t}>")
        return "".join(out)


def parse(html_text):
    tb = TreeBuilder()
    try:
        tb.feed(html_text)
        tb.close()
    except Exception:  # noqa: BLE001 - malformed archived HTML
        pass
    root = tb.root
    content = None
    for cid in ("mw-content-text", "bodyContent", "content", "page"):
        content = find(root, lambda n, cid=cid: n.attrs.get("id") == cid)
        if content is not None:
            break
    if content is None:
        content = find(root, lambda n: n.tag == "body") or root
    m = re.search(r"[?&;]oldid=(\d+)", html_text) or re.search(r"revision id (\d+)", html_text)
    cats = re.findall(r'title="Category:([^"]+)"', html_text)
    red = re.search(r"\(Redirected from <a[^>]*>([^<]+)</a>\)", html_text)
    meta = {"revision_id": m.group(1) if m else "",
            "categories": list(dict.fromkeys(c for c in cats if "page does not exist" not in c)),
            "redirected_from": red.group(1) if red else ""}
    body = "\n\n".join(blocks(content)).strip()
    return meta, content, body


CSS = """
:root{color-scheme:light;--ink:#1c2430;--muted:#5d6878;--line:#d9dee6;--bg:#f5f6f8;--card:#fff;--accent:#0b5cad;--accent-soft:#e8f1fb;--warn:#8a5a00;--warn-bg:#fff6dd}
*{box-sizing:border-box}
html{font-size:16px}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
.wa-top{background:#17212e;color:#fff;position:sticky;top:0;z-index:5}
.wa-top-in{max-width:1240px;margin:0 auto;padding:10px 20px;display:flex;gap:18px;align-items:center;flex-wrap:wrap}
.wa-brand{font-weight:650;color:#fff;font-size:16px;margin-right:6px}
.wa-top a{color:#cfe0f5}
.wa-top a.wa-brand{color:#fff}
.wa-top form{margin-left:auto;display:flex;gap:6px}
.wa-top input[type=search]{width:230px;max-width:46vw;padding:6px 10px;border-radius:6px;border:1px solid #3a495c;background:#223043;color:#fff;font:inherit}
.wa-top input[type=search]::placeholder{color:#9fb0c5}
.wa-top button{padding:6px 12px;border-radius:6px;border:1px solid #3a495c;background:#2c3d54;color:#fff;font:inherit;cursor:pointer}
.wa-main{max-width:1240px;margin:0 auto;padding:22px 20px 60px}
.wa-crumb{color:var(--muted);font-size:13px;margin-bottom:6px}
h1.wa-title{font-size:28px;line-height:1.2;margin:0 0 12px;overflow-wrap:anywhere}
.wa-meta{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:8px;padding:10px 14px;font-size:13.5px;color:var(--muted);margin-bottom:18px}
.wa-meta b{color:var(--ink);font-weight:600}
.wa-meta .wa-sep{margin:0 8px;color:var(--line)}
.wa-meta details{margin-top:6px}
.wa-meta summary{cursor:pointer;color:var(--accent)}
.wa-meta ol{margin:6px 0 2px;padding-left:22px}
.wa-old{background:var(--warn-bg);border:1px solid #ecd9a0;color:var(--warn);border-radius:8px;padding:9px 14px;margin-bottom:12px;font-size:14px}
.wa-content{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:22px 26px;overflow-wrap:anywhere}
.wa-content h1{font-size:24px;border-bottom:1px solid var(--line);padding-bottom:4px;margin:26px 0 12px}
.wa-content h2{font-size:21px;border-bottom:1px solid var(--line);padding-bottom:4px;margin:26px 0 10px}
.wa-content h3{font-size:17.5px;margin:22px 0 8px}
.wa-content h4,.wa-content h5,.wa-content h6{font-size:15.5px;margin:18px 0 6px}
.wa-content>:first-child{margin-top:0}
.wa-content pre{background:#f3f5f8;border:1px solid var(--line);border-radius:6px;padding:10px 12px;overflow-x:auto;font:13px/1.45 ui-monospace,SFMono-Regular,Consolas,"Liberation Mono",monospace;white-space:pre-wrap}
.wa-content code,.wa-content tt{font:13px ui-monospace,SFMono-Regular,Consolas,monospace;background:#f3f5f8;padding:1px 4px;border-radius:4px}
.wa-content img{max-width:100%;height:auto}
.wa-content dd{margin-left:1.6em}
.wa-tablewrap{overflow-x:auto;margin:12px 0}
.wa-content table{border-collapse:collapse;font-size:13.5px;overflow-wrap:normal;word-break:normal}
.wa-content caption{text-align:left;padding:0 0 6px}
.wa-content th,.wa-content td{border:1px solid var(--line);padding:5px 9px;vertical-align:top}
.wa-content th{background:#eef1f5;text-align:left}
.wa-content .toc{display:inline-block;background:#f7f8fa;border:1px solid var(--line);border-radius:6px;padding:8px 16px 8px 10px;margin:4px 0 14px;font-size:13.5px}
.wa-content .toc ul{list-style:none;margin:0;padding-left:16px}
.wa-content .toc>ul{padding-left:4px}
.wa-content .toc h2{font-size:14px;border:0;margin:0 0 4px;padding:0}
.wa-content .tocnumber{color:var(--muted);margin-right:5px}
a.wa-wb{color:#7a4bb0}
a.wa-wb::after{content:" \\29C9";font-size:.8em}
.wa-redlink{color:#a33}
.wa-cats{margin-top:14px;font-size:13px;color:var(--muted)}
.wa-foot{max-width:1240px;margin:0 auto;padding:0 20px 40px;color:var(--muted);font-size:12.5px}
.wa-cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px;margin:14px 0 26px}
.wa-card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px 14px}
.wa-card a{font-weight:600}
.wa-card p{margin:4px 0 0;color:var(--muted);font-size:13.5px}
.wa-stats{display:flex;gap:26px;flex-wrap:wrap;margin:6px 0 18px}
.wa-stat b{display:block;font-size:24px}
.wa-stat span{color:var(--muted);font-size:13px}
.wa-tools{display:flex;gap:14px;align-items:center;flex-wrap:wrap;margin:10px 0}
.wa-tools input[type=search],.wa-q{padding:7px 10px;border:1px solid var(--line);border-radius:6px;font:inherit;width:340px;max-width:100%}
table.wa-list{border-collapse:collapse;width:100%;background:var(--card);border:1px solid var(--line);font-size:14px}
table.wa-list th,table.wa-list td{border-bottom:1px solid var(--line);padding:6px 10px;text-align:left;vertical-align:top}
table.wa-list th{background:#eef1f5;font-weight:600;white-space:nowrap}
table.wa-list th[data-sort]{cursor:pointer}
table.wa-list td.wa-num,table.wa-list th.wa-num{text-align:right;white-space:nowrap}
table.wa-list td.wa-nowrap{white-space:nowrap}
#wa-ci{table-layout:fixed;font-size:13px}
#wa-ci td{overflow-wrap:anywhere}
#wa-ci th:nth-child(1){width:13%}#wa-ci th:nth-child(2){width:13%}#wa-ci th:nth-child(3){width:12%}#wa-ci th:nth-child(4){width:17%}#wa-ci th:nth-child(5){width:11%}#wa-ci th:nth-child(6){width:11%}#wa-ci th:nth-child(7){width:15%}#wa-ci th:nth-child(8){width:8%}
.wa-tools button{padding:7px 14px;border-radius:6px;border:1px solid var(--line);background:var(--card);font:inherit;cursor:pointer}
h2.wa-h{font-size:20px;margin:30px 0 4px}
.wa-note{color:var(--muted);font-size:13.5px;margin:2px 0 10px}
.wa-result{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin:8px 0}
.wa-result a{font-weight:600}
.wa-result p{margin:4px 0 0;color:var(--muted);font-size:13.5px}
.wa-result mark{background:#ffe9a8;color:inherit}
.wa-files{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
.wa-file{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px;font-size:13.5px;overflow-wrap:anywhere}
.wa-file img{width:100%;height:150px;object-fit:cover;border-radius:4px;display:block;margin-bottom:6px;background:#eef1f5}
"""

JS = r"""
(function(){
  function norm(s){return (s||'').toLowerCase();}
  document.querySelectorAll('input[data-filter]').forEach(function(inp){
    var apply=function(){
      var q=norm(inp.value).split(/\s+/).filter(Boolean);
      var only=document.querySelector('input[data-only="'+inp.getAttribute('data-filter')+'"]');
      var flag=only&&only.checked;
      var shown=0;
      document.querySelectorAll(inp.getAttribute('data-filter')+' tbody tr').forEach(function(tr){
        var t=norm(tr.textContent);
        var ok=q.every(function(w){return t.indexOf(w)>=0;});
        if(ok&&flag){ok=tr.getAttribute('data-flag')==='1';}
        tr.style.display=ok?'':'none';
        if(ok){shown++;}
      });
      var c=document.querySelector('[data-count="'+inp.getAttribute('data-filter')+'"]');
      if(c){c.textContent=shown+' shown';}
    };
    inp.addEventListener('input',apply);
    var only=document.querySelector('input[data-only="'+inp.getAttribute('data-filter')+'"]');
    if(only){only.addEventListener('change',apply);}
    apply();
  });
  document.querySelectorAll('th[data-sort]').forEach(function(th){
    th.addEventListener('click',function(){
      var table=th.closest('table'),tbody=table.tBodies[0];
      var idx=Array.prototype.indexOf.call(th.parentNode.children,th);
      var dir=th.getAttribute('data-dir')==='asc'?'desc':'asc';
      th.setAttribute('data-dir',dir);
      var num=th.getAttribute('data-sort')==='num';
      var rows=Array.prototype.slice.call(tbody.rows);
      rows.sort(function(a,b){
        var x=a.cells[idx].textContent.trim(),y=b.cells[idx].textContent.trim();
        var r=num?(parseFloat(x)||0)-(parseFloat(y)||0):x.localeCompare(y,undefined,{sensitivity:'base'});
        return dir==='asc'?r:-r;
      });
      rows.forEach(function(r){tbody.appendChild(r);});
    });
  });
  var box=document.getElementById('wa-results');
  if(box&&window.WA_INDEX){
    var params=new URLSearchParams(location.search);
    var q=(params.get('q')||'').trim();
    var input=document.getElementById('wa-q');
    if(input){input.value=q;}
    var info=document.getElementById('wa-info');
    if(!q){info.textContent='Type one or more words. Every word must appear in the page.';return;}
    var words=norm(q).split(/\s+/).filter(Boolean);
    var hits=[];
    window.WA_INDEX.forEach(function(p){
      var title=norm(p.t),text=norm(p.x),score=0;
      for(var i=0;i<words.length;i++){
        var w=words[i],inTitle=title.indexOf(w)>=0,pos=text.indexOf(w);
        if(!inTitle&&pos<0){return;}
        score+=(inTitle?50:0);
        var n=0,at=pos;
        while(at>=0&&n<20){n++;at=text.indexOf(w,at+w.length);}
        score+=n;
      }
      hits.push({p:p,score:score,pos:text.indexOf(words[0])});
    });
    hits.sort(function(a,b){return b.score-a.score;});
    info.textContent=hits.length+' page'+(hits.length===1?'':'s')+' match "'+q+'"'+(hits.length>150?' (showing the first 150)':'');
    hits.slice(0,150).forEach(function(h){
      var div=document.createElement('div');div.className='wa-result';
      var a=document.createElement('a');a.href=h.p.u;a.textContent=h.p.t;div.appendChild(a);
      var para=document.createElement('p');
      var start=Math.max(0,(h.pos<0?0:h.pos)-90),snip=h.p.x.substr(start,260);
      var lower=norm(snip),i=0;
      while(i<snip.length){
        var best=-1,len=0;
        words.forEach(function(w){var k=lower.indexOf(w,i);if(k>=0&&(best<0||k<best)){best=k;len=w.length;}});
        if(best<0){para.appendChild(document.createTextNode(snip.substr(i)));break;}
        para.appendChild(document.createTextNode(snip.substring(i,best)));
        var m=document.createElement('mark');m.textContent=snip.substr(best,len);para.appendChild(m);
        i=best+len;
      }
      div.appendChild(para);box.appendChild(div);
    });
  }
})();
"""


def main():
    arch = Path(sys.argv[1])
    S = Site(arch)
    shutil.rmtree(S.site, ignore_errors=True)  # generated output, rebuilt from raw/
    (S.site / "assets").mkdir(parents=True)
    (S.site / ".nojekyll").write_text("", encoding="utf-8")
    (S.site / "assets" / "style.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    (S.site / "assets" / "site.js").write_text(JS.strip() + "\n", encoding="utf-8")
    files_src = arch / "files"
    if files_src.is_dir():
        shutil.copytree(files_src, S.site / "files")
        S.local_files = {f.name for f in files_src.iterdir() if f.is_file()}

    by_page = {}
    for mf in sorted((arch / "index").glob("manifest*.tsv")):
        for line in mf.read_text(encoding="utf-8").splitlines():
            parts = line.split("\t")
            if len(parts) >= 3:
                by_page.setdefault(parts[0], {})[parts[1]] = parts[2]

    # pass 1: parse every capture, keep distinct versions
    pages = {}
    used = {}
    for key in sorted(by_page, key=str.lower):
        caps = by_page[key]
        versions, seen = [], {}
        for ts in sorted(caps):
            f = arch / "raw" / safe_raw(key) / f"{ts}.html"
            if not f.exists():
                continue
            data = f.read_bytes()
            if data[:2] == b"\x1f\x8b":
                data = gzip.decompress(data)
            text = data.decode("utf-8", errors="replace")
            if 'id="mw-content-text"' not in text and ("Anubis" in text or "not a bot" in text):
                continue
            meta, content, body = parse(text)
            if not body.strip():
                continue
            h = hashlib.sha1(body.encode("utf-8")).hexdigest()
            if h in seen:
                v = versions[seen[h]]
                v["last"] = ts
                v["n"] += 1
            else:
                seen[h] = len(versions)
                versions.append({"first": ts, "last": ts, "n": 1, "orig": caps[ts], "meta": meta,
                                 "content": content, "body": body})
        if not versions:
            continue
        rel = "/".join(re.sub(r'[<>:"|?*\\]', "_", p) for p in key.split("/"))
        if rel.lower() in used:
            rel += "~2"
        used[rel.lower()] = key
        S.rel_of[key] = rel
        if key.startswith("_oldstyle/"):
            S.oldmap[key[len("_oldstyle/"):]] = rel
        else:
            S.relmap[unquote(key).replace(" ", "_")] = rel
        all_ts = sorted(caps)
        pages[key] = {"rel": rel, "versions": versions, "first": all_ts[0], "last": all_ts[-1],
                      "captures": sum(v["n"] for v in versions)}

    def display(key):
        k = key[len("_oldstyle/"):] if key.startswith("_oldstyle/") else key
        return unquote(k).replace("_", " ")

    def shell(out_file, title, body_html, scripts=(), no_script=False):
        root = S.url(out_file, S.site / "index.html")[:-len("index.html")]
        csp = ('<meta http-equiv="Content-Security-Policy" content="script-src \'none\'; object-src \'none\'; '
               'base-uri \'none\'">\n') if no_script else ""
        tags = "".join(f'<script src="{esc(root + s)}"></script>\n' for s in scripts)
        doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{csp}<title>{esc(title)} - wiki.openstack.org archive</title>
<link rel="stylesheet" href="{esc(root)}assets/style.css">
</head>
<body>
<header class="wa-top"><div class="wa-top-in">
<a class="wa-brand" href="{esc(root)}index.html">wiki.openstack.org archive</a>
<a href="{esc(root)}index.html">All pages</a>
<a href="{esc(root)}ci-systems.html">CI systems</a>
<a href="{esc(root)}files.html">Files</a>
<form action="{esc(root)}search.html" method="get"><input type="search" name="q" placeholder="Search the archive" aria-label="Search the archive"><button type="submit">Search</button></form>
</div></header>
<main class="wa-main">
{body_html}
</main>
<footer class="wa-foot">Archived copies of wiki.openstack.org pages, recovered from the Internet Archive Wayback Machine. Wiki content was published under the <a href="https://creativecommons.org/licenses/by/3.0/" rel="noopener noreferrer">Creative Commons Attribution 3.0</a> licence. Raw captures, Markdown copies and the build scripts are in the <a href="{REPO}" rel="noopener noreferrer">GitHub repository</a>. Built {datetime.date.today().isoformat()}.</footer>
{tags}</body>
</html>
"""
        out_file.parent.mkdir(parents=True, exist_ok=True)
        out_file.write_text(doc, encoding="utf-8")

    # pass 2: write page and history files
    search = []
    n_files = 0
    for key, pg in pages.items():
        rel, versions = pg["rel"], pg["versions"]
        is_old = key.startswith("_oldstyle/")
        source = f"{WIKI}/{key[len('_oldstyle/'):]}" if is_old else f"{WIKI}/wiki/{key}"
        name = display(key)
        for i, v in enumerate(versions):
            newest = i == len(versions) - 1
            out = S.page_file(rel) if newest else S.hist_file(rel, v["first"])
            ctx = {"file": out, "key": unquote(key).replace(" ", "_"), "rel": rel}
            content_html = S.ser(v["content"], ctx)
            crumbs = [f'<a href="{esc(S.url(out, S.site / "index.html"))}">All pages</a>']
            if not is_old:
                parts = key.split("/")
                for j in range(1, len(parts)):
                    parent = "/".join(parts[:j])
                    prel = S.relmap.get(unquote(parent).replace(" ", "_"))
                    label = esc(unquote(parts[j - 1]).replace("_", " "))
                    crumbs.append(f'<a href="{esc(S.url(out, S.page_file(prel)))}">{label}</a>' if prel else label)
            else:
                crumbs.append("Pre-2013 wiki")
            seen_range = fmt_ts(v["first"]) if v["first"] == v["last"] else f'{fmt_ts(v["first"])} to {fmt_ts(v["last"])}'
            meta_bits = [f"<b>Archived copy.</b> This content was captured {seen_range}",
                         f'<a href="{esc("https://web.archive.org/web/" + v["first"] + "/" + v["orig"])}" rel="noopener noreferrer">Wayback Machine capture</a>',
                         f'Original address: {esc(source)}']
            if v["meta"]["revision_id"]:
                meta_bits.append(f'Wiki revision {esc(v["meta"]["revision_id"])}')
            if v["meta"]["redirected_from"]:
                meta_bits.append(f'Redirected from {esc(v["meta"]["redirected_from"])}')
            meta_html = '<span class="wa-sep">|</span>'.join(meta_bits)
            if len(versions) > 1:
                items = []
                for j in range(len(versions) - 1, -1, -1):
                    w = versions[j]
                    target = S.page_file(rel) if j == len(versions) - 1 else S.hist_file(rel, w["first"])
                    rng = fmt_ts(w["first"]) if w["first"] == w["last"] else f'{fmt_ts(w["first"])} to {fmt_ts(w["last"])}'
                    label = rng + (" (newest)" if j == len(versions) - 1 else "")
                    rev = f' - revision {esc(w["meta"]["revision_id"])}' if w["meta"]["revision_id"] else ""
                    if j == i:
                        items.append(f"<li><b>{label}</b>{rev} - this version</li>")
                    else:
                        items.append(f'<li><a href="{esc(S.url(out, target))}">{label}</a>{rev}</li>')
                meta_html += (f'<details><summary>{len(versions)} archived versions of this page</summary>'
                              f'<ol reversed>{"".join(items)}</ol></details>')
            old_note = ""
            if not newest:
                old_note = (f'<div class="wa-old">This is an older version of the page. '
                            f'<a href="{esc(S.url(out, S.page_file(rel)))}">Go to the newest archived version</a>.</div>')
            cats = ""
            if v["meta"]["categories"]:
                links = []
                for c in v["meta"]["categories"]:
                    crel = S.relmap.get("Category:" + c.replace(" ", "_"))
                    links.append(f'<a href="{esc(S.url(out, S.page_file(crel)))}">{esc(c)}</a>' if crel else esc(c))
                cats = f'<div class="wa-cats">Categories: {", ".join(links)}</div>'
            body_html = (f'<div class="wa-crumb">{" / ".join(crumbs)}</div>\n'
                         f'<h1 class="wa-title">{esc(name)}</h1>\n{old_note}'
                         f'<div class="wa-meta">{meta_html}</div>\n'
                         f'<article class="wa-content">{content_html}</article>\n{cats}')
            shell(out, name, body_html, no_script=True)
            n_files += 1
        latest = versions[-1]
        text = re.sub(r"\]\([^)]*\)", "]", latest["body"])
        text = re.sub(r"<https?://[^>]*>", " ", text)
        text = re.sub(r"[\[\]|*`#>]|-{3,}|<br>", " ", text)
        text = re.sub(r"\s+", " ", text).strip()
        search.append({"t": name, "u": "pages/" + quote(rel, safe="/~.-_") + ".html", "x": text})

    (S.site / "assets" / "search-index.js").write_text(
        "window.WA_INDEX=" + json.dumps(search, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8")

    def plink(key, label=None):
        rel = pages[key]["rel"]
        return f'<a href="pages/{esc(quote(rel, safe="/~.-_"))}.html">{esc(label or display(key))}</a>'

    # ---- home page ------------------------------------------------------------------
    def is_tp(k):
        return "thirdparty" in k.lower() or "third-party" in k.lower()

    groups = [("cinder", "Cinder pages", lambda k: "cinder" in k.lower() and not is_tp(k) and not k.startswith("_oldstyle/")),
              ("ci", "Third-party CI pages", lambda k: is_tp(k) and not k.startswith("_oldstyle/")),
              ("related", "Related pages (volumes, drivers, meetings, sister projects)",
               lambda k: "cinder" not in k.lower() and not is_tp(k) and not k.startswith("_oldstyle/")),
              ("old", "Pre-2013 wiki pages", lambda k: k.startswith("_oldstyle/"))]
    n_versions = sum(len(p["versions"]) for p in pages.values())
    n_caps = sum(p["captures"] for p in pages.values())
    first_all = min(p["versions"][0]["first"] for p in pages.values())
    last_all = max(p["versions"][-1]["last"] for p in pages.values())
    starts = [("Cinder", "Cinder", "The project's main wiki page, with its full archived history."),
              ("ThirdPartySystems", "Third-party systems", "The wiki's register of third-party CI systems."),
              ("Cinder/tested-3rdParty-drivers", "Driver testing and CI requirements", "What a Cinder driver CI had to do, and the non-compliance policy."),
              ("Cinder/how-to-contribute-a-driver", "How to contribute a driver", "The driver submission checklist."),
              ("Cinder/third-party-ci-status", "Third-party CI status", "Status tracking page for Cinder CIs."),
              ("Cinder/certified-drivers", "Certified drivers", ""),
              ("CinderSupportMatrix", "Cinder support matrix", "Feature support by driver and release."),
              ("CinderMeetings", "Cinder meetings", "Meeting times, agenda conventions and history."),
              ("Meetings/ThirdParty", "Third-party CI meetings", ""),
              ("ThirdPartyCIWorkingGroup", "Third-party CI working group", "")]
    cards = []
    for key, label, blurb in starts:
        if key in pages:
            cards.append(f'<div class="wa-card">{plink(key, label)}<p>{esc(blurb) if blurb else esc(display(key))}</p></div>')
    cards.append('<div class="wa-card"><a href="ci-systems.html">All CI systems in one table</a><p>Gerrit account, contact, programs and status for each registered system.</p></div>')
    cards.append('<div class="wa-card"><a href="files.html">Uploaded files</a><p>PDFs, diagrams and PTG team photos.</p></div>')
    ptg = sorted(k for k in pages if re.search(r"(PTG|MidCycle)Summary$", k))
    home = [f'<h1 class="wa-title">wiki.openstack.org archive: Cinder and third-party CI</h1>',
            '<p class="wa-note">wiki.openstack.org no longer answers. These are copies of its Cinder and third-party CI pages '
            'recovered from the Internet Archive Wayback Machine. Each page shows the newest archived version; earlier versions are linked from the page.</p>',
            f'<div class="wa-stats"><div class="wa-stat"><b>{len(pages)}</b><span>pages</span></div>'
            f'<div class="wa-stat"><b>{n_versions}</b><span>distinct versions</span></div>'
            f'<div class="wa-stat"><b>{n_caps}</b><span>captures used</span></div>'
            f'<div class="wa-stat"><b>{fmt_ts(first_all)[:4]} to {fmt_ts(last_all)[:4]}</b><span>capture dates</span></div></div>',
            '<h2 class="wa-h">Start here</h2>', f'<div class="wa-cards">{"".join(cards)}</div>']
    if ptg:
        home.append('<h2 class="wa-h">PTG and mid-cycle summaries</h2><p>' +
                    " &middot; ".join(plink(k, re.sub(r"^Cinder|Summary$", "", k)) for k in ptg) + "</p>")
    sprints = sorted(k for k in pages if k.startswith("Sprints/Cinder"))
    if sprints:
        links = [plink(k, re.sub(r"^Sprints/Cinder|Sprint$", "", k) + " sprint") for k in sprints]
        for key, label in (("Sprints", "All OpenStack sprints"), ("Sprints/Guidelines", "Sprint guidelines")):
            if key in pages:
                links.append(plink(key, label))
        home.append('<h2 class="wa-h">Cinder sprints (mid-cycle meetups)</h2><p>' + " &middot; ".join(links) + "</p>")
    home.append('<h2 class="wa-h">All pages</h2>'
                '<div class="wa-tools"><input type="search" data-filter="#wa-all" placeholder="Filter by page name" aria-label="Filter by page name">'
                '<span class="wa-note" data-count="#wa-all"></span></div>'
                '<table class="wa-list" id="wa-all"><thead><tr><th data-sort="text">Page</th><th data-sort="text">Group</th>'
                '<th data-sort="num" class="wa-num">Versions</th><th data-sort="text">First capture</th>'
                '<th data-sort="text">Newest content</th></tr></thead><tbody>')
    for gid, gtitle, pred in groups:
        for key in sorted((k for k in pages if pred(k)), key=str.lower):
            p = pages[key]
            home.append(f'<tr><td>{plink(key)}</td><td class="wa-nowrap">{esc(gtitle.split(" (")[0])}</td>'
                        f'<td class="wa-num">{len(p["versions"])}</td><td class="wa-nowrap">{fmt_ts(p["first"])}</td>'
                        f'<td class="wa-nowrap">{fmt_ts(p["versions"][-1]["last"])}</td></tr>')
    home.append("</tbody></table>")
    home.append('<h2 class="wa-h">What is missing</h2><ul>'
                '<li>From July 2026 the wiki answered some crawlers with a bot-challenge page instead of content. Those captures are left out, so a few pages show an older version than their last capture date.</li>'
                '<li>Some pages were never archived, including a number of newer CI system pages. Links to pages outside this set are purple and open the Wayback Machine.</li>'
                '<li>Versions exist only where a crawler captured the page. The wiki\'s own revision history and wikitext are not recoverable.</li>'
                '<li>The wiki did not show a last-modified date, so age is indicated by capture dates and the wiki revision number.</li></ul>')
    shell(S.site / "index.html", "All pages", "\n".join(home), scripts=("assets/site.js",))

    # ---- CI systems -----------------------------------------------------------------
    cols = ["Gerrit Account", "Contact Information", "Intent", "Structure", "Method", "OpenStack Programs", "Current Status"]
    rows = []
    for key in sorted((k for k in pages if k.startswith("ThirdPartySystems/")), key=str.lower):
        body = pages[key]["versions"][-1]["body"]
        fields = {}
        m = re.search(r"\*\*3rd party system:\*\*\s*(.*)", body)
        fields["System"] = m.group(1).strip().strip("*").strip() if m else ""
        for name in cols:
            m = re.search(r"\*\*" + re.escape(name) + r"\*\*\s*:\s*(.*)", body)
            val = m.group(1).strip() if m else ""
            val = re.sub(r"\s*<br>\s*", "; ", val)
            val = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", val)
            fields[name] = re.sub(r"<(https?://[^>]*)>", r"\1", val).replace("\\|", "|")
        blob = (fields["OpenStack Programs"] + " " + fields["Intent"] + " " + key).lower()
        flag = "1" if any(w in blob for w in ("cinder", "manila", "brick", "storage")) else "0"
        rows.append(f'<tr data-flag="{flag}"><td>{plink(key, display(key).split("/", 1)[1])}</td>'
                    f'<td>{esc(fields["System"])}</td><td>{esc(fields["Gerrit Account"])}</td>'
                    f'<td>{esc(fields["Contact Information"])}</td><td>{esc(fields["OpenStack Programs"])}</td>'
                    f'<td>{esc(fields["Current Status"])}</td><td>{esc(fields["Intent"])}</td>'
                    f'<td class="wa-nowrap">{fmt_ts(pages[key]["versions"][-1]["last"])}</td></tr>')
    ci = ['<div class="wa-crumb"><a href="index.html">All pages</a></div>',
          '<h1 class="wa-title">Third-party CI systems</h1>',
          '<p class="wa-note">One row for each <code>ThirdPartySystems/&lt;name&gt;</code> page, read from the newest archived version of that page. '
          'Status is what the page said when it was last captured, not the state of the CI today. Click a column heading to sort.</p>',
          '<div class="wa-tools"><input type="search" data-filter="#wa-ci" placeholder="Filter, for example: cinder voting" aria-label="Filter CI systems">'
          '<label><input type="checkbox" data-only="#wa-ci"> Storage only (Cinder, Manila, os-brick)</label>'
          '<span class="wa-note" data-count="#wa-ci"></span></div>',
          '<div class="wa-tablewrap"><table class="wa-list" id="wa-ci"><thead><tr><th data-sort="text">Wiki page</th><th data-sort="text">System</th>'
          '<th data-sort="text">Gerrit account</th><th data-sort="text">Contact</th><th data-sort="text">OpenStack programs</th>'
          '<th data-sort="text">Status</th><th data-sort="text">Intent</th><th data-sort="text">Last captured</th></tr></thead><tbody>',
          "".join(rows), "</tbody></table></div>"]
    shell(S.site / "ci-systems.html", "Third-party CI systems", "\n".join(ci), scripts=("assets/site.js",))

    # ---- search and files -----------------------------------------------------------
    sr = ['<div class="wa-crumb"><a href="index.html">All pages</a></div>', '<h1 class="wa-title">Search</h1>',
          '<form action="search.html" method="get" class="wa-tools"><input class="wa-q" id="wa-q" type="search" name="q" placeholder="Words to find" aria-label="Words to find">'
          '<button type="submit">Search</button></form>',
          '<p class="wa-note" id="wa-info"></p>', '<div id="wa-results"></div>']
    shell(S.site / "search.html", "Search", "\n".join(sr), scripts=("assets/search-index.js", "assets/site.js"))

    fl = ['<div class="wa-crumb"><a href="index.html">All pages</a></div>', '<h1 class="wa-title">Uploaded files</h1>',
          '<p class="wa-note">Original uploads recovered from the wiki whose names mention Cinder, volumes or block storage.</p>', '<div class="wa-files">']
    for name in sorted(S.local_files, key=str.lower):
        href = "files/" + quote(name, safe="/~.-_")
        size = (S.site / "files" / name).stat().st_size
        thumb = f'<a href="{esc(href)}"><img src="{esc(href)}" alt="" loading="lazy"></a>' \
            if name.lower().endswith((".png", ".jpg", ".jpeg", ".gif")) else ""
        fl.append(f'<div class="wa-file">{thumb}<a href="{esc(href)}">{esc(name)}</a><br>{size // 1024:,} KB</div>')
    fl.append("</div>")
    shell(S.site / "files.html", "Uploaded files", "\n".join(fl))

    print(f"pages: {len(pages)}  html files written: {n_files + 4}  search index entries: {len(search)}  "
          f"CI rows: {len(rows)}  uploads: {len(S.local_files)}")


if __name__ == "__main__":
    main()
