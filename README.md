# GEO Starter

GEO Starter is a Drupal CMS site-template scaffold for teams moving from headless/composable or legacy page/post CMS stacks into a governed foundation for Generative Engine Optimization (GEO). It provides sourceable services, answers, articles, and evidence records designed to be readable by humans and inspectable by retrieval systems.

This scaffold is intentionally lean. The Starter Kit/DDEV spike proved that `drush site:export` can generate a valid site template after a Drupal CMS site is installed, but raw export output from the default non-interactive Starter template was too broad to ship as a lean recipe. This package starts from the verified `type: Site` and `drupal-recipe` shape instead.

## Status

Latest stable release: `1.3.0` (see `docs/VALIDATION.md` and `docs/RELEASE_CHECKLIST.md`). Not Marketplace-ready.

## Stability contract

From `1.0.0`, the 1.x line promises discipline, not in-place upgrades:

1. **Fresh install is the only supported path.** Recipes are apply-once
   configuration artifacts; no `hook_update_N` migration ships. This is the
   Drupal CMS site-template posture, not a project deficiency.
2. **Content-model freeze, additive-only.** Within 1.x: no field deletions,
   no field-type or storage changes, no vocabulary restructuring, no changes
   to the `@id` scheme or entity-type set. New optional fields and bundles
   may be added. Breaking changes force `2.0.0`.
3. **Breaking-change documentation duty.** If rule 2 must be broken (security
   or data-integrity only), the release notes carry an explicit manual
   migration note — as the `1.0.0-alpha4` `office_hours` change did.
4. **Sample content is exempt** — demo content in `content/` may change
   freely within 1.x.

A `stable`-floor Composer project (default `minimum-stability`) can require
this recipe without any stability override. The companion module
`drupal/geo_starter_jsonld` carries its own parallel contract (see its README).

## Current Scope

- Drupal CMS recipe package shape.
- Core modules needed for content modeling, moderation, JSON:API retrieval proof, media, taxonomy, paths, and views.
- Drupal CMS admin, media, privacy, and basic SEO recipes.
- Required package dependencies for Canvas and Paragraphs authoring lanes.
- Schema.org JSON-LD emission via the required companion module `drupal/geo_starter_jsonld` (its own composer package — a recipe cannot bundle a module): `Service` with provider `ContactPoint`/`PostalAddress`/`hoursAvailable`, `Question`/`Answer`, `Article`, `CreativeWork` evidence records with resolvable cross-page `citation` `@id`s, and gated `FAQPage`, `HowTo`, and `ItemList` from section content. Full canonical published pages only; never beyond what the visible page renders.
- A ten-bundle section library attached via `field_sections` (8 top-level bundles on Service, 6 on Article, 2 on Answer, plus 2 child item bundles — see `docs/AUTHORING_MODEL.md`): `geo_starter_section`, `section_faq`(+`_item`), `section_step_list`(+`_item`), `section_card_grid`, `section_contact_panel` (structured `office_hours`), `section_cta`, `section_alert`, `section_media_text`.
- Four component-composed Canvas sample pages (homepage, migration landing, topic hub, campaign) plus the front-page Canvas shell, all built from stock Mercury SDCs.
- Mercury as the public frontend theme, with `geo_starter_jsonld_markup` semantic templates for the ten section bundles.
- MVP content model config for Service, Answer, Article, Evidence Source, Audience and Topic.
- Public-service sample content: 4 Services, 8 Answers, 3 Articles, 6 Evidence Sources, seeded taxonomy terms, and worked FAQ, step-list, card-grid, and contact-panel sections that exercise the JSON-LD path on install.
- Planning docs frame the starter as a migration destination for headless/composable and page/post CMS patterns; importer automation is not included.
- Representative `screenshot.webp` captured from the composed homepage on a fresh install.

## GEO Readiness

This section shows what the 1.x stable line supports now, what is partial, and what remains open. It focuses on capabilities a content platform needs when search engines and AI systems decide what to cite.

**Content structure and operations**

| Capability | Status | What proves it today |
| --- | --- | --- |
| Structured content model | Yes | Typed Service, Answer, Article, and Evidence Source entities with shared fields and controlled Topic and Audience vocabularies. |
| Composable content operations | Yes | Typed content, taxonomy, entity references, moderation, JSON:API, the ten-bundle section library, four component-composed Canvas pages, and an editorial dashboard View at `/admin/content/geo`. |
| Editorial governance | Yes | Draft → needs-review → published → archived moderation workflow across all four content types, with reviewed-date provenance. |

**Retrieval and rendering output**

