"""Render this static GitHub Pages blog. No JavaScript or server required."""
from pathlib import Path
import html,re,json,hashlib
from markdown_it import MarkdownIt
from site_components import author_sidebar, stylesheet_url, site_navigation, comments_section, analytics_scripts
from build_draft import build as build_swarm_article
from build_parks import build as build_parks_article
ROOT=Path(__file__).resolve().parents[1]
SLUG='when-llms-failed-at-traffic-control'
POST=ROOT/'posts'/SLUG
URL='https://ak-ws.github.io'
SWARM_SLUG='the-types-of-errors-swarms-do'
source=(POST/'article.md').read_text()
title=source.splitlines()[0].removeprefix('# ')
words=len(source.split());minutes=round(words/220)
md=MarkdownIt('commonmark',{'html':False}).enable('table')
body=md.render('\n'.join(source.splitlines()[1:]))
headings=[]
def heading(m):
 text=m.group(1);anchor=re.sub('[^a-z0-9]+','-',html.unescape(re.sub('<[^>]+>','',text)).lower()).strip('-');headings.append((anchor,text));return f'<h2 id="{anchor}">{text}</h2>'
body=re.sub(r'<h2>(.*?)</h2>',heading,body)
body=body.replace('<table>','<div class="table-wrap" role="region" aria-label="Experiment results" tabindex="0"><table>').replace('</table>','</table></div>')
nav=site_navigation()
foot='<footer class="shell foot">Alok Kothari · Experiments and research notes.<br>Published December 8, 2026.</footer>'
def page(title,description,path,content,article=False):
 content=content.replace('</main>',comments_section()+'</main>')
 url=URL+path
 navigation=site_navigation('personal' if path.startswith('/personal/') else 'professional')
 social_image=URL+('/assets/alok-kothari.png' if path.startswith('/personal/') else f'/posts/{SLUG}/figures/early-comparison.png')
 return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)} · Alok Kothari</title><meta name="description" content="{html.escape(description,quote=True)}"><meta name="theme-color" content="#faf9f5"><link rel="canonical" href="{url}"><link rel="stylesheet" href="{stylesheet_url('site.css')}"><meta property="og:type" content="{'article' if article else 'website'}"><meta property="og:title" content="{html.escape(title,quote=True)}"><meta property="og:description" content="{html.escape(description,quote=True)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{social_image}"><meta name="twitter:card" content="summary_large_image">{analytics_scripts()}</head><body>{navigation}{content}{foot}<script src="/assets/comments.js" defer></script></body></html>'''
desc='A negative result from multi-agent traffic control: PPO, GRPO, whiteboards, and why simple baselines kept winning.'
toc=''.join(f'<li><a href="#{a}">{t}</a></li>' for a,t in headings)
download='<div class="download"><a href="data/early-comparison.csv">Download the early results ↓</a></div>'
content=f'''<main class="shell profile-page" id="main"><header class="article-header"><p class="kicker">Field notes / multi-agent reinforcement learning</p><h1>{html.escape(title)}</h1><div class="meta"><span>Alok Kothari</span><span><time datetime="2026-12-08">December 8, 2026</time></span><span>{minutes} min read</span></div></header><div class="article-layout"><article class="article">{body}</article>{author_sidebar(toc, 'In this experiment', download)}</div></main>'''
(POST/'index.html').write_text(page(title,desc,f'/posts/{SLUG}/',content,True))
build_swarm_article(SWARM_SLUG, published=True)
build_parks_article()
swarm_source=(ROOT/'posts'/SWARM_SLUG/'article.md').read_text()
swarm_title=html.escape(swarm_source.splitlines()[0].removeprefix('# '))
swarm_minutes=max(1,round(len(swarm_source.split())/220))
swarm_card=f'''<article class="post-card"><p class="kicker">Multi-agent systems · Updated December 9, 2026</p><h2><a href="/posts/{SWARM_SLUG}/">{swarm_title}</a></h2><p>Practical considerations for building an agent harness or designing swarms from the ground up: lost objectives, abandoned tasks, recovery failures, scheduling boundaries, and native search crashes.</p><a class="read" href="/posts/{SWARM_SLUG}/">Read the field notes →</a><span class="meta"> &nbsp; {swarm_minutes} min read · experiment summary included</span></article>'''
parks_source=(ROOT/'posts/parks-prompt-case-study/article.md').read_text()
parks_title=html.escape(parks_source.splitlines()[0].removeprefix('# '))
parks_minutes=max(1,round(len(parks_source.split())/220))
parks_card=f'''<article class="post-card"><p class="kicker">Model execution · December 11, 2026</p><h2><a href="/posts/parks-prompt-case-study/">{parks_title}</a></h2><p>The same model, fixed token IDs, different probabilities. A 90-response case study with exact scores, request groupings, 16 single-token comparisons, and 12 full-distribution comparisons.</p><a class="read" href="/posts/parks-prompt-case-study/">Read the case study →</a><span class="meta"> &nbsp; {parks_minutes} min read · numerical appendix and data included</span></article>'''
home=f'''<main class="shell home-page" id="main"><div class="home-content"><header class="home-header home-hero"><div class="home-intro"><p class="kicker">Alok Kothari / research notes</p></div>{author_sidebar()}</header>{parks_card}{swarm_card}<article class="post-card"><p class="kicker">Reinforcement learning · December 8, 2026</p><h2><a href="/posts/{SLUG}/">{html.escape(title)}</a></h2><p>Four agents, a miniature city, and a lot of messages. PPO, GRPO, and a shared whiteboard did not establish an advantage over simple traffic controllers. Here is what the recorded experiments actually showed.</p><a class="read" href="/posts/{SLUG}/">Read the experiment →</a><span class="meta"> &nbsp; {minutes} min read · data included</span></article></div></main>'''
(ROOT/'index.html').write_text(page('Experiments and research notes','Alok Kothari’s notes on AI systems and experiments, including negative results.','/',home))
personal=f'''<main class="shell home-page" id="main"><header class="home-header home-hero"><div class="home-intro"><p class="kicker">Alok Kothari / personal</p><h1>Personal notes.</h1><p>Info hazard, personal stuff ahead.</p></div>{author_sidebar()}</header><article class="personal-post" aria-labelledby="comedy-title"><h2 id="comedy-title">My Comedy Talent Showcase</h2><figure><video data-video-title="My Comedy Talent Showcase" controls playsinline preload="none" poster="/personal/media/comedy-showcase-poster.jpg" aria-label="My Comedy Talent Showcase"><source src="/personal/media/alok-hella-funny-talentshowcase.mp4" type="video/mp4">Your browser does not support embedded video. <a href="/personal/media/alok-hella-funny-talentshowcase.mp4">Watch the video</a>.</video><figcaption>Talent showcase at The Function SF, 25 June 2026</figcaption></figure></article></main>'''
(ROOT/'personal').mkdir(exist_ok=True)
(ROOT/'personal/index.html').write_text(page('Personal notes','Personal notes and reflections by Alok Kothari.','/personal/',personal))
(ROOT/'.nojekyll').touch()
(ROOT/'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{URL}/</loc></url><url><loc>{URL}/personal/</loc></url><url><loc>{URL}/posts/{SLUG}/</loc></url><url><loc>{URL}/posts/{SWARM_SLUG}/</loc></url><url><loc>{URL}/posts/parks-prompt-case-study/</loc></url><url><loc>{URL}/posts/parks-prompt-case-study/parks-numerical-appendix.html</loc></url></urlset>\n')
(ROOT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n')
print(f'Built home + post: {words} words, {len(headings)} sections, {minutes}-minute read.')
