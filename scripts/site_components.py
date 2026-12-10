"""Shared presentation used by the homepage, published articles, and drafts."""
import html
import hashlib
from pathlib import Path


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
<nav class="author-social" aria-label="Alok Kothari profiles"><a href="https://www.linkedin.com/in/alokkothari/">LinkedIn ↗</a><a href="https://x.com/ametaheuristic">Twitter ↗</a></nav>
</section>{navigation}</aside>'''
