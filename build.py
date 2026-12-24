#!/usr/bin/env python3
"""Builds index.html, the essay page, from README.md.

    python3 build.py

README.md is rendered by GitHub's Markdown API (the renderer that shows it on the repo
page), called through the GitHub CLI, so `gh` must be installed and logged in.
The team-profiles page (team-profiles/index.html) is built elsewhere and copied in as is.
"""
import html
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://vikramsardana.github.io/world-cup-analysis/"

# GitHub wraps each heading with a permalink whose id is "user-content-<slug>" and whose href
# is "#<slug>" (its own script joins the two). Here the heading itself carries id="<slug>".
HEADING = re.compile(
    r'<div class="markdown-heading"><(h[1-6]) class="heading-element">(.*?)</\1>'
    r'<a id="user-content-([^"]+)" class="anchor"[^>]*>.*?</a></div>',
    re.S,
)

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
<meta property="og:type" content="article">
<meta property="og:title" content="__TITLE__">
<meta property="og:description" content="__DESC__">
<meta property="og:url" content="__URL__">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:ital,wght@0,400;0,600;0,700;1,400&display=swap">
<style>
/* Same palette and type as team-profiles/index.html. */
:root {
  --bg: #f3f5f1; --surface: #fdfdfb; --ink: #141815; --ink-2: #49514b; --muted: #6f7770;
  --rule: #dfe3dc; --accent: #1b6a4a;
  --f-display: "Barlow Condensed", "Arial Narrow", "Roboto Condensed", sans-serif;
  --f-body: "Barlow", system-ui, -apple-system, "Segoe UI", sans-serif;
  --f-mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  color-scheme: light;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #0f1210; --surface: #171b18; --ink: #eef1ed; --ink-2: #c1c8c0; --muted: #8e968e;
    --rule: #2a312b; --accent: #66c79a; color-scheme: dark;
  }
}
:root[data-theme="dark"] {
  --bg: #0f1210; --surface: #171b18; --ink: #eef1ed; --ink-2: #c1c8c0; --muted: #8e968e;
  --rule: #2a312b; --accent: #66c79a; color-scheme: dark;
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink); font-family: var(--f-body); font-size: 18px; line-height: 1.6; }
main { max-width: 720px; margin: 0 auto; padding: 48px 16px 96px; }
@media (min-width: 600px) { main { padding-inline: 32px; } }
h1, h2, h3, h4 { font-family: var(--f-display); font-weight: 700; line-height: 1.1; letter-spacing: 0.01em; text-wrap: balance; }
h1 { font-size: clamp(36px, 7vw, 54px); margin: 0 0 28px; }
h2 { font-size: clamp(28px, 4.4vw, 34px); margin: 56px 0 14px; padding-top: 18px; border-top: 1px solid var(--rule); }
h3 { font-size: 24px; margin: 36px 0 10px; }
p { margin: 0 0 18px; }
ul, ol { margin: 0 0 18px; padding-left: 1.3em; }
li { margin: 0 0 10px; }
li > ul { margin: 10px 0 0; }
li::marker { color: var(--muted); }
strong { font-weight: 700; }
a { color: var(--accent); text-underline-offset: 2px; }
a:hover { text-decoration-thickness: 2px; }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
pre { margin: 0 0 18px; padding: 14px 16px; overflow-x: auto; background: var(--surface); border: 1px solid var(--rule); border-radius: 6px; }
code { font-family: var(--f-mono); font-size: 0.82em; }
:target { scroll-margin-top: 16px; }
</style>
</head>
<body>
<main>
<article>
__BODY__
</article>
</main>
</body>
</html>
"""


def render(md):
    """README.md as GitHub renders it on the repo page ("markdown" mode: single newlines are spaces)."""
    out = subprocess.run(
        ["gh", "api", "-X", "POST", "markdown", "--input", "-"],
        input=json.dumps({"text": md, "mode": "markdown"}),
        capture_output=True, text=True, check=True,
    )
    return out.stdout


def plain(fragment):
    """Text of an HTML fragment: tags dropped, entities decoded, whitespace collapsed."""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", fragment)).split())


def main():
    body = render((ROOT / "README.md").read_text(encoding="utf-8"))
    body, n = HEADING.subn(r'<\1 id="\3">\2</\1>', body)
    assert n > 0 and "markdown-heading" not in body and "user-content-" not in body, \
        "GitHub's heading markup changed; update HEADING in build.py"

    title = plain(re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S).group(1))
    # Link previews use the first paragraph without a link (skipping the "click here" line).
    desc = plain(next(p for p in re.findall(r"<p>(.*?)</p>", body, re.S) if "<a " not in p))

    page = TEMPLATE
    for key, value in (("__TITLE__", html.escape(title)), ("__DESC__", html.escape(desc)),
                       ("__URL__", SITE_URL), ("__BODY__", body.strip())):
        page = page.replace(key, value)
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    print("wrote index.html (%d headings, %d KB)" % (n, len(page.encode("utf-8")) // 1024))


if __name__ == "__main__":
    main()
