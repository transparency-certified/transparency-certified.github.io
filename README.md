# Transparency Certified (TRACE)

Source for the TRACE public website, <https://transparency-certified.github.io>,
built with [MyST / Jupyter Book 2](https://mystmd.org) and deployed to GitHub
Pages by `.github/workflows/deploy.yml`. Pull requests get a preview on
Cloudflare Pages (needs the `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`
secrets; skipped otherwise; see [`DEPLOY-PREVIEW.md`](DEPLOY-PREVIEW.md)).

## Build locally

CI pins Python (3.13.18), Node (22.23.5) and every Python package
(`requirements-lock.txt`, generated from `requirements.txt`). To build with
exactly the same versions, use the container in `example/Dockerfile`:

```bash
docker build -t trace-site:ci -f example/Dockerfile .
docker run --rm --network host -u $(id -u):$(id -g) -e HOME=/tmp -v "$PWD:/work" \
  trace-site:ci jupyter-book build --html   # static site in _build/html
```

Replace `build --html` with `start` for a live preview. `--network host` lets
the build reach its local content server. When changing a version, update the
workflow, `requirements-lock.txt` and `example/Dockerfile` together.

## Layout

- `myst.yml` -- site configuration and table of contents
- `docs/` -- pages (`intro.md` is the landing page); `docs/inception/` holds the
  project-inception pages moved from
  [trace-specification](https://github.com/transparency-certified/trace-specification) (#7, trace-specification#44)
- `example/` -- `provider-tutorial.md`, the tutorial linked from "For
  providers" (published, not in the navigation), with its `zenodo_upload.py`;
  `verify-sivacor.ipynb`, the worked example whose stored outputs
  the "For consumers" page embeds (published, not in the navigation; not
  executed by CI), and the `Dockerfile` for the CI-equivalent environment
- `figs/`, `assets/site.css`, `logo.png`, `favicon.ico`, `references.bib`
- `generated/` -- tables copied from `output/paper/` in the (private)
  trace-paper-2026 repository, where `code/analysis/04_paper_tables.py`
  generates them; re-copy to update
- `img/logo/trace-logo.png` -- the full TRACE logo, kept at its old URL
  (<https://transparency-certified.github.io/img/logo/trace-logo.png>)
- The previous Jekyll site has been removed; it is preserved in the tags `v1.0`
  (2023-01-13) through `v1.0.8` (2026-11-16).
