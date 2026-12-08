# Session Handoff — `1.3.0` Archive-Proven & Ready to Push/Tag (2026-12-08)

Internal working note (export-ignored).

## Current State

All workstreams, CP-0..CP-3 critic reviews, and the independent **Claude Fable 5.2** critical readiness review (all 3 Blockers + Warnings + Nitpicks) are implemented, verified, and committed on local `main` (not yet pushed):

- **Release commit:** `79c976c3d128b8720b9137485f65fe4f0609a6f2` (tree `7425e7d7584934625e0e28c989af30c6526a884d`, `git archive --format=tar.gz` SHA-256 `df0ab22c508d42eb6bf50390a3155bc238b0435712c2720699ade1100932af11`).
- **Evidence-binding commit:** Follows `79c976c` touching only `docs/RELEASE_CHECKLIST.md` (`## 1.3.0 release gate`), `docs/VALIDATION.md`, and `docs/SESSION_HANDOFF.md`; `recipe.yml`, `composer.json`, `config/`, `content/`, `tools/`, `tests/`, and `docs/api/` are byte-identical to `79c976c`.
- **Archive-bound proof summary:** Clean `stable`-floor install on Drupal CMS `2.2.10` / core `11.4.14` / Canvas `1.13.0` / Mercury `1.0.5` / published `geo_starter_jsonld 1.2.0` / PHP `8.5.8` — `composer audit` 0 advisories, `drupal_cms_seo_basic` module list verified (no `metatag`; Drupal core emits `<link rel="canonical">`), archive `generate-content-model-schema.php --check` OK, `jsonapi.settings:read_only = true` + `POST 405`, `/sitemap.xml` 26 URLs, `/llms.txt` 404, 23/23 JSON-LD probe, 0/0 offline schema.org across all 4 node types, 5-page Lighthouse `13.4.1` 100/100 accessibility + `CLS = 0` + `agent-accessibility-tree` PASS, and full positive + 3 negative live `import-draft-article.php` dry-run/`--apply`/403/duplicate-refusal checks.

## Remaining Maintainer Steps (Push, Tag, & Publish `1.3.0`)

1. Push `main` to `drupalcode` and `origin`, and confirm both GitHub Actions and DrupalCode GitLab CI pass green (verifying `php-cli` + `openapi-spec-validator` in GitLab).
2. Create annotated tag `1.3.0` on `HEAD` and push the identical tag object to both `drupalcode` and `origin`.
3. Run the post-tag no-arg `tools/quickstart.sh` proof against the public `1.3.0` tag and record the tag SHA, CI run URLs, and Drupal.org archive hashes in `docs/RELEASE_CHECKLIST.md` and `docs/VALIDATION.md`.
4. Publish the Drupal.org release node for `1.3.0` using `docs/DRUPAL_ORG_RELEASE_NOTES_1.3.0.md` and sync `/node/3592789/edit` from `docs/PROJECT_PAGE_DRAFT.md`.
5. Optionally prune superseded pre-1.2.0 branches (`wip/plans-005-009-local`, `wip/plans-005-009-reconciled`, `wip/phantom-depends-reconciled`, `advisor/improve-2026-06`).
