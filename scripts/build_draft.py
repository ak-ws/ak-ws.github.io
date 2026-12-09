"""Render an article, defaulting to an unlisted local draft."""
from pathlib import Path
import argparse
import html
import re

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]


def build(slug, published=False):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise ValueError("Use a lowercase, hyphen-separated draft slug")
    folder = ROOT / ("posts" if published else "drafts") / slug
    source = (folder / "article.md").read_text()
    title = source.splitlines()[0].removeprefix("# ")
    content = "\n".join(
        line for line in source.splitlines()[1:]
        if not line.startswith("Draft started:")
    )
    body = MarkdownIt("commonmark", {"html": False}).enable("table").render(content)
    headings = []

    def heading(match):
        label = match.group(1)
        plain = html.unescape(re.sub("<[^>]+>", "", label))
        anchor = re.sub("[^a-z0-9]+", "-", plain.lower()).strip("-")
        headings.append((anchor, label))
        return f'<h2 id="{anchor}">{label}</h2>'

    body = re.sub(r"<h2>(.*?)</h2>", heading, body)
    body = body.replace(
        "<table>",
        '<div class="table-wrap" role="region" aria-label="Observed swarm errors" tabindex="0"><table>',
    ).replace("</table>", "</table></div>")
    toc = "".join(f'<li><a href="#{anchor}">{label}</a></li>' for anchor, label in headings)
    minutes = max(1, round(len(source.split()) / 220))
    safe_title = html.escape(title)
    description = "Reasoning, tool, handoff, scheduling, and recovery failures from our Enron swarm experiments—and what we learned from them."
    page_url = f"https://ak-ws.github.io/posts/{slug}/"
    page_title = safe_title if published else f"Draft: {safe_title}"
    metadata = (
        f'<link rel="canonical" href="{page_url}">'
        f'<meta property="og:type" content="article">'
        f'<meta property="og:title" content="{safe_title}">'
        f'<meta property="og:description" content="{html.escape(description, quote=True)}">'
        f'<meta property="og:url" content="{page_url}">'
        '<meta property="og:image" content="https://ak-ws.github.io/assets/alok-kothari.png">'
        '<meta name="twitter:card" content="summary">'
        if published else '<meta name="robots" content="noindex, nofollow, noarchive">'
    )
    notice = '' if published else '<div class="draft-notice"><strong>Draft</strong><span>Local preview · Not published</span></div>'
    source_note = 'Experiment notes.' if published else 'Working draft.'
    footer_note = 'Published December 8, 2026.' if published else 'Unpublished local draft.'
    result = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{page_title} · Alok Kothari</title>
<meta name="description" content="{description}">
{metadata}
<meta name="theme-color" content="#faf9f5">
<link rel="stylesheet" href="/assets/site.css"><link rel="stylesheet" href="/assets/draft.css">
</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="shell"><nav class="nav" aria-label="Main"><a class="name" href="/">Alok Kothari</a><div class="links"><a href="/">Notes</a></div></nav></div>
<main class="shell draft-page" id="main">
<header class="article-header"><p class="kicker">Field notes / multi-agent systems</p>
{notice}
<h1>{safe_title}</h1><div class="meta"><span>Alok Kothari</span><span><time datetime="2026-12-08">December 8, 2026</time></span><span>{minutes} min read</span></div>
</header>
<div class="article-layout"><article class="article">{body}
<div class="source-note">{source_note} <a href="article.md">Markdown source</a> · <a href="data/experiment-summary.json">Experiment summary</a></div>
</article><aside class="author-sidebar" aria-label="Author and article navigation">
<section class="author-card" aria-labelledby="author-name">
<img class="author-photo" src="/assets/alok-kothari.png" alt="Alok Kothari" width="208" height="260" decoding="async">
<h2 id="author-name" class="author-name">Alok Kothari</h2>
<nav class="author-social" aria-label="Alok Kothari profiles"><a href="https://www.linkedin.com/in/alokkothari/">LinkedIn ↗</a><a href="https://github.com/ak-ws">GitHub ↗</a></nav>
</section>
<nav class="author-toc" aria-label="On this page"><strong>In these notes</strong><ul>{toc}</ul></nav>
</aside></div>
</main><footer class="shell foot">Alok Kothari · Experiments and research notes.<br><a href="https://ak-ws.github.io/">Website</a> · <a href="https://x.com/ametaheuristic">X</a> · <a href="https://www.linkedin.com/in/alokkothari/">LinkedIn</a><br>{footer_note}</footer>
</body></html>'''
    (folder / "index.html").write_text(result)
    print(f"Built {'published article' if published else 'local draft'}: /{'posts' if published else 'drafts'}/{slug}/ ({minutes} min read)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug")
    parser.add_argument("--publish", action="store_true", help="Render an article already promoted into posts/")
    args = parser.parse_args()
    build(args.slug, published=args.publish)
