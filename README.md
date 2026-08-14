# oreoluwadavid.github.io

Personal portfolio site (GitHub Pages). A curated showcase of selected ML / geospatial / AI projects.
**Private repositories stay private** — this site contains only written case studies, not source code.

## Stack
- **Jekyll** (markdown-driven, GitHub Pages builds it — no local Ruby required).
- **Custom dark "v4" layout** (`_layouts/default.html` + `assets/css/v4.css`) — dark-tech × editorial
  design system. Not the minima default.

## Structure
- `index.md` — landing (editorial rows of flagship projects)
- `about.md` — bio / skills
- `projects.md` — full index (4 flagships + 10 second-tier)
- `_projects/*.md` — flagship case studies
- `_projects-second/*.md` — condensed second-tier pages
- `assets/css/v4.css` — the design system

## How to add a project
1. Create `_projects/<slug>.md` (flagship) or `_projects-second/<slug>.md` (second-tier) with
   front matter `layout: default` and a `.grad` title.
2. Write: Problem → Architecture → Results → (Portfolio move).
3. Link it from `index.md` (flagship) and/or `projects.md`.
4. Commit + push. GitHub rebuilds automatically.

## Local preview (optional)
GitHub builds Jekyll server-side, so no local Ruby is required. To preview locally:
```bash
gem install jekyll bundler
bundle exec jekyll serve
```
