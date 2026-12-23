"""Convert raw Wayback captures of wiki.openstack.org pages to Markdown.

Usage: python -I convert.py <archive-dir>
Reads  <archive-dir>/index/manifest*.tsv and <archive-dir>/raw/<safe key>/<ts>.html
Writes <archive-dir>/pages/<key>.md            (latest distinct version of each page)
       <archive-dir>/history/<key>/<ts>.md     (earlier distinct versions)
       <archive-dir>/INDEX.md, index/versions.tsv
       <archive-dir>/third-party-ci-systems.md / .csv
Standard library only.
"""
import csv
import gzip
import hashlib
import os
import re
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote

WIKI = "https://wiki.openstack.org"
VOID = {"br", "hr", "img", "input", "meta", "link", "area", "base", "col", "embed", "source", "wbr"}
BLOCK = {"p", "div", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "dl", "table", "pre", "hr",
         "blockquote", "center", "section", "article", "form", "fieldset", "header", "footer", "nav"}
SKIP_TAGS = {"script", "style", "noscript", "head"}
SKIP_IDS = {"toc", "catlinks", "siteSub", "contentSub", "jump-to-nav", "mw-navigation"}
SKIP_CLASSES = {"mw-editsection", "editsection", "printfooter", "catlinks", "mw-jump", "noprint", "toc"}
BR = "\x00"


class Node:
    __slots__ = ("tag", "attrs", "children")

    def __init__(self, tag, attrs=None):
        self.tag = tag
        self.attrs = dict(attrs or [])
        self.children = []

    def classes(self):
        return set((self.attrs.get("class") or "").split())


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.stack = [self.root]

    def _pop_to(self, tags, boundary):
        # close an open element in `tags` unless a `boundary` element is met first
        for i in range(len(self.stack) - 1, 0, -1):
            t = self.stack[i].tag
            if t in boundary:
                return
            if t in tags:
                del self.stack[i:]
                return

    def handle_starttag(self, tag, attrs):
        if tag == "li":
            self._pop_to({"li"}, {"ul", "ol"})
        elif tag == "tr":
            self._pop_to({"tr"}, {"table"})
        elif tag in ("td", "th"):
            self._pop_to({"td", "th"}, {"tr", "table"})
        elif tag in ("dd", "dt"):
            self._pop_to({"dd", "dt"}, {"dl"})
        elif tag in BLOCK and self.stack[-1].tag == "p":
            self.stack.pop()
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, attrs))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def find(node, pred):
    for c in node.children:
        if isinstance(c, Node):
            if pred(c):
                return c
            r = find(c, pred)
            if r is not None:
                return r
    return None


def has_desc(node, tags):
    return find(node, lambda n: n.tag in tags) is not None


def skipped(n):
    if n.tag in SKIP_TAGS:
        return True
    if n.attrs.get("id") in SKIP_IDS:
        return True
    return bool(n.classes() & SKIP_CLASSES)


def raw_text(node):
    out = []
    for c in node.children:
        if isinstance(c, str):
            out.append(c)
        elif c.tag == "br":
            out.append("\n")
        elif not skipped(c):
            out.append(raw_text(c))
    return "".join(out)


def resolve(href):
    if href.startswith("//"):
        href = "https:" + href
    elif href.startswith("/"):
        href = WIKI + href
    return href.replace(" ", "%20").replace("(", "%28").replace(")", "%29")


def inline(node):
    out = []
    for c in node.children:
        if isinstance(c, str):
            out.append(re.sub(r"\s+", " ", c))
            continue
        if skipped(c):
            continue
        t = c.tag
        if t == "br":
            out.append(BR)
        elif t == "a":
            text = clean_inline(inline(c))
            href = c.attrs.get("href") or ""
            if not text:
                continue
            if (not href or href.startswith("#") or "new" in c.classes() or "redlink=1" in href
                    or href.startswith("javascript:")):
                out.append(text)
            else:
                url = resolve(href)
                if text == href or text == url:
                    out.append(f"<{url}>")
                else:
                    out.append(f"[{text}]({url})")
        elif t in ("b", "strong"):
            text = clean_inline(inline(c))
            if text:
                out.append(f"**{text}**")
        elif t in ("i", "em"):
            text = clean_inline(inline(c))
            if text:
                out.append(f"*{text}*")
        elif t in ("code", "tt", "kbd", "samp"):
            text = clean_inline(inline(c))
            if text:
                out.append(f"`{text}`")
        elif t in ("s", "strike", "del"):
            text = clean_inline(inline(c))
            if text:
                out.append(f"~~{text}~~")
        elif t == "img":
            continue
        elif t in BLOCK:
            out.append(BR + " ".join(b.replace("\n", " ") for b in blocks(c)) + BR)
        else:
            out.append(inline(c))
    return "".join(out)