| Capability | Status | What proves it today |
| --- | --- | --- |
| Rendered semantic HTML | Partial | Section bundles render through `geo_starter_jsonld_markup` semantic templates (h2/h3 hierarchy, `<dl>` FAQ, `<ol>` steps, `<address>` contact, accented CTA/alert, card grid, media/text) on top of Mercury's stock styling. The node field-stack above the sections still renders through core's classless field template — a grouped provenance footer and visual de-emphasis are documented future work. A GEO-specific design system is not included. |
| Schema.org / metadata from fields | Yes, with a validation boundary | `drupal/geo_starter_jsonld` emits one parity-correct schema.org `@graph` per full canonical published page, from the same fields the page renders. Useful for Bing/Copilot grounding, rich-result validation, and machine inspection — not a proven Google AI Overview lift lever (Google states structured data is not required for generative AI search). Covered by PHPUnit suites in Drupal.org CI, a full-surface acceptance probe (23/23 on a fresh install), an offline schema.org domain-correctness check, and a hosted schema.org validator pass (zero errors/warnings, all four node types). A Google Rich Results URL-mode run against a public production install parsed cleanly with zero errors (2026-07-17), but it did not exercise the gated FAQ/HowTo output. [Google limits FAQ rich appearances to qualifying authoritative government and health sites and has deprecated HowTo rich results](https://developers.google.com/search/blog/2023/08/howto-faq-changes); valid markup is not a display guarantee. |
| Structured API access | Yes | Core JSON:API explicitly pinned read-only (`jsonapi.settings: read_only: true`) with published/draft/POST-405 access proven on a fresh install. This is a machine-readable integration surface — not, by itself, the channel through which answer engines form citations (those read rendered pages and the public web). |
| Crawler access policy & measurement (Axis C) | Operator-owned (documented) | Deployment-layer controls — per-bot `robots.txt` policies (training vs retrieval vs user-fetch), Cloudflare `Content-Signal` and WAF coherence, Google's Search generative AI control toggle, Search Console Generative AI Performance, and Bing AI Performance — are documented in `docs/ACCESS_POLICY_AND_MEASUREMENT.md`. |

**Agent and ownership readiness**

| Capability | Status | What proves it today |
| --- | --- | --- |
| Agent-facing docs & machine-readable model | Yes | `docs/AGENT_GUIDE.md` (example-first install → inspect → modify → verify loop) plus versioned, fetchable references in `docs/api/` — `content-model.schema.json` (generated from `config/`, drift-guarded) and `openapi.yaml` (JSON:API read surface) — so agents resolve the model without stale training data. The schema rejects unknown fields and invalid root payloads. |
| One-command scaffolding | Yes | `tools/quickstart.sh` is the sole supported one-command install path. It reads dependencies from the selected recipe tag and copies an installed-project agent handoff only when the new project has no `AGENTS.md`. |
| Agent draft handoff / MCP protocol | Draft-only CLI / MCP deferred | The recipe ships a local, schema-validated Article draft handoff/importer. It defaults to no mutation and, with an explicit `--apply`, can create one new unpublished Draft only; it cannot publish, update, delete, or expose a network/API write surface. MCP remains deferred: `drupal/mcp_server` has a `2.0.0-alpha1` release but no stable supported release, and the recipe neither depends on nor recommends it. |
| AI provider choice | Open | The recipe configures no AI provider; provider choice stays an open Drupal AI integration decision, with no proprietary runtime. |
| Open ownership / no lock-in | Yes | Distributed as an open Drupal recipe with no proprietary runtime dependency. |

**Migration readiness**

| Capability | Status | What proves it today |
| --- | --- | --- |
| Migration destination for headless/composable and page/post stacks | Partial | A destination content model and migration map exist; turnkey importer automation is not included. |

**Scope and honest limits**

- AI citation, ranking, rich results, and answer-engine placement are never guaranteed. No single on-page change has a demonstrated causal guarantee of live citation, traffic, or revenue lift, and AI citation visibility is separate from organic click traffic (see `docs/ACCESS_POLICY_AND_MEASUREMENT.md`).
- AI engines do not behave identically, so treat **AI search citation (Axis A)**, **agent usability (Axis B)**, and **access policy coherence (Axis C)** separately rather than as a single score. Google Search emphasizes indexing, snippet eligibility, and non-commodity content (and does not require structured data or `llms.txt`); Microsoft Bing / Copilot explicitly highlights clear headings, HTML tables, FAQ sections, cited data, entity consistency, and canonical consolidation; browser agents rely on clean semantic HTML, stable layouts, and WAI-ARIA. Identify the engines your audience uses and measure per engine.

## Provenance

This repository contains the starter package only. It does not vendor the externally hosted Drupal modules that were present in the broader research workspace. See `docs/PROVENANCE.md`.

## Install

Fresh install only. Site templates are not served by the packages.drupal.org
Composer facade, so the recipe tree is placed from its release tag.

**Quick start** — the sole supported one-command path. The wrapper runs the
verified steps below (SQLite by default, for a local trial):

```bash
git clone --branch 1.3.0 https://git.drupalcode.org/project/geo_starter.git
./geo_starter/tools/quickstart.sh my-site 1.3.0
```

**Manual reference path** — useful for diagnosis or a custom deployment, but
not a second supported one-command installer. These commands show the stable
`1.3.0` pair:

```bash
composer create-project drupal/cms my-site
cd my-site

# Require the recipe's dependencies at the project root (the Drupal CMS
# installer adds these at install time; the manual path must require them):
composer require 'drupal/geo_starter_jsonld:^1.2' \
  'drupal/canvas:>=1.11 <1.14' 'drupal/mercury:>=1.0.5 <1.1' \
  'drupal/paragraphs:^1.20' 'drupal/entity_reference_revisions:^1.14' \
  'drupal/office_hours:^1.29' 'drupal/simple_sitemap:^4.2' \
  'drupal/drupal_cms_admin_ui:^2' 'drupal/drupal_cms_media:^2' \
  'drupal/drupal_cms_privacy_basic:^2' 'drupal/drupal_cms_seo_basic:^2'

# Place the recipe at the release tag:
git clone --branch 1.3.0 https://git.drupalcode.org/project/geo_starter.git recipes/geo_starter
rm -rf recipes/geo_starter/.git

# Install (or use the Drupal CMS installer and select GEO Starter):
drush site:install "$(pwd)/recipes/geo_starter" \
  --account-pass="$(openssl rand -base64 18)" -y
drush cron   # populates /sitemap.xml
```

Full instructions, post-install checks, and what a successful install looks
like: `docs/INSTALL.md`.

## Install And Release Readiness

- `docs/INSTALL.md`
- `docs/LIMITATIONS.md`
- `docs/PUBLISHING_AND_ACCEPTANCE_PLAN.md`
- `docs/TECHNICAL_ACCEPTANCE_PLAN.md`
- `docs/PROJECT_PAGE_DRAFT.md`
- `docs/MARKETPLACE_SUBMISSION_PACKET.md`
- `docs/RELEASE_CHECKLIST.md`
- `docs/DEPENDENCIES.md`
- `docs/CONTENT_LICENSES.md`
- `docs/AUTHORING_MODEL.md`
- `docs/MIGRATION_MAP.md`
- `docs/SCHEMA_MAP.md`
- `docs/ACCESS_POLICY_AND_MEASUREMENT.md` — Axis C crawler policy, WAF coherence, Google/Bing controls, and measurement caveats
- `docs/AGENT_GUIDE.md` — agent-facing install → inspect → modify → verify loop
- `docs/api/` — versioned machine-readable content model + JSON:API OpenAPI
- `docs/OPTIONAL_MCP.md` — experimental, opt-in MCP add-on (not shipped/required)

## Validation

See `docs/VALIDATION.md` for the current smoke-test evidence and the helper scripts used to reproduce the sample-content and JSON:API checks.

## Not In This Scaffold Yet

- GEO-specific theme/design-system implementation. The section bundles have
  lightly-styled semantic rendering via `geo_starter_jsonld_markup`; the node
  field-stack above them and a full visual design system are not included.
- A public URL-mode Rich Results Test that exercises the recipe's gated
  `FAQPage`/`HowTo` output. The completed URL-mode run parsed cleanly, but the
  public page did not emit those types. This is validation evidence only:
  Google limits FAQ rich appearances to qualifying authoritative government
  and health sites and has deprecated HowTo rich results.
- Turnkey source-CMS import automation.
- Marketplace submission metadata, final support commitments, or preview URL.
- Required AI provider, agent, or credential setup. (A programmatic MCP
  introspection/write surface is an experimental manual opt-in only — see
  `docs/OPTIONAL_MCP.md` — never a recipe dependency.)
- A default-enabled `/llms.txt` or agent manifest on the installed site. The companion module ships an opt-in `geo_starter_jsonld_llms` submodule, which is **Axis A neutral** ([Google Search does not use AI text/Markdown files such as `llms.txt`](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), and Ahrefs' May 2026 Web Analytics study of 137,210 domains found ~38K hosted an `llms.txt` file and 97% of those received zero requests) and a low-cost **Axis B** option for documentation/knowledge surfaces or Lighthouse 13.3+ Agentic Browsing checks. It provides no ranking or citation promise and is never enabled by `recipe.yml`.
