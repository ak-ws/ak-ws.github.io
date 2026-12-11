"""Render the Parks fixed-weight inference case study and numerical appendix."""
from pathlib import Path
import html
import re

from markdown_it import MarkdownIt
from site_components import author_sidebar, stylesheet_url, site_navigation, comments_section, analytics_scripts

ROOT = Path(__file__).resolve().parents[1]
SLUG = 'parks-prompt-case-study'
FOLDER = ROOT / 'posts' / SLUG
DESCRIPTION = 'Fixed-weight Qwen scoring differences: 90 Parks responses, explicit request geometry, and separate single-token and full-vocabulary comparisons.'


def render(filename, output, appendix=False):
    source = (FOLDER / filename).read_text()
    title = source.splitlines()[0].removeprefix('# ')
    body = MarkdownIt('commonmark', {'html': False}).enable('table').render('\n'.join(source.splitlines()[1:]))
    headings = []

    def heading(match):
        label = match.group(1)
        anchor = re.sub('[^a-z0-9]+', '-', html.unescape(re.sub('<[^>]+>', '', label)).lower()).strip('-')
        headings.append((anchor, label))
        return f'<h2 id="{anchor}">{label}</h2>'

    body = re.sub(r'<h2>(.*?)</h2>', heading, body)
    body = body.replace('href="PARKS_NUMERICAL_APPENDIX.md"', 'href="parks-numerical-appendix.html"')
    body = body.replace('<table>', '<div class="table-wrap" role="region" aria-label="Parks experiment results" tabindex="0"><table>').replace('</table>', '</table></div>')
    if appendix:
        body = '<p><a href="./">← Back to the case study</a> · <a href="PARKS_NUMERICAL_APPENDIX.md">Download appendix Markdown</a></p>' + body
    toc = ''.join(f'<li><a href="#{anchor}">{label}</a></li>' for anchor, label in headings)
    minutes = max(1, round(len(source.split()) / 220))
    url = f'https://ak-ws.github.io/posts/{SLUG}/' + (output if appendix else '')
    safe_title = html.escape(title)
    result = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{safe_title} · Alok Kothari</title><meta name="description" content="{DESCRIPTION}">
<link rel="canonical" href="{url}"><meta property="og:type" content="article"><meta property="og:title" content="{safe_title}">
<meta property="og:description" content="{DESCRIPTION}"><meta property="og:url" content="{url}">
<meta property="og:image" content="https://ak-ws.github.io/assets/alok-kothari.png"><meta name="twitter:card" content="summary">
<meta name="theme-color" content="#faf9f5"><link rel="stylesheet" href="{stylesheet_url('site.css')}">
{analytics_scripts()}</head><body>{site_navigation()}
<main class="shell profile-page" id="main"><header class="article-header"><p class="kicker">Case study / model execution{' / numerical appendix' if appendix else ''}</p>
<h1>{safe_title}</h1><div class="meta"><span>Alok Kothari</span><span><time datetime="2026-12-11">December 11, 2026</time></span><span>{minutes} min read</span></div></header>
<div class="article-layout"><article class="article">{body}</article>{author_sidebar(toc, 'In this case study')}</div>{comments_section()}</main>
<footer class="shell foot">Alok Kothari · Experiments and research notes.<br>Published December 11, 2026.</footer>
<script src="/assets/comments.js" defer></script></body></html>'''
    (FOLDER / output).write_text(result)
    print(f'Built Parks {"appendix" if appendix else "article"}: {minutes} min read')


def build():
    render('article.md', 'index.html')
    render('PARKS_NUMERICAL_APPENDIX.md', 'parks-numerical-appendix.html', appendix=True)


if __name__ == '__main__':
    build()
