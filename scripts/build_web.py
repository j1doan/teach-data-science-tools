#!/usr/bin/env python3
"""Build the 20 web handouts (web/wNN-day.html) from web_src/week_*/*-questions.tex and scripts/web_parts/*.

The "Your Turn" part of each page is instructor/week_N/*-questions.tex converted with pandoc. The explanation,
demonstration and templates are written by hand in scripts/web_parts/wNN-day.html. Every page
inlines scripts/web_parts/shared.js and links the shared web/style.css, so web/ is 21 files.
"""
import base64
import html
import io
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTS = ROOT / "scripts" / "web_parts"
MEETINGS = [(w, d) for w in range(1, 11) for d in ("tues", "thurs")]
MONTHS = {"Jan": "January", "Feb": "February", "Mar": "March"}
DAYS = {"tues": ("tue", "Tuesday"), "thurs": ("thu", "Thursday")}


def qpath(w, d):
    return ROOT / "web_src" / f"week_{w}" / f"{d}-questions.tex"


def fname(i):
    w, d = MEETINGS[i]
    return f"w{w:02d}-{DAYS[d][0]}.html"


def bib_urls():
    urls = {}
    for entry in (ROOT / "references.bib").read_text(encoding="utf8").split("@misc{")[1:]:
        urls[entry.split(",")[0].strip()] = re.search(r"url\s*=\s*\{(.*?)\}", entry, re.S).group(1)
    return urls


def plan_rows():
    rows = {}
    for line in (ROOT / "PLAN.md").read_text(encoding="utf8").splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if c and c[0].isdigit() and len(c) >= 5:
            rows[int(c[0])] = {"date": c[1], "workflow": c[2], "story": c[4]}
    return rows


def code(s):
    return re.sub(r"`([^`]*)`", r"<code>\1</code>", html.escape(s))


def tex_to_html(path):
    t = path.read_text(encoding="utf8")
    title = re.search(r"\\title\{(.*?)\}", t).group(1)
    b = t.split(r"\begin{document}")[1].split(r"\end{document}")[0]
    b = b.replace(r"\maketitle", "").replace(r"\newpage", "")
    b = re.sub(r"\s*\\footnote\{Source: \\citeurl\{([^}]*)\}\}", r" @@SRC:\1@@", b)
    b = b.replace("$\\square$", "@@CB@@")
    b = re.sub(r"\\underline\{\\hspace\{[^}]*\}\}", "@@HR@@", b)
    b = b.replace(r"\wl", "@@WL@@").replace(r"\hrulefill", "@@HR@@")
    b = b.replace(r"\begin{itemize}[nosep]", r"\begin{itemize}")
    b = re.sub(r"\\begin\{(keyidea|notebox|taskbox|example)\}(?:\[([^\]]*)\]|\{([^}]*)\})",
               lambda m: "\\begin{%s}\\textbf{%s}\\par" % (m[1], m[2] or m[3]), b)
    r = subprocess.run(["pandoc", "-f", "latex", "-t", "html", "--wrap=none", "--no-highlight"],
                       input=b.encode("utf8"), capture_output=True, check=True)
    return title, r.stdout.decode("utf8").replace("\r\n", "\n")


def split_turn(h):
    """Return (overview html, your-turn html) from the pandoc output."""
    head, _, rest = h.partition("<h1")
    rest = "<h1" + rest
    head = re.sub(r"<p>Name @@HR@@</p>", "", head)
    head = re.sub(r'<div class="keyidea">\s*<p><strong>(.*?)</strong></p>',
                  r'<div class="callout"><b class="k">\1</b>', head)
    head = head.replace("<h2", "<h3").replace("</h2>", "</h3>")
    rest = re.sub(r"<h1[^>]*>(.*?)</h1>", lambda m: _heading(m[1]), rest, flags=re.S)
    rest = rest.replace("<h2", "<h4").replace("</h2>", "</h4>")
    rest = re.sub(r'<div class="example">\s*<p><strong>(.*?)</strong></p>(.*?)</div>',
                  r'<details class="example"><summary>\1</summary>\2</details>', rest, flags=re.S)
    return head, rest


def _heading(s):
    s = " ".join(s.split())
    m = re.match(r"(.*?)\s*\((\d+) min\)$", s)
    n = re.match(r"(\d+)\.", s)
    i = f' id="s{n[1]}"' if n else ""
    return f'<h3{i}>{m[1]}<span class="time">{m[2]} min</span></h3>' if m else f"<h3{i}>{s}</h3>"


