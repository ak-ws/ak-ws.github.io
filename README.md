# Alok Kothari — research notes

Public site: https://ak-ws.github.io/

Writing sections: Professional at `/` (research articles and upcoming experiments),
Personal at `/personal/` (ready for future personal writing). Shared navigation is
rendered by `site_navigation()` in `scripts/site_components.py`.

GitHub Pages publishes static files from the main branch, repository root.
Article Markdown and public companion data are under posts/. Generated HTML is
committed, so publishing requires no server or build service.

To rebuild locally:

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/plot_traffic.py
.venv/bin/python scripts/build.py
python3 -m http.server 8765
```

The traffic article is a retrospective synthesis of preserved experiment records.
Public CSVs, selected numerical summaries and hashes accompany it. Private cloud
controls, authentication, checkpoints and raw research archives are not published.

Published swarm article: https://ak-ws.github.io/posts/the-types-of-errors-swarms-do/
The main build renders both articles and updates the homepage and sitemap.
The homepage and every article share the author photo, name, LinkedIn, and GitHub
card from `scripts/site_components.py`, with its responsive layout in
`assets/site.css`. New draft/article renders use the same component.

Local unpublished drafts live under `drafts/`, which is excluded from Git. To rebuild the swarm-errors draft
with the site's existing Python dependencies installed:

```sh
python3 scripts/build_draft.py the-types-of-errors-swarms-do
python3 -m http.server 8765 --bind 127.0.0.1
```

Preview: http://127.0.0.1:8765/drafts/the-types-of-errors-swarms-do/
The draft is unlisted, marked `noindex`, and excluded from the public homepage and
sitemap. To publish a reviewed draft, promote its article and public-safe data to
`posts/`, then add it to the main build. Draft flags alone do not make a static
file private if it is deliberately deployed.

## Comments

Public pages use click-to-load Utterances comments, matched by pathname.
No third-party comment script loads until the reader clicks **Load comments**.
Readers sign in with GitHub; comments are stored in this repository's Issues.
The repository owner must install https://github.com/apps/utterances for
`ak-ws/ak-ws.github.io` before commenting will work. Keep Issues enabled.
Local article drafts do not include the comment widget.

## Analytics

Umami is configured in `analytics.json`. An empty `website_id` disables analytics.
Paste the public website ID and tracker URL from the Umami tracking snippet, then
rebuild. Never put an Umami API key or password here. Production domain only;
local previews and unpublished drafts do not report activity.

Umami records pageviews automatically. `assets/analytics.js` adds native-video
events: `video_start`, `video_progress` (25/50/75% of distinct timeline watched),
`video_complete` (ended with at least 95% watched), and `video_end` (ended after
skipping content). `video_watch` reports additional distinct seconds watched
on pause, end, page hide or tab hide, excluding seeking over unwatched content.
These are approximate browser measurements, not certified audience counts;
replayed segments in the same page visit are not counted twice. No playback
recordings, GitHub account details, or personal identifiers are sent by our code.

## Parks case study

Published article: `/posts/parks-prompt-case-study/`. Its Markdown, rendered
numerical appendix and seven original data files are stored together in that
directory. `scripts/build_parks.py` renders both pages as part of the main build.
The article covers fixed-weight inference and rescoring, with 16 matched
single-token comparisons, 12 full-distribution pairs and 16 Transformers replays
kept distinct. `publication-manifest.json` records source and download hashes.
Private review scripts and research controls are excluded from the publication.
