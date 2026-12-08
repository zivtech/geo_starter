# GEO Starter 1.3.0 Improvement Plan

**Date:** 2026-12-07 (Revised after CP-0 multi-critic review)
**Target repository:** `drupal/geo_starter` (starting from stable `1.2.0`, commit `06b1a1b`)
**Companion repository boundary:** `drupal/geo_starter_jsonld` (`^1.2` / optional `1.3` follow-ups explicitly flagged as out-of-repo)
**Status:** CP-0 revised — ready to execute T1.1 + T1.2, followed by Phase 0 live baseline check.

---

## Meta-Plan Routing

> **Engine substitution disclosure (per `meta-plan` lane policy):** The skill registry stamps `engine: claude` for planner and critic lanes. Both the planning pass and CP-0 multi-critic review executed on **Gemini** (Antigravity) rather than Claude — an explicit engine substitution. No lane's benchmark evidence covers an engine the policy does not name.

**Request analysis:** Align `drupal/geo_starter` with post-July 2026 primary-source AI-search and agent-usability standards, close verified CI/graph/contract/documentation defects, and preserve the 1.x additive-only stability contract and lean Drupal CMS site-template boundaries.

**Selected planners (in dependency order):**
1. `ai-optimization-planner` — grounds post-July 2026 three-axis GEO/AEO updates against primary-source multi-engine guidance (Axis A citation, Axis B agent usability, Axis C access policy coherence) without overclaiming.
2. `drupal-recipe-planner` — governs the Drupal CMS `type: Site` recipe architecture, 1.x additive-only stability contract, `recipe.yml` config actions, `content/` dependency graph and sample content, agent introspection surface, and companion-module packaging boundary.
3. `test-planner` — designs the risk-based verification strategy: `.gitlab-ci.yml` gate parity, draft-contract schema/parser split testing, content-graph Invariant 4 regression tests, and live released-artifact install + Agentic Browsing gates.

**Companion critics (CP-0 completed; re-invoked at CP-1 through CP-4):**
- `ai-optimization-critic` — reviews Axis A/B/C framing, primary-source attributions, `llms.txt`/schema claims, and overclaim boundaries.
- `drupal-critic` — reviews `recipe.yml` actions, PHP draft-contract/importer code, `.gitattributes` packaging, and recipe-vs-module boundaries.
- `qa-critic` — reviews CI parity, contract parity + raw-bytes parser tests, graph lint tests, and deferral discipline.
- `proposal-critic` — pressure-tests phase sequencing, release-cut coupling, risk assumptions, and Marketplace-blocker separation.

**Multi-critic review handoff note:** Multi-critic reviews run as parallel independent specialist subagents with main-session deduplication and adversarial codebase verification.

---

## Improvement Summary (Primary-Source Standards & Repo Audit)

### 1. Post-July 2026 Public Primary-Source GEO & Agent-Usability Updates