def clean_inline(s):
    return re.sub(r"\s+", " ", s.replace(BR, " ")).strip()


def paragraph(s):
    s = re.sub(r"[ \t\r\n]+", " ", s)
    parts = [p.strip() for p in s.split(BR)]
    while parts and not parts[0]:
        parts.pop(0)
    while parts and not parts[-1]:
        parts.pop()
    # collapse runs of empty lines created by repeated <br>
    cleaned = []
    for p in parts:
        if p or (cleaned and cleaned[-1]):
            cleaned.append(p)
    return "  \n".join(cleaned)


def blocks(node):
    out = []
    buf = []

    def flush():
        if buf:
            text = paragraph("".join(buf))
            if text:
                out.append(text)
            buf.clear()

    for c in node.children:
        if isinstance(c, str):
            buf.append(re.sub(r"\s+", " ", c))
            continue
        if skipped(c):
            continue
        t = c.tag
        if t not in BLOCK:
            buf.append(inline_one(c))
            continue
        flush()
        if t == "p":
            out.extend(blocks(c))
        elif re.fullmatch(r"h[1-6]", t):
            text = clean_inline(inline(c))
            if text:
                out.append("#" * int(t[1]) + " " + text)
        elif t in ("ul", "ol"):
            text = render_list(c, t == "ol")
            if text:
                out.append(text)
        elif t == "dl":
            lines = []
            for d in c.children:
                if not isinstance(d, Node):
                    continue
                if d.tag == "dt":
                    text = clean_inline(inline(d))
                    if text:
                        lines.append(f"**{text}**")
                elif d.tag == "dd":
                    body = "\n".join(blocks(d))
                    for i, line in enumerate(body.split("\n")):
                        lines.append((": " if i == 0 else "  ") + line)
            if lines:
                out.append("\n".join(lines))
        elif t == "pre":
            text = raw_text(c).strip("\n")
            if text.strip():
                out.append("```\n" + text + "\n```")
        elif t == "hr":
            out.append("---")
        elif t == "table":
            out.extend(render_table(c))
        elif t == "blockquote":
            body = "\n\n".join(blocks(c))
            if body:
                out.append("\n".join("> " + line for line in body.split("\n")))
        else:
            out.extend(blocks(c))
    flush()
    return out


def inline_one(c):
    wrapper = Node("x")
    wrapper.children = [c]
    return inline(wrapper)


def render_list(node, ordered):
    lines = []
    n = 0
    for li in node.children:
        if not isinstance(li, Node) or li.tag != "li":
            continue
        n += 1
        body = "\n".join(blocks(li))
        if not body.strip():
            continue
        marker = f"{n}. " if ordered else "- "
        pad = " " * len(marker)
        for i, line in enumerate(body.split("\n")):
            lines.append((marker if i == 0 else pad) + line)
    return "\n".join(lines)


def table_rows(table):
    rows, caption = [], ""
    for c in table.children:
        if not isinstance(c, Node):
            continue
        if c.tag == "tr":
            rows.append([x for x in c.children if isinstance(x, Node) and x.tag in ("td", "th")])
        elif c.tag in ("thead", "tbody", "tfoot"):
            r, cap = table_rows(c)
            rows.extend(r)
            caption = caption or cap
        elif c.tag == "caption":
            caption = clean_inline(inline(c))
    return [r for r in rows if r], caption


def cell_text(cell):
    text = "\n".join(blocks(cell))
    text = text.replace("  \n", "<br>").replace("\n", "<br>").replace("|", "\\|")
    return text.strip()


