"""Shared presentation used by the homepage, published articles, and drafts."""
import html
import hashlib
import json
import uuid
from pathlib import Path
from urllib.parse import urlsplit


def analytics_scripts():
    root = Path(__file__).resolve().parents[1]
    config = json.loads((root / "analytics.json").read_text())
    website_id = config.get("website_id", "")
    if not website_id:
        return ""
    uuid.UUID(website_id)
    source = config["script_url"]
    parsed = urlsplit(source)
    if parsed.scheme != "https" or not parsed.netloc:
        raise ValueError("Umami tracker must use an HTTPS URL")
    domains = ",".join(config["domains"])
    return (
        f'<script defer src="{html.escape(source, quote=True)}" '
        f'data-website-id="{html.escape(website_id, quote=True)}" '
        f'data-domains="{html.escape(domains, quote=True)}"></script>'
        '<script defer src="/assets/analytics.js"></script>'
    )


def stylesheet_url(filename):
    path = Path(__file__).resolve().parents[1] / "assets" / filename
    version = hashlib.sha256(path.read_bytes()).hexdigest()[:12]
    return f"/assets/{filename}?v={version}"


def site_navigation(active="professional"):
    if active not in ("professional", "personal"):
        raise ValueError("Unknown writing section")
    links = "".join(
        f'<a href="{url}"' + (' aria-current="true"' if key == active else '') + f'>{label}</a>'
        for key, label, url in (
            ("professional", "Professional", "/"),
            ("personal", "Personal", "/personal/"),
        )
    )
    return (
        '<a class="skip" href="#main">Skip to content</a>'
        '<div class="shell"><nav class="nav" aria-label="Main">'
        '<a class="name" href="/">Alok Kothari</a>'
        f'<div class="links" aria-label="Writing sections">{links}</div></nav></div>'
    )


def comments_section():
    return '''<section class="comments" aria-labelledby="comments-title">
<h2 id="comments-title">Comments</h2>
<p>Join the conversation with your GitHub account.</p>
<button class="comments-load" type="button" data-load-comments>Load comments</button>
<p class="comments-status" role="status"></p>
<div class="comments-thread"></div>
<noscript><p>Enable JavaScript to load comments, or <a href="https://github.com/ak-ws/ak-ws.github.io/issues">view the discussions on GitHub</a>.</p></noscript>
</section>'''


def author_sidebar(toc="", toc_title="In these notes", download=""):
    navigation = ""
    if toc:
        navigation = (
            '<nav class="author-toc" aria-label="On this page">'
            f'<strong>{html.escape(toc_title)}</strong><ul>{toc}</ul>{download}</nav>'
        )
    return f'''<aside class="author-sidebar" aria-label="About Alok Kothari">
<section class="author-card" aria-labelledby="author-name">
<img class="author-photo" src="/assets/alok-kothari.png" alt="Alok Kothari" width="208" height="260" decoding="async">
<h2 id="author-name" class="author-name">Alok Kothari</h2>
<nav class="author-social" aria-label="Alok Kothari profiles">
<a href="https://www.linkedin.com/in/alokkothari/" aria-label="Alok Kothari on LinkedIn" title="LinkedIn"><svg viewBox="0 0 24 24" width="24" height="24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M20.45 2H3.55C2.69 2 2 2.68 2 3.52v16.96c0 .84.69 1.52 1.55 1.52h16.9c.86 0 1.55-.68 1.55-1.52V3.52c0-.84-.69-1.52-1.55-1.52ZM7.93 18.75H4.98V9.2h2.95v9.55ZM6.45 7.9a1.71 1.71 0 1 1 0-3.42 1.71 1.71 0 0 1 0 3.42Zm12.3 10.85H15.8V14.1c0-1.11-.02-2.54-1.55-2.54-1.55 0-1.79 1.21-1.79 2.46v4.73H9.51V9.2h2.83v1.3h.04c.39-.74 1.36-1.52 2.79-1.52 2.98 0 3.58 1.96 3.58 4.51v5.26Z"/></svg></a>
<a href="https://x.com/ametaheuristic" aria-label="Alok Kothari on Twitter (X)" title="Twitter / X"><svg viewBox="0 0 24 24" width="24" height="24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.64 7.584H.47l8.6-9.835L0 1.154h7.594l5.243 6.932 6.064-6.933Zm-1.29 19.49h2.039L6.487 3.24H4.3l13.31 17.403Z"/></svg></a>
</nav>
</section>{navigation}</aside>'''
