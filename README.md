# oreoluwadavid.github.io

Personal portfolio site (GitHub Pages). A curated showcase of selected ML / geospatial / AI projects.
**Private repositories stay private** — this site contains only written case studies, not source code.

## Structure
- `index.md` — landing page (bio + flagship cards)
- `about.md` — bio / skills
- `projects.md` — full project index (flagship + second tier)
- `_projects/*.md` — individual flagship case studies
- `assets/css/custom.scss` — card-grid styling
- `_config.yml` — Jekyll config (minima theme)

## How to add a project
1. Create `_projects/<slug>.md` with front matter:
   ```yaml
   ---
   layout: page
   title: Your Project
   ---
   ```
2. Write the case study: Problem → Architecture → Results → Portfolio move.
3. Link it from `index.md` (add a card) and `projects.md` (add a row).
4. Commit + push. GitHub builds the site automatically (Pages → Deploy from branch `main`).

## Local preview (optional)
GitHub builds Jekyll server-side, so no local Ruby is required. To preview locally:
```bash
gem install jekyll bundler
bundle exec jekyll serve
```

## Notes
- Bitcoin mDE=0.0 is a project-reported custom metric; phrased carefully, not claimed as SOTA.
- nasaharvest-skills links to the live public repo.