def render_table(table):
    rows, caption = table_rows(table)
    out = []
    if caption:
        out.append(caption if caption.startswith("**") else f"**{caption}**")
    if not rows:
        return out
    cells = [c for r in rows for c in r]
    layout = any(has_desc(c, {"h1", "h2", "h3", "h4", "h5", "h6", "table", "pre"}) for c in cells)
    if not layout and len(rows) <= 2 and any(has_desc(c, {"ul", "ol"}) for c in cells):
        layout = True
    if layout:
        for c in cells:
            out.extend(blocks(c))
        return out

    def span(c):
        try:
            return max(1, int(c.attrs.get("colspan", "1")))
        except ValueError:
            return 1

    ncols = max(sum(span(c) for c in r) for r in rows)
    if ncols == 1 or all(len(r) == 1 for r in rows):
        items = [cell_text(r[0]) for r in rows]
        out.append("\n".join("- " + i for i in items if i))
        return out
    grid = []
    for r in rows:
        line = []
        for c in r:
            text = cell_text(c)
            if c.tag == "th" and text and not (r is rows[0] and all(x.tag == "th" for x in r)):
                text = f"**{text}**"
            line.append(text)
            line.extend([""] * (span(c) - 1))
        line.extend([""] * (ncols - len(line)))
        grid.append(line[:ncols] if len(line) > ncols else line)
    if all(x.tag == "th" for x in rows[0]):
        header, body = grid[0], grid[1:]
    else:
        header, body = [""] * ncols, grid
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join([" --- "] * ncols) + "|"]
    lines += ["| " + " | ".join(r) + " |" for r in body]
    out.append("\n".join(lines))
    return out


def parse_capture(html):
    tb = TreeBuilder()
    try:
        tb.feed(html)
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
    heading = find(root, lambda n: n.attrs.get("id") == "firstHeading")
    title = clean_inline(inline(heading)) if heading is not None else ""
    if not title:
        t = find(root, lambda n: n.tag == "title")
        title = clean_inline(raw_text(t)) if t is not None else ""
        title = re.sub(r"\s+-\s+OpenStack.*$", "", title)
    body = "\n\n".join(blocks(content)).strip()
    body = re.sub(r"\n{3,}", "\n\n", body)
    meta = {"title": title}
    m = re.search(r"[?&;]oldid=(\d+)", html) or re.search(r"revision id (\d+)", html)
    meta["revision_id"] = m.group(1) if m else ""
    m = re.search(r"This page was last (?:modified|edited) on ([^<]*?)\.?\s*<", html)
    meta["last_modified"] = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    cats = re.findall(r'title="Category:([^"]+)"', html)
    meta["categories"] = ", ".join(dict.fromkeys(c for c in cats if "page does not exist" not in c))
    m = re.search(r"\(Redirected from <a[^>]*>([^<]+)</a>\)", html)
    meta["redirected_from"] = m.group(1) if m else ""
    return meta, body


def rewrite_links(body, out_path, arch, relmap, self_key=""):
    """Point links at the local copy of a page, or at the Wayback Machine if it is not in the set."""

    def target(url):
        m = re.match(r"https://wiki\.openstack\.org/wiki/([^#?]+)(#.*)?$", url)
        if m:
            key = unquote(m.group(1)).replace(" ", "_")
            rel = relmap.get(key)
            if rel:
                dest = arch / "pages" / (rel + ".md")
                r = os.path.relpath(dest, out_path.parent).replace("\\", "/")
                return quote(r, safe="/~.-_")
        return "https://web.archive.org/web/2026/" + url

    def is_self(url):
        m = re.match(r"https://wiki\.openstack\.org/wiki/([^#?]+)", url)
        return bool(m) and unquote(m.group(1)).replace(" ", "_") == self_key

    def md_link(m):
        if is_self(m.group(2)):
            return m.group(1)
        return "[" + m.group(1) + "](" + target(m.group(2)) + ")"

    body = re.sub(r"\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\((https://wiki\.openstack\.org/[^)\s]*)\)", md_link, body)
    body = re.sub(r"<(https://wiki\.openstack\.org/[^>\s]*)>",
                  lambda m: "[" + m.group(1) + "](" + target(m.group(1)) + ")", body)
    return body


def safe_raw(key):
    return re.sub(r"[^A-Za-z0-9._-]", "_", key.replace("/", "__"))[:150]


def fmt_ts(ts):
    return f"{ts[0:4]}-{ts[4:6]}-{ts[6:8]}"