def inputs(h):
    h = re.sub(r"(?:@@WL@@\s*)+", lambda m: f'<textarea class="ans" rows="{m[0].count("@@WL@@") + 1}" aria-label="Answer"></textarea>', h)
    h = h.replace("@@HR@@", '<input class="ans short" aria-label="Answer">')
    h = h.replace("@@CB@@", '<input type="checkbox" class="ans" aria-label="Done">')
    return re.sub(r"<td([^>]*)>\s*</td>", r'<td\1><input class="ans" aria-label="Answer"></td>', h)


def sources(h, urls):
    order = []

    def sup(m):
        k = m[1]
        if k not in order:
            order.append(k)
        n = order.index(k) + 1
        return f'<sup class="src"><a href="{urls[k]}" title="Source {n}">{n}</a></sup>'

    h = re.sub(r"\s*@@SRC:([^@]*)@@", sup, h)
    if not order:
        return h
    items = "".join(f'<li><a href="{urls[k]}">{urls[k]}</a></li>' for k in order)
    return h + f'<section id="sources"><h2>Sources</h2><ol class="sources">{items}</ol></section>'


def analogies():
    """Every Analogy box of the 20 handouts, so the tool cards reuse the fixed wording."""
    out = []
    for w, d in MEETINGS:
        t = qpath(w, d).read_text(encoding="utf8")
        title = re.search(r"\\title\{(.*?)\}", t).group(1)
        a = re.search(r"\\begin\{keyidea\}\[Analogy\]\s*(.*?)\s*\\end\{keyidea\}", t, re.S)
        if a and title != "Mock Interviews on Tools":
            out.append([title, re.sub(r"\\texttt\{(.*?)\}", r"\1", a[1]).replace("``", "\u201c").replace("''", "\u201d")])
    return json.dumps(out)


def titles():
    return [re.search(r"\\title\{(.*?)\}", qpath(w, d).read_text(encoding="utf8"))[1]
            for w, d in MEETINGS]


# ---- answer keys -------------------------------------------------------------------------------
def clean(s):
    """LaTeX fragment to plain text."""
    s = re.sub(r"\\footnote\{Source: \\citeurl\{[^}]*\}\}", "", s)
    s = re.sub(r"\\begin\{lstlisting\}(?:\[[^\]]*\])?(.*?)\\end\{lstlisting\}", lambda m: " " + m[1].strip() + " ", s, flags=re.S)
    s = s.replace("~", " ")
    s = re.sub(r"\\textasciitilde(?:\{\})?", "\x00", s)
    for a, b in ((r"\_", "_"), (r"\$", "$"), (r"\&", "&"), (r"\%", "%"), (r"\#", "#"), (r"\{", "\x01"), (r"\}", "\x02"), (r"\textbackslash", "\x03")):
        s = s.replace(a, b)
    s = re.sub(r"\\newline|\\\\", " ", s)
    for _ in range(3):
        s = re.sub(r"\\(?:texttt|textit|textbf|emph|underline)\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\[a-zA-Z]+\*?", "", s).replace("{", "").replace("}", "")
    s = s.replace("``", "\u201c").replace("''", "\u201d")
    s = s.replace("\x00", "~").replace("\x01", "{").replace("\x02", "}").replace("\x03", "\\")
    return " ".join(s.split())


OPEN = re.compile(r"differs|vary|varies|such as|for example|an example|examples|\bown\b|\bany\b|depends|student", re.I)
ENUM = re.compile(r"\\begin\{(enumerate|itemize)\}(?:\[[^\]]*\])?|\\end\{(enumerate|itemize)\}|\\item\b")


def key_spec(raw):
    p = clean(raw)
    if re.match(r"No written answers?", p):
        return None
    toks = [t for t in (clean(x) for x in re.findall(r"\\texttt\{((?:[^{}]|\{[^{}]*\})*)\}", raw)) if t]
    if not toks or OPEN.search(p):
        return {"m": "c", "a": p}
    return {"m": "t", "t": toks, "a": p}


