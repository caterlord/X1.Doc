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

A published stable GitHub Release runs **Docs release review** in the repository that published it. The workflow builds all five manual locales and adds a review to the Actions run summary. Open the summary to find the release notes, the comparison with the preceding stable release, and manual pages that may need checking.

Use the [release update checklist](./AGENTS.md#release-update-checklist-must-follow) to verify customer-facing changes and decide which pages to add, update, or remove. Keep any private release evidence in the source repository and use the normal documentation pull request process for public changes.

For a release you need to review again, run **Docs release review** from the source repository’s Actions tab with the published stable release tag. An app-store or production rollout uses this hook when its release process publishes the matching stable GitHub Release.

If your publishing workflow uses GitHub Actions’ built-in `GITHUB_TOKEN` to publish the release, have that workflow dispatch **Docs release review** with the same tag. GitHub suppresses new release-triggered workflow runs for events created with that token. [GitHub token behavior](https://docs.github.com/en/actions/concepts/security/github_token#when-github_token-triggers-workflow-runs)

To register another X1 repository, copy an existing caller workflow or subscribe to the `published` activity of the `release` event and call `caterlord/X1.Doc/.github/workflows/docs-release-review.yml@main`. Pass the release’s `tag_name` as `release-tag` and grant `contents: read`. GitHub must be able to find the caller workflow at the release tag.
