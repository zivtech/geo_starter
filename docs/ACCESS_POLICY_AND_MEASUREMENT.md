# Access Policy And Measurement Guide

GEO Starter ships the structural content foundation (semantic HTML, structured fields, canonical URLs, `/sitemap.xml`, and parity-checked JSON-LD). What happens once a site is live on the public web also depends on **access policy coherence (Axis C)** and **honest, per-engine measurement**.

These operational controls live at the deployed site, CDN/WAF, and search-console layer — not inside the Drupal recipe. Use this guide when launching or auditing a site built from GEO Starter.

---

## 1. Three-Axis Model (Do Not Collapse Into One Score)

Search engines, answer engines, and browser agents consume different signals. Treat them as three distinct axes with no composite score:

| Axis | Primary consumer | What the recipe provides | What the site operator owns |
| --- | --- | --- | --- |
| **A. AI search citation** | Google AI Overviews / AI Mode, ChatGPT search, Perplexity, Bing / Copilot, Claude search | Clean semantic HTML, structured content model, visible citations and dates, `/sitemap.xml`, Drupal core canonical links and `drupal_cms_seo_basic` aliases/redirects, parity-checked JSON-LD (for Bing/Copilot grounding and machine inspection) | Indexing health, original non-commodity content, off-site authority, Google/Bing platform controls, per-engine measurement |
| **B. Agent usability** | Browser agents, coding agents, programmatic consumers | Server-rendered HTML (`<main>` landmark), accessible section templates, read-only JSON:API, versioned `docs/api/` schemas, optional `/llms.txt` (`geo_starter_jsonld_llms`) | Core Web Vitals / CLS, ARIA & keyboard quality across custom theme code, ensuring consent banners do not block content, optional custom-module extensions (such as `Accept: text/markdown` or WebMCP where appropriate) |
| **C. Access policy coherence** | Every crawler, user-fetch agent, and your CDN/WAF | None (deployment-specific) | Deliberate per-bot `robots.txt` rules, `Content-Signal` alignment, WAF/IP allowlisting, and Google's Search generative AI control toggle |

---

## 2. AI Crawler Taxonomy (`robots.txt` And WAF Coherence)

Major AI vendors separate crawlers into three classes: **training** (foundation-model corpus collection), **retrieval/search** (indexing and grounding for live answers), and **user-fetch** (on-demand fetch triggered when a person asks an assistant to open a URL). Silence in `robots.txt` is rarely deliberate; choose an explicit policy per class.

| Vendor | Training | Retrieval / Search | User-Fetch | `robots.txt` & WAF notes |
| --- | --- | --- | --- | --- |
| **Google** | `Google-Extended` | `Googlebot` | — | `Googlebot` governs Search and AI Overviews / AI Mode indexing. `Google-Extended` is a separate training/grounding control and does **not** opt a site out of Google Search AI features (use the Search Console toggle below). |
| **OpenAI** | `GPTBot` | `OAI-SearchBot` | `ChatGPT-User` | Opting out of `OAI-SearchBot` excludes the site from ChatGPT search answers. `ChatGPT-User` is user-initiated and OpenAI notes `robots.txt` rules may not apply. If a URL is blocked only by `robots.txt`, ChatGPT Atlas may still surface the link and title learned from a third-party search index; stopping that requires `noindex` on a crawlable page. Publishes official IP ranges (`platform.openai.com/docs/bots`). |
| **Anthropic** | `ClaudeBot` | `Claude-SearchBot` | `Claude-User` | All three honor `robots.txt` and `Crawl-delay` (so blocking `Claude-User` stops user-directed fetches). Publishes IP ranges at `claude.com/crawling/bots.json`. Legacy tokens `anthropic-ai` and `Claude-Web` are superseded. |
| **Perplexity** | — | `PerplexityBot` | `Perplexity-User` | `PerplexityBot` surfaces links in Perplexity search and honors `robots.txt`. `Perplexity-User` generally ignores `robots.txt`; only a WAF/IP rule gates it. Publishes IP ranges (`docs.perplexity.ai/docs/resources/perplexity-crawlers`). |
| **Microsoft** | — | `Bingbot` | — | Feeds Bing Search, Bing AI summaries, and Copilot grounding. Supports IndexNow URL submission. |
| **Apple** | `Applebot-Extended` | `Applebot` | — | `Applebot-Extended` opts out of Apple Intelligence training without blocking Siri/Spotlight (`Applebot`). |
| **Meta** | `Meta-ExternalAgent` | — | `Meta-ExternalFetcher` | `Meta-ExternalFetcher` is user-initiated and may bypass `robots.txt`. |
| **Amazon** | `Amazonbot` | `Amzn-SearchBot` | — | `Amzn-SearchBot` feeds Alexa/Rufus retrieval and does not train. |
| **Mistral** | `MistralAI-Training` | `MistralAI-Index` | `MistralAI-User` | Separate tokens documented at `docs.mistral.ai/robots`; IP lists published at `mistral.ai/mistralai-user-ips.json` and `mistral.ai/mistralai-index-ips.json` (`MistralAI-Training` publishes no IP feed). |
| **Common Crawl** | `CCBot` | — | — | Feeds open web archives widely used in model training datasets. |

