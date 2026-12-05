# Transparency Certified (TRACE)

Source for the TRACE public website, <https://transparency-certified.github.io>,
built with [MyST / Jupyter Book 2](https://mystmd.org) and deployed to GitHub
Pages by `.github/workflows/deploy.yml`. Pull requests get a preview on
Cloudflare Pages (needs the `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`
secrets; skipped otherwise; see [`DEPLOY-PREVIEW.md`](DEPLOY-PREVIEW.md)).

## Build locally

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/jupyter-book start          # live preview
.venv/bin/jupyter-book build --html   # static site in _build/html
```

## Layout

- `myst.yml` -- site configuration and table of contents
- `docs/` -- pages (`intro.md` is the landing page); `docs/inception/` holds the
  project-inception pages moved from
  [trace-specification](https://github.com/transparency-certified/trace-specification) (#7, trace-specification#44)
- `figs/`, `assets/site.css`, `logo.png`, `favicon.ico`, `references.bib`
- `generated/` -- tables copied from `output/paper/` in the (private)
  trace-paper-2026 repository, where `code/analysis/04_paper_tables.py`
  generates them; re-copy to update
- `img/logo/trace-logo.png` -- the full TRACE logo, kept at its old URL
  (<https://transparency-certified.github.io/img/logo/trace-logo.png>)
- `legacy/` -- the previous Jekyll site, kept for reference and not built. Its
  history is tagged `v1.0` (2023-01-13) through `v1.0.8` (2026-11-16).
