#!/usr/bin/env python3
"""Write the take-home cheat sheets handouts/week_N/{tues,thurs}.tex.

Each sheet collects what a student keeps after the meeting: the analogy, the terms, the commands and code of the
web page "Templates" section (scripts/web_parts/wNN-day.html) and the common errors of the instructor guide.
The questions themselves live in instructor/week_N/*-questions.tex and in the web pages.
"""
import html
import re
import sys
from pathlib import Path

PREAMBLE = r"""\input{../../lecturenotes}
\geometry{margin=0.7in}
\makeatletter
\renewcommand\maketitle{%
  \begin{tcolorbox}[enhanced,sharp corners,boxrule=0pt,frame hidden,colback=lnblue,coltext=white,
    left=14pt,right=14pt,top=10pt,bottom=10pt,after skip=14pt]
    \sffamily\small\textbf{\coursename}\hfill\bannerterm\par\vspace{8pt}
    {\LARGE\bfseries\raggedright\@title\par}
  \end{tcolorbox}}
\makeatother
\AtBeginDocument{\pagestyle{empty}}
"""

ROOT = Path(__file__).resolve().parent.parent
DAY = {"tues": "tue", "thurs": "thu"}


def tex_escape(s):
    s = s.replace("\\", "\x00")
    for a, b in (("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"), ("{", r"\{"), ("}", r"\}"),
                 ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}")):
        s = s.replace(a, b)
    return s.replace("\x00", r"\textbackslash{}")


def caption(h):
    """HTML paragraph to TeX, keeping <code> as \\texttt and dropping sentences about the page widgets."""
    h = re.sub(r"<code>(.*?)</code>", lambda m: "\x01" + html.unescape(m[1]) + "\x02", h)
    t = html.unescape(re.sub(r"<[^>]+>", "", h))
    sents = [x for x in re.split(r"(?<=\.)\s+", " ".join(t.split())) if not re.search(r"update|Enter the two values|Fill the box", x)]
    out = ""
    for part in re.split(r"(\x01.*?\x02)", " ".join(sents)):
        out += r"\texttt{" + tex_escape(part[1:-1]) + "}" if part.startswith("\x01") else tex_escape(part)
    return out


def templates(w, d):
    h = (ROOT / "scripts" / "web_parts" / f"w{w:02d}-{DAY[d]}.html").read_text(encoding="utf8")
    h = h[h.index('id="templates"'):]
    out = []
    for m in re.finditer(r"(?:<p>(.*?)</p>\s*)?(?:<div class=\"fills\">.*?</div>\s*)?<pre>(.*?)</pre>", h, re.S):
        code = html.unescape(re.sub(r'<span class="ph"[^>]*>(.*?)</span>', r"\1", m[2])).strip("\n")
        lang = "Python" if re.search(r"^(import |from \S+ import |def |assert )", code, re.M) else "SQL" if re.search(r"^(CREATE TABLE|SELECT)", code, re.M) else ""
        cap = caption(m[1]) if m[1] else ""
        out.append((cap, lang, code))
    return out


def block(path, env):
    t = path.read_text(encoding="utf8")
    return re.findall(r"\\begin\{%s\}.*?\\end\{%s\}" % (env, env), t, re.S)


def terms(t):
    m = re.search(r"\\(?:subsection|section)\*\{(?:Terms defined in Week \d+|Course terms)\}(.*?)(?=\\section\*|\\newpage|\\begin\{|\\end\{document\})", t, re.S)
    return m[1].strip() if m else ""


def sheet(w, d):
    q = (ROOT / "instructor" / f"week_{w}" / f"{d}-questions.tex").read_text(encoding="utf8")
    title = re.search(r"\\title\{(.*?)\}", q)[1]
    meeting = re.search(r"\\meeting\{(.*?)\}", q)[1]
    ideas = block(ROOT / "instructor" / f"week_{w}" / f"{d}-questions.tex", "keyidea")
    pit = [b for b in block(ROOT / "instructor" / f"week_{w}" / f"{d}.tex", "pitfall")]
    parts = [f"% !TeX root = {d}.tex\n% !LW recipe=latexmk (xelatex)\n\\input{{../preamble}}\n\\setlength{{\\emergencystretch}}{{3em}}\n"
             f"\\title{{{title}}}\n\\meeting{{{meeting}}}\n\\begin{{document}}\n\\maketitle\n"]
    parts += [b + "\n" for b in ideas]
    tm = terms(q)
    if tm:
        parts.append("\\section*{Terms}\n" + tm + "\n")
    tpl = templates(w, d)
    if tpl:
        parts.append("\\section*{Commands and Code}\n")
        for cap, lang, code in tpl:
            if cap:
                parts.append(cap + "\n")
            parts.append("\\begin{lstlisting}" + (f"[language={lang}]" if lang else "") + "\n" + code + "\n\\end{lstlisting}\n")
    if pit:
        body = re.sub(r"\\begin\{pitfall\}|\\end\{pitfall\}", "", "\n".join(pit))
        items = [i for i in re.findall(r"\\item\b.*?(?=\\item\b|\\end\{itemize\}|\Z)", body, re.S)
                 if not re.search(r"room preparation|instructor|\bTA\b|circulate|projector|laptop of the student|pair", i, re.I)]
        if items:
            parts.append("\\section*{Common Errors}\n\\begin{itemize}[nosep]\n" + "".join(i.rstrip() + "\n" for i in items) + "\\end{itemize}\n")
    parts.append("\\end{document}\n")
    return "\n".join(parts)


if __name__ == "__main__":
    for w in range(1, 11):
        for d in ("tues", "thurs"):
            (ROOT / "handouts" / f"week_{w}").mkdir(parents=True, exist_ok=True)
            (ROOT / "handouts" / f"week_{w}" / f"{d}.tex").write_text(sheet(w, d), encoding="utf8", newline="\n")
    (ROOT / "handouts" / "preamble.tex").write_text(PREAMBLE, encoding="utf8", newline="\n")
    print("wrote 20 cheat sheets", file=sys.stderr)

