# Session Handoff — `1.3.0` Pre-Tag Candidate Ready (2026-12-08)

Internal working note (export-ignored).

## Current State

All workstreams in `docs/plans/2026-12-07-geo-starter-drupal-recipe-plan.md` through **T5.2a (pre-tag candidate proof & 12-file release flip)** are complete in the working tree (uncommitted):

- **CP-0 (Plan Gate)** and **CP-1/CP-2/CP-3 (Implementation Critics)** completed across `drupal-critic`, `qa-critic`, `ai-optimization-critic`, and `proposal-critic`, with every verified CRITICAL/MAJOR finding fixed and re-verified.
- **WS-1:** `.gitlab-ci.yml` full gate parity with `.github/workflows/ci.yml`; `.gitattributes` / `.gitignore` hygiene; 28 phantom `taxonomy_term` `_meta.depends` stripped; `tools/content-graph-lint.py` Invariant 4 + `tests/test-content-graph-lint.py` (10/10); `recipe.yml` `jsonapi.settings: read_only: true`; `composer.json` `drupal/canvas: >=1.11 <1.14`.
- **WS-2:** Draft-Article contract & importer hardened (`depth=32`, `JSON_ERROR_DEPTH`/`JSON_ERROR_UTF16`, `/./su` fallback, `\A...\z/D` anchors, `body.summary: ""` preserved under `1.0.0`, non-empty optional attribution, dry-run `$node->validate()` + `content_format` actor access + `try/finally` `account_switcher`, split schema-parity & raw-bytes tests).
- **WS-3:** Authored `docs/ACCESS_POLICY_AND_MEASUREMENT.md` (with late-2026 Google Search Console Generative AI Performance clicks/impressions/CTR, Google Favorites, Mistral/OpenAI/Anthropic/Perplexity/Cloudflare primary sources); aligned all core docs & checklists (`README.md`, `AGENTS.md`, `AUTHORING_MODEL.md` 8/6/2 matrix + PDF un-trapping, `MIGRATION_MAP.md`, `SCHEMA_MAP.md`, `LIMITATIONS.md`, `AGENT_GUIDE.md`, `DEPENDENCIES.md`, `INSTALL.md`, `TECHNICAL_ACCEPTANCE_PLAN.md`, `RELEASE_CHECKLIST.md`, `PROJECT_PAGE_DRAFT.md`, `MARKETPLACE_SUBMISSION_PACKET.md`).
- **WS-4:** Rewrote sample visitor copy to resident-facing Demo City voice; added `content_format`-compliant semantic HTML `<table>` on Service 1; linked all 25 published pages (including all 3 sample Articles and all 4 Canvas pages) from `/geo-starter`; added `tools/sample-content-audit.py` + `tests/test-sample-content-audit.py` (8/8) to both CIs.
- **WS-5 (T5.2a):** Clean `stable`-floor install proof passed on Drupal CMS `2.2.10` / core `11.4.14` / Canvas `1.13.0` / Mercury `1.0.5` / `geo_starter_jsonld` `1.2.0` / PHP `8.5.8` (0 advisories, 26 sitemap URLs, `POST 405`, 23/23 JSON-LD, 0/0 offline schema.org across all 4 node types, live draft-Article `--apply` + 403 + duplicate refusal, 5-page Lighthouse `13.4.1` 100/100 a11y + CLS 0 + `agent-accessibility-tree` PASS). Recorded in `docs/VALIDATION.md`, `CHANGELOG.md`, and `docs/DRUPAL_ORG_RELEASE_NOTES_1.3.0.md`.

## Remaining Maintainer Steps (T5.2b — Publish `1.3.0`)

1. Commit working changes to `main` (or PR/MR branch), run post-commit `python3 tools/mcp-residue-check.py` and `python3 tools/exported-doc-link-check.py`, and confirm both GitHub Actions and DrupalCode GitLab CI pass green (verifying `php-cli` + `openapi-spec-validator` in GitLab).
2. Create annotated tag `1.3.0` and push identical tag object to both `drupalcode` and `origin`.
3. Run post-tag no-arg `tools/quickstart.sh` proof against the public `1.3.0` tag and record the tag SHA / CI run URLs / Drupal.org archive hashes in `docs/VALIDATION.md`.
4. Publish Drupal.org release node for `1.3.0` using `docs/DRUPAL_ORG_RELEASE_NOTES_1.3.0.md` and sync live project page via `/node/3592789/edit` using `docs/PROJECT_PAGE_DRAFT.md`.
5. Prune superseded pre-1.2.0 branches (`wip/plans-005-009-local`, `wip/plans-005-009-reconciled`, `wip/phantom-depends-reconciled`, `advisor/improve-2026-06`).
