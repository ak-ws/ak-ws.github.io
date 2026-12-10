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