def answer_keys(w, d):
    """{part number: [spec or None, ...]} from the instructor answer key, top-level enumerate items only."""
    t = (ROOT / "instructor" / f"week_{w}" / f"{d}.tex").read_text(encoding="utf8")
    if r"\section{Answer key}" not in t:
        return {}
    k = re.split(r"\\section\*?\{", t.split(r"\section{Answer key}")[1])[0]
    parts = {}
    for m in re.finditer(r"\\subsection\*\{(?:Part|Section) (\d+)\}(.*?)(?=\\subsection\*|\Z)", k, re.S):
        body, stack, cur, items = m[2], [], None, []
        for tok in ENUM.finditer(body):
            top = len(stack) == 1 and stack[0] == "enumerate"
            if tok[1]:
                stack.append(tok[1])
            elif tok[2]:
                if top and cur is not None:
                    items.append(body[cur:tok.start()])
                    cur = None
                stack.pop()
            elif top:
                if cur is not None:
                    items.append(body[cur:tok.start()])
                cur = tok.end()
        parts[int(m[1])] = [key_spec(x) for x in items]
    return parts


LIST = re.compile(r"<(/?)(ol|ul)\b[^>]*>|<li>|</li>")
CODE_ITEM = ((re.compile(r"\bwrite the quer(?:y|ies)\b|\bwrite the line that groups\b", re.I), "sql"),
             (re.compile(r"\brewrite the function below\b", re.I), "python"),
             (re.compile(r"\bwrite the commands?\b", re.I), "bash"))


def tag_items(turn, keys, store, name=""):
    """Label every answer box by part and item, mark code answers, and attach answer-key entries."""
    out = []
    for chunk in re.split(r"(?=<h3[ >])", turn):
        m = re.match(r'<h3(?: id="s\d+")?>(\d+)\.', chunk)
        out.append(_tag(chunk, keys.get(int(m[1])), int(m[1]), store, name) if m else chunk)
    return "".join(out)


def _tag(chunk, spec, n, store, name):
    stack, segs, start = [], [], None
    for t in LIST.finditer(chunk):
        if t[2]:
            stack.pop() if t[1] else stack.append(t[2])
        elif t[0] == "<li>" and stack == ["ol"]:
            start = t.start()
        elif t[0] == "</li>" and stack == ["ol"] and start is not None:
            segs.append((start, t.end()))
            start = None
    if spec and len(segs) > len(spec) and "<details" in chunk:
        segs = segs[:len(spec)]  # interviewer packets follow the last numbered item
    keyed = spec is not None and len(spec) == len(segs)
    if spec is not None and not keyed:
        print(f"note: {name} section {n}: {len(segs)} items but {len(spec)} key entries, no checker there", file=sys.stderr)
    res, pos = [], 0
    for idx, (a, b) in enumerate(segs):
        seg = chunk[a:b]
        seg = seg.replace('aria-label="Answer"', f'aria-label="Section {n}, item {idx + 1}"')
        prompt = re.sub(r"<[^>]+>", "", re.sub(r"<pre>.*?</pre>", "", seg, flags=re.S))
        for rx, lang in CODE_ITEM:
            if rx.search(prompt):
                seg = seg.replace('<textarea class="ans"', f'<textarea class="ans code" data-lang="{lang}" placeholder="Type your {lang} here"')
                break
        if keyed and spec[idx]:
            seg = seg.replace("<li>", f'<li data-key="{len(store)}">', 1)[:-5] + '<div class="verdict" aria-live="polite"></div></li>'
            store.append({**spec[idx], "p": n, "i": idx + 1, "q": " ".join(html.unescape(re.sub(r"\s*@@SRC:[^@]*@@", "", prompt)).split())[:110]})
        res += [chunk[pos:a], seg]
        pos = b
    btn = (f'<div class="checker"><button class="check-btn" type="button" data-part="{n}">Check my answers, Section {n}</button>'
           f'<span class="score mute" data-part="{n}" role="status"></span></div>') if keyed and any(spec) else ""
    return "".join(res) + chunk[pos:] + btn


# ---- fonts -------------------------------------------------------------------------------------
GLYPHS = [*range(0x20, 0x7F), *range(0xA0, 0x100), 0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x2190, 0x2191, 0x2192, 0x2193]