| Public Primary Source | Finding | Decision for `geo_starter` |
| --- | --- | --- |
| Google Search Central (*AI features*, *Guide to optimizing for generative AI features*, *Control what you share*, *Favorites / Preferred Sources*, May–Dec 2026) | Indexing + snippet eligibility are the technical prerequisites; structured data and `llms.txt` are not required for Google AI Overviews. Google's **Search generative AI control** toggle (worldwide Aug 2026, defaults to Include) is distinct from `Google-Extended`. Search Console Generative AI Performance reports clicks, impressions, and average CTR (with aggregated query groups in Insights). | **Adopt (WS-3):** Update `README.md`, `docs/SCHEMA_MAP.md`, `docs/LIMITATIONS.md`, `docs/PROJECT_PAGE_DRAFT.md`, and `docs/AGENT_GUIDE.md`; ship vendor-neutral operator guide `docs/ACCESS_POLICY_AND_MEASUREMENT.md`. |
| Microsoft Bing Webmaster Tools (*AI Performance*, Feb 2026; *Webmaster Guidelines*, Sept 2026) | Explicit content-structure and discovery guidance for Bing/Copilot grounding and citations: clear headings, **HTML tables**, FAQ sections, cited data, freshness, entity consistency across text/media, crawlable internal links, and canonical URL consolidation. | **Adopt (WS-3, WS-4):** Attribute structured-data, tables, FAQ, and canonical consolidation accurately to Bing/Copilot grounding and machine inspection (never Google AIO lift); add a semantic HTML `<table>` to sample content. |
| Google `web.dev` (*Build agent-friendly websites*, Apr 2026), Lighthouse 13.3+ (`agentic-browsing`), OpenAI Atlas WAI-ARIA docs, `llmstxt.org` + Ahrefs Web Analytics study (May 2026) | **Axis B (Agent usability):** 4 Lighthouse Agentic Browsing audit groups (accessibility tree, WebMCP, `/llms.txt`, CLS; no composite score), semantic `<button>`/`<a>`, `<label for>`, no blocking cookie/modal overlays, server-rendered `<main>` extraction fidelity, WAI-ARIA. Resolves `/llms.txt`: Axis A neutral (Google ignores it; Ahrefs' study of 137,210 domains found ~38K hosted a file and 97% of those got zero requests), Axis B low-cost positive for knowledge/docs surfaces. | **Adopt (WS-3, WS-5):** Add Lighthouse 13.3+ Agentic Browsing (with explicit default-install pass/expected-`notApplicable` expectations) and `web.dev`/ARIA checks to acceptance docs; frame optional `geo_starter_jsonld_llms` honestly across Axis A vs Axis B. |
| Vendor crawler docs (OpenAI, Anthropic, Perplexity, Google, Apple, Meta, Amazon, Mistral), Cloudflare `Content-Signal` (`contentsignals.org`), IETF AIPREF | **Axis C (Access policy coherence):** Major vendors split **training**, **retrieval/search**, and **user-fetch** bots (`robots.txt` honored vs partial/ignored). `Content-Signal: search=yes` explicitly excludes AI summaries (`ai-input` governs RAG/grounding); WAF Managed Challenges silently contradict permissive `robots.txt`. | **Adopt (WS-3):** Document per-bot taxonomy, official bot IP allowlists, OpenAI's `Disallow` vs `noindex` behavior, `Content-Signal`, WAF coherence checks, visibility-vs-traffic caveats (Pew/Ahrefs CTR suppression + two-traffic-questions caveat), and qualitative staged-edit guardrails in `docs/ACCESS_POLICY_AND_MEASUREMENT.md`. |
| Editorial & web-content quality discipline + JSON Schema Draft 2020-12 cross-runtime contract engineering | Visitor-facing pages should speak to audience tasks (not narrate CMS/demo mechanics); trapped PDF tables/guides belong in native HTML alongside the source link; JSON Schema Draft 2020-12 treats `format` as annotation-only and has no nesting-depth keyword, requiring explicit PHP parse-boundary guards and tests. | **Adopt (WS-2, WS-3, WS-4):** Harden `tools/draft-article-contract.php` & `tools/import-draft-article.php`; document PDF-to-native-HTML pattern; rewrite meta-commentary in sample content into resident-facing copy; fix orphan sample articles. |

### 2. Independent `geo_starter` Audit Findings

| Area | Verified Defect / Gap | Priority |
| --- | --- | --- |
| `.gitlab-ci.yml` | **CI parity regression:** Claims parity with `.github/workflows/ci.yml`, but 1.2.0 added 5 gates (`tests/schema-contracts.py`, `tests/draft-article-contract.sh`, `openapi-spec-validator`, `tools/exported-doc-link-check.py`, `docs/api/*.yaml` YAML parse) ONLY to GitHub Actions — leaving canonical `drupalcode` unprotected. | **P0 (WS-1)** |
| `content/node/*.yml` & `tools/content-graph-lint.py` | **28 unresolved phantom `taxonomy_term` UUIDs** sit in `_meta.depends` on `main`; `content-graph-lint.py` lacks Invariant 4 (resolvability + `dep_type` agreement) and has zero automated negative-fixture regression tests. | **P0 (WS-1)** |
| `recipe.yml` | Does not explicitly pin `jsonapi.settings: read_only: true` in `config.actions`, despite `docs/api/openapi.yaml` and `docs/AGENT_GUIDE.md` declaring read-only JSON:API by contract. | **P1 (WS-1)** |
| `docs/AUTHORING_MODEL.md`, `README.md`, `AGENTS.md` | Prose implies all 10 section bundles attach to Service, Answer, and Article; actual `config/field.field.node.*.field_sections.yml` allows **8 on Service, 6 on Article, 2 on Answer**. | **P1 (WS-3)** |
| `content/node/43000000-*.yml` | All **3 sample `article` nodes** have **zero inbound internal links** anywhere in `content/` (real internal-link orphans), and sample copy contains CMS meta-commentary. | **P1 (WS-4)** |
| `.gitattributes` & `.gitignore` | `/.gitlab-ci.yml` is currently shipped inside `git archive` Composer tarballs (unlike `/.github` which is `export-ignore`d); `.claude/` is untracked and absent from `.gitignore` and `.gitattributes`. | **P1 (WS-1)** |
| `tools/import-draft-article.php` | Dry-run skips `$node->validate()` (moderation-transition mismatch vs `--apply`), skips `content_format` actor access check, and lacks `try/finally` around `account_switcher`. | **P1 (WS-2)** |
| `docs/MIGRATION_MAP.md`, `docs/SESSION_HANDOFF.md`, `docs/RELEASE_CHECKLIST.md`, `docs/TECHNICAL_ACCEPTANCE_PLAN.md` | `MIGRATION_MAP.md` line 23 still marks SEO metadata "Deferred" despite `drupal_cms_seo_basic`; `SESSION_HANDOFF.md` is stale at post-1.1.0; `RELEASE_CHECKLIST.md` line 325 has a stale unchecked `llms.txt` box; `TECHNICAL_ACCEPTANCE_PLAN.md` header is at `1.0.0`. | **P2 (WS-1, WS-3, WS-5)** |
| Marketplace / Companion Track | Node field-stack provenance footer (`geo_starter_jsonld_markup`), `geo_starter_jsonld_llms` header/regex test, Canvas/Mercury minor-cap review, full WCAG 2.2 AA + perf + responsive evidence, and manual Paragraph UI reorder proof remain open Marketplace blockers. | **Phase 2 Track** |

### 3. Explicitly Declined (Recorded So They Are Not Re-Imported)

- **No base-recipe bloat:** No required `llms.txt` enablement, no MCP server/OAuth, no WebMCP JS polyfill, no AI provider, no turnkey migration importer in `recipe.yml`.
- **No 1.x breaking changes:** No field deletions/retypes, no `@id` scheme changes, no new required node fields, no `hook_update_N` promises, and no breaking change to `body.summary: ""` under `artifactVersion: "1.0.0"`.
- **No unverified GEO vendor claims:** No composite GEO/AEO scores, no +40% lift figures, no fan-out coverage as a scored citation lever, no claiming JSON-LD causes Google AIO lift, and no claiming author bylines drive AI citation.

---

# Part I — AI Optimization Plan (`ai-optimization-planner` Contract)

> **Evidence posture (2026-09+):** Grounded in primary-source multi-engine guidance. E-E-A-T is treated as editorial/site hygiene and query fan-out as topical completeness — neither is claimed as a proven citation lever. Schema.org is attributed to Bing/Copilot grounding, rich-result validation, and machine inspection, not Google AI Overview lift. No citations, rankings, traffic, or ROI are promised.

## Feature Overview

Upgrade `geo_starter` 1.2.0 → 1.3.0 into a primary-source-aligned **three-axis GEO and agent-readiness foundation**:
1. **Axis A (AI search citation readiness):** Honest multi-engine documentation, Bing/Copilot-aligned semantic structure (headings, native HTML `<table>`, open `<dl>` FAQ, `<ol>` steps, cited sources, canonical/sitemap hygiene), orphan-article remediation, and visibility-vs-traffic / staged-edit operational guardrails.
2. **Axis B (Agent usability):** Server-rendered semantic HTML (`<main>` landmark), verified accessibility tree, WAI-ARIA on interactive controls, cookie-overlay/CLS verification, Lighthouse 13.3+ Agentic Browsing acceptance checks, and honest positioning of optional `/llms.txt` (`geo_starter_jsonld_llms`).
3. **Axis C (Access policy coherence):** Operator runbook (`docs/ACCESS_POLICY_AND_MEASUREMENT.md`) for deliberate per-bot `robots.txt` policies (training vs retrieval vs user-fetch), official bot IP allowlists, Cloudflare `Content-Signal` and WAF coherence verification, Google's Search generative AI control toggle, and Search Console / Bing AI Performance measurement.

## Tooling Survey

| Tool / Surface | Status in Workspace | Usage in This Plan | Impact If Unavailable |
| --- | --- | --- | --- |
| Local PHP 8.x + Python 3 + `composer` + `git` | Available | Runs `content-graph-lint.py`, `test-content-graph-lint.py`, `mcp-residue-check.py`, `exported-doc-link-check.py`, `schema-contracts.py`, `draft-article-contract.sh`, `generate-content-model-schema.php --check`. | Hard CI gate failure (blocks PR/release). |
| DDEV / fresh Drupal CMS install | Required at **Phase 0** and **WS-5** | Verifies Canvas component hashes (A-4), dumps `filter.format.content_format` (A-2), runs `tools/quickstart.sh`, 23/23 JSON-LD probe, JSON:API access + `POST` 405 checks, `/sitemap.xml`, rendered `<table>` + `<time datetime>`. | Blocks WS-4 finalization (Phase 0) and 1.3.0 release sign-off (WS-5). |
| Lighthouse 13.3+ CLI (Chrome 150+) & Playwright/axe-core | External local runner at WS-5 | Runs `agentic-browsing` (4 boolean audits) and axe-core WCAG 2.2 AA / keyboard checks on 5 stratified sample pages. | Fallback defined in AC #5: if Chrome 150+ / Lighthouse 13.3+ is unavailable on the release host, run Playwright + axe-core + CLS measurement and record Lighthouse Agentic Browsing as *unrun* (never claimed passed). |
| Google Search Console / Bing Webmaster / Cloudflare WAF | Site-operator runtime (not recipe-time) | Documented in `docs/ACCESS_POLICY_AND_MEASUREMENT.md` as post-deploy operator controls. | N/A for recipe CI; documented as operator responsibility. |
| Hosted Schema.org Validator / offline `schema-domain-check.py` | External / companion repo (`geo_starter_jsonld`) | Validates emitted `@graph` on all 4 node types during WS-5 release proof. | Offline vocabulary check covers domain correctness if hosted tool is rate-limited. |

## RAG Retrievability Report

| Check | Current `geo_starter` 1.2.0 State | Target 1.3.0 State |
| --- | --- | --- |
| Indexing & canonicals | `drupal_cms_seo_basic` + `simple_sitemap` index 4 node types + Canvas pages (26 URLs post-cron). `MIGRATION_MAP.md` erroneously still says SEO metadata is "Deferred". | Accurate docs across `MIGRATION_MAP.md`, `SCHEMA_MAP.md`, and `ACCESS_POLICY_AND_MEASUREMENT.md` (attributing canonical consolidation for AI grounding to Bing/Copilot; inference only for Google); verified canonicals & `lastmod` in install proof. |
| Snippet eligibility & AI controls | No accidental `noindex`/`nosnippet` shipped; zero operator docs on `data-nosnippet`, `X-Robots-Tag`, `Google-Extended` vs Google's Search generative AI control toggle. | Operator matrix in `docs/ACCESS_POLICY_AND_MEASUREMENT.md` separating indexing, presentation (`nosnippet`), training opt-out (`Google-Extended`), and Google AI inclusion toggle, plus OpenAI's `Disallow` vs `noindex` rule. |
| Crawler & WAF coherence (Axis C) | `LIMITATIONS.md` notes absence of a crawler control plane; no operator playbook exists. | Full per-bot taxonomy (training / retrieval / user-fetch), official IP allowlist references, `Content-Signal` (`search=yes` excludes AI summaries; `ai-input` governs RAG), and WAF coherence test procedure in `docs/ACCESS_POLICY_AND_MEASUREMENT.md`. |
| Internal-link findability | All **3 sample `article` nodes** have zero inbound internal links (orphans); 6 `evidence_source` nodes are structurally terminal citation endpoints (leaves by design). | Add natural inbound links to all 3 sample `article` nodes (from Canvas hub/migration pages or `section_card_grid`, never mutual entity refs); preserve sitemap-vs-internal-link OR framing and exempt `evidence_source` from outbound-leaf checks. |

## E-E-A-T Signal Matrix

> **Evidence Caveat:** Treated strictly as **editorial governance and site hygiene**, never as a verified AI-citation ranking lever (neither Google's May 2026 gen-AI guide nor Bing's Webmaster Guidelines tie author bylines to AI citations).

| Dimension | Current 1.2.0 State | Rating | Planned 1.3.0 Improvement |
| --- | --- | --- | --- |
| Experience / audience voice | Sample copy across nodes, paragraphs, Canvas cards, and `evidence_source.field_credibility_note` narrates demo/CMS mechanics. | **PARTIAL** | Rewrite sample visitor copy to speak directly to residents' tasks (WS-4), keeping Article 1 aligned with its shipped relationship diagram and isolating demo disclosure to docs/site notice. |
| Expertise / authorship hygiene | Distinct `field_author_name` and `field_reviewed_by_name` fields; draft contract allows blank/whitespace strings. | **STRONG** | Reject empty/whitespace-only `field_author_name` and `field_reviewed_by_name` (and reject whitespace-only non-empty `body.summary`, keeping `body.summary: ""` valid under `1.0.0`) in WS-2. |
| Authoritativeness / citations | Dedicated `evidence_source` content type with cross-page `@id` citations and visible links. | **STRONG** | Add native HTML table + Evidence Source citation example (WS-4) and document PDF un-trapping pattern (WS-3). |
| Trustworthiness / freshness | Visible `field_reviewed_date` and `field_publication_date` rendered via `datetime_default`; raw classless field stack above sections. | **PARTIAL** | Confirm `<time datetime="YYYY-MM-DD...">` output in install proof (WS-5); track grouped provenance footer in Companion/Marketplace Phase 2. |

## Query Fan-Out Coverage Matrix

> **Evidence Caveat:** Query fan-out coverage is scoped as **topical completeness for human readers and multi-turn questions**, NOT as a scored AI-citation lever (C-SEO Bench found conversational-SEO tactics generally yield no gain, and Google warns against scaled query-variant pages).

| Sample Topic Cluster | Existing Coverage in `content/` | Gap / Action |
| --- | --- | --- |
| Emergency food & utility assistance | 1 Service + 4 Answers + FAQ section + Step List + Contact Panel + Evidence Sources | Add one semantic HTML `<table>` (using exact `content_format`-permitted elements verified in Phase 0) on a Service or companion Article so structured comparison facts are natively parseable without creating thin variant pages (WS-4). |
| Permits, community programs, water bill help, governance articles | 3 Services + 4 Answers + 3 orphan Articles + 4 Canvas pages | Link all 3 orphan `article` nodes from natural hubs/sections; verify non-`evidence_source` published nodes have crawlable outbound `<main>` links; remove CMS meta-speak (WS-4). |

## Semantic HTML Signal Map

| Surface | Current 1.2.0 HTML | Gap | Planned Action |
| --- | --- | --- | --- |
| 10 Paragraph section bundles | Semantic templates via `geo_starter_jsonld_markup` (`h2`/`h3`, `<dl>`, `<ol>`, `<address>`, alert/CTA/media-text/card-grid). | Exact per-type availability (8/6/2) undocumented in `AUTHORING_MODEL.md`. | Document 8/6/2 matrix in `AUTHORING_MODEL.md` & align `README.md`/`AGENTS.md` (WS-3). |
| Tabular data (`<table>`) | Zero `<table>` elements in sample content; `content_format` allowed table attributes unverified. | Missing Bing/Copilot table signal & native-HTML document-matrix pattern. | Dump `filter.format.content_format` in **Phase 0**, author one semantic table strictly within allowed tags/attributes in WS-4, and assert rendered DOM in WS-5. |
| Node field stack (above sections) | Core classless field templates; dates render via `datetime_default`. | Visual hierarchy & grouped provenance band absent (Marketplace Blocker #1). | Scoped cleanly to Companion/Marketplace Phase 2 (`geo_starter_jsonld_markup` node templates). |
| Interactive controls, landmarks & overlays | Mercury base theme + Canvas SDCs + `drupal_cms_privacy_basic`; skip-link spot-check passed on 2 pages. | `<main>`/SSR extraction fidelity, WAI-ARIA on Mercury controls, `drupal_cms_privacy_basic` cookie-overlay/CLS impact, and stratified axe-core baseline unverified. | Verify all 4 in T5.1/T5.2 across the 5 stratified sample pages (WS-5). |
| Schema.org JSON-LD | Parity-correct `@graph` on all 4 node types + gated `FAQPage`/`HowTo`/`ItemList` via `geo_starter_jsonld`. | Docs need clearer Google vs Bing/agent attribution (Ahrefs no-lift on Google AIO). | Calibrate claims in `README.md`, `SCHEMA_MAP.md`, and `PROJECT_PAGE_DRAFT.md` (WS-3). |

## Agentic Channel Readiness

**Assessment:** `N/A: non-transactional content` for commerce channels (Merchant Center, UCP, Agentic Commerce Protocol) — GEO Starter is a general public-service/editorial Drupal CMS site template, not a commerce or booking platform.

For **non-transactional agentic browsing (Axis B)**:
- **WebMCP (`navigator.modelContext.registerTool`):** Informational boolean only (W3C draft, Chrome origin trial); explicitly NOT shipped in 1.3.0, documented in prose only (never in machine surfaces — see `mcp-residue-check.py`) as an optional custom-module frontier for sites with interactive forms/locators.
- **`Accept: text/markdown` / `.md` twins:** Explicitly NOT shipped in 1.3.0; recorded as an optional custom-module frontier for documentation-heavy sites.
- **`/llms.txt`:** Optional via companion `geo_starter_jsonld_llms` submodule (never required in `recipe.yml`). Reframed accurately as Axis A neutral (ignored by Google Search; Ahrefs found 97% of 137K domains' files got zero requests) and Axis B low-cost positive for documentation/knowledge surfaces and Lighthouse 13.3+ Agentic Browsing checks.
- **Programmatic read surfaces:** Read-only core JSON:API (explicitly pinned `read_only: true` in WS-1) + versioned `docs/api/content-model.schema.json` + `docs/api/openapi.yaml` + narrow local draft-only Article CLI (hardened in WS-2).

---

# Part II — Drupal Recipe Architecture Plan (`drupal-recipe-planner` Contract)

## Recipe Scope

- **Capability:** Maintain and harden `drupal/geo_starter` as a lean, additive-only Drupal CMS `type: Site` recipe (`1.3.0`) for governed, source-backed GEO content.
- **Layering:** Layers directly on Drupal CMS (`composer create-project drupal/cms`), composing `core/recipes/*` and `drupal_cms_*` rather than duplicating them.
- **Stability contract (1.x frozen):** Fresh install only (no `hook_update_N`); additive-only content model (zero field deletions, zero field-type/storage changes, zero `@id` changes); sample content in `content/` is exempt from freeze; breaking changes force `2.0.0`.
- **Distribution target:** Drupal.org Community project (`drupal/geo_starter`, `drupal-recipe`), installable at the default `stable` Composer minimum-stability floor via `tools/quickstart.sh` or manual git-tag placement.
- **Out of scope for 1.3.0:** New node types or required fields, turnkey source-CMS importer automation, AI providers/MCP/OAuth in base recipe, Canvas+Paragraphs free mixing, and Marketplace submission (Phase 2).

## Recipe Overview

`geo_starter` 1.3.0 retains its exact package shape (`composer.json` type `drupal-recipe`, `recipe.yml` type `Site`) and zero-PHP-in-recipe rule. Every 1.3.0 change fits into one of four clean layers:
1. **Declarative recipe & packaging hardening** (`recipe.yml` `jsonapi.settings: read_only: true`, `.gitattributes`/`.gitignore` hygiene, plus Canvas component hash refresh *only if* Phase 0 shows core drift under A-4).
2. **Sample content & graph integrity** (28 phantom `_meta.depends` removed, audience-first copy, semantic HTML table, inbound links to the 3 orphan articles).
3. **Agent/developer tooling & CI parity** (`.gitlab-ci.yml` full 9-gate parity with `php-cli` in the Python job, `content-graph-lint.py` Invariant 4 + unit tests, `draft-article-contract.php` / `import-draft-article.php` hardening + split schema-parity & raw-bytes parser tests).
4. **Primary-source three-axis documentation** (`docs/ACCESS_POLICY_AND_MEASUREMENT.md`, updated `README.md`, `AUTHORING_MODEL.md`, `SCHEMA_MAP.md`, `MIGRATION_MAP.md`, `LIMITATIONS.md`, `AGENT_GUIDE.md`, `PROJECT_PAGE_DRAFT.md`, `TECHNICAL_ACCEPTANCE_PLAN.md`, `RELEASE_CHECKLIST.md`, `SESSION_HANDOFF.md`).

## Base Recipe Composition

Existing `recipes:` in `recipe.yml` are preserved unchanged — no reinvention of Drupal CMS base capabilities:

| Base Recipe | Role | Classification | Rationale |
| --- | --- | --- | --- |
| `core/recipes/administrator_role` | Admin role foundation | Functional requirement | Core RBAC baseline. |
| `core/recipes/core_recommended_maintenance` | Logging/cron maintenance | Functional requirement | Keeps automated cron (sitemap generation) working. |
| `core/recipes/core_recommended_performance` | Page/dynamic caching | Functional requirement | Essential for crawler and anonymous JSON:API performance. |
| `drupal_cms_admin_ui` | Editorial UI, Gin/dashboard, `content_format` | Functional requirement | Provides editor UX and text format without custom duplication (keep `content_format` owned upstream). |
| `drupal_cms_media` | Media types & Media Library | Functional requirement | Powers `section_media_text` and accessible image alt text. |
| `drupal_cms_privacy_basic` | Baseline privacy posture | Opinionated default | Drupal CMS site-template standard; verify overlay/CLS impact in WS-5. |
| `drupal_cms_seo_basic` | Metatag, canonicals, pathauto/redirect baseline | Functional requirement | Covers Axis A technical SEO fundamentals (`MIGRATION_MAP.md` updated to reflect this). |

*Not composed (deliberate deferrals):* `drupal_cms_search`, `drupal_cms_ai`, `drupal/mcp_server`.

## Module Set

No new Composer dependencies or modules are added in `geo_starter` 1.3.0 (`composer.json` stays 100% `stable`-floor, zero patches, zero exact pins):

| Group | Modules (`recipe.yml` `install:`) | Package Boundary |
| --- | --- | --- |
| Core content & governance | `node`, `field`, `text`, `datetime`, `link`, `options`, `taxonomy`, `content_moderation`, `workflows`, `views`, `path`, `path_alias`, `user`, `block`, `ckeditor5`, `editor`, `filter`, `file`, `image`, `media`, `media_library` | Drupal Core |
| Authoring lanes & theme | `canvas`, `mercury`, `paragraphs`, `entity_reference_revisions`, `office_hours` | Contrib Composer packages (Canvas/Mercury minors capped to validated range `>=1.4 <1.6`, `>=1.0.5 <1.1`) |
| Retrieval & discovery | `jsonapi`, `simple_sitemap` | Core + Contrib |
| Structured data & semantic markup | `geo_starter_jsonld`, `geo_starter_jsonld_markup` | **Separate companion Composer package (`drupal/geo_starter_jsonld:^1.2`)** — PHP never bundled in the recipe. |
| Optional companion submodule (NOT installed by recipe) | `geo_starter_jsonld_llms` | Opt-in Axis B `/llms.txt` experiment inside `drupal/geo_starter_jsonld`; never enabled by default. |

## Content Model (Executor Handoff)

**Zero content-model/schema mutations to entity types or fields in 1.3.0** — the 1.x content model remains frozen and `drupal-config-executor` is **not required** for 1.3.0 (`config/` changes are limited strictly to Canvas component-hash maintenance *only if* Phase 0 detects core drift under A-4).

The authoritative shipped model (verified against `config/` and `docs/api/content-model.schema.json` v1.1.0) that `docs/AUTHORING_MODEL.md` must document accurately:

- **Node types (4):** `service`, `answer`, `article`, `evidence_source` (all governed by `geo_starter_editorial`: `draft` → `needs_review` → `published` → `archived`).
- **Vocabularies (2):** `topic`, `audience`.
- **Paragraph section library (10 bundles total: 8 top-level + 2 child items):**
  - `service.field_sections` (8): `geo_starter_section`, `section_faq`, `section_step_list`, `section_card_grid`, `section_contact_panel`, `section_cta`, `section_alert`, `section_media_text`.
  - `article.field_sections` (6): `geo_starter_section`, `section_step_list`, `section_card_grid`, `section_cta`, `section_alert`, `section_media_text`.
  - `answer.field_sections` (2): `geo_starter_section`, `section_step_list`.
  - Child-only bundles (2): `section_faq_item` (under `section_faq`), `section_step_item` (under `section_step_list`).

## Sub-Recipe Decomposition

**Decision for 1.x: Keep monolithic `type: Site` recipe; defer sub-recipe splitting to 2.0.**
- **Rationale:** Within 1.x, `geo_starter` is a fresh-install Drupal CMS site template. Splitting into sub-recipes now would complicate `tools/quickstart.sh` and Drupal.org tarball packaging without solving a verified 1.x adoption bottleneck.
- **Reopen trigger (for 2.0):** Revisit decomposition when teams request applying only the GEO content model onto an existing non-Mercury Drupal CMS site without Canvas sample pages.

## Config Actions and Defaults

`recipe.yml` `config.actions` adds one targeted, non-breaking defense-in-depth action (verified: `jsonapi` is in `install:`, no conflicting `config/jsonapi.settings.yml` exists, and `simpleConfigUpdate` runs after composed recipes while preserving other keys):

| Config Target | Action | Value | Dotted-Key / Risk Note |
| --- | --- | --- | --- |
| `jsonapi.settings` | `simpleConfigUpdate` | `read_only: true` | **New in 1.3.0.** Explicitly enforces the read-only JSON:API contract declared in `docs/api/openapi.yaml` and `docs/AGENT_GUIDE.md`. |
| `system.theme` | `simpleConfigUpdate` | `default: mercury` | Unchanged. |
| `system.site` | `simpleConfigUpdate` | `page.front: /geo-starter` | Unchanged; retains dotted key so `page.403`/`page.404` are preserved. |
| `extra.recipe_installer_kit.finish_url` | Recipe metadata | `'/admin/dashboard/welcome'` | Unchanged. |

## Agent-Readiness Surface

Strengthening all four stages of the **install → inspect → modify → verify** loop:

1. **Install:** `tools/quickstart.sh` remains the sole supported one-command path (reading dependencies dynamically from the selected tag's `composer.json` and installing `AGENTS.md` from `docs/INSTALLED_PROJECT_AGENT_HANDOFF.md` only if absent).
2. **Inspect:** `docs/api/content-model.schema.json` (generated from `config/` via `tools/generate-content-model-schema.php`, drift-checked in both GitHub & GitLab CI) + `docs/api/openapi.yaml` (validated via `openapi-spec-validator` in both CIs) + accurate 8/6/2 section matrix in `docs/AUTHORING_MODEL.md`.
3. **Modify (Moderation-Gated Local Draft Lane):**
   - Local CLI only (`tools/validate-draft-article.php` + `tools/import-draft-article.php`), default dry-run, requires explicit `--actor-uid` with `create article content`, creates **one unpublished Draft revision only**, refuses existing UUIDs, never publishes/updates/archives/deletes, logs SHA-256 fingerprint of exact input bytes.
   - **1.3.0 hardening (WS-2):**
     - Cap `json_decode` depth in `geo_starter_read_draft_article()` to `32` with distinct error messages for `JSON_ERROR_DEPTH` and `JSON_ERROR_UTF16`.
     - Keep `body.summary: ""` valid under `artifactVersion: "1.0.0"` (matching Drupal's `text_with_summary` export convention) while rejecting whitespace-only non-empty strings (`^(?:|.*\S.*)$`), and require non-empty non-whitespace strings (`minLength: 1`, `pattern: "\\S"`) when optional `field_author_name` or `field_reviewed_by_name` is supplied.
     - Run `$node->validate()` and `FilterFormat::load('content_format')?->access('use', $actor)` *before* `if (!$apply)` in `tools/import-draft-article.php` (closing dry-run vs `--apply` drift), and wrap `account_switcher` in `try/finally`.
     - Document Draft 2020-12 `format` annotation limits and PHP parse-boundary guarantees (depth 32, RFC 8259 surrogate rejection, 256 KiB cap) in `docs/api/DRAFT_ARTICLE_CONTRACT.md`.
   - **Threat-model posture:** Execution remains local trusted-Drush CLI only; any future MCP/network write surface requires a dedicated `security-threat-model-planner` pass before adoption (`docs/OPTIONAL_MCP.md`).
4. **Verify:** JSON:API anonymous published-200 / draft-403(or 404) / `POST`-405 checks, 23/23 JSON-LD acceptance probe, `/sitemap.xml` check, plus Lighthouse 13.3+ Agentic Browsing and `web.dev`/ARIA/axe-core verification steps in `docs/TECHNICAL_ACCEPTANCE_PLAN.md` and `docs/RELEASE_CHECKLIST.md`.

## Assumption Register

| ID | Assumption | Evidence | Verification Method | Rating | Mitigation (if FRAGILE) |
| --- | --- | --- | --- | --- | --- |
| A-1 | `jsonapi.settings: read_only: true` applies cleanly via `simpleConfigUpdate` during `drush site:install` on Drupal CMS 2.1+. | `jsonapi` is in `install:`, no conflicting `config/jsonapi.settings.yml` exists; `simpleConfigUpdate` works for `system.theme`/`system.site`. | Phase 0 / WS-5 install proof: `drush config:get jsonapi.settings read_only` == `true` + `POST /jsonapi/node/article` → `405`. | **REASONABLE** | — |
| A-2 | `drupal_cms_admin_ui`'s `content_format` text format permits semantic HTML `<table>`, `<thead>`, `<tbody>`, `<caption>`, `<th scope>`, `<td>` without stripping them. | `content_format` is owned by `drupal_cms_admin_ui` (not in `geo_starter/config/`); `filter_html` often restricts attributes like `<th scope>` or `<caption>`. | **Phase 0 live smoke check** (*before* WS-4): dump `drush config:get filter.format.content_format`. | **FRAGILE** | Author the WS-4 sample table strictly within the verified `content_format` allowed subset; do NOT fork `filter.format.content_format.yml` into `config/`. |
| A-3 | Stripping all 28 unresolved `taxonomy_term` UUIDs from `content/node/*.yml` `_meta.depends` has zero effect on imported entity field references. | Verified: all 28 UUIDs are absent from `content/taxonomy_term/` and unused in `default:` field values. | `content-graph-lint.py` (with Invariant 4) + `test-content-graph-lint.py` + WS-5 fresh install proof. | **VERIFIED** | — |
| A-4 | Current `drupal/canvas:>=1.4 <1.6` and `drupal/mercury:>=1.0.5 <1.1` caps + `canvas.page_region.*` hashes (July 2026, core 11.4.4) still boot and render 200 on current Drupal CMS/core. | 5 months have elapsed since 1.2.0; core-era hash shifts previously caused 500s (`OutOfRangeException` in `assertVersionExists()`). | **Phase 0 live smoke check** (*before* WS-3/WS-4): clean `stable`-floor build + HTTP 200 on `/`, Service page, `/sitemap.xml`. | **FRAGILE** | **Release-Split Gate:** If A-4 is broken today, re-export drifted `config/canvas.*` pins immediately and cut a fast **`1.2.1` hotfix** (with T1.1–T1.4) before continuing `1.3.0`. |
| A-5 | Keeping `body.summary: ""` valid (rejecting only whitespace-only non-empty strings) while rejecting empty/whitespace-only `field_author_name` and `field_reviewed_by_name` stays compatible with `artifactVersion: "1.0.0"`. | Drupal `text_with_summary` exports `summary: ''`; `draft-article.valid.json` uses non-empty attribution strings; unused optional provenance keys should be omitted. | `tests/schema-contracts.py` + `tests/draft-article-contract.sh`; document explicitly in `DRAFT_ARTICLE_CONTRACT.md` and `CHANGELOG.md`. | **REASONABLE** | — |
| A-6 | Moving `/.gitlab-ci.yml` and `/.claude` into `.gitattributes` `export-ignore` does not break `exported-doc-link-check.py` or `mcp-residue-check.py`. | Verified: zero Markdown docs link to `.gitlab-ci.yml` or `.claude`. | Commit `.gitattributes` and run both checks against `git archive HEAD`. | **VERIFIED** | — |
| A-7 | GitLab CI (`drupalcode`) can run all 9 GitHub gates cleanly when `php-cli` is installed alongside `git` in the Debian `python:3.12-slim` container. | Verified: `tests/schema-contracts.py:56` spawns `php` and `tests/draft-article-contract.sh` uses `bash` + `php`; Debian `python:3.12-slim` includes `bash` and installs `php-cli` via `apt-get`. | Push T1.1 trial branch to `drupalcode` and confirm all jobs run and pass green. | **REASONABLE** | — |
| A-8 | Pre-1.2.0 parked branches (`wip/plans-005-009-*`, `wip/phantom-depends-reconciled`) cannot be merged into `main` without reverting 1.2.0 features. | Verified via `git diff` (3,000+ lines of 1.2.0 deletions). | Port T1.3/T1.4/T3.2 changes cleanly onto `main` by hand; **never** `git merge` those branches. | **VERIFIED** | — |

## Packaging and Scaffolding Strategy

- **Composer package:** `drupal/geo_starter` (`type: drupal-recipe`, GPL-2.0-or-later); companion `drupal/geo_starter_jsonld` (`^1.2`, separate Drupal.org project).
- **Committed vs export-ignored (`.gitattributes`):**
  - Export-ignored: `/.gitignore`, `/.github`, `/.gitlab-ci.yml` *(new)*, `/.ddev`, `/.claude` *(new)*, `/.DS_Store`, `/docs/plans`, `/docs/SESSION_HANDOFF.md`, `/docs/DEMO_RUNBOOK.md`.
  - Shipped in release tarball: `recipe.yml`, `composer.json`, `config/`, `content/`, `docs/` (including `docs/ACCESS_POLICY_AND_MEASUREMENT.md` and `docs/api/`), `tools/`, `tests/` (kept shipped because `docs/api/DRAFT_ARTICLE_CONTRACT.md` documents running `bash tests/draft-article-contract.sh`), `README.md`, `AGENTS.md`, `CHANGELOG.md`, `SECURITY.md`, `SUPPORT.md`, `LICENSE.md`, `screenshot.webp`.
- **12-File Release-Cut Flip Manifest (for `1.3.0`, executed in T5.2a):**
  1. `tools/generate-content-model-schema.php` (line 54 `$schemaId` → `1.3.0`)
  2. `docs/api/content-model.schema.json` (regenerated via `php tools/generate-content-model-schema.php`, never hand-edited; `version` stays `"1.1.0"`)
  3. `docs/api/draft-article.schema.json` (`$id` → `1.3.0`; `artifactVersion` stays `"1.0.0"`)
  4. `docs/api/DRAFT_ARTICLE_CONTRACT.md` (tag reference → `1.3.0`)
  5. `tools/quickstart.sh` (`TAG="${2:-1.3.0}"` + header comment)
  6. `README.md` (latest release + install tag)
  7. `AGENTS.md` (quickstart example tag + exported config count accuracy)
  8. `docs/INSTALL.md` (release tag commands)
  9. `docs/LIMITATIONS.md` (latest proof + Canvas pin era note)
  10. `docs/DEPENDENCIES.md` (verified date & version header)
  11. `docs/PROJECT_PAGE_DRAFT.md` (mirrors live Drupal.org page)
  12. `CHANGELOG.md` + `docs/DRUPAL_ORG_RELEASE_NOTES_1.3.0.md` + `docs/VALIDATION.md` + `docs/MARKETPLACE_SUBMISSION_PACKET.md` + `docs/TECHNICAL_ACCEPTANCE_PLAN.md`

---

# Part III — Risk-Based Verification Strategy (`test-planner` Contract)

## Scope Summary

Design the verification gates for `geo_starter` 1.3.0 across GitHub/GitLab CI parity, content-graph linter self-tests, split schema-parity vs raw-bytes draft-Article contract tests, Phase 0 live compatibility baseline, and the two-stage `1.3.0` released-artifact install + Agentic Browsing / axe-core proof.

## Existing Verification Surface

| Layer | Current Checks | Runner | Trust Posture |
| --- | --- | --- | --- |
| Manifest & YAML | `composer validate --strict`, Python `yaml.safe_load` over `config/`, `content/`, `recipe.yml`, `docs/api/*.yaml` | GitHub CI (all), GitLab CI (missing `docs/api/*.yaml`, fail-fast list comprehension) | **Trustworthy** on GitHub; **partial blind spot** on GitLab. |
| Content graph & archive hygiene | `tools/content-graph-lint.py` (Invariants 1–3), `tools/mcp-residue-check.py`, `tools/exported-doc-link-check.py` | GitHub CI (all 3), GitLab CI (missing `exported-doc-link-check.py`) | **Partial blind spot:** Invariant 4 missing (28 phantoms pass); no unit test for the linter itself; `exported-doc-link-check.py` reads `HEAD` only. |
| Schema & Draft Contract | `tests/schema-contracts.py`, `tests/draft-article-contract.sh`, `openapi-spec-validator`, `generate-content-model-schema.php --check` | GitHub CI (all 4), GitLab CI (only `schema-drift`) | **Major blind spot on canonical `drupalcode`**; `assert_draft_parity()` collapses PHP exit `1` and `2`; `draft-article-importer-contract.php` bypasses reader depth/byte caps. |
| Live Drupal install & parity | `tools/quickstart.sh`, `geo_starter_jsonld` 23/23 probe, JSON:API 200/403, `/sitemap.xml`, WS-B 21/21 checks | Manual release proof (`docs/RELEASE_CHECKLIST.md`) | **Trustworthy when run**, but coupled to Drupal core/Canvas era (last run 2026-07-21). |
| Accessibility, Agentic Browsing, Perf, Responsive | 2-page keyboard/AA spot-check (WS-F), per-bundle screenshots (WS-B) | Manual | **No full release gate yet** (explicitly disclosed in `LIMITATIONS.md`). |

## Risk Model

| Risk ID | Failure Mode ("Wrong in Production") | Severity | Cheapest Credible Test Layer |
| --- | --- | --- | --- |
| R-1 | Broken schema, broken draft importer, invalid OpenAPI, or dead doc link lands on canonical `drupalcode` without failing CI. | **High** | Static CI parity in `.gitlab-ci.yml` (`python:3.12-slim` + `php-cli` + `git`) mirroring `.github/workflows/ci.yml` 1:1. |
| R-2 | Orphaned/phantom UUIDs or wrong entity types accumulate in `content/` `_meta.depends`, or linter silently regresses. | **High** | `tools/content-graph-lint.py` Invariant 4 + `tests/test-content-graph-lint.py` negative-fixture suite in both CIs + fresh `site:install` proof. |
| R-3 | Composed recipe flips `jsonapi.settings: read_only` to `false`, exposing unintended write surface. | **High** | Live fresh-install config assertion (`drush config:get jsonapi.settings read_only` → `true`) + HTTP `POST /jsonapi/node/article` → `405 Method Not Allowed`. |
| R-4 | Deeply nested JSON (>32), escaped lone surrogates, oversized files (>256 KiB), or whitespace-only optional fields bypass PHP validation or diverge from JSON Schema. | **Medium** | Split tests: `tests/schema-contracts.py` (schema parity asserting exact `returncode == 1`) + raw-bytes parse-boundary suite in `tests/draft-article-importer-contract.php` (asserting exact exit `2` + depth/UTF-16 stderr). |
| R-5 | Sample HTML `<table>` stripped by `content_format`, orphan sample articles remain, or WS-4 breaks `geo_starter_jsonld` 23/23 probe or Article 1's diagram truthfulness. | **Medium** | Phase 0 `content_format` dump + static `tools/sample-content-audit.py` (reachability + targeted CMS-narration check) + WS-5 live DOM & 23/23 probe check. |
| R-6 | Canvas `page_region` version-hash pins break fresh install on Dec 2026 Drupal core (`OutOfRangeException`). | **High** | **Phase 0** clean `stable`-floor smoke build + WS-5 two-stage pre-tag/post-tag install proof. |
| R-7 | Rendered pages regress accessibility tree, CLS, cookie consent overlays, or baseline WCAG 2.2 AA on modified sample pages. | **Medium** | Live Playwright/axe-core + Lighthouse 13.3+ `agentic-browsing` sweep over 5 stratified sample pages (`/`, Service with `<table>`, Answer, Article, Evidence Source). |

## Coverage Architecture

| Layer | Owns | Explicitly Does NOT Own | Mapped Risks |
| --- | --- | --- | --- |
| **Static Lint & Contract CI (GitHub + GitLab)** | `composer validate`, multi-error YAML parse (incl. `docs/api/*.yaml`), `content-graph-lint.py` (Invariants 1–4) + `tests/test-content-graph-lint.py`, `mcp-residue-check.py`, `exported-doc-link-check.py`, `generate-content-model-schema.php --check`, `openapi-spec-validator`, `tests/schema-contracts.py` (schema parity, exit `1`), `tests/draft-article-contract.sh` (incl. raw-bytes reader tests, exit `2`), `tools/sample-content-audit.py`. | Live Drupal bootstrap, Canvas hash validation, rendered HTML/CSS, Lighthouse/a11y. | R-1, R-2, R-4, R-5 |
| **Phase 0 Live Baseline Smoke** | Early `stable`-floor install verifying Canvas pins (A-4) and dumping `filter.format.content_format` (A-2) before WS-3/WS-4 begin. | Final release sign-off. | R-5, R-6 |
| **WS-5 Two-Stage Release Proof** | Pre-tag `git archive` candidate proof + post-tag default `quickstart.sh` proof: `jsonapi.settings.read_only == true`, `POST /jsonapi/node/article` → `405`, JSON:API published-200/draft-403(or 404), 23/23 JSON-LD probe + offline schema.org domain check, `/sitemap.xml`, rendered `<table>` & `<time datetime>` DOM, live `import-draft-article.php` dry-run/apply/duplicate-refusal. | Per-PR database execution. | R-3, R-5, R-6 |
| **Live Browser / Agentic & Baseline A11y Gate** | 5 stratified sample pages: Lighthouse 13.3+ `agentic-browsing` (4 audits: `accessibility-tree`, `CLS`, `WebMCP`, `/llms.txt`), axe-core baseline scan (0 critical/serious violations), `drupal_cms_privacy_basic` overlay/CLS check, `<main>`/SSR extraction & Mercury WAI-ARIA spot-check. | Full site-wide + admin-dashboard WCAG 2.2 AA Marketplace sign-off (Phase 2); live AI-engine citation probing. | R-7 |

## Tool And Environment Strategy

- **CI (database-free):** In `.gitlab-ci.yml`, install `git` + `php-cli` in `python:3.12-slim` (Debian, includes `bash`) so `tests/schema-contracts.py`, `tests/draft-article-contract.sh`, `openapi-spec-validator`, `content-graph-lint.py`, `test-content-graph-lint.py`, `mcp-residue-check.py`, and `exported-doc-link-check.py` all run reliably in one runtime with both Python 3 and PHP CLI; keep `composer:2` for `composer validate --strict` and `schema-drift`. Pin/upper-bound Python validator majors if flake risk arises.
- **Contract tests:** Keep schema parity in `tests/schema-contracts.py` (asserting exact `returncode == 1` on invalid schema cases) and raw-bytes parse-boundary tests in `tests/draft-article-importer-contract.php` (temp raw-byte files asserting exact `exit 2` + depth/UTF-16/size stderr).
- **Live release proof:** Reuse `tools/quickstart.sh` + MariaDB/DDEV per `docs/RELEASE_CHECKLIST.md`, plus local Lighthouse 13.3+ CLI and Playwright/axe-core for R-7.

## Acceptance Criteria

Release `1.3.0` is "sufficiently tested" when ALL of the following pass:
1. Both GitHub Actions and GitLab CI (`drupalcode`) execute the identical gate suite (including `tests/test-content-graph-lint.py` and `tools/sample-content-audit.py`) and pass green on the release commit.
2. `tools/content-graph-lint.py` reports 0 violations across all 4 invariants (0 phantom depends, 0 `dep_type` mismatches, 0 duplicate UUIDs across all 49 entities), and `tests/test-content-graph-lint.py` passes all synthetic negative fixtures.
3. `tests/schema-contracts.py` passes all Python↔PHP schema-parity cases (`returncode == 1` on schema-invalid payloads, incl. `2026-02-30` on both date fields, empty/whitespace/`null` `field_author_name`/`field_reviewed_by_name`, whitespace-only `body.summary`, while accepting `body.summary: ""` and omitted optional fields), and `tests/draft-article-contract.sh` passes all raw-bytes reader boundary tests (`depth 32` exit `1` vs `depth 33` exit `2` + depth error, raw `\uD800` exit `2`, `262144` vs `262145` bytes).
4. Two-stage fresh `stable`-floor install proof (`git archive` candidate → post-tag default `quickstart.sh`) succeeds with:
   - `drush config:get jsonapi.settings read_only` == `true` AND HTTP `POST /jsonapi/node/article` returns `405`;
   - HTTP 200 on `/`, all 4 Canvas pages, all 4 node types, and `/sitemap.xml` (post-cron);
   - Rendered HTML contains the semantic `<table>` (matching every tag/attribute verified allowed by `content_format` in Phase 0) and `<time datetime="YYYY-MM-DD...">` on sample nodes;
   - `geo_starter_jsonld` acceptance probe passes 23/23 and offline schema.org domain check returns 0 errors/warnings;
   - Draft Article CLI passes dry-run (including `$node->validate()` and `content_format` access check), creates 1 unpublished Draft on `--apply`, refuses duplicate UUID, and anonymous JSON:API returns 403/404 for that Draft.
5. **Stratified Agentic Browsing & Baseline A11y Gate** on 5 sample pages (`/`, Service with `<table>`, Answer, Article, Evidence Source) recorded in `docs/VALIDATION.md`:
   - Zero critical/serious axe-core violations and no blocking cookie consent overlay on anonymous load;
   - Lighthouse 13.3+ `agentic-browsing` (4 audits, no composite score): `accessibility-tree` = **PASS**, `CLS <= 0.1` = **PASS**, `WebMCP` = **expected `notApplicable` (informational; out of scope in 1.x)**, `/llms.txt` = **expected `notApplicable` on base recipe when returning HTTP 404 (optional via `geo_starter_jsonld_llms`)**;
   - *Fallback rule:* If Chrome 150+ / Lighthouse 13.3+ is unavailable on the release host, run Playwright + axe-core + CLS (`<= 0.1`) as the required baseline and record Lighthouse `agentic-browsing` explicitly as *not run* (never claimed passed).

## Non-Goals And Deferrals

- **No database-backed Drupal install in CI:** Deferred by design (recipes are database-free config/content artifacts; live proof runs per release).
- **No live AI-engine citation probing or WAF/Cloudflare testing in `geo_starter` CI:** Deferred — belongs to deployed site operations, not a starter recipe.
- **Full site-wide + admin-dashboard WCAG 2.2 AA & performance Marketplace sign-off:** Deferred to Phase 2 Marketplace track alongside `geo_starter_jsonld_markup` node provenance-band templates.

---

# Part IV — Ordered Implementation Tasks, Governance, & Review Checkpoints

## Implementation Tasks

### WS-1: CI Parity, Packaging Hygiene, and Graph Integrity (P0)
- **T1.1 — GitLab CI parity (`.gitlab-ci.yml`) — merge immediately (no `config/`/`content/` edits):**
  - *Artifacts:* `.gitlab-ci.yml`.
  - *Work:* In the `python:3.12-slim` job, install `git` + `php-cli` via `apt-get` and `pyyaml`, `jsonschema`, `openapi-spec-validator` via `pip`; mirror GitHub's multi-error YAML parser (including `docs/api/*.yaml` and non-zero file count check); run `tests/schema-contracts.py`, `bash tests/draft-article-contract.sh`, `openapi-spec-validator docs/api/openapi.yaml`, `tools/content-graph-lint.py`, `tools/mcp-residue-check.py`, and `tools/exported-doc-link-check.py`. Keep `composer:2` for `composer validate --strict` and `schema-drift`.
  - *Static check:* Run all commands locally; push trial branch to `drupalcode` and confirm every job runs and passes green.
  - *Rollback:* Revert `.gitlab-ci.yml` commit.
- **T1.2 — `.gitattributes` and `.gitignore` hygiene — merge alongside T1.1:**
  - *Artifacts:* `.gitattributes`, `.gitignore`.
  - *Work:* Add `/.gitlab-ci.yml export-ignore` and `/.claude export-ignore` to `.gitattributes`; add `.claude/` to `.gitignore`. Keep `/tests` shipped.
  - *Static check:* Commit first (note `exported-doc-link-check.py` reads `git archive HEAD`), then run `python3 tools/mcp-residue-check.py` (confirm `.gitlab-ci.yml` is no longer in shipped archive) and `python3 tools/exported-doc-link-check.py`.
  - *Rollback:* Revert commit.
- **T0 — Phase 0 Live Baseline Smoke Gate (run before WS-3/WS-4):**
  - *Artifacts:* Recorded note in `docs/SESSION_HANDOFF.md` (no shipped edits unless A-4 fails).
  - *Work:* Run one clean `stable`-floor install of current `main` to: (1) verify A-4 Canvas component hashes still render HTTP 200 on current Drupal CMS/core, and (2) dump `drush config:get filter.format.content_format` to lock exact allowed `<table>`/`<caption>`/`<thead>`/`<tbody>`/`<th scope>` elements for A-2.
  - *Release-Split Gate:* If A-4 fails with Canvas `OutOfRangeException`, re-export drifted `config/canvas.*` pins immediately and release **`1.2.1`** (with T1.1–T1.4) before continuing `1.3.0`.
- **T1.3 — Strip 28 phantom `taxonomy_term` depends + Lint Invariant 4 + Regression Suite:**
  - *Artifacts:* `content/node/*.yml`, `tools/content-graph-lint.py`, `tests/test-content-graph-lint.py`, `.github/workflows/ci.yml`, `.gitlab-ci.yml`.
  - *Prerequisites:* T1.1. *(Port cleanly onto `main` — **never** `git merge` pre-1.2.0 `wip/phantom-depends-reconciled`.)*
  - *Work:* Remove the 28 unresolved `taxonomy_term` UUIDs from `_meta.depends`; add Invariant 4 to `tools/content-graph-lint.py` (every `_meta.depends` UUID must exist in `content/` with matching `dep_type == entity_types[uuid]`, with empty-by-default exact allowlist or `EXTERNAL_TYPES = {'user'}` explicitly documented) plus duplicate-UUID detection; add `tests/test-content-graph-lint.py` testing Invariants 1–4 + `dep_type` mismatch + duplicate UUID on synthetic temp fixtures and wire it into both CIs.
  - *Static check:* `python3 tests/test-content-graph-lint.py` and `python3 tools/content-graph-lint.py`.
  - *Rollback:* Revert commit.
- **T1.4 — Explicitly pin `jsonapi.settings: read_only: true`:**
  - *Artifacts:* `recipe.yml`.
  - *Prerequisites:* T1.1. *(Port cleanly onto `main` — **never** `git merge` `wip/plans-005-009-reconciled`.)*
  - *Work:* Add `jsonapi.settings: simpleConfigUpdate: { read_only: true }` to `recipe.yml` `config.actions`.
  - *Static check:* YAML parse + `mcp-residue-check.py`.
  - *Live proof:* Verified in WS-5 (`drush config:get jsonapi.settings read_only` + `POST /jsonapi/node/article` → `405`).
  - *Rollback:* Revert commit.
- **T1.5 — Refresh `docs/SESSION_HANDOFF.md` & clean superseded WIP branches:**
  - *Artifacts:* `docs/SESSION_HANDOFF.md` (export-ignored).
  - *Work:* Update handoff from post-1.1.0 (2026-07-15) to post-1.2.0 / 1.3.0 state; prune superseded pre-1.2.0 `wip/*` branches after landing T1.3/T1.4/T3.2.

### WS-2: Draft Article Contract & Importer Hardening (P1)
- **T2.1 — Harden `draft-article-contract.php`, `import-draft-article.php`, & `draft-article.schema.json`:**
  - *Artifacts:* `tools/draft-article-contract.php`, `tools/import-draft-article.php`, `docs/api/draft-article.schema.json`, `docs/api/DRAFT_ARTICLE_CONTRACT.md`.
  - *Prerequisites:* T1.1.
  - *Work:*
    - Change `json_decode` depth in `geo_starter_read_draft_article()` from `512` to `32`, inspecting `$e->getCode()` for `JSON_ERROR_DEPTH` and `JSON_ERROR_UTF16` to emit clear, specific parse errors.
    - Keep `body.summary: ""` valid under `artifactVersion: "1.0.0"` while rejecting whitespace-only non-empty strings (`pattern: "^(?:|.*\\S.*)$"` in schema; `$value === '' || preg_match('/\S/u', $value) === 1` in PHP); require non-empty non-whitespace (`minLength: 1`, `pattern: "\\S"`) on optional `field_author_name` and `field_reviewed_by_name`.
    - In `tools/import-draft-article.php`, build `$node`, run `$node->validate()`, and check `FilterFormat::load('content_format')?->access('use', $actor)` *before* `if (!$apply)` (zero DB writes), and wrap `$accountSwitcher->switchTo($actor)` in `try { ... } finally { $accountSwitcher->switchBack(); }`.
    - Add a "Schema Annotations vs Runtime Enforcement" section in `docs/api/DRAFT_ARTICLE_CONTRACT.md` noting Draft 2020-12 `format: "date"` annotation behavior and PHP parse-boundary guarantees (depth 32, RFC 8259 surrogate rejection, 256 KiB cap) plus `body.summary: ""` compatibility.
  - *Rollback:* Revert commit (non-breaking within 1.x; no DB/config impact).
- **T2.2 — Split schema-parity vs raw-bytes parse-boundary tests:**
  - *Artifacts:* `tests/schema-contracts.py`, `tests/draft-article-importer-contract.php`, `tests/draft-article-contract.sh`.
  - *Prerequisites:* T2.1.
  - *Work:*
    - In `tests/schema-contracts.py`: assert exact `php_result.returncode == 1` for schema-invalid `assert_draft_parity()` cases; add dynamic parity cases for `2026-02-30` on both `field_publication_date` and `field_reviewed_date`, `""`/`"   "`/`null` on `field_author_name` & `field_reviewed_by_name`, `"   "`/`null` (invalid) and `""` (valid) on `body.summary`, and omitted optional fields (valid).
    - In `tests/draft-article-importer-contract.php` (and `tests/draft-article-contract.sh` asserting exact `exit 1` for schema-invalid fixtures + non-zero glob count): add temp raw-bytes tests exercising `geo_starter_read_draft_article()` and `tools/validate-draft-article.php` for: `depth 32` (parses JSON, fails schema exit `1`) vs `depth 33` (fails parse exit `2` + depth stderr), raw `\uD800` lone surrogate (exit `2` + UTF-16 stderr), and `262144` vs `262145` bytes. Do **not** place raw-parse failures under `docs/api/examples/draft-article.invalid-*.json`.
  - *Static check:* Both GitHub and GitLab CI pass green.
  - *Rollback:* Revert commit.

### WS-3: Post-July 2026 Three-Axis GEO/AEO Docs & Accuracy Updates (P1)
- **T3.1 — Author `docs/ACCESS_POLICY_AND_MEASUREMENT.md`:**
  - *Artifacts:* `docs/ACCESS_POLICY_AND_MEASUREMENT.md` (shipped in archive; linked from `README.md`, `docs/SCHEMA_MAP.md`, `docs/LIMITATIONS.md`, `docs/AGENT_GUIDE.md`).
  - *Work:* Vendor-neutral operator guide grounded strictly in primary public sources:
    - **Axis C crawler matrix:** Training vs Retrieval/Search vs User-Fetch tokens (`GPTBot` / `OAI-SearchBot` / `ChatGPT-User`, `ClaudeBot` / `Claude-SearchBot` / `Claude-User`, `PerplexityBot` / `Perplexity-User`, `Googlebot` / `Google-Extended`, `Bingbot`, `Applebot` / `Applebot-Extended`, `Meta-ExternalAgent` / `Meta-ExternalFetcher`, `Amazonbot` / `Amzn-SearchBot`, `CCBot`, and Mistral after primary-doc verification of token name), noting which honor vs may bypass `robots.txt`, plus official bot IP allowlist docs and OpenAI's `Disallow` vs `noindex` rule.
    - **WAF & `Content-Signal` coherence:** `Content-Signal` (`ai-train`, `search` [explicitly excludes AI summaries], `ai-input` [RAG/grounding]), Cloudflare managed `robots.txt` auto-injection caveat, and WAF Managed Challenge verification.
    - **Google & Bing platform controls:** Google's **Search generative AI control** toggle (defaults to Include; separate from `Google-Extended`), `nosnippet`/`data-nosnippet`/`X-Robots-Tag`, **Google Favorites (formerly Preferred Sources)** (domain/subdomain eligible, requires AI inclusion, no proven lift), `utm_source=chatgpt.com`, **Search Console Generative AI Performance** (clicks, impressions, CTR + Insights query groups), and **Bing Webmaster AI Performance** + IndexNow.
    - **Honest measurement caveats:** Visibility ≠ traffic (Pew/Ahrefs CTR suppression) + "two different traffic questions" caveat (AIO SERP presence ≠ site opt-out recovery; run controlled before/after test), no proven causal intervention → outcome link, "citation ≠ use / faithful attribution is unmeasured", and qualitative **staged-edit guardrail** (answer attractiveness can trade off against retrieval; stage edits and re-check indexing).
  - *Static check:* Commit first, then run `exported-doc-link-check.py` (use `../` for root files outside `README`/`SUPPORT`/`SECURITY`) and `mcp-residue-check.py` (keep `WebMCP` strictly in prose).
  - *Rollback:* Revert commit.
- **T3.2 — Align core docs with three-axis framing & fix documented inaccuracies:**
  - *Artifacts:* `README.md`, `AGENTS.md`, `docs/AUTHORING_MODEL.md`, `docs/SCHEMA_MAP.md`, `docs/MIGRATION_MAP.md`, `docs/LIMITATIONS.md`, `docs/AGENT_GUIDE.md`, `docs/PROJECT_PAGE_DRAFT.md`.
  - *Prerequisites:* T3.1.
  - *Work:*
    - Add the verified **8 / 6 / 2 per-type section availability matrix** to `docs/AUTHORING_MODEL.md` and align `README.md` and `AGENTS.md`.
    - Document the **un-trapping document/PDF content** pattern (native web tables/steps/disclosures + retained Evidence Source link) in `docs/AUTHORING_MODEL.md` and `docs/MIGRATION_MAP.md`.
    - Fix `docs/MIGRATION_MAP.md` line 23 (`SEO metadata` is provided by `drupal_cms_seo_basic`, not "Deferred").
    - Reframe `README.md`, `docs/SCHEMA_MAP.md`, `docs/LIMITATIONS.md`, and `docs/PROJECT_PAGE_DRAFT.md` around Axes A, B, and C: attribute schema/tables/FAQ/canonical consolidation accurately to Bing/Copilot & machine inspection (not Google AIO lift); position optional `geo_starter_jsonld_llms` honestly as Axis A neutral (with Ahrefs' 97%-zero-request caveat) / Axis B low-cost positive for knowledge surfaces; tighten loose wording at `README.md:86` and `PROJECT_PAGE_DRAFT.md:84`.
  - *Static check:* Commit, then run `exported-doc-link-check.py` and `mcp-residue-check.py`.
  - *Rollback:* Revert commit.

### WS-4: Audience-First Sample Content & Extraction Signal Upgrade (P1)
- **T4.1 — Rewrite meta-commentary in sample visitor copy:**
  - *Artifacts:* `content/node/*.yml` (including `evidence_source.field_credibility_note`), `content/paragraph/*.yml`, `content/canvas_page/*.yml`.
  - *Prerequisites:* T1.3, T0.
  - *Work:* Replace CMS-narration phrasing (*"This fictional demo service..."*, *"demonstrates audience labels..."*, *"illustrates how answer pages..."*) with natural Demo City resident-facing guidance while preserving `Demo City` / `example.org`-only external URLs, no future dates, and a single clear demo-site disclosure.
  - *Invariants (must NOT break):*
    - Preserve all UUIDs, path aliases (especially `/apply-emergency-food-and-utility-assistance`), and `geo_starter_jsonld` 23/23 probe structural counts on Service `41000000-0000-4000-8000-000000000001`: exact **2 FAQ items**, exact **2 HowTo steps** with non-empty heading, **>=1 card grid item**, non-empty `telephone` + `PostalAddress`, exact **5 `OpeningHoursSpecification` (Mon–Fri)** with first = **Monday 09:00–17:00**, `reviewedBy`, and >=1 published `evidence_source`.
    - Keep Article 1 (`43000000-0000-4000-8000-000000000001`) framed naturally as a Demo City web-publishing/editorial-standards explainer so its shipped PNG diagram (`geo-starter-content-relationships.png`) remains 100% truthful to the prose and alt text.
    - Leave legacy `tools/create-alpha-sample-content.php` untouched (or explicitly note it as historical non-install utility).
  - *Rollback:* Revert commit.
- **T4.2 — Add one semantic HTML `<table>`, close 3 orphan `article` nodes, & add `tools/sample-content-audit.py`:**
  - *Artifacts:* Selected sample `content/node/*.yml`, `content/canvas_page/*.yml` (or `section_card_grid`), `tools/sample-content-audit.py`, `.github/workflows/ci.yml`, `.gitlab-ci.yml`.
  - *Prerequisites:* T4.1 and T0 (`content_format` verified).
  - *Work:*
    - Add one accessible HTML `<table>` strictly within the `content_format` subset confirmed in T0 (targeting `<caption>`, `<thead>`, `<tbody>`, `<th scope>`, `<td>` where permitted), illustrating program timelines/eligibility cited to an Evidence Source.
    - Add natural inbound links to all **3 orphan `article` nodes** (`43000000-0000-4000-8000-000000000001..003`) via Canvas hubs/cards or rich-text `<a href="/...">` links (**never** mutual entity references that could trigger Invariant 2 cycles). Explicitly exempt `evidence_source` citation-endpoint nodes from outbound-leaf checks.
    - Add `tools/sample-content-audit.py` (wired into both CIs) checking: (a) 0 unreachable published sample nodes from `/geo-starter` (counting Canvas links, rich-text `<a href="/...">`, `internal:/...`, and entity refs), (b) 0 dead-end leaves among non-`evidence_source` published nodes, (c) non-brittle CMS-narration anti-pattern check (allowing `"Demo City"` and the site-level demo notice), and (d) non-empty `alt` text on sample media.
  - *Static check:* `python3 tools/content-graph-lint.py`, `python3 tools/sample-content-audit.py`, YAML parse, `mcp-residue-check.py`.
  - *Rollback:* Revert commit.

### WS-5: Two-Stage Live Release Proof, Agentic Browsing Gate, and Release Cut `1.3.0` (P0 Gate)
- **T5.1 — Update acceptance checklists & resolve stale doc items:**
  - *Artifacts:* `docs/TECHNICAL_ACCEPTANCE_PLAN.md` (refresh header from `1.0.0`), `docs/RELEASE_CHECKLIST.md` (resolve/archive stale line 325 `llms.txt` checkbox).
  - *Work:* Document the 5-page stratified Lighthouse 13.3+ `agentic-browsing` command & pass/expected-false contract (AC #5), `drupal_cms_privacy_basic` overlay/CLS check, `<main>`/SSR extraction fidelity, Mercury WAI-ARIA spot-check, axe-core baseline (0 critical/serious), and `POST /jsonapi/node/article` → `405`.
- **T5.2a — Pre-tag candidate flip & `git archive` install proof:**
  - *Artifacts:* All 12 files in the **Release-Cut Flip Manifest** (starting with `tools/generate-content-model-schema.php` line 54 + regenerating `docs/api/content-model.schema.json`).
  - *Prerequisites:* T1.1–T5.1 complete and CP-3 approved.
  - *Work:* Build a clean `stable`-floor site from `git archive HEAD` per `docs/RELEASE_CHECKLIST.md` and run all AC #4 and AC #5 checks (incl. `jsonapi.settings.read_only`, `POST` 405, 23/23 JSON-LD probe, offline schema.org domain check, rendered `<table>` + `<time datetime>`, draft-Article CLI dry-run + `--apply` + duplicate refusal, `/sitemap.xml`, axe-core, and Lighthouse 13.3+ `agentic-browsing`). Record evidence in `docs/VALIDATION.md`.
- **T5.2b — Tag push, post-tag default `quickstart.sh` proof, & Drupal.org sync:**
  - *Owner:* Named `drupal/geo_starter` Drupal.org maintainer.
  - *Work:* Push identical annotated tag `1.3.0` to both `drupalcode` and `origin`; verify green CI on both remotes; run post-tag no-arg `tools/quickstart.sh` proof; create Drupal.org release node for `1.3.0`; sync live Drupal.org project page via `/node/3592789/edit` (matching `docs/PROJECT_PAGE_DRAFT.md`) and verify via `api-d7`.
  - *Post-tag rollback / abort policy:* Drupal.org tags are immutable — **never** force-push or delete a published tag. If a post-tag defect is discovered, cut `1.3.1` with the fix and release note.

### Phase 2 Track (Out of Scope for `geo_starter` 1.3.0 — Coordinated Companion / Marketplace)
1. **Companion `drupal/geo_starter_jsonld` (`geo_starter_jsonld_markup`):** Add node field-stack & grouped provenance-footer Twig templates + scoped CSS (closes Marketplace Blocker #1).
2. **Companion `drupal/geo_starter_jsonld_llms`:** Verify `/llms.txt` response headers (`Content-Type: text/plain` or `text/markdown`, never `text/html`) and Lighthouse 13.3+ `llms-txt` requirements in `LlmsTxtRouteTest` (confirming exact length/link thresholds against Lighthouse 13.3+ source).
3. **Canvas/Mercury minor-cap update:** Evaluate bumping `drupal/canvas` / `drupal/mercury` version ranges for the next Drupal CMS minor, re-exporting `canvas.component.*` and `canvas.page_region.*` pins with full install proof.
4. **Marketplace submission packet closure:** Manual Paragraph UI reorder screenshots, full site-wide + admin-dashboard WCAG 2.2 AA + perf + responsive sign-off, named support/security owner, and final `screenshot.webp`.

---

## Review Checkpoint Plan

| Checkpoint | After Task(s) | Companion Critic(s) | Review Focus | Required Proof Before Proceeding |
| --- | --- | --- | --- | --- |
| **CP-0 (Plan Gate)** | This plan | `ai-optimization-critic`, `drupal-critic`, `qa-critic`, `proposal-critic` | Completed 2026-12-07 (`REVISE`); all 2 CRITICAL + 6 MAJOR findings incorporated into this revision. | Ready to execute T1.1 + T1.2 + T0. |
| **CP-1 (Foundation & CI)** | WS-1 (T1.1–T1.5) + T0 | `drupal-critic`, `qa-critic` | Verify `.gitlab-ci.yml` exact 9-gate parity with `php-cli`, `content-graph-lint.py` Invariant 4 + `test-content-graph-lint.py`, `.gitattributes` archive contents, `recipe.yml` `jsonapi.settings` action, and Phase 0 A-2/A-4 results. | Green GitHub + GitLab CI; `test-content-graph-lint.py` green; 0 phantom depends; Phase 0 smoke recorded. |
| **CP-2 (Contract Hardening)** | WS-2 (T2.1–T2.2) | `drupal-critic`, `qa-critic` | Verify split schema-parity (`returncode == 1`) vs raw-bytes parse-boundary (`exit 2`) tests, `body.summary: ""` compatibility, and `import-draft-article.php` dry-run validation + `try/finally`. | `tests/schema-contracts.py` and `tests/draft-article-contract.sh` green on both CIs. |
| **CP-3 (GEO Docs & Sample Content)** | WS-3 & WS-4 (T3.1–T4.2) | `ai-optimization-critic`, `copy-critic` (or `proposal-critic`) | Verify zero overclaims, primary-source Axis A/B/C accuracy, audience-first sample copy, Article 1 diagram alignment, semantic table matching T0 `content_format`, and 0 orphan articles. | Committed `exported-doc-link-check.py`, `content-graph-lint.py`, `sample-content-audit.py`, and `mcp-residue-check.py` green. |
| **CP-4 (Release Proof Gate)** | WS-5 (T5.1–T5.2a) | `drupal-critic`, `qa-critic`, `ai-optimization-critic` | Verify complete 12-file release flip, live `stable`-floor candidate proof, `POST` 405, 23/23 JSON-LD parity, rendered `<table>`/`<time>`, draft-only moderation boundary, and AC #5 Agentic Browsing + axe-core results. | Complete `docs/VALIDATION.md` 1.3.0 proof record with zero blocking failures before T5.2b tag push. |

---

### Contract Appendix (`test-planner`)

#### Architecture Overview
- **Static layer (per commit, GitHub + GitLab):** `composer validate --strict` → multi-error YAML syntax (`config/`, `content/`, `recipe.yml`, `docs/api/*.yaml`) → `content-graph-lint.py` (Invariants 1–4) → `tests/test-content-graph-lint.py` → `tools/sample-content-audit.py` → `mcp-residue-check.py` → `exported-doc-link-check.py` → `generate-content-model-schema.php --check` → `openapi-spec-validator` → `tests/schema-contracts.py` (Python↔PHP schema parity, exact exit `1`) → `tests/draft-article-contract.sh` (incl. raw-bytes reader tests, exact exit `2`).
- **Live layer (Phase 0 smoke + WS-5 two-stage release proof):** clean `stable`-floor build → Canvas render 200 check & `content_format` dump → `jsonapi.settings.read_only == true` + `POST /jsonapi/node/article` → `405` → `geo_starter_jsonld` 23/23 probe + offline schema.org domain check → JSON:API published-200/draft-403(or 404) → live `import-draft-article.php` dry-run/apply/duplicate-refusal → `/sitemap.xml` → rendered `<table>`/`<time datetime>` DOM → 5-page axe-core + Lighthouse 13.3+ `agentic-browsing`.

#### Implementation Tasks (Verification Order)
1. T1.1 + T1.2 (GitLab CI parity + `.gitattributes`) — closes canonical-remote blind spot immediately.
2. T0 (Phase 0 live smoke) — resolves FRAGILE A-2 & A-4 before any WS-3/WS-4 investment.
3. T1.3 + `tests/test-content-graph-lint.py` — locks sound content graph and tests the linter itself.
4. T2.1–T2.2 — locks split schema-parity and raw-bytes parse-boundary contract suites.
5. T4.2 + `tools/sample-content-audit.py` — locks orphan-free reachability and audience-first copy.
6. T5.1–T5.2b — executes two-stage release proof and Drupal.org publication.

#### Failure Modes
- **Green CI masking broken live install:** Mitigated by Phase 0 smoke gate + mandatory two-stage `docs/RELEASE_CHECKLIST.md` proof whenever `recipe.yml`, `composer.json`, `config/`, or `content/` changes.
- **Exit-code collapse hiding depth-limit regression:** Mitigated by asserting exact `returncode == 1` for schema failures and exact `exit 2` + depth/UTF-16 stderr for parse-boundary tests.
- **Stale `HEAD` check on `exported-doc-link-check.py`:** Mitigated by committing doc/attribute edits before local runs (and always verified in CI against the PR/branch commit).
- **Canvas component-version hash drift on newer Drupal core (A-4):** Mitigated by Phase 0 live smoke + `1.2.1` Release-Split Gate.