def main():
    arch = Path(sys.argv[1])
    for generated in ("pages", "history"):  # rebuilt from raw/ on every run
        shutil.rmtree(arch / generated, ignore_errors=True)
    rows = []
    for mf in sorted((arch / "index").glob("manifest*.tsv")):
        for line in mf.read_text(encoding="utf-8").splitlines():
            parts = line.split("\t")
            if len(parts) >= 3:
                rows.append(parts[:3])
    by_page = {}
    for key, ts, orig in rows:
        by_page.setdefault(key, {})[ts] = orig
    used_paths = {}
    rel_of = {}
    for key in sorted(by_page, key=str.lower):
        if not (arch / "raw" / safe_raw(key)).is_dir():
            continue
        rel = "/".join(re.sub(r'[<>:"|?*\\]', "_", p) for p in key.split("/"))
        if rel.lower() in used_paths:
            rel += "~2"
        used_paths[rel.lower()] = key
        rel_of[key] = rel
    relmap = {unquote(k).replace(" ", "_"): r for k, r in rel_of.items() if not k.startswith("_oldstyle/")}
    index_rows = []
    versions_tsv = []
    ci_rows = []
    challenges = []
    no_content = []
    missing = 0
    for key in sorted(by_page, key=str.lower):
        caps = by_page[key]
        versions = []  # (first_ts, last_ts, n_captures, orig, meta, body)
        seen = {}
        n_ok = 0
        for ts in sorted(caps):
            f = arch / "raw" / safe_raw(key) / f"{ts}.html"
            if not f.exists():
                missing += 1
                continue
            data = f.read_bytes()
            if data[:2] == b"\x1f\x8b":
                data = gzip.decompress(data)
            html = data.decode("utf-8", errors="replace")
            if 'id="mw-content-text"' not in html and ("Anubis" in html or "not a bot" in html):
                challenges.append(f"{key}\t{ts}")
                continue
            meta, body = parse_capture(html)
            if not body.strip():
                continue
            n_ok += 1
            h = hashlib.sha1(body.encode("utf-8")).hexdigest()
            if h in seen:
                v = versions[seen[h]]
                v[1] = ts
                v[2] += 1
            else:
                seen[h] = len(versions)
                versions.append([ts, ts, 1, caps[ts], meta, body])
        if not versions:
            no_content.append(key)
            continue
        rel = rel_of[key]
        is_old = key.startswith("_oldstyle/")
        source = f"{WIKI}/{key[len('_oldstyle/'):]}" if is_old else f"{WIKI}/wiki/{key}"

        def write(path, v, note=""):
            first, last, n, orig, meta, body = v
            fm = ["---", f"title: \"{meta['title']}\"", f"source: {source}",
                  f"wayback: https://web.archive.org/web/{first}/{orig}",
                  f"content_first_captured: {fmt_ts(first)}", f"content_last_captured: {fmt_ts(last)}"]
            if meta["revision_id"]:
                fm.append(f"wiki_revision_id: {meta['revision_id']}")
            if meta["last_modified"]:
                fm.append(f"wiki_last_modified: \"{meta['last_modified']}\"")
            if meta["categories"]:
                fm.append(f"categories: \"{meta['categories']}\"")
            if meta["redirected_from"]:
                fm.append(f"redirected_from: \"{meta['redirected_from']}\"")
            if note:
                fm.append(note)
            fm.append("---")
            path.parent.mkdir(parents=True, exist_ok=True)
            text = rewrite_links(body, path, arch, relmap, unquote(key).replace(" ", "_"))
            path.write_text("\n".join(fm) + f"\n\n# {meta['title'] or key}\n\n{text}\n", encoding="utf-8")

        latest = versions[-1]
        write(arch / "pages" / f"{rel}.md", latest,
              f"distinct_versions_archived: {len(versions)}" if len(versions) > 1 else "")
        for v in versions[:-1]:
            write(arch / "history" / rel / f"{v[0]}.md", v)
        for v in versions:
            versions_tsv.append("\t".join([key, v[0], v[1], str(v[2]), v[4]["revision_id"],
                                           v[4]["last_modified"], str(len(v[5]))]))
        all_ts = sorted(caps)
        index_rows.append((key, rel, latest[4], n_ok, len(versions), all_ts[0], all_ts[-1], len(latest[5])))
        if key.startswith("ThirdPartySystems/"):
            body = latest[5]
            fields = {}
            m = re.search(r"\*\*3rd party system:\*\*\s*(.*)", body)
            fields["System"] = m.group(1).strip().strip("*").strip() if m else ""
            for name in ("Gerrit Account", "Contact Information", "Intent", "Structure", "Method",
                         "OpenStack Programs", "Current Status"):
                m = re.search(r"\*\*" + re.escape(name) + r"\*\*\s*:\s*(.*)", body)
                val = m.group(1).strip() if m else ""
                fields[name] = re.sub(r"\s*<br>\s*", "; ", val)
            ci_rows.append((key, rel, fields, latest[4]["revision_id"], latest[1]))

    (arch / "index" / "bot_challenge_captures.tsv").write_text("\n".join(challenges) + "\n", encoding="utf-8")
    (arch / "index" / "pages_without_content.txt").write_text("\n".join(no_content) + "\n", encoding="utf-8")
    print(f"bot-challenge captures skipped: {len(challenges)}  pages with no usable capture: {len(no_content)}")
    (arch / "index" / "versions.tsv").write_text(
        "page\tfirst_capture\tlast_capture\tcaptures\trevision_id\twiki_last_modified\tmarkdown_bytes\n"
        + "\n".join(versions_tsv) + "\n", encoding="utf-8")

    def link(rel):
        return "pages/" + quote(rel, safe="/~.-_") + ".md"

    def is_tp(k):
        return "thirdparty" in k.lower() or "third-party" in k.lower()

    groups = [("Cinder pages", lambda k: "cinder" in k.lower() and not is_tp(k) and not k.startswith("_oldstyle/")),
              ("Third-party CI pages", lambda k: is_tp(k) and not k.startswith("_oldstyle/")),
              ("Related pages (volumes, drivers, meetings, sister projects)",
               lambda k: "cinder" not in k.lower() and not is_tp(k) and not k.startswith("_oldstyle/")),
              ("Pre-2013 wiki URLs (wiki.openstack.org/<Page>)", lambda k: k.startswith("_oldstyle/"))]
    lines = ["# wiki.openstack.org archive index", "",
             "Recovered from the Internet Archive Wayback Machine. `pages/` holds the newest archived "
             "version of each page, `history/` the earlier distinct versions, `raw/` the original HTML.", ""]
    for title, pred in groups:
        sel = [r for r in index_rows if pred(r[0])]
        if not sel:
            continue
        lines += [f"## {title} ({len(sel)})", "",
                  "| Page | Wiki revision id | Captures | Distinct versions | First capture | Last capture |",
                  "| --- | --- | --- | --- | --- | --- |"]
        for key, rel, meta, n_ok, nver, first, last, _size in sel:
            lines.append(f"| [{key}]({link(rel)}) | {meta['revision_id']} | {n_ok} | {nver} | "
                         f"{fmt_ts(first)} | {fmt_ts(last)} |")
        lines.append("")
    (arch / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")

    cols = ["System", "Gerrit Account", "Contact Information", "Intent", "Structure", "Method",
            "OpenStack Programs", "Current Status"]
    with (arch / "third-party-ci-systems.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["Wiki page"] + cols + ["Wiki revision id", "Last capture"])
        for key, rel, fields, lastmod, last in ci_rows:
            w.writerow([key] + [fields[c] for c in cols] + [lastmod, fmt_ts(last)])
    md = ["# Third-party CI systems registered on wiki.openstack.org", "",
          "One row per `ThirdPartySystems/<name>` page, taken from the newest archived version of each page.", "",
          "| Wiki page | System | Gerrit account | OpenStack programs | Status | Last capture |",
          "| --- | --- | --- | --- | --- | --- |"]
    for key, rel, fields, lastmod, last in ci_rows:
        esc = {c: fields[c].replace("|", "\\|") for c in cols}
        md.append(f"| [{key.split('/', 1)[1]}]({link(rel)}) | {esc['System']} | {esc['Gerrit Account']} | "
                  f"{esc['OpenStack Programs']} | {esc['Current Status']} | {fmt_ts(last)} |")
    (arch / "third-party-ci-systems.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"pages written: {len(index_rows)}  distinct versions: {len(versions_tsv)}  "
          f"CI systems: {len(ci_rows)}  raw files missing: {missing}")


if __name__ == "__main__":
    main()
