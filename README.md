# X1 Documentation

Public documentation site for the X1 platform, built with Docusaurus.

This repository contains the manuals for:

- POS store operations
- HQ back-office administration
- MCP integration guidance

Official links:

- Documentation: [https://docs.posx1.ai/](https://docs.posx1.ai/)
- X1 website: [https://posx1.ai/](https://posx1.ai/)

## What Is In This Repository

- `docs/getting-started/`: onboarding and first-use guidance
- `docs/client/`: POS workflows for store teams
- `docs/hq/`: HQ workflows for managers and admins
- `docs/reference/`: troubleshooting, glossary, and support references
- `docs/mcp/`: MCP and integration documentation
- `src/`: landing page and theme-level customization
- `i18n/`: translated content and theme strings

## Languages

- English (`en`)
- Traditional Chinese, Hong Kong (`zh-HK`)
- Traditional Chinese, Taiwan (`zh-TW`)
- Simplified Chinese, Singapore (`zh-SG`)
- Simplified Chinese (`zh-CN`)

## Local Development

Prerequisites:

- Node.js `20+`
- npm

Start the site locally:

```bash
npm install
npm start
```

Build the production site:

```bash
npm run build
npm run serve
```

Write translation files for a locale:

```bash
npm run write-translations -- --locale zh-HK
npm run write-translations -- --locale zh-TW
npm run write-translations -- --locale zh-SG
npm run write-translations -- --locale zh-CN
```

## Contributing

Contributions are welcome.

If you found a problem in the manual or want to improve it:

1. Open an issue using the repository issue forms.
2. Fork the repository and create a focused branch for your change.
3. Update the relevant page, screenshot, or wording.
4. Run `npm run build`.
5. Submit a pull request and link the related issue.

See [CONTRIBUTING.md](./CONTRIBUTING.md) for the full workflow.

## Reporting Documentation Problems

Use GitHub Issues for:

- incorrect steps
- outdated UI labels
- missing screenshots
- unclear wording
- broken links
- missing pages or workflows

Issue tracker:

- [https://github.com/caterlord/X1.Doc/issues](https://github.com/caterlord/X1.Doc/issues)

## Repository Policy

- This repository is public and intended for documentation collaboration.
- Do not commit local machine paths, private repository URLs, credentials, or environment-specific internal references.
- Companion product source repositories may have separate visibility and access rules.

## CI

GitHub Actions validates the documentation build on pull requests and on updates to `main`.

### Review the manual after a product release

A stable GitHub Release in a connected repository starts **Docs release review**. The workflow builds the manual from `main` and fails if any language lacks a dated [Version Notes](./docs/release-notes/version-notes.md) entry for that product and release. Open the Actions summary for links to all five files, the source release, the previous release comparison and guides to check.

1. Confirm the public date and channel. Follow the [release checklist](./AGENTS.md#release-update-checklist-must-follow) and update the guides and Version Notes in [one documentation PR](./CONTRIBUTING.md#version-notes-on-pull-requests). Keep private evidence in the source repository. The workflow has read-only access.
2. Under the appropriate month, add a dated heading and a short explanation in every language. Keep the product next to its version. For example, use `### 2026-12-14 · POS v1.9.3 on Google Play` or `### 2026-12-12 · X1 HQ plugin v0.9.2`. The Chinese plugin labels are `X1 HQ 外掛程式` and `X1 HQ 插件`.
3. For an unversioned rollout, use a heading such as `### 2026-11-21 · X1 HQ release` or `### 2026-11-21 · X1 HQ 更新`. Use `guide update` for a documentation change on its own. A version mentioned only in the body cannot satisfy a release check.
4. After the PR merges, rerun **Docs release review** from the source repository's Actions tab with the stable `release-tag`. Verify that all five languages show the same date.

### Rollouts without a GitHub Release

An app store or production deployment can go live without sending a GitHub Release event. Once public availability is confirmed, run [Docs release review](https://github.com/caterlord/X1.Doc/actions/workflows/docs-release-review.yml) on `main` with only `public-release` set. Supply a public product and version, or the release date for an unversioned product. For example, either of these commands checks an existing release.

```sh
gh workflow run docs-release-review.yml -R caterlord/X1.Doc --ref main -f public-release=pos@1.9.3
gh workflow run docs-release-review.yml -R caterlord/X1.Doc --ref main -f public-release=hq@2026-11-21
```

The supported product IDs are `pos`, `hq`, `plugin`, `assistant`, `site` and `docs`. Use only public values. You can check the working copy before opening the PR with `PUBLIC_RELEASE=pos@1.9.3 python3 .github/scripts/version_notes.py release`.

### Connect a release workflow

A deployment workflow can call `caterlord/X1.Doc/.github/workflows/docs-release-review.yml@main` with `public-release` after a successful public rollout. Grant `contents: read`. Use exactly one of `public-release` and `release-tag`.

If your publishing workflow uses GitHub Actions’ built-in `GITHUB_TOKEN` to publish the release, have that workflow dispatch **Docs release review** with the same tag. GitHub suppresses new release-triggered workflow runs for events created with that token. [GitHub token behavior](https://docs.github.com/en/actions/concepts/security/github_token#when-github_token-triggers-workflow-runs)

For stable GitHub Releases, subscribe to the `published` activity of the `release` event, exclude drafts and prereleases, and pass `tag_name` as `release-tag`. Include the caller workflow in the released revision. When adding a product, register its public heading labels and caller mapping in [the checker](./.github/scripts/version_notes.py) and run `python3 -B -m unittest discover -s .github/scripts`.
