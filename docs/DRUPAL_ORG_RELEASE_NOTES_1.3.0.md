# Drupal.org Release Notes — geo_starter 1.3.0

Release notes for `geo_starter 1.3.0`. Complete the tag push, CI verification,
and post-tag default-quickstart proof in `docs/RELEASE_CHECKLIST.md` before
creating the Drupal.org release node.

**Short description (plain text):**

Drupal CMS 2.2 / Canvas 1.13 compatibility, explicit read-only JSON:API,
primary-source Axis A/B/C GEO guidance, hardened draft-Article contracts,
audience-first sample content with semantic tables, and GitLab CI gate parity.
Requires GEO Starter JSON-LD `^1.2`.

---

## Release notes

GEO Starter 1.3.0 restores clean default-stability installation on current
Drupal CMS (`2.2.10` / Drupal core `11.4.14`), aligns documentation and sample
content with current multi-engine AI-search and agent-usability standards, and
hardens CI, content-graph, and local draft-Article verification. The release
remains fresh-install-only with zero breaking content-model changes under the
1.x stability contract.

### Drupal CMS 2.2 and Canvas 1.13 compatibility

- Updated `drupal/canvas` in `composer.json` from `>=1.4 <1.6` to
  `>=1.11 <1.14`, required because Drupal CMS `2.2.10` requires
  `drupal/canvas ^1.11`; the new floor also excludes every version affected by
  `SA-CONTRIB-2026-065` and `SA-CONTRIB-2026-066`. Resolves cleanly on Drupal
  CMS `2.2.10` (`drupal/canvas` `1.13.0`, `drupal/mercury` `1.0.5`,
  `drupal/geo_starter_jsonld` `1.2.0`) with zero Composer security advisories.
- Verified all 11/11 shipped `canvas.component.*` `active_version` hashes match
  Canvas `1.13.0` cleanly on fresh install.

### Read-only JSON:API and draft-Article hardening

- Explicitly pinned `jsonapi.settings: read_only: true` in `recipe.yml`
  (verified `POST /jsonapi/node/article` returns HTTP `405`).
- Capped draft-Article JSON nesting depth at `32` with explicit
  `JSON_ERROR_DEPTH` and `JSON_ERROR_UTF16` error reporting, aligned Unicode
  whitespace and newline/anchor validation between JSON Schema and PHP, and ran
  in-memory entity validation plus `content_format` actor access checks inside
  `try/finally` account switching during dry-run in
  `tools/import-draft-article.php`. **Compatibility note:** relative to `1.2.0`,
  empty `field_author_name`/`field_reviewed_by_name` strings and
  whitespace-only non-empty `body.summary` values are now rejected under
  `artifactVersion: "1.0.0"` (omit optional attribution keys rather than
  sending `""`; `body.summary: ""` remains valid).

### Three-axis GEO documentation and audience-first sample content

- Added `docs/ACCESS_POLICY_AND_MEASUREMENT.md` covering AI crawler classes
  (training / retrieval / user-fetch), Cloudflare `Content-Signal` and WAF
  coherence, Google's Search generative AI control toggle, Google Favorites
  (formerly Preferred Sources), Search Console Generative AI Performance, Bing
  AI Performance, visibility-vs-traffic caveats, and the staged-edit guardrail.
- Documented the verified 8/6/2 per-type section bundle matrix and the
  PDF-to-native-HTML un-trapping pattern in `docs/AUTHORING_MODEL.md` and
  `docs/MIGRATION_MAP.md`.
- Rewrote CMS/demo meta-narration in sample content into resident-facing Demo
  City copy, added a `content_format`-compliant semantic HTML `<table>` on
  `/apply-emergency-food-and-utility-assistance`, and linked all 25 published
  sample pages (including all 3 sample Articles and all 4 Canvas pages) from
  `/geo-starter`.

### Content-graph integrity and CI parity

- Stripped 28 unused phantom `taxonomy_term` `_meta.depends` entries from
  sample nodes and added Invariant 4 (resolvability & entity-type agreement)
  plus duplicate-UUID checks to `tools/content-graph-lint.py`.
- Added `tests/test-content-graph-lint.py`, `tools/sample-content-audit.py`,
  and `tests/test-sample-content-audit.py`, and brought `.gitlab-ci.yml` to
  full gate parity with `.github/workflows/ci.yml` (while export-ignoring
  `/.gitlab-ci.yml` and `/.claude` in `.gitattributes`).

### Release verification

The `1.3.0` release archive passed a clean default-stability install on Drupal CMS
`2.2.10` / Drupal core `11.4.14` / Canvas `1.13.0` / Mercury `1.0.5` /
`geo_starter_jsonld` `1.2.0` / PHP `8.5.8`: `composer audit` (0 advisories),
all public routes + `/sitemap.xml` (26 URLs), `POST /jsonapi/node/article`
(405), rendered semantic `<table>` and `<time datetime>`, 23/23 JSON-LD
acceptance probe, 0/0 offline schema.org domain check on all 4 node types,
live draft-Article dry-run/`--apply`/403/duplicate-refusal, and 5-page
Lighthouse `13.4.1` `agentic-browsing` + accessibility (`100/100` accessibility,
`0` failed axe audits, `CLS = 0`, `agent-accessibility-tree` PASS). Full
evidence is recorded in `docs/VALIDATION.md`.

No AI citation, ranking, rich-result, indexing, or answer-engine placement is
guaranteed.

## Install

```bash
git clone --branch 1.3.0 https://git.drupalcode.org/project/geo_starter.git
./geo_starter/tools/quickstart.sh my-site 1.3.0
```

See `docs/INSTALL.md` for the manual reference path and post-install checks.
