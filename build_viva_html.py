#!/usr/bin/env python3
"""Convert VIVA_PREPARATION.md into a self-contained HTML file.

No third-party dependencies. Supports the subset of Markdown used by the
preparation document: ATX headings, fenced code blocks, tables, blockquotes,
ordered/unordered lists, bold/italic/code inline, horizontal rules.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "VIVA_PREPARATION.md"
OUT = ROOT / "VIVA_PREPARATION.html"

TEMPLATE = """<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>EventPulse24 — Viva Preparation</title>
<style>
  :root{
    --surface-paper:#0A0A0B;
    --surface-raised:#121214;
    --surface-sunken:#08080A;
    --ink-primary:#F2F2F4;
    --ink-muted:#9A9AA2;
    --ink-faint:#6A6A72;
    --accent-terracotta:#FF6A47;
    --accent-terracotta-dim:#C4502B;
    --warn-amber:#8A5A1C;
    --ok-green:#3F8F5C;
    --line:#232327;
    --line-strong:#33333A;
    --type-family-body:"Inter",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;
    --type-family-mono:"SF Mono",ui-monospace,"JetBrains Mono",Menlo,Consolas,monospace;
    --sidebar-w:300px;
  }
  *{box-sizing:border-box}
  html{scroll-behavior:smooth}
  body{
    margin:0;background:var(--surface-paper);color:var(--ink-primary);
    font-family:var(--type-family-body);font-size:16px;line-height:1.65;
    -webkit-font-smoothing:antialiased;
  }
  a{color:var(--accent-terracotta);text-decoration:none}
  a:hover{text-decoration:underline}

  /* ---------- layout ---------- */
  .wrap{display:flex;min-height:100vh}
  .sidebar{
    width:var(--sidebar-w);flex:0 0 var(--sidebar-w);border-right:1px solid var(--line);
    background:var(--surface-sunken);padding:28px 20px 60px;position:sticky;top:0;
    height:100vh;overflow-y:auto;
  }
  .sidebar h1{
    font-size:15px;letter-spacing:.08em;text-transform:uppercase;margin:0 0 4px;
    color:var(--ink-primary);font-weight:600;
  }
  .sidebar .sub{font-size:12.5px;color:var(--ink-faint);margin:0 0 22px;line-height:1.5}
  .sidebar nav a{
    display:block;padding:5px 10px;margin:1px 0;border-radius:6px;font-size:13.5px;
    color:var(--ink-muted);border-left:2px solid transparent;
  }
  .sidebar nav a:hover{background:var(--surface-raised);color:var(--ink-primary);text-decoration:none}
  .sidebar nav a.l2{padding-left:22px;font-size:12.5px;color:var(--ink-faint)}
  .sidebar nav a.top{margin-top:12px;font-weight:600;color:var(--ink-primary);font-size:13px;
    letter-spacing:.04em;text-transform:uppercase}
  .main{flex:1;min-width:0;padding:56px 64px 140px;max-width:1080px}

  /* ---------- typography ---------- */
  h1{font-size:34px;line-height:1.2;margin:0 0 8px;font-weight:650;letter-spacing:-.02em}
  h2{
    font-size:25px;margin:72px 0 20px;font-weight:620;letter-spacing:-.015em;
    padding-top:26px;border-top:1px solid var(--line);
  }
  h3{font-size:19px;margin:44px 0 14px;font-weight:600;color:var(--ink-primary)}
  h4{font-size:16px;margin:30px 0 10px;font-weight:600;color:var(--ink-muted);
    text-transform:uppercase;letter-spacing:.06em;font-size:13px}
  p{margin:0 0 16px}
  ul,ol{margin:0 0 18px;padding-left:24px}
  li{margin:5px 0}
  li>p{margin:0 0 8px}
  strong{font-weight:640;color:#fff}
  hr{border:0;border-top:1px solid var(--line);margin:56px 0}

  /* ---------- blocks ---------- */
  code{
    font-family:var(--type-family-mono);font-size:.855em;background:var(--surface-raised);
    border:1px solid var(--line);border-radius:5px;padding:1.5px 5px;color:#E6B89C;
    white-space:nowrap;
  }
  pre{
    background:var(--surface-sunken);border:1px solid var(--line);border-left:3px solid var(--accent-terracotta);
    border-radius:8px;padding:16px 18px;overflow-x:auto;margin:0 0 22px;
  }
  pre code{background:none;border:0;padding:0;color:var(--ink-primary);white-space:pre;
    font-size:12.5px;line-height:1.6}
  blockquote{
    margin:0 0 22px;padding:14px 20px;background:rgba(255,106,71,.055);
    border-left:3px solid var(--accent-terracotta);border-radius:0 8px 8px 0;color:var(--ink-primary);
  }
  blockquote p:last-child{margin:0}
  blockquote em{color:var(--ink-muted)}

  /* ---------- tables ---------- */
  .tw{overflow-x:auto;margin:0 0 26px;border:1px solid var(--line);border-radius:9px}
  table{border-collapse:collapse;width:100%;font-size:14px;min-width:520px}
  th{
    background:var(--surface-raised);text-align:left;padding:11px 14px;font-weight:600;
    font-size:12px;letter-spacing:.05em;text-transform:uppercase;color:var(--ink-muted);
    border-bottom:1px solid var(--line-strong);white-space:nowrap;
  }
  td{padding:10px 14px;border-bottom:1px solid var(--line);vertical-align:top;color:var(--ink-primary)}
  tr:last-child td{border-bottom:0}
  tbody tr:hover{background:rgba(255,255,255,.018)}
  td code{white-space:normal}

  /* ---------- checklist ---------- */
  .check{list-style:none;padding-left:0}
  .check li{padding-left:26px;position:relative;margin:7px 0}
  .check li::before{
    content:"";position:absolute;left:0;top:5px;width:14px;height:14px;
    border:1.5px solid var(--line-strong);border-radius:3px;
  }

  .callout{
    border:1px solid var(--line);border-left:3px solid var(--warn-amber);
    background:rgba(138,90,28,.07);border-radius:0 8px 8px 0;padding:16px 20px;margin:0 0 24px;
  }
  .callout p:last-child{margin:0}
  .callout strong{color:#E8B96A}
  blockquote.callout{border-left-color:var(--warn-amber)}
  .callout .lbl{
    display:block;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;
    color:#C79340;margin-bottom:7px;font-weight:600;
  }
  .lede{
    font-size:19px;line-height:1.6;color:var(--ink-primary);border-left:3px solid var(--accent-terracotta);
    padding-left:20px;margin:0 0 40px;
  }
  .hero{padding-bottom:8px;margin-bottom:12px}
  .hero .kicker{
    font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent-terracotta);
    margin:0 0 14px;font-weight:600;
  }
  .hero .dek{font-size:17px;color:var(--ink-muted);max-width:70ch;margin:14px 0 0}
  .stats{display:flex;flex-wrap:wrap;gap:10px;margin:26px 0 40px}
  .stat{
    border:1px solid var(--line);background:var(--surface-raised);border-radius:9px;
    padding:12px 16px;min-width:112px;
  }
  .stat .n{font-size:24px;font-weight:680;color:var(--accent-terracotta);line-height:1.1;
    font-variant-numeric:tabular-nums}
  .stat .l{font-size:11.5px;color:var(--ink-faint);text-transform:uppercase;letter-spacing:.06em;margin-top:3px}
  .q{border:1px solid var(--line);border-radius:10px;padding:18px 22px;margin:0 0 18px;
    background:var(--surface-raised)}
  .q .q-t{font-weight:640;color:#fff;margin:0 0 10px;font-size:16.5px}
  .q .q-a{color:var(--ink-muted)}
  .q .q-a p:last-child{margin:0}
  .toc-inline{columns:2;column-gap:36px;font-size:14px}

  .topbar{
    position:fixed;top:0;right:0;left:var(--sidebar-w);z-index:20;
    display:flex;justify-content:flex-end;gap:8px;padding:10px 24px;
    background:rgba(10,10,11,.86);backdrop-filter:blur(10px);border-bottom:1px solid var(--line);
  }
  .topbar button{
    background:var(--surface-raised);border:1px solid var(--line-strong);color:var(--ink-muted);
    border-radius:7px;padding:6px 13px;font-size:12.5px;cursor:pointer;font-family:inherit;
  }
  .topbar button:hover{color:var(--ink-primary);border-color:var(--accent-terracotta)}

  @media (max-width:960px){
    .sidebar{display:none}
    .main{padding:64px 22px 100px;max-width:none}
    .topbar{left:0}
    .toc-inline{columns:1}
  }
  @media print{
    .sidebar,.topbar{display:none}
    .main{padding:0;max-width:none}
    body{background:#fff;color:#111;font-size:11pt}
    h2{page-break-before:always;border:0}
    .q,.callout,.tw,pre{page-break-inside:avoid}
    a{color:#111}
    code{background:#f2f2f2;color:#111}
  }
</style>
</head>
<body>
<div class="topbar">
  <button onclick="window.print()">Print / PDF</button>
</div>
<div class="wrap">
  <aside class="sidebar">
    <h1>EventPulse24</h1>
    <p class="sub">Viva preparation — AI-DLC, BMAD, SPECsmd/FIRE, terminology &amp; where it lives in the repo.</p>
    <nav id="nav">__NAV__</nav>
  </aside>
  <main class="main" id="main">
__BODY__
  </main>
</div>
</body>
</html>
"""


def inline(text: str) -> str:
    """Inline markdown -> HTML (code spans first so their contents stay literal)."""
    stash = []

    def keep_code(m):
        stash.append(m.group(1))
        return f"\x00{len(stash)-1}\x00"

    text = re.sub(r"`([^`]+)`", keep_code, text)
    text = html.escape(text)
    text = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", text, flags=re.S)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text, flags=re.S)
    text = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    for i, c in enumerate(stash):
        text = text.replace(f"\x00{i}\x00", f"<code>{html.escape(c)}</code>")
    return text


def split_row(line: str):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def convert(md: str) -> str:
    lines = md.split("\n")
    out, i = [], 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # fenced code
        if stripped.startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append("<pre><code>" + html.escape("\n".join(buf)) + "</code></pre>")
            continue

        # horizontal rule
        if stripped in ("---", "___", "***"):
            out.append("<hr>")
            i += 1
            continue

        # heading
        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            lvl = len(m.group(1))
            txt = inline(m.group(2))
            anchor = re.sub(r"[^a-z0-9]+", "-", re.sub(r"[^\x20-\x7E]", "", m.group(2)).lower()).strip("-")
            out.append(f'<h{lvl} id="{anchor}">{txt}</h{lvl}>')
            i += 1
            continue

        # table
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            head = split_row(stripped)
            i += 2
            body = []
            while i < n and lines[i].strip().startswith("|"):
                body.append(split_row(lines[i].strip()))
                i += 1
            t = ['<div class="tw"><table><thead><tr>']
            t += [f"<th>{inline(c)}</th>" for c in head]
            t.append("</tr></thead><tbody>")
            for row in body:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
            continue

        # blockquote
        if stripped.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            inner = convert("\n".join(buf))
            out.append(f"<blockquote>{inner}</blockquote>")
            continue

        # list
        m = re.match(r"^\s*([-*])\s+(.*)$", line)
        m2 = re.match(r"^\s*(\d+)\.\s+(.*)$", line)
        if m or m2:
            ordered = bool(m2)
            items = []
            while i < n:
                cur = lines[i]
                mm = re.match(r"^\s*(\d+)\.\s+(.*)$", cur) if ordered else re.match(r"^\s*([-*])\s+(.*)$", cur)
                if not mm:
                    break
                items.append(mm.group(2))
                i += 1
                # continuation lines
                while i < n and lines[i].strip() and not re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
                    items[-1] += " " + lines[i].strip()
                    i += 1
            tag = "ol" if ordered else "ul"
            cls = ' class="check"' if (not ordered and all(
                re.match(r"^\[[ xX]\]\s+", it) for it in items)) else ""
            lis = []
            for it in items:
                checkbox = re.match(r"^\[[ xX]\]\s+(.*)$", it)
                if checkbox:
                    lis.append("<li>" + inline(checkbox.group(1)) + "</li>")
                else:
                    lis.append("<li>" + inline(it) + "</li>")
            out.append(f"<{tag}{cls}>" + "".join(lis) + f"</{tag}>")
            continue

        # paragraph
        if stripped:
            buf = []
            while i < n and lines[i].strip() and not re.match(r"^\s*(#{1,6}\s|[-*]\s|\d+\.\s|\||>|```|---)", lines[i]):
                buf.append(lines[i].strip())
                i += 1
            if buf:
                out.append("<p>" + inline(" ".join(buf)) + "</p>")
            continue

        i += 1

    return "\n".join(out)


def build_nav(body: str) -> str:
    """Sidebar navigation, generated server-side from the h2/h3 headings."""
    items = []
    for m in re.finditer(r'<h([23]) id="([^"]+)">(.*?)</h\1>', body, flags=re.S):
        level, anchor, text = m.group(1), m.group(2), m.group(3)
        label = re.sub(r"<[^>]+>", "", text)
        label = html.unescape(label).strip()
        cls = "top" if level == "2" else "l2"
        items.append(f'<a class="{cls}" href="#{anchor}">{label}</a>')
    return "\n".join(items)


def main():
    md = SRC.read_text(encoding="utf-8")
    body = convert(md)

    # Hero kicker + a stat strip so the key numbers are visible on arrival.
    body = re.sub(
        r'<h1 id="eventpulse24-viva-preparation-guide">',
        '<div class="hero"><p class="kicker">Viva preparation</p>'
        '<h1 id="eventpulse24-viva-preparation-guide">',
        body,
        count=1,
    )
    stats = (
        '<div class="stats">'
        '<div class="stat"><div class="n">23</div><div class="l">Intents</div></div>'
        '<div class="stat"><div class="n">251</div><div class="l">Work items</div></div>'
        '<div class="stat"><div class="n">57</div><div class="l">Runs</div></div>'
        '<div class="stat"><div class="n">45</div><div class="l">MVP FRs traced</div></div>'
        '<div class="stat"><div class="n">21</div><div class="l">Arch. decisions</div></div>'
        '<div class="stat"><div class="n">12,048</div><div class="l">Tests</div></div>'
        "</div>\n"
        '<p class="lede">Everything below was read out of the repository — not written from '
        "memory. If an examiner asks you to prove a claim, the file path is right there.</p>\n"
    )
    # close the hero div right after the h1, then drop the stat strip in
    body = body.replace(
        "</h1>\n", "</h1></div>\n" + stats, 1
    )

    # The "honest caveat" block gets the amber callout treatment.
    body = body.replace(
        '<blockquote><h3 id="the-honest-caveat-say-this-yourself">',
        '<blockquote class="callout"><h3 id="the-honest-caveat-say-this-yourself">',
    )

    nav = build_nav(body)
    OUT.write_text(TEMPLATE.replace("__BODY__", body).replace("__NAV__", nav), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size/1024:.0f} KB), {nav.count('<a ')} nav links")


if __name__ == "__main__":
    main()
