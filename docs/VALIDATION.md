# Validation

> **Current release evidence** appears in the public-tag and release-archive
> sections below. The
> earlier 2026-07-20 section is a local-path preflight only. The "Stable 1.1.0
> Released-Artifact Proof + Fresh-Install
> Regression (2026-07-15)" remains the prior-release record. The "Stable
> 1.0.0 Released-Artifact Proof
> (2026-06-08)" below validated `1.0.0` against the June core era; its
> render assertions no longer hold for fresh installs of 1.0.x on current
> core (see the regression record). The
> "Released-Artifact Install Proof — WS-E Precondition (2026-06-07)" section
> below records the beta2-era run that established the method and found the
> install-breaking defects. Earlier sections are kept as history; in particular,
> everything before "Corrected-Taxonomy Acceptance Proof (2026-05-29)" predates
> the corrected taxonomy and does **not** reflect the shipping model.

## 1.3.0 Public Tag and Default Quickstart (2026-12-08)

Both remotes serve annotated tag `477c522210496c23a39ca9053df34a063c4694f5`
at commit `9108504e024574b644e93100d6a46a67508bfd90`.
GitHub Actions passed for [main](https://github.com/zivtech/geo_starter/actions/runs/48208056194)
and [the tag](https://github.com/zivtech/geo_starter/actions/runs/48208227154).
DrupalCode CI passed for [main](https://git.drupalcode.org/project/geo_starter/-/pipelines/1089400)
and [the tag](https://git.drupalcode.org/project/geo_starter/-/pipelines/1089401).

`tools/quickstart.sh <new-directory>` selected the public `1.3.0` tag by
default and completed SQLite installation and cron. The installed recipe
matched an independent public tag clone byte-for-byte, excluding Git metadata.
The install resolved Drupal core 11.4.14, Canvas 1.13.0, Mercury 1.0.6, and
the published GEO Starter JSON-LD 1.2.0 on PHP 8.5.8. Composer audit
reported zero security advisories. All 23 JSON-LD assertions passed.

Anonymous HTTP checks returned 200 for the front page, sample Service, and
26-URL sitemap. The Service rendered JSON-LD, a table, and a machine-readable
date. The default installation returned 404 for `/llms.txt` and 405 for
`POST /jsonapi/node/article`.

### Drupal.org publication (2026-12-09)

Drupal.org published release node [3645480](https://www.drupal.org/project/geo_starter/releases/1.3.0)
for project 3592789. The public API reported version `1.3.0` and status `1`.
The [update feed](https://updates.drupal.org/release-history/geo_starter/current)
reported `published` with security advisory coverage. Both downloads opened
as archives containing the recipe and matched the feed's sizes and checksums.

| Archive | Bytes | SHA-256 |
| --- | ---: | --- |
| tar.gz | 298936 | `bc23803570b7d302289f005583b2224fc1f779a3ba36757db9e21cd4876f1283` |
| zip | 448643 | `1c97347935a5d6087a3937d2623c1421e667370a63033da39e19b7b99b23f4bf` |

Anonymous requests confirmed that the [project page](https://www.drupal.org/project/geo_starter)
links to the release. All 71 project description blocks and 20 release-note
blocks matched the source text after whitespace normalization. The project
summary and body links matched as well. The short release description omits
“explicit” to fit the 255-character field.

## 1.3.0 Release-Archive Proof (2026-12-08)

Validated in a clean default-stability (`stable` floor) Drupal CMS project
built from `composer create-project drupal/cms` against the exact `git archive`
of commit `79c976c3d128b8720b9137485f65fe4f0609a6f2` (tree
`7425e7d7584934625e0e28c989af30c6526a884d`, `tar.gz` SHA-256
`df0ab22c508d42eb6bf50390a3155bc238b0435712c2720699ade1100932af11`) on PHP
`8.5.8`, Composer `2.10.2`, SQLite, Google Chrome `158.0.8127.108`, and
Lighthouse `13.4.1` (the Lighthouse and offline schema.org runs ran against
the identical `recipe.yml`, `composer.json`, `config/`, and `content/` tree on
the same date). The subsequent evidence-binding commit updates only
`docs/RELEASE_CHECKLIST.md`, `docs/VALIDATION.md`, and `docs/SESSION_HANDOFF.md`.

### Resolved Package Versions & Security Audit

- `composer audit`: **No security vulnerability advisories found.**
- `drupal/cms`: `2.2.10`
- `drupal/core`: `11.4.14`
- `drupal/canvas`: `1.13.0` (under updated `>=1.11 <1.14` cap, required because
  `drupal/cms 2.2.10` requires `drupal/canvas ^1.11`; the new floor also
  excludes every version affected by `SA-CONTRIB-2026-065` / `SA-CONTRIB-2026-066`)
- `drupal/mercury`: `1.0.5`
- `drupal/geo_starter_jsonld`: `1.2.0` (published Drupal.org artifact)
- `drupal/paragraphs`: `1.23.0`, `drupal/entity_reference_revisions`: `1.15.0`,
  `drupal/office_hours`: `1.29.0`, `drupal/simple_sitemap`: `4.2.3`

### Install, Canvas Compatibility, Routes, And Access Proof

- `drush site:install` + `drush cron`: **Installation complete. (Admin)**, zero
  errors.
- **Canvas 1.13.0 parity:** All **11/11** shipped `canvas.component.*.yml`
  `active_version` hashes matched live Canvas `1.13.0` exactly. On
  `drush config:export`, Canvas `1.13.0` automatically normalizes
  `canvas.page_region.mercury.{header,footer}` `component_tree` keys to
  position-prefixed keys and populates `derived_schema_metadata` on SDC
  components; keeping the shipped configs untouched validates cleanly at Canvas
  `1.13.0` without rewriting `config/` (Canvas `1.11` and `1.12` were not
  separately installed).
- **HTTP route sweep:**
  - `/` (`200`), `/geo-starter` (`301`), `/topics/benefits-and-assistance` (`200`),
    `/migrate` (`200`), `/campaign/winter-utility-help` (`200`)
  - `/apply-emergency-food-and-utility-assistance` (`200`),
    `/who-can-apply-emergency-assistance` (`200`),
    `/how-answer-hub-keeps-public-service-pages-reviewable` (`200`),
    `/preparing-complete-assistance-application` (`200`),
    `/what-do-when-service-page-cites-more-one-source` (`200`),
    `/demo-city-benefits-guide` (`200`)
  - `/sitemap.xml` (`200`, **26** `<loc>` URLs), `/jsonapi/node/service` (`200`),
    `/llms.txt` (`404` — optional submodule not enabled by base recipe)
- **Enabled SEO/routing modules (`drush pm:list --status=enabled`):**
  `easy_breadcrumb`, `pathauto`, `redirect`, `redirect_404`, `simple_sitemap`,
  `token` (`metatag` is **not** installed by `drupal_cms_seo_basic`; canonical
  `<link rel="canonical">` headers come from Drupal core).
- **Archive schema drift check:** `php tools/generate-content-model-schema.php --check`
  run directly inside the extracted archive passed (`OK: content-model.schema.json matches config/.`).
- **Read-only JSON:API contract:** `drush config:get jsonapi.settings read_only`
  → `true`; HTTP `POST /jsonapi/node/article` → **`405 Method Not Allowed`**.
- **Rendered HTML on `/apply-emergency-food-and-utility-assistance`:**
  `<link rel="canonical">` present, `<table>` = `2` (new eligibility table +
  `office_hours` table), `<caption>` = `1`, `<thead>` = `2`, `<tbody>` = `2`,
  `<th>` = `6`, `<td>` = `30`, `<th scope>` = `0` (strictly within
  `filter.format.content_format` allowed HTML), `<time datetime="2026-05-10T12:00:00Z">` = `1`,
  `<main>` = `1`, `application/ld+json` = `1`, `klaro` cookie overlay references = `0`.
- **`geo_starter_jsonld` acceptance probe:** **23 passed, 0 failed**.
- **Offline `schema-domain-check.py` (all 4 node types):**
  - Service (`/apply-emergency-food-and-utility-assistance`): `errors=0 warnings=0`
  - Answer (`/who-can-apply-emergency-assistance`): `errors=0 warnings=0`
  - Article (`/preparing-complete-assistance-application`): `errors=0 warnings=0`
  - Evidence Source (`/demo-city-benefits-guide`): `errors=0 warnings=0`
- **Live `import-draft-article.php` positive + negative matrix (against archive):**
  - Negative dry-run 1 (actor with `create article content` + `geo_starter_editorial`
    `create_new_draft` but lacking `use text format content_format`) → **REFUSED (exit `1`)**:
    `The selected actor is not allowed to use text format content_format.`
  - Negative dry-run 2 (valid editor + unresolved `field_evidence_sources` UUID)
    → **REFUSED (exit `1`)**: `field_evidence_sources reference ... is unresolved or has the wrong bundle.`
  - Negative dry-run 3 (actor with `create article content` + `use text format content_format`
    but lacking `use geo_starter_editorial transition create_new_draft`) →
    **REFUSED (exit `1`)** by in-memory `$node->validate()` inside `try/finally`
    `account_switcher`: `moderation_state: You do not have access to transition from Draft to Draft`.
  - Zero node mutations across all 3 negative dry-runs and positive dry-run (`22` → `22`).
  - Positive dry-run (actor uid `3` with `create article content`, `use text format content_format`,
    and `use geo_starter_editorial transition create_new_draft`) → `DRY RUN` passed.
  - `--apply` → created unpublished `Article 23` (`uuid=53000000-0000-4000-8000-000000000001`,
    `artifact_sha256=b98939e52133f273b186c697073539a2f14ce36511a690e8be41653abb2f5be9`)
    in `moderation_state: draft` (`22` → `23`).
  - Anonymous `GET /jsonapi/node/article/53000000-0000-4000-8000-000000000001` →
    **HTTP `403`**.
  - Duplicate UUID `--apply` → **REFUSED (exit `1`)**.

### 5-Page Stratified Lighthouse 13.4.1 (`agentic-browsing` + `accessibility`)

Run on headless Chrome `158.0.8127.108` with Lighthouse `13.4.1` across the
five stratified pages:

| Page | Lighthouse Accessibility | Failed axe Audits | `agent-accessibility-tree` | `CLS` | `webmcp-*` (3 audits) | `llms-txt` |
| --- | ---: | ---: | --- | ---: | --- | --- |
| `/` | 100 | 0 | PASS | 0 | `notApplicable` | `notApplicable` |
| `/apply-emergency-food-and-utility-assistance` | 100 | 0 | PASS | 0 | `notApplicable` | `notApplicable` |
| `/who-can-apply-emergency-assistance` | 100 | 0 | PASS | 0 | `notApplicable` | `notApplicable` |
| `/preparing-complete-assistance-application` | 100 | 0 | PASS | 0 | `notApplicable` | `notApplicable` |
| `/demo-city-benefits-guide` | 100 | 0 | PASS | 0 | `notApplicable` | `notApplicable` |

### Static Contract & Linter Suite

All local gates passed: `composer validate --strict`, YAML parse,
`tests/test-content-graph-lint.py` (11/11), `tools/content-graph-lint.py` (49
entities, 117 resolved depends edges, 0 cycles), `tests/test-sample-content-audit.py`
(8/8), `tools/sample-content-audit.py` (25/25 pages reachable, 0 non-evidence
dead-end leaves, 1 compliant `<table>`, 0 meta-narration hits),
`tests/schema-contracts.py`, `bash tests/draft-article-contract.sh`,
`tools/generate-content-model-schema.php --check`, `tools/mcp-residue-check.py`,
and `tools/exported-doc-link-check.py`.

## 1.2.0 Public Tag + Default Quickstart Proof (2026-07-21)

The annotated `1.2.0` tag object
`77a6daeb4f9e63f31e3af8694f233c07cd1ae8f0` resolves to release commit
`95b341d1a6e7ecfe29b07c766f4ac150d54ba27e` on both GitHub and DrupalCode.
The two immutable schema `$id` URLs at that tag return their matching JSON
documents. Exact-SHA GitHub Actions runs
[29850317944](https://github.com/zivtech/geo_starter/actions/runs/29850317944)
and
[29850318000](https://github.com/zivtech/geo_starter/actions/runs/29850318000)
passed, as did DrupalCode tag pipeline
[896738](https://git.drupalcode.org/project/geo_starter/-/pipelines/896738)
with all three jobs green.

Drupal.org release node
[3612337](https://www.drupal.org/project/geo_starter/releases/1.2.0) is
published. Its API-D7 record reports project 3592789, version 1.2.0, and status
1; the current release-history feed reports the tag as `published` and covered
by Drupal's security advisory policy. The public tar.gz is 271,962 bytes with
SHA-256
`6bae3dc18ec965e8e5cb663b0fe656d0fbb392e1d4c1c489ce194316330dc4a4`;
the public zip is 417,896 bytes with SHA-256
`d003acd915dfb30d9d4a21efbfc830e114b2750fdb28688b402555c8a3847d27`.
The packaged content carries the immutable 1.2.0 schema identifier. The live
project page lists 1.2.0 first and displays the stable-release security shield.

The release checkout's default command — `tools/quickstart.sh <new-directory>`
with no tag argument — completed in a new temporary directory by fetching the
public `1.2.0` tag. A second fresh public tag clone was byte-identical to the
installed project's recipe directory after excluding only its `.git`
metadata. The install resolved Drupal CMS 2.1.3, Drupal core 11.4.4, PHP 8.5.5,
SQLite 3.53.3, and the published `drupal/geo_starter_jsonld` 1.2.0, plus Canvas
1.5.2, Mercury 1.0.5, Paragraphs 1.21.0, Entity Reference Revisions 1.14.0,
Office Hours 1.29.0, and Simple XML Sitemap 4.2.3. `composer audit` reported no
security advisories.

The exact-tag installed-site JSON-LD probe passed 23/23. Anonymous local HTTP
requests returned 200 for `/`, the sample Service page, and `/sitemap.xml`;
the Service carried one JSON-LD block with `WebPage`, `Service`, `FAQPage`,
`HowTo`, and `ItemList`, while the sitemap contained 26 URLs. The optional
`geo_starter_jsonld_llms` follow-on initially exhausted this host's 128 MiB CLI
limit during route rebuilding; the default quickstart was already complete
and was not affected. Re-running that optional operation and the interrupted
route rebuild at the quickstart's 512 MiB limit produced a registered
`/llms.txt` route, HTTP 200, and four governed content sections. This records a
low-memory diagnostic boundary, not a claim that optional module installation
succeeds under 128 MiB.

**Boundary.** This was the exact-tag/default-quickstart gate and passed before
the Drupal.org release node was created. It repeats installation, dependency,
JSON-LD, public-route, sitemap, and audit coverage against the public tag; it
does not repeat the draft Article mutation tests, whose runtime inputs are
unchanged from the fully installed candidate below. It makes no claim about a
public demo, indexing, rich-result display, rankings, AI citations, or
Marketplace readiness.

## 1.2.0 Published-Companion + Exact Recipe-Candidate Proof (2026-07-21)

This is the 1.2 release gate, run from a new temporary directory with no
reused install. The companion module was published first. The recipe was then
materialized with `git archive` from the exact candidate rather than copied
from a working tree. No local Composer path repository, dev/alpha stability
escape, or provider credential was used.

**Published companion and native CI.** `drupal/geo_starter_jsonld 1.2.0` is
the Drupal.org release node
[3612321](https://www.drupal.org/project/geo_starter_jsonld/releases/1.2.0),
tagged at `f0f98ac5fdfd8337583ab5fdb4b0a275d79808d8`. Drupal.org packaged both
tar.gz and zip downloads; the project page shows the stable-release security
shield. Native DrupalCode tag pipeline
[896693](https://git.drupalcode.org/project/geo_starter_jsonld/-/pipelines/896693)
passed all eight jobs at that exact SHA. The preceding exact-SHA full run
[896661](https://git.drupalcode.org/project/geo_starter_jsonld/-/pipelines/896661)
reported 126 tests and 996 assertions, including Functional and
FunctionalJavascript coverage.

**Immutable recipe input.** Candidate commit
`c1be36e75e25955653a0615969423c3a368f7a07`, tree
`da4fe1724f6635e29cab268e227d2f45931e001f`, was archived with SHA-256
`9e956964983a0979307594a525dac37520fd076e40ea9b7856aa95b81e3265d9` and
extracted beneath a fresh project's `recipes/geo_starter`. That tree requires
the companion at plain `^1.2`.

**Final pre-tag candidate bridge.** The subsequent release-truth and live
schema-identifier corrections were committed as
`af7618c2c09912900529b52e8d9449ba872d06fa`, tree
`863cc7f80f40744b3d664b1625028acdbc571b20`, archive SHA-256
`a7f3635f9157aa67ae0ad48a640763915b976f57778efcee308b52aaf76e0470`.
The delta from the fully installed candidate changes no `recipe.yml`,
`composer.json`, `config/`, `content/`, or runtime importer input; the
quickstart's executable lines are identical. Its schema changes affect only
the two `$id` values, moving them from a not-yet-created tag to the public
candidate branch. The extracted `af7618c` archive independently passed strict
Composer validation, all 228 YAML parses, schema fixtures, the draft PHP
runtime contract, semantic OpenAPI validation, content-graph lint, and the
generator drift guard. This evidence-only record necessarily follows the
candidate it identifies; the exact tag/default-quickstart proof remains a
separate pre-release-node gate.

**Stable-floor resolution.** `composer create-project drupal/cms` selected
Drupal CMS 2.1.3 and Drupal core 11.4.4 under the default `stable` floor.
Requiring the recipe's own sorted dependency map resolved:

- `drupal/geo_starter_jsonld 1.2.0` from
  `https://ftp.drupal.org/files/projects/geo_starter_jsonld-1.2.0.zip`
  (Composer lock-file SHA-1
  `3bbb977ee23b4770f3500bf69a0422b34f19fbc3`), not a path install;
- Canvas 1.5.2, Mercury 1.0.5, Paragraphs 1.21.0, Entity Reference Revisions
  1.14.0, Office Hours 1.29.0, and Simple XML Sitemap 4.2.3;
- PHP 8.5.5 and SQLite 3.53.3 for the local runtime.

`composer audit` reported no security advisories.

**Archived-tree contracts.** Composer strict validation passed. All 228 YAML
files parsed with zero errors. JSON Schema fixtures, the draft Article PHP
runtime contract, semantic OpenAPI validation, and the generated schema drift
guard passed. `content-graph-lint.py` reported 49 entities, 145 dependency
edges, no cycles, every field entity reference declared, and all 11 placed
components covered by shipped config.

**Installed-site contract.** `site:install` and cron completed. The companion
and markup submodule were enabled at 1.2.0; the installed JSON-LD probe passed
23/23. After enabling the optional `geo_starter_jsonld_llms` submodule and
rebuilding caches, a local anonymous HTTP server returned:

- `/` — 200 (the Canvas shell intentionally has no node JSON-LD block);
- `/apply-emergency-food-and-utility-assistance` — 200 with one
  `application/ld+json` block containing `Service`;
- `/sitemap.xml` — 200 with 26 locations;
- `/llms.txt` — 200 with the published Services, Articles, Answers, and
  Evidence Sources grouped under an anonymous, language-specific index.

**Draft-only Article lane.** A new valid artifact with UUID
`39d054b3-f9a1-4e00-a2bd-29cb6d154954` and SHA-256
`988f8fcdeefd9d84cd6d2a4407f64eb8288a4bfbd8a67b2f5948550bfccbfc0b`
first passed a dry run with the Article count unchanged at three. Explicit
`--apply` created node 23 as exactly one unpublished `draft` revision owned by
the selected editor, retaining the supplied publication/review dates and
Evidence Source UUID in its fields and the artifact UUID/SHA in the revision
log. A repeat refused the duplicate UUID. A second valid artifact attributed
to active UID 2, which had no Article-create permission, was refused and made
no entity. Anonymous JSON:API returned 403 for the created draft; neither its
title nor UUID appeared in that response or a rebuilt `/llms.txt`.

**Boundary.** This proof validates the published companion plus the exact
recipe candidate and is sufficient to tag the recipe. It does not yet prove a
Drupal.org-packaged recipe 1.2.0 archive or the default quickstart against that
tag; those are post-tag release checks. It makes no claim about a public demo,
indexing, rich-result display, rankings, or AI citations.

## Development 1.2.0 local integration preflight (2026-07-20)

The paired development trees were installed into a fresh Drupal CMS 2.1.3
project (Drupal core 11.4.4, PHP 8.5.5, SQLite). The companion was supplied by
a local path repository declaring version `1.2.0`, and the recipe tree was
copied into `recipes/geo_starter`. Composer resolved the intended companion
version and, with `--with-all-dependencies`, selected Canvas 1.5.2 within the
recipe's supported range. `site:install` and cron completed.

The installed-site checks passed:

- content-graph lint: 49 entities, 145 dependency edges, no cycles, and all 11
  placed components covered by shipped config;
- generated content-model drift check, strict schema fixtures, semantic
  OpenAPI validation, Composer validation, and the 23/23 JSON-LD probe;
- anonymous HTTP 200 responses for the sample Service, sitemap, and optional
  `/llms.txt`; the Service graph contained `Service`, `WebPage`, `FAQPage`,
  `HowTo`, and `ItemList`, while the sample Article emitted its visible
  `2026-05-01` publication date;
- `/llms.txt` output was byte-identical when built as anonymous and as user 1,
  and excluded the new unpublished draft;
- the draft Article CLI performed a zero-mutation dry run, created exactly one
  unpublished Draft with `--apply`, retained its supplied UUID/date/evidence
  and SHA-256 provenance, refused a duplicate UUID, refused an actor without
  Article-create access, and left anonymous JSON:API access at 403. A final
  dry-run after provenance hardening returned the artifact UUID plus the
  SHA-256 of the exact bytes parsed; a UUID lookup immediately afterward
  confirmed zero created nodes.

The companion module also passed Drupal/DrupalPractice PHPCS, 49 Unit tests
(58 assertions), and the combined parent/`llms.txt`/markup Kernel suite: 53
tests and 738 assertions. The Kernel run reported only upstream/contrib
deprecations. Its bounded-work regression proved that a two-entry section cap
queries and loads no more than four candidates, across two batches, even when
every candidate fails the defensive entity-access check.

The final Drupal critic gate first rejected the candidate because PHP and JSON
Schema disagreed on object-shaped collections, year zero, URL ports/percent
escapes, and a terminal-line-feed regex edge. After the contract and
differential fixtures were corrected, the read-only re-review returned
**ACCEPT** with no critical, major, or minor findings. Its independent probes
covered the original counterexamples plus 27 URL cases, 17 date boundaries,
Unicode whitespace, and 120 randomized field/type cases.

**Limit of this evidence.** A borrowed PHPUnit binary was first rejected
because its child processes inherited a different checkout's `DRUPAL_ROOT`.
A second run used the native PHPUnit binary in a disposable DDEV Drupal CMS
2.1.3 project (core 11.3.11, PHP 8.4.20, MariaDB). There, all six companion
Functional tests failed during test-site setup, before any module assertion,
because Drupal's ActionManager could not discover core's
`node_make_sticky_action`. A control run of core's own `NodeCreationTest`
reproduced the identical setup defect in all eight tests, also with zero
assertions. This isolates the result to that local Functional harness; it is
neither a companion failure nor a Functional pass. Live HTTP checks cover the
changed public behavior, but native Functional CI on the companion's tagged
Drupal.org artifact remains a release gate. This preflight also does not prove
published package resolution, a candidate tag archive, a public host,
indexing, rich results, rankings, or AI citations.

## Stable 1.1.0 Released-Artifact Proof + Fresh-Install Regression (2026-07-15)

Running the two queued 1.1.0 gates from the local session surfaced a real
regression, fixed in this release.

**Fresh-install regression (pre-fix tree).** A fresh default-floor build
(`composer create-project drupal/cms` → Drupal core 11.4.3; recipe tree from
`git archive`) installed cleanly and passed the JSON-LD probe, but **every
HTML page returned 500**: `OutOfRangeException: The requested version
'b168140fdcaebae5' is not available. Available versions: '7d528e00f56b3abf'`
from canvas `VersionedConfigEntityBase::assertVersionExists()`. The shipped
`canvas.page_region.mercury.header/footer` pin component-version hashes from
the June core era, and core 11.4 changed the block/SDC schema data canvas
hashes over. Isolation matrix: identical failure and identical recomputed
hashes under canvas 1.4.2 and 1.5.2, and under PHP 8.4.23 and 8.5.5 — the
driver is the core era, not canvas or PHP (the June Phase-5 proof itself ran
canvas 1.5.1 green). Four of eleven shipped `canvas.component.*` configs
drift (branding block, main menu block, mercury `cta`, mercury `heading`);
stored config content is otherwise byte-identical — hash-only drift.
Upstream: canvas #3563959, drupal_cms #3573892 (same branding pin,
language-context variant), canvas #3571366 (pin-less placements, proposal).
Consequence: **fresh installs of 1.0.0/1.0.1 on current core are broken**;
already-running sites are unaffected. Known-issue note posted on the
project issue queue.

**Stable 1.1.0 floor proof (fixed tree, recipe `1bb278a`).** Method of the
1.0.0 proof — fresh `composer create-project drupal/cms` at the default
`stable` floor (core 11.4.3, PHP 8.5.5 host CLI, SQLite), root-require of
the dependency set from real d.o artifacts, recipe tree from `git archive`:

- Resolved: geo_starter_jsonld **1.1.0**, canvas **1.5.2**, mercury
  **1.0.5**, paragraphs 1.21.0, entity_reference_revisions 1.14.0,
  office_hours 1.29.0, simple_sitemap 4.2.3 — all stable; **none of the
  deferred MCP-capability packages** (the `tools/mcp-residue-check.py`
  signature set) in the resolved set. (The `drupal_cms_*` recipes unpack
  into `recipes/` and leave the installed-package list by design — assert
  the directories, not `composer show`.)
- `composer audit` clean; `drush site:install <recipe>` exit 0 (absolute
  recipe path, 512M); cron OK.
- JSON-LD probe **23 passed, 0 failed**; `content-graph-lint` OK — 49
  entities, 145 depends edges, no cycles, 11 placed components all with
  shipped configs.
- `/`, the sample Service page, and `/sitemap.xml` → **200**; the Service
  page emits its `application/ld+json` block.

**One-command scaffolding.** `tools/quickstart.sh` re-verified live
2026-07-15 (full Drupal CMS build, released recipe, one-time login link
printed). `ddev geo-install` **failed its first end-to-end live run** with
five distinct defects — composer partial-update conflict against the
`drupal/cms` lock (needs `--with-all-dependencies`), bare `drush` not on
the container PATH, recipe placement (core's RecipeConfigurator resolves
`recipes:` entries relative to the recipe's parent directory, and a
path-repo recipe materializes nothing under `recipes/`), no explicit
`--db-url`, and a `docroot` mismatch (`web` vs `web/web`) — and is descoped
to **experimental** for 1.1.0; redesign tracked in the project issue queue.

## Stable 1.0.0 Released-Artifact Proof (2026-06-08)

The stable-readiness gates were run against packaged artifacts, never a
working-tree rsync (the beta1 masking method):

- **Phase 3 — tag-tree install rehearsal** (recipe `a38e31b`, module `ad1d8ab`,
  built via `git archive`): fresh `drush site:install` clean (exit 0);
  `content-graph-lint.py` OK — 49 entities, 145 depends edges, no cycles, all
  field entity-refs declared; JSON-LD probe **23/23**; `/`, Service page, and
  `/sitemap.xml` return 200 anonymously; `composer audit` clean. Stable-floor
  resolution is not locally testable (path repositories bypass
  `minimum-stability`), so that assertion was deferred to Phase 5.
- **Phase 5 — real-artifact proof**: fresh `composer create-project drupal/cms`
  under `minimum-stability: stable`, pulling `drupal/geo_starter_jsonld
  1.0.0-rc1` **from drupal.org** (dist zip + drupalcode source). Fresh
  `site:install` clean; JSON-LD probe **23/23**; content-graph-lint OK;
  `/`, Service page, `/sitemap.xml` → 200; JSON-LD present; `composer audit`
  clean. Composer resolved canvas 1.5.0 → 1.5.1 (within the `>=1.4 <1.6` cap)
  and all checks stayed green, validating the bound on canvas 1.5.1 as well.
- **Stable-floor resolution proven**: after `geo_starter_jsonld 1.0.0` was
  published stable on drupal.org (release page 200, composer facade carries
  `1.0.0`), a default-stability project's `drupal/geo_starter_jsonld:^1.0`
  (no `@rc`) dry-run resolved `1.0.0-rc1 => 1.0.0`. The module's `1.0.0` is
  byte-identical to `rc1` and `beta1` (zero-diff assertion), so the Phase 5
  install/probe/render results carry to the stable artifact.

Together these prove what the `1.0.0` release claims: a site at the default
`stable` Composer floor can require the recipe's dependency set without any
stability override, install cleanly from the packaged tag tree, import all
sample content acyclically, render all pages, and emit validated JSON-LD.

## Corrected-Taxonomy Acceptance Proof (2026-05-29)

The breaking taxonomy correction (subjects moved into `topic`; `service_area`,
`field_service_area`, and the page-aspect terms removed) was validated on a fresh Drupal CMS
install. This run also surfaced and fixed a stale content dependency graph: nine demo nodes
referenced the new `topic` terms in `field_topic` without declaring them in `depends`, which
aborted content import with `field_topic=This value should not be null`. The missing term
dependencies were added and the install was re-run clean.

- DDEV project: `geostarter-reval-20260529-171053`
- Drupal CMS package: `drupal/cms`; recipe required as `drupal/geo_starter:@dev` via a local
  Composer path repository.
- Recipe installed via `drush site:install recipes/geo_starter` (run three times clean after
  the fix).

Passed checks:

- `drush site:install recipes/geo_starter --account-pass=admin -y` → `Installation complete.`
- 22 nodes imported (21 published, 1 unpublished — the Privacy policy page).
- Node bundles: `service=4`, `answer=8`, `article=3`, `evidence_source=6`, `page=1`.
- Taxonomy: `topic=4`, `audience=5`. No `service_area` vocabulary; `field_service_area` and
  its storage absent; `field_topic` present.
- The `topic` vocabulary returns the four subject terms: Benefits and assistance, Community
  programs, Housing and utilities, Permits and records.
- Front page `/` returns `200`; the sample Service alias
  `/apply-emergency-food-and-utility-assistance` returns `200`.

JSON:API access checks (anonymous):

| Endpoint | Expected | Actual |
| --- | ---: | ---: |
| Published Service collection (`/jsonapi/node/service`) | `200`, 4 items | `200`, 4 items |
| Individual published Service node | `200` | `200` |
| Draft Service node (created at runtime) | `403` | `403` |
| Draft node present in anonymous collection | no | no |

What this proves:

- The recipe applies cleanly into a fresh Drupal CMS site with the corrected taxonomy and
  `field_topic` required on Service and Answer.
- A `topic` query returns subjects, not page sections.
- Anonymous JSON:API serves published content and protects drafts.

What this run did **not** re-exercise:

- The `tools/` generator scripts (development-only; they delete and re-create demo content
  and are not run by the recipe install).
- Rendered JSON-LD/schema, sitemap, search, accessibility, performance, and Canvas
  component composition (unchanged from the limits noted in the older sections below).

---

## Service FAQ Paragraph Slice Proof (2026-05-30)

The first specialized Paragraph slice was applied on the existing DDEV validation site:
`geostarter-reval-20260529-171053`.

Passed checks:

- `drush recipe /var/www/html/recipes/geo_starter -y` → `GEO Starter applied successfully`.
- `section_faq` and `section_faq_item` Paragraph types load.
- Service `field_sections` allows `section_faq`; it does not allow `section_faq_item` directly.
- Answer and Article `field_sections` do not allow `section_faq` in this slice.
- The emergency assistance Service node references one `section_faq` paragraph with two
  nested `section_faq_item` children.
- The rendered Service page returns `200` and includes the FAQ heading, both questions, and
  both answers.
- JSON:API for the published Service returns `200` and exposes the `field_sections`
  relationship as `paragraph--section_faq`.
- Draft JSON:API probe Service returns `403`, and the published Service collection remains
  at four items with no draft leakage.

What this proves:

- The Service-only FAQ Paragraph configuration applies through the recipe, renders visible
  FAQ content, and preserves the existing published/draft JSON:API access behavior.
- This is not a JSON-LD proof. Structured-data emission remains deferred until the
  `geo_starter_jsonld` package exists and its parity gates are validated.

---

## Historical: Pre-Correction Smoke-Test Evidence

The original lean alpha package was validated in a disposable Drupal CMS DDEV install before the Canvas and Paragraphs dependency expansion.

Passed checks:

- `composer validate --strict`
- Fresh Drupal CMS install with the recipe selected
- Import of 4 Services, 8 Answers, 3 Articles, 6 Evidence Sources, 5 Audience terms, 8 Topic terms, and 4 Service area terms
- Anonymous JSON:API detail endpoints return `200` for published sample content
- Anonymous JSON:API detail endpoints return `403` for draft probe content
- JSON:API collection endpoints exclude draft probe content

After adding the required Canvas, Paragraphs, and Entity Reference Revisions package constraints on 2026-05-29, the lightweight package checks were rerun:

- `composer validate --strict`
- `git diff --check`

After the follow-up controlled-vocabulary and GEO readiness copy revisions on 2026-05-29, static checks were rerun:

- `composer validate --strict`
- `git diff --check`
- Ruby YAML parse across 124 YAML files
- Config dependency and sample-content field reference consistency check

## Fresh GEO Starter Follow-Up Acceptance Proof (2026-05-29)

The controlled-vocabulary and GEO readiness follow-up was validated in a clean Drupal CMS DDEV project after commit `e72b881`.

- Project path: `<local-ddev-workspace>/geo_starter_acceptance_20260529152151`
- DDEV project: `geo-starter-152151`
- Local URL: `https://geo-starter-152151.ddev.site`
- Drupal CMS package: `drupal/cms` 2.1.2
- Drupal core: 11.3.11
- Drush: 13.7.3.0

The current recipe was copied into the project as a local Composer path repository and required as `drupal/geo_starter:1.0.0-alpha1@alpha`.

Passed checks:

- `ddev composer create-project drupal/cms . --no-interaction`
- `ddev composer require 'drupal/geo_starter:1.0.0-alpha1@alpha' --no-interaction`
- Composer installed `drupal/geo_starter`, `drupal/canvas` 1.4.1, `drupal/paragraphs` 1.20.0, and `drupal/entity_reference_revisions` 1.14.0.
- Composer reported `No security vulnerability advisories found.`
- `ddev drush site:install recipes/geo_starter --account-pass=admin --site-name='GEO Starter Followup Validation' -y`
- Drupal reported `Installation complete. (Admin)`.
- Enabled module check confirmed `canvas`, `paragraphs`, `entity_reference_revisions`, `jsonapi`, `content_moderation`, `workflows`, and `media_library`.
- Route checks returned `200` for `/geo-starter` and `/apply-emergency-food-and-utility-assistance`.
- YAML lint passed for all 124 recipe YAML files.

Imported content counts:

| Type | Count |
| --- | ---: |
| Service nodes | 4 |
| Answer nodes | 8 |
| Article nodes | 3 |
| Evidence Source nodes | 6 |
| Audience terms | 5 |
| Topic terms | 8 |
| Service Area terms | 4 |
| Canvas Page entities | 1 |

Field checks:

| Field | Exists |
| --- | --- |
| `node.service.field_service_area` | Yes |
| `node.service.field_topic` | Yes |
| `node.service.field_audience` | Yes |
| `node.evidence_source.field_topic` | Yes |

JSON:API detail checks:

| Endpoint content | Expected | Actual |
| --- | ---: | ---: |
| Published Service | `200` | `200` |
| Published Answer | `200` | `200` |
| Published Article | `200` | `200` |
| Published Evidence Source | `200` | `200` |
| Draft Service probe | `403` | `403` |
| Draft Answer probe | `403` | `403` |
| Draft Article probe | `403` | `403` |
| Draft Evidence Source probe | `403` | `403` |

JSON:API collection checks filtered by each draft probe title returned zero matching items for Service, Answer, Article, and Evidence Source collections.

## Fresh GEO Starter `1.0.0-alpha1` Acceptance Proof (2026-05-29)

The GEO rename, basic Olivero public theme, and authoring configuration were validated in a clean Drupal CMS DDEV project:

- Project path: `<local-ddev-workspace>/geo_starter_acceptance_20260529134806`
- DDEV project: `geo-starter-134806`
- Local URL: `https://geo-starter-134806.ddev.site`
- Drupal CMS package: `drupal/cms` 2.1.2
- Drupal core: 11.3.11
- Drush: 13.7.3.0

The current recipe was copied into the project as a local Composer path repository and installed as `drupal/geo_starter:1.0.0-alpha1@alpha`.

Passed checks:

- `composer require 'drupal/geo_starter:1.0.0-alpha1@alpha' --no-interaction`
- Composer installed `drupal/geo_starter`, `drupal/paragraphs` 1.20.0, and `drupal/entity_reference_revisions` 1.14.0.
- Composer reported `No security vulnerability advisories found.`
- `drush site:install recipes/geo_starter --account-pass=admin --site-name='GEO Starter Alpha Readiness' -y`
- Drupal reported `Installation complete. (Admin)`.
- Enabled module check confirmed `canvas`, `paragraphs`, `entity_reference_revisions`, `jsonapi`, `content_moderation`, `workflows`, and `media_library`.
- Public default theme check confirmed `olivero`.
- The unpacked recipe directory contains 123 YAML files, all parsed successfully with Symfony YAML in the Drupal CMS project.
- The empty `recommended.yml` placeholder was removed because the alpha does not ship curated Project Browser add-ons.
- Service, Answer, and Article bundles each expose `field_sections` as an `entity_reference_revisions` field.
- The `geo_starter_section` Paragraph type is installed.
- One Canvas Page entity imports with UUID `45000000-0000-4000-8000-000000000001`.
- `/geo-starter` returns `200`.
- A runtime Paragraph section probe can be created, attached to the sample Service node, saved, and rendered.
- `/apply-emergency-food-and-utility-assistance` returns `200` after the Paragraph section is attached.
- Rendered HTML includes `Migration proof`, `Keep answer-ready facts together`, and the section body text.
- `screenshot.webp` was captured from the rendered sample Service page at 1280x900 and converted to WebP.
- JSON:API published/draft checks were rerun after the authoring config and still passed.

Imported content counts:

| Type | Count |
| --- | ---: |
| Service nodes | 4 |
| Answer nodes | 8 |
| Article nodes | 3 |
| Evidence Source nodes | 6 |
| Audience terms | 5 |
| Topic terms | 8 |
| Service Area terms | 4 |
| Canvas Page entities | 1 |

JSON:API detail checks:

| Endpoint content | Expected | Actual |
| --- | ---: | ---: |
| Published Evidence Source | `200` | `200` |
| Published Service | `200` | `200` |
| Published Answer | `200` | `200` |
| Published Article | `200` | `200` |
| Draft Service probe | `403` | `403` |
| Draft Answer probe | `403` | `403` |
| Draft Article probe | `403` | `403` |
| Draft Evidence Source probe | `403` | `403` |

JSON:API collection checks filtered by each draft probe title returned `200` with zero matching items for Service, Answer, Article, and Evidence Source collections.

What this proves:

- The package can be required into a fresh Drupal CMS project through Composer.
- The recipe can be selected as the installation recipe for a fresh Drupal CMS site.
- The current dependency set is resolvable without patches or exact pins.
- The starter content imports with the expected counts.
- Anonymous JSON:API access protects draft node content for the current content model.
- The recipe installs a real Paragraph authoring lane for structured content.
- A Canvas Page shell can be imported and served.

What this does not prove:

- A finished GEO-specific public theme or design system implementation.
- Component-composed Canvas landing pages authored from the recipe.
- Manual editor UI create/edit/reorder behavior for Paragraph sections.
- Paragraph access behavior across a broader set of Paragraph bundles.
- Rendered JSON-LD/schema output.
- Sitemap/internal search behavior.
- Full responsive screenshot, accessibility, or performance acceptance.

## External Structured-Data Validation — WS-D Phase 1 (2026-06-05)

Hosted-validator sweep of rendered JSON-LD for **all four node types** (plus a
second Service page), per the beta plan WS-D Phase 1 (snippet mode — no public
demo URL exists yet). Source: fresh `site:install` of the recipe on the reval
DDEV workbench; full rendered page HTML curled anonymously, the
`application/ld+json` blocks extracted verbatim into minimal HTML snippet
documents.

### Schema Markup Validator (validator.schema.org) — PASS, zero errors

Method: each snippet POSTed to the hosted validator's own `/validate`
endpoint (the same service the UI calls). Entity detection confirmed non-zero
on every run, so the zeros are real passes, not empty parses.

| Page (type) | Types detected | Errors | Warnings |
| --- | --- | --- | --- |
| Service, flagship (`/apply-emergency-food-and-utility-assistance`) | WebPage, Service, FAQPage, HowTo, ItemList (4 triple groups) | 0 | 0 |
| Service, water bill (`/get-help-past-due-water-bill`) | WebPage, Service | 0 | 0 |
| Answer (`/who-can-apply-emergency-assistance`) | WebPage, Question | 0 | 0 |
| Article (`/how-answer-hub-keeps-public-service-pages-reviewable`) | WebPage, Article | 0 | 0 |
| Evidence Source (`/demo-city-benefits-guide`) | WebPage, CreativeWork | 0 | 0 |

This satisfies the WS-D DoD's hard bar: **zero errors on
validator.schema.org for all four types**.

Observation (not a violation): the emitted `Service.provider.name` follows
`system.site` name — on the workbench it reads "Drush Site-Install" (the
drush default). Correct module behavior; reads properly on any named install.

### Google Rich Results Test (code-snippet mode) — run 2026-06-07, one violation found and fixed

The snippet-mode RRT sweep ran (authenticated session; headless code-mode is
auth-walled — see note). It **caught a real rich-result violation that
validator.schema.org did not**, which is precisely why the beta plan made the
RRT sweep a hard Phase-1 gate.

**Findings (pre-fix):**

| Page (type) | Detected items | Result |
| --- | --- | --- |
| Service, flagship | FAQ, Carousels, Review snippets | FAQ ✅ valid · Carousels ✅ valid · **Review snippets ❌ invalid (1 critical issue)** |
| Service, water bill | Review snippets | **❌ invalid (1 critical issue)** |

The Rich Results Test classified the FAQ item as valid in **code-snippet
mode**. That was syntax/tool feedback, not proof of eligibility or display:
Google now limits FAQ rich appearances to qualifying authoritative government
and health sites. The invalid item was **Review snippets**, on every node
carrying a reviewer.

**Root cause:** `geo_starter_jsonld`'s `schemaReviewedBy()` emitted both
`reviewedBy` (Person — correct provenance) *and* a paired `review` → `Review`
object with `author` + `dateModified` but **no `reviewRating`**. Google reads
the bare `Review` as a star-rating snippet attempt and rejects it as invalid
without a rating. The schema is valid (validator.schema.org passed it), but the
rich result is not — the snippet-mode RRT is the only gate that surfaces this.

**Fix (`geo_starter_jsonld`, commit `672a07e`):** the `review` object is
dropped at its single source; only `reviewedBy` is emitted. Provenance intent
is fully preserved — `reviewedBy` (person) plus the `dateModified` each
normalizer already emits on its primary entity (Service→WebPage, Answer→
Question, Article→Article). A graph-level regression guard in
`ReviewedByPlacementTest` now asserts no node emits a `review` property.

**Post-fix re-validation (2026-06-07):**

- validator.schema.org re-run on all five corrected snippets: **0 errors,
  0 warnings**, entity detection non-empty (real passes).
- `tools/jsonld-probe.php` on the live install: **23/23** (parity held through
  the emission change).
- Kernel suite green (`ReviewedByPlacementTest` + `JsonLdGraphBuilderTest`,
  9 tests / 126 assertions); live emission confirmed `review`-free with
  `reviewedBy` retained on every type.

### Google Rich Results Test (URL mode) — run 2026-07-17 against the public joyus.ai instance

The post-fix URL-mode run the June gate left open. Target: the production
geo_starter install at `https://joyus.ai` (the designated public demo since
`geo-demo.zivtech.com`'s DNS was retired — real content, same emission
engine, `drupal/geo_starter_jsonld`).

- URL tested:
  `https://joyus.ai/how-do-i-make-a-drupal-site-citable-by-ai-assistants`
  (Answer type; emits `WebPage` + `Question` plus site-wide
  `Organization`/`WebSite`).
- Crawl: successful (RRT, Jul 17 2026).
- Result: **"1 valid item detected" — Organization, valid. Zero
  structured-data errors or warnings** on the page's JSON-LD.
- **Review-fix re-confirmed on a public URL:** the served markup emits
  `reviewedBy` + `dateModified` with no bare `review` property (verified
  in the fetched HTML the same day), and RRT reports no invalid
  Review-snippet item — the `672a07e` violation class is gone in URL
  mode, not just snippet mode.
- `Question`/`WebPage` parse but are not listed as detected items:
  standalone `Question` is not a rich-result-surfaced type. Consistent
  with the standing boundary — no rich-result eligibility is claimed.
- **Not exercised:** gated `FAQPage`/`HowTo`/`ItemList` emission — no public
  joyus.ai page carries FAQ/step/card sections (six candidate pages probed
  2026-07-17, none emit those types). The June FAQ observation remains
  snippet-mode-only. A public page with sample-style sections could extend
  parity/tool coverage, but it would not establish FAQ eligibility or display:
  Google limits FAQ rich appearances to qualifying authoritative government
  and health sites, and has deprecated HowTo rich results.

**Post-fix RRT eligibility re-confirmation: deferred to WS-D Phase 2 URL mode**
(maintainer decision, 2026-06-07). The sole invalid item's cause is structurally
eliminated and regression-guarded, and validator.schema.org is green post-fix;
the snippet-mode RRT re-submission is auth-walled for automation, so the
positive eligibility re-confirm rolls into the plan's already-scheduled Phase 2
URL-mode run against the WS-E public demo. Per the honest-claims rule, the
observed pre-fix findings are recorded as above and no post-fix eligibility
result is *claimed* until re-observed in Phase 2.

> **Headless note:** code-mode RRT submission requires a logged-in Google
> session. Anonymous headless and `--profile Default` (which did not carry the
> session — page showed "Sign in") both hit Google's "Log in and try again"
> wall on TEST CODE. validator.schema.org (POST endpoint) remains the reliable
> headless schema gate; RRT eligibility is a URL-mode/authenticated concern.

## WS-F — JSON:API re-proof, sitemap, a11y (2026-06-07)

Run on the reval workbench (`geostarter-reval-20260529-171053`) against the
current recipe (post WS-B markup + the simple_sitemap addition below).

### JSON:API access re-proof (Track-3 gate 6) — PASS

The last published-200/draft-403 proof predated every surface beta added
(Canvas pages, the new paragraph samples, the markup layer). Re-run anonymously
with runtime draft probes (4 draft nodes via `tools/create-jsonapi-access-probes.php`,
plus a draft `canvas_page` and a `section_faq` paragraph attached to an
unpublished parent; all probes deleted after).

| Check | Expected | Actual |
| --- | --- | --- |
| Published node detail — service/answer/article/evidence_source | `200` | `200` (4/4) |
| Draft node detail — all four types | `403` | `403` (4/4) |
| Draft node absent from anonymous collection `data[]` | yes | yes (4/4) |
| Published `canvas_page` detail | `200` | `200` |
| Draft `canvas_page` detail | `403` | `403` |
| Draft `canvas_page` absent from collection `data[]` | yes | yes |
| Paragraph of an **unpublished** parent absent from `paragraph/section_faq` `data[]` | yes | yes |
| Paragraph of a **published** parent present (positive contrast) | yes | yes |

Nuance worth recording: Drupal JSON:API withholds inaccessible items via
`meta.omitted` (disclosing *that* items exist + their self-URLs, never their
content) rather than silently dropping them — the secure, by-design pattern. A
naive whole-body substring check false-flags this; the real assertion is
membership in `data[].id`, which excludes every draft.

> The matrix was executed before `simple_sitemap` was added to the recipe.
> `simple_sitemap` touches only sitemap generation — it does not alter node,
> canvas_page, or paragraph entity access — so the result stands for the final
> recipe. Stated explicitly rather than left to inference.

### XML sitemap (`simple_sitemap`) — PASS (config-complete; populates on cron)

`drupal_cms_seo_basic` (this Drupal CMS version) ships pathauto/redirect/
easy_breadcrumb but **no XML sitemap module**. Added `simple_sitemap` to the
recipe (on-thesis: answer engines can only cite what they can discover) with
per-bundle index config for the four canonical node types + `canvas_page`
(`config/simple_sitemap.bundle_settings.default.*`, priority 0.5, weekly).

Fresh `site:install` → generate (`drush simple-sitemap:generate`) →
`/sitemap.xml` **200, 26 `<loc>` entries**: all four content types
(service/answer/article/evidence_source), all three aliased Canvas pages
(homepage, topic hub, campaign), front page; the unpublished Privacy page is
excluded. JSON-LD probe re-run **23/23** (emission unaffected by the addition).

- **Recipe-completeness finding:** a recipe `site:install` imports a module's
  *simple* config from `config/install/` but skips its config-*entities* — the
  `default` sitemap variant + `default_hreflang` type never get created during
  the install batch (they do under interactive `drush en`). Fix: the recipe
  ships those four entities verbatim in `config/`
  (`simple_sitemap.sitemap.default`, `…type.default_hreflang`, the index pair);
  the recipe's config-import phase runs after module install with entity types
  available. Verified on a fresh install: entities present, no collision.
- **Cron caveat (honest DoD):** on a truly fresh install `/sitemap.xml` 404s
  until the first `automated_cron` run (Drupal CMS ships it) or a manual
  generate — recipes are config-only and cannot generate. The proof above is
  "config correct + on-demand generate → full coverage," not "live at install."

### Accessibility spot-check — PASS (no failures to fix or ticket)

Keyboard-only walks (agent-browser, real Tab presses) on the homepage and the
flagship Service page (the page carrying the WS-B section markup):

- **Skip-to-main-content** link is the first focusable element on both.
- **Visible focus indicator** (1px outline) on every interactive element at
  every tab stop; focus returns to the document after the last element — **no
  trap**. Logical focus order on both pages.
- The WS-B additions are all reachable with visible focus: the CTA button-link,
  the contact `mailto`. The open `<dl>` FAQ and plain-text phone correctly add
  no spurious tab stops (no hidden disclosure widget; no invented `tel:` link).
  The markup ships **zero JS and zero custom interactive widgets** — there is no
  focus-management surface to get wrong.

Contrast (WCAG 2.1) of every color pair the WS-B CSS ships — all **AA (≥4.5)**:

| Pair | Ratio |
| --- | ---: |
| Alert info heading `#1d4ed8` / `#eff6ff` | 6.16 |
| Alert success heading `#15803d` / `#f0fdf4` | 4.79 |
| Alert warning heading `#a16207` / `#fefce8` | 4.76 |
| Alert danger heading `#b91c1c` / `#fef2f2` | 5.91 |
| Alert body `#1f2937` / `#fefce8` | 14.19 |
| CTA button text `#ffffff` / `#1d4ed8` | 6.70 |

Not covered: the editorial dashboard (`/admin/content/geo`) is admin-gated and
rendered by core Views + the admin theme with no custom project markup —
keyboard behavior is inherited from core and not spot-checked here. Mercury's
own base-theme WCAG conformance is the theme's responsibility, not a
recipe-level gate.

## Released-Artifact Install Proof — WS-E Precondition (2026-06-07)

First install ever built the way a real user gets the packages, instead of
rsyncing the local checkout: fresh DDEV project (`geostarter-beta1-proof`),
`composer create-project drupal/cms` (template-era `drupal_cms_*` 2.1.3,
core 11.3.11, default `minimum-stability: stable` + `prefer-stable`), then
the recipe's dependency set required from packages.drupal.org —
`drupal/geo_starter_jsonld 1.0.0-beta1` via a root `^1.0@beta` constraint
(plain `^1.0` empirically refused: "does not match your minimum-stability"),
canvas 1.5.0, mercury 1.0.5, paragraphs 1.20.0, entity_reference_revisions
1.14.0, simple_sitemap 4.2.3, office_hours 1.29.0, and the four
`drupal_cms_*` recipes at 2.1.3 (a bare `drupal/cms` project does NOT carry
them — they are install-time selections; the manual path must require them).
The recipe itself was placed in `recipes/` from the repo: **site templates
are not served by the packages.drupal.org composer facade** (control:
`drupal/haven` 404s identically); the documented install path is the
Drupal CMS installer flow.

**Three ship-blocking defects found, each masking the next** (none had ever
been visible because every prior install rsynced a tree whose directory
order happened to dodge them):

1. **Default-content dependency cycle** — service `41…0001` →
   (`field_sections`, ERR) → card-grid ¶`46…0031` → (`field_section_cards`)
   → answers `42…0001/0002` → (`field_related_services`) → the same
   service. Core's `DefaultContent\Importer` has no cycle detection and
   passes unresolved dependencies to `setValue()` as NULL
   (`Importer.php:318`): with a cycle, **every** import order silently
   drops at least one reference, and when the broken edge is an
   entity_reference_revisions field the install crashes fatally
   (`EntityReferenceRevisionsItem::onChange()` calls `getRevisionId()` on
   NULL — ERR 1.14, line 230). The previously "green" acceptance installs
   were importing with 1 of 2 card references silently missing. Fixed in
   `ebdfc26` (cards retargeted to cycle-free answers); guarded by
   `tools/content-graph-lint.py` (`2c8f1bc`) which enforces depends
   completeness + acyclicity — run it before any release.
2. **Six of nine `canvas.component.*` configs were never exported** to
   `config/` (WS-A shipped only the chrome set: footer/navbar/text). Under
   the 2.1.3-era installer stack, canvas's component-config auto-generation
   runs after recipe content import — and skips `cta`/`section`/
   `hero-billboard` for mercury 1.0.5 entirely — so canvas_page import
   failed validation ("The 'canvas.component.sdc.mercury.section' config
   does not exist"). Fixed in `596a0d5`: all nine components the trees use
   now ship as recipe config (the byte/haven site-template pattern; byte
   ships 41 such files).
3. **Mercury 1.0.5 added a required `overlay_opacity` prop to `cta`.**
   Canvas validates tree items against BOTH the shipped component config
   and the live SDC schema, and discovery does not refresh imported
   configs before content import. Fixed in `596a0d5`: the prop is defined
   in the shipped cta config (default `20%` per the SDC) and set (`0%`,
   visually inert without a background image) on all four CTA tree items;
   `drupal/mercury` floor raised to `^1.0.5`. **Maintainer rule:** when
   the mercury floor moves, re-export the shipped component configs and
   re-validate the trees.

**Final matrix (all fixes applied, canvas 1.5.0 + mercury 1.0.5):**

| Check | Result |
|---|---|
| `drush site:install recipes/geo_starter` | exit 0, zero error lines |
| Entities | 22 nodes (21 recipe + privacy page), 12/12 paragraphs, 4/4 canvas_pages |
| Card-grid ¶`46…0031` references | 2/2 (silent-drop class eliminated) |
| JSON-LD probe (`tools/jsonld-probe.php`) | 23/23 |
| `/` | 200, `path-frontpage`, renders C-01 |
| Service page | one `application/ld+json` block; `Service` + `FAQPage` present |

The fixes postdate the pushed-but-unreleased `1.0.0-beta1` tag; they ship
as `1.0.0-beta2` (release node held until WS-D Phase 2 runs against the
public demo). Module `geo_starter_jsonld 1.0.0-beta1` was released on
drupal.org earlier the same day and is unaffected.

## Local Helper Scripts

The helper scripts are not part of Drupal runtime behavior and are **not run by the recipe
install**.

- `tools/quickstart.sh` — operator convenience: wraps the verified install
  path (`docs/INSTALL.md`) into one command. It changes nothing about the
  install sequence itself; SQLite default is for local trials only (the
  acceptance proofs ran on MariaDB under DDEV).

  **Live end-to-end run (2026-06-10, pre-`1.0.1`):** `quickstart.sh
  <dir> 1.0.0` on macOS host PHP 8.5.5 / Composer 2.9.7, SQLite default
  path, real network. `composer create-project drupal/cms` (2.1.3, core
  11.3.11, canvas 1.5.1), the 11-package root `require` set, and the
  drupalcode tag clone all resolved; `drush site:install` completed
  (`Installation complete`); cron ran; one-time login link issued; demo
  content probe on the installed site returned 4 Services / 8 Answers /
  3 Articles / 6 Evidence Sources / 4 Canvas pages. The first run attempt
  **failed real**: the stock 128M PHP CLI `memory_limit` OOMs during the
  Canvas module install step — fixed by running drush through its PHP
  front controller (`vendor/drush/drush/drush.php`) at `PHP_MEMORY_LIMIT`
  (default 512M). (`php vendor/bin/drush` is wrong — that file is a shell
  proxy, and PHP prints it instead of executing drush, exiting 0: a false
  green.) The run used the `1.0.0` recipe tag; `config/` and `content/`
  are identical in `1.0.1`, so the result carries.
- `tools/content-graph-lint.py` — dev lint: depends-completeness + acyclicity
  of `content/`. Run before any release.

The two PHP scripts below are development-only generators, kept so the demo
content can be regenerated:

- `tools/create-alpha-sample-content.php`
- `tools/create-jsonapi-access-probes.php`

> **Destructive — do not run on a fresh install.** The recipe already imports the demo
> content from `content/`. `create-alpha-sample-content.php` calls `deleteExistingNodes()`
> on the Service, Answer, Article, and Evidence Source bundles and re-creates them, which
> collides with the bundled content. Run these only against a site where that content is
> absent (for example, when regenerating `content/` for export).

```bash
drush php:script /path/to/tools/create-alpha-sample-content.php
drush php:script /path/to/tools/create-jsonapi-access-probes.php
```

## Not Proven Yet

- A GEO-specific design system (the WS-B semantic-template pass for the ten
  section bundles is done and assertion-gated; the node field-stack above the
  sections and a full visual design pass remain — see `docs/LIMITATIONS.md`)
- Public URL-mode parity/tool coverage for a page that emits the gated
  `FAQPage`/`HowTo` output. The URL-mode run happened 2026-07-17 against
  joyus.ai (clean parse, Organization valid, no invalid Review — see WS-D
  above), but no public page there emits those types. This is not a
  rich-result eligibility gate: Google limits FAQ rich appearances to
  qualifying authoritative government and health sites and has deprecated
  HowTo rich results.
- Full accessibility release gate (the WS-F spot-check passed on the homepage
  and Service page — keyboard walk, skip-link, focus, WCAG AA contrast on
  WS-B CSS pairs; the admin dashboard keyboard pass and Mercury's own full
  WCAG conformance remain)
- Responsive, performance, and cache release gates
- Manual editor UI/reorder proof for Paragraph sections
- Source-CMS import automation or migration execution
- Marketplace submission readiness

Internal site search is **not shipped** (deferred by decision, WS-F
2026-06-07 — see `docs/LIMITATIONS.md`), so it is out of validation scope.

*(Removed 2026-06-05 as now proven: rendered JSON-LD/schema output —
validated externally above; component-composed Canvas pages — C-01..C-04
shipped and fresh-install gated. Removed 2026-06-09 as now proven: sitemap
behavior — WS-F, config + generate → 26 URLs, drafts excluded.)*