### `Content-Signal` And WAF Coherence Checks

1. **Check for injected `Content-Signal` lines:** Cloudflare's managed `robots.txt` injects `Content-Signal:` directives (`contentsignals.org`) across many zones automatically, sometimes without site-owner awareness. Know the three keys:
   - `search` — traditional search indexing and short snippets (**explicitly excludes AI summaries**);
   - `ai-input` — RAG, grounding, and real-time use in generative AI answers;
   - `ai-train` — model training.
   Verify that `Content-Signal` agrees with your per-bot `Allow`/`Disallow` blocks.
2. **Test the WAF layer, not just `robots.txt`:** A permissive `robots.txt` means nothing if a CDN or WAF serves a Managed Challenge / HTTP 403 to automated fetchers. Test a plain non-browser fetch against your production origin, verify in your WAF dashboard which verified search/retrieval bots pass, and allowlist official vendor IP ranges rather than trusting spoofable `User-Agent` headers.
3. **Check sitemap vs `robots.txt` agreement:** Ensure URLs listed in `/sitemap.xml` are not accidentally disallowed to search bots (`Googlebot`, `Bingbot`, `OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`).

---

## 3. Google And Bing Platform Controls

- **Google "Search generative AI control" toggle:** Governs whether an indexed site's content is used in Google AI Overviews and AI Mode, separate from `Google-Extended` (which controls Gemini/Vertex training/grounding rather than Search AI features). Snippet and presentation controls remain `nosnippet`, `data-nosnippet`, `max-snippet`, and `X-Robots-Tag` ([Control what you share](https://developers.google.com/search/docs/crawling-indexing/control-what-you-share)).
- **Google Favorites (formerly Preferred Sources):** Domain and subdomain sites included in Search generative AI features can offer users an "Add to favorites" button or deeplink (`https://www.google.com/preferences/favorites?q=example.com`; legacy `preferences/source` links map through) so opting-in readers see a Favorite badge across Search AI Overviews, AI Mode, Top Stories, and Discover ([Google Search Central docs](https://developers.google.com/search/docs/appearance/preferred-sources)). Treat this as a low-cost user convenience, not a proven citation or click-lift lever.
- **Google Search Console Generative AI Performance report:** Covers generative AI experiences on Google Search (AI Overviews and AI Mode), reporting **clicks**, **impressions**, and **average CTR** sliced by page, country, device, and date ([Generative AI performance report](https://support.google.com/webmasters/answer/16984139?hl=en)). Discover has its own separate report, and Search Labs experiments, the Gemini app, and external AI engines are excluded.
- **Bing Webmaster Tools AI Performance & IndexNow:** Reports total citations, cited pages, and grounding queries across Bing AI summaries and Copilot. Microsoft explicitly recommends clear headings, HTML tables, FAQ sections, cited data, regular updates, consistent entities across text and media, crawlable internal links, and canonical URL consolidation for grounding eligibility.
- **Referral tracking:** OpenAI appends `utm_source=chatgpt.com` automatically on ChatGPT referrals; filter server/CDN logs by verified AI user agents alongside web analytics.

---

## 4. Honest Measurement Caveats And Guardrails

1. **Visibility is not traffic or revenue:** Independent studies (including Pew Research and Ahrefs CTR studies) show that when an AI summary appears on a results page, clicks to traditional organic links drop substantially and clicks inside summaries remain low. Report AI citation visibility and site traffic on **separate lines** — a site can gain citations while losing sessions.
2. **Two different traffic questions:** Measuring how an AI Overview's presence on a results page suppresses clicks does **not** prove that opting your own site out of Google AI features will recover clicks. If an organization considers opting out, run a controlled before-and-after measurement using Search Console generative-AI impressions and organic clicks against comparison pages.
3. **No proven causal recipe:** Across peer-reviewed benchmarks (such as C-SEO Bench) and empirical schema studies (such as Ahrefs' schema study showing no measurable Google AI Overview lift from JSON-LD alone), no single on-page edit has a demonstrated causal guarantee of live citation, traffic, or revenue gains.
4. **Citation is not use, and attribution can be unfaithful:** A page can be linked without meaningfully shaping an answer, and automated summaries sometimes misattribute statements that the cited page does not actually support. For public-service eligibility, deadlines, and policy pages, periodically spot-check whether AI answers accurately reflect your published qualifications.
5. **Stage answer-shaping edits (retrieval-vs-generation guardrail):** Rewriting copy aggressively to sound "quotable" for an answer generator can simultaneously hurt retrieval/reranking performance or resemble automated manipulation. Stage structural or copy rewrites on a small page cohort first, and re-verify indexing, canonicals, and organic retrieval before rolling them out site-wide.

---

## Related Documentation

- [README.md](../README.md) — GEO readiness matrix and 1.x stability contract
- [docs/SCHEMA_MAP.md](SCHEMA_MAP.md) — rendered HTML, JSON-LD, and retrieval surface posture
- [docs/LIMITATIONS.md](LIMITATIONS.md) — known limits and explicit non-goals
- [docs/AGENT_GUIDE.md](AGENT_GUIDE.md) — install → inspect → modify → verify loop for coding agents