def fonts_css():
    """@font-face rules with the Google Sans files of slides/assets/fonts, Latin subset, embedded as woff."""
    from fontTools import subset
    css = ""
    for family, stem, faces in (("Google Sans", "GoogleSans", (("Regular", "400 500"), ("Bold", "600 700"))),
                                ("Google Sans Code", "GoogleSansCode", (("Regular", "400 500"), ("Bold", "600 700")))):
        for face, weight in faces:
            o = subset.Options()
            o.flavor, o.layout_features, o.notdef_outline = "woff", ["kern", "liga", "calt"], True
            f = subset.load_font(ROOT / "slides" / "assets" / "fonts" / f"{stem}-{face}.ttf", o)
            sub = subset.Subsetter(o)
            sub.populate(unicodes=GLYPHS)
            sub.subset(f)
            buf = io.BytesIO()
            subset.save_font(f, buf, o)
            css += (f'@font-face{{font-family:"{family}";font-weight:{weight};font-style:normal;font-display:swap;'
                    f'src:url(data:font/woff;base64,{base64.b64encode(buf.getvalue()).decode()}) format("woff")}}\n')
    logo = base64.b64encode((ROOT / "slides" / "assets" / "ucsd-logo.png").read_bytes()).decode()
    return css + f".brand .logo{{background:url(data:image/png;base64,{logo}) left center/contain no-repeat}}\n"


# ---- pages -------------------------------------------------------------------------------------
HELP = """<details class="help"><summary>How This Page Works</summary><ul>
<li>Read the explanation, then type the commands under Run It in your own terminal. The answers come from the output on your own screen.</li>
<li>The Practice Simulator is optional. It never touches your own files.</li>
<li>The Copy button on a template copies the whole block. Boxes above a template fill in the capital words.</li>
<li>Write your answers under Your Turn, one section at a time. They are saved on this computer while you type.</li>
<li>Each section ends with Check my answers, which marks every box in that section. After a miss, Show answer gives the key.</li></ul></details>"""


RUN = json.loads((PARTS / "run.json").read_text(encoding="utf8"))


def run_block(key):
    """Section with the commands a student types in their own terminal. Pages without an entry get none."""
    r = RUN.get(key)
    if not r:
        return ""
    pre = lambda t: f"<pre>{html.escape(t)}</pre>"
    get = f'<h3>Get the data</h3><p>{r["getnote"]}</p>{pre(r["get"])}' if r.get("get") else ""
    look = "".join(f"<li>{code(x)}</li>" for x in r["look"])
    proj = (f'<h3>Project and starter files</h3><p>This meeting adds to Week {r["project"]} of the Course Project. '
            f'The numbered requirements are in <code>project.pdf</code>.</p>') if r.get("project") else ""
    if r.get("starter"):
        files = ", ".join(f"<code>{html.escape(x)}</code>" for x in r["starter"])
        proj += f'<p>Copy {files} from the course <code>starter</code> folder into <code>movie-stats</code>, keeping the folder names that follow <code>week_N</code>.</p>'
    return (f'<section id="run"><h2>Run It</h2><p>Type these commands in your own terminal, not in this page. '
            f'Read the output on your own screen, then answer the questions under Your Turn.</p>{get}'
            f'<h3>Commands</h3>{pre(r["cmds"])}<h3>What to look for</h3><ul>{look}</ul>{proj}</section>')


def pager(i, names, where):
    prev = f'<a href="{fname(i - 1)}"><span aria-hidden="true">&larr;</span> {html.escape(names[i - 1])}</a>' if i else "<span></span>"
    nxt = f'<a href="{fname(i + 1)}">{html.escape(names[i + 1])} <span aria-hidden="true">&rarr;</span></a>' if i < len(MEETINGS) - 1 else "<span></span>"
    return f'<nav class="pager" aria-label="Meetings, {where}">{prev}<span class="pos">Meeting {i + 1} of {len(MEETINGS)}</span>{nxt}</nav>'


def menu(i, names):
    """Hamburger list of all 20 meetings, so a student can jump without the Next link. No JavaScript."""
    cur = ' aria-current="page"'
    li = "".join(f'<li><a href="{fname(j)}"{cur if j == i else ""}>Week {w}, {DAYS[d][1]}: {html.escape(names[j])}</a></li>'
                 for j, (w, d) in enumerate(MEETINGS))
    return f'<details class="menu"><summary><span class="bars" aria-hidden="true"></span>All Meetings</summary><ol>{li}</ol></details>'


