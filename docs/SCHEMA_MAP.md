# Schema And Retrieval Map

Structured data must match visible rendered page content. Do not emit hidden claims or use JSON-LD to make the starter look more complete than the page actually is.

> **Machine-readable twin:** the versioned, fetchable content model lives at
> `docs/api/content-model.schema.json` (generated from `config/`). This page is
> the human-readable map; that file is what AI agents fetch. See `docs/AGENT_GUIDE.md`.

## Rules

- Render visible HTML first (including semantic headings, lists, and native `<table>` markup for structured comparisons or timelines).
- Show sources, reviewed dates, direct answers, and next actions in public HTML.
- Add JSON-LD only where visible content supports it. Attribute schema.org and structured HTML accurately: Google Search Central states that structured data is not required for Google AI Overviews (and independent studies show no Google AIO lift from JSON-LD alone), whereas Microsoft Bing / Copilot explicitly recommends clear headings, HTML tables, FAQ sections, cited data, canonical URL consolidation, and consistent entity markup for grounding and citations.
- Do not claim guaranteed rich results, AI citations, AI rankings, or answer-engine inclusion.
- Use `FAQPage` only when the rendered page has the required visible Q&A and
  the site independently qualifies for Google's narrow FAQ rich-appearance
  policy. Otherwise prefer visible Q&A content plus `WebPage`.

## Emitted Types (1.x)

`drupal/geo_starter_jsonld` emits one parity-correct schema.org `@graph` per
full canonical published page (see the module's README for the authoritative
contract):

| Content item | Schema.org types emitted | Notes |
| --- | --- | --- |
| Service page | `WebPage`, `Service`; provider `ContactPoint` + `PostalAddress` + `hoursAvailable` from a contact panel section; gated `FAQPage` from `section_faq` | `Service` describes the service; `WebPage` describes the page. `FAQPage` requires ≥2 valid rendered Q&A pairs. |
| Answer page | `WebPage`, `Question`/`Answer` | Models the page's single direct answer; broad `FAQPage` claims stay gated to real multi-Q&A sections. |
| Article page | `WebPage`, `Article` | `NewsArticle` is not emitted; reserve it for time-sensitive news if ever added. |
| Evidence Source page | `CreativeWork` at a stable fragment `@id` | Cross-page `citation` `@id`s from citing pages resolve here; unpublished sources are suppressed. |
| Section content | Gated `HowTo` (step list), `ItemList` (card grid) | Emitted only when the rendered section supports them. |
| Navigation breadcrumbs | Not emitted | Candidate only; would have to match visible navigation. |

## Retrieval Surfaces

| Surface | Current posture (1.x) |
| --- | --- |
| Rendered HTML | Shipping: semantic section templates on Mercury plus `<main>` landmark and native HTML tables/lists (see `docs/LIMITATIONS.md` for the rendering boundary). |
| JSON:API | Shipping read-only (`jsonapi.settings: read_only: true` pinned in `recipe.yml`): proven published 200 / draft 403 across governed nodes, Canvas pages, and paragraphs, plus HTTP `POST /jsonapi/node/article` → `405 Method Not Allowed`. |
| Sitemap & canonicals | Shipping: `simple_sitemap` indexes the four canonical node types + Canvas pages (populates on first cron) alongside Drupal core canonical `<link rel="canonical">` headers and `drupal_cms_seo_basic` aliases/redirects (Metatag is not shipped; add `drupal_cms_seo_tools` if needed). Canonical consolidation is explicitly cited by Microsoft Bing/Copilot for grounding confidence (inference only for Google). Internal site search is deliberately not shipped. |
| JSON-LD | Shipping for all four node types + gated section emission; validated by PHPUnit suites in CI, the 23/23 acceptance probe, an offline domain-correctness check, and a hosted schema.org validator pass (0 errors/warnings). Useful for Bing/Copilot grounding, rich-result syntax validation, and machine inspection — not a proven Google AI Overview citation lever. Google limits FAQ rich appearances to qualifying authoritative government and health sites, and has deprecated HowTo rich results; no eligibility or display is claimed. |
| Optional `/llms.txt` | Optional companion submodule (`geo_starter_jsonld_llms`, not enabled by `recipe.yml`). Axis A neutral (ignored by Google Search; Ahrefs' May 2026 Web Analytics study of 137,210 domains found ~38K hosted an `llms.txt` file and 97% of those received zero requests); Axis B low-cost positive for documentation/knowledge surfaces and Lighthouse 13.3+ Agentic Browsing checks. |
| Crawler & WAF policy (Axis C) | Operational layer owned by each deployed site — see `docs/ACCESS_POLICY_AND_MEASUREMENT.md` for training vs retrieval vs user-fetch bot classes, `Content-Signal`, WAF coherence, and Google/Bing platform controls. |
| MCP (typed agent introspection/write) | Deferred from the recipe. `drupal/mcp_server` has an alpha release but no stable supported release; see `docs/OPTIONAL_MCP.md`. No typed GEO tools ship. |
| Hypermedia / RDF / RDFa | Research-only; not 1.x dependencies. |

## Validation

- JSON:API published/draft access checks on every release proof.
- Section render checks on structured nodes (WS-B assertions).
- Canvas page render checks (front page + C-01..C-04).
- Visible source links and reviewed dates.
- JSON-LD parity probe (23/23) plus external validator evidence — see `docs/VALIDATION.md`.
- Copy/proposal review before any public GEO or structured-data claims.
