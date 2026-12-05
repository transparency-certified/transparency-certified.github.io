# PR previews via Cloudflare Pages

The site is built by [.github/workflows/deploy.yml](.github/workflows/deploy.yml).
Its **build** job runs on pushes to `master`, on pull requests, and on manual
dispatch. On pull requests opened from a branch of this repository (not a
fork), it also deploys the built site to
[Cloudflare Pages](https://pages.cloudflare.com/) as a per-PR preview, and
posts or updates a PR comment with the preview link. The **deploy** job
publishes `master` to GitHub Pages, and never runs for pull requests.

Forked PRs get no preview. Forks have no access to repository secrets; that
is a GitHub Actions security boundary, not a bug. PRs from a branch get a
warning and no preview while the secrets below are missing.

The Cloudflare Pages project name is set by `PREVIEW_PROJECT` in the
workflow (here `transparency-certified-preview`). The workflow creates the project
on first use. That step fails harmlessly once the project exists.

## One-time setup: GitHub secrets

The workflow needs two repository secrets, `CLOUDFLARE_API_TOKEN` and
`CLOUDFLARE_ACCOUNT_ID`. Both are kept in 1Password, in the `cloudflare.com`
item:

| 1Password field | GitHub secret |
|---|---|
| `API token: trace-lars` | `CLOUDFLARE_API_TOKEN` |
| `Account ID` | `CLOUDFLARE_ACCOUNT_ID` |

Pipe them from the `op` CLI straight into `gh`. Run these from the repo root,
or add `--repo transparency-certified/<repo>` to set them on another
repository, such as the website:

```bash
op item get "cloudflare.com" --fields "API token: trace-lars" --reveal | gh secret set CLOUDFLARE_API_TOKEN
op item get "cloudflare.com" --fields "Account ID" --reveal | gh secret set CLOUDFLARE_ACCOUNT_ID
gh secret list    # both should be listed (values are never shown)
```

If the item or field ever has to be recreated, follow these steps:

- **API token:** Cloudflare dashboard → My Profile → API Tokens → Create Token.
  Use a custom token with `Account.Cloudflare Pages: Edit`. The value is shown
  only once.
- **Account ID:** shown in the sidebar of any zone overview page in the
  dashboard, or by `npx wrangler whoami`.

## After setup

Re-run the workflow on an open PR, or push to it, to get the first preview.
From then on, every push to a PR from a branch of this repository updates
two things:

- **Preview:** a live preview at
  `https://pr-<N>.<PREVIEW_PROJECT>.pages.dev`. The URL stays the same for
  the life of the PR.
- **PR comment:** one comment with the preview link, edited in place on
  each push rather than posted again.