def page(i, urls, plan, shared, names):
    w, d = MEETINGS[i]
    title, h = tex_to_html(qpath(w, d))
    head, turn = split_turn(h)
    frag = (PARTS / fname(i)).read_text(encoding="utf8").replace("{{ANALOGIES}}", analogies())
    frag = frag.replace('<section id="demo"><h2>Demonstration</h2>', run_block(fname(i)[:-5]) + '<section id="demo"><h2>Demonstration</h2><details class="sim"><summary>Practice Simulator (optional)</summary>', 1)
    frag = re.sub(r'</section>(\s*<section id="templates")', r'</details></section>\1', frag, count=1)
    p = plan[i + 1]
    meet = f"Week {w}, {DAYS[d][1]}"
    store = []
    turn = tag_items(inputs(turn), answer_keys(w, d), store, fname(i))
    story = f'<div class="callout story"><b class="k">Example story</b><p>{code(p["story"])}.</p></div>'
    toc = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in (("overview", "Overview"), ("explain", "Explanation"), *((("run", "Run It"),) if fname(i)[:-5] in RUN else ()), ("demo", "Demonstration"), ("templates", "Templates"), ("turn", "Your Turn")))
    secs = re.findall(r'<h3 id="s(\d+)">(.*?)<span class="time">', turn)
    toc += '<li><ul class="sub">' + "".join(f'<li><a href="#s{n}">{n}. {re.sub(r"^\d+\.\s*", "", t)}</a></li>' for n, t in secs) + "</ul></li>"
    body = f"""<section id="overview"><h2>Overview</h2>{inputs(head)}{story}{HELP}</section>
{frag}
<section id="turn"><h2>Your Turn</h2>
<p class="mute">Your answers stay on this computer. Leave a box blank if you are unsure.</p>
<p><label>Name <input class="ans short" aria-label="Name" placeholder="Your name"></label></p>
{turn}
<p class="row"><button class="alt" id="clear" type="button">Clear all answers</button></p></section>"""
    body = re.sub(r"<th(?=[ >])", '<th scope="col"', sources(body, urls))
    plain = re.sub(r"<(script|pre)\b.*?</\1>", "", body, flags=re.S)
    assert "@@" not in body and not re.search(r"\\[a-zA-Z]{2,}", plain), (fname(i), re.findall(r".{30}(?:@@|\\[a-zA-Z]{2,}).{30}", plain)[:3])
    keys = json.dumps(store).replace("</", "<\\/")
    wf = p["workflow"]
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(meet)}, {html.escape(title)}</title><meta name="description" content="{html.escape(re.sub('`', '', wf))}">
<meta name="theme-color" content="#182B49"><link rel="stylesheet" href="style.css"></head>
<body><a class="skip" href="#main">Skip to the content</a>
<header class="site-header"><div class="brand"><span class="logo" role="img" aria-label="UC San Diego"></span><span class="bar" aria-hidden="true"></span><div class="name"><b>Data Science Tools and Skills</b><span>Winter 2027</span></div></div>
<div class="head-r"><span class="pos">Meeting {i + 1} of {len(MEETINGS)}</span>{menu(i, names)}</div></header>
<div class="progressbar" role="progressbar" aria-label="Answer boxes filled" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><i></i></div>
<div class="hero"><div class="wrap"><p class="eyebrow">Week {w} &middot; {MONTHS[p["date"].split()[1]]} {p["date"].split()[2]}</p>
<h1>{html.escape(title)}</h1><p class="sub">{code(wf)}</p>
<p class="progress" id="progress" role="status"></p></div></div>
<noscript><div class="wrap"><p>The demonstrations and the answer checker need JavaScript. The explanations, templates and questions still work.</p></div></noscript>
<script defer src="https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js" integrity="sha384-CjloA8y00+1SDAUkjs099PVfnY2KmDC2BZnws9kh8D/lX1s46w6EPhpXdqMfjK6i" crossorigin="anonymous"></script>
<script>const KEYS={keys};{shared}</script>
<div class="wrap page"><aside class="side"><nav aria-label="On this page"><ul class="toc">{toc}</ul></nav><div id="ring" class="ring" aria-hidden="true"></div><p class="ring-cap" aria-hidden="true">answer boxes filled</p></aside>
<main id="main" tabindex="-1">
{body}
{pager(i, names, "bottom")}</main></div><footer><div class="wrap"><p>Data Science Tools and Skills, UC San Diego, Winter 2027</p></div></footer>
<script>startPage()</script></body></html>
"""


def build(out=ROOT / "web"):
    urls, plan, names = bib_urls(), plan_rows(), titles()
    shared = (PARTS / "shared.js").read_text(encoding="utf8")
    out.mkdir(exist_ok=True)
    (out / "style.css").write_text(fonts_css() + (PARTS / "style.css").read_text(encoding="utf8"), encoding="utf8", newline="\n")
    for i in range(len(MEETINGS)):
        (out / fname(i)).write_text(page(i, urls, plan, shared, names), encoding="utf8", newline="\n")


if __name__ == "__main__":
    build()
    print("built", len(MEETINGS), "pages and style.css", file=sys.stderr)
