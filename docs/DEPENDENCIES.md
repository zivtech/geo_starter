# Dependency Summary

**Last checked:** 2026-12-08 for the `1.3.0` release archive install proof
at the default `stable` Composer floor with the published `geo_starter_jsonld`
1.2.0 artifact.

This starter declares stable Composer constraints and must not pin exact versions or require patches.

## Direct Requirements

All direct requirements resolve stable releases at the default `stable`
Composer minimum-stability floor (re-verified 2026-12-08 with Drupal CMS
2.2.10, core 11.4.14, and Canvas 1.13.0; see `docs/VALIDATION.md`).

| Package | Constraint | Purpose | Current compatibility notes |
| --- | --- | --- | --- |
| `drupal/drupal_cms_admin_ui` | `^2` | Drupal CMS admin experience | Provided by Drupal CMS ecosystem. |
| `drupal/drupal_cms_media` | `^2` | Media handling baseline | Provided by Drupal CMS ecosystem. |
| `drupal/drupal_cms_privacy_basic` | `^2` | Basic privacy baseline | Provided by Drupal CMS ecosystem. |
| `drupal/drupal_cms_seo_basic` | `^2` | Basic SEO baseline | Provided by Drupal CMS ecosystem. |
| `drupal/canvas` | `>=1.11 <1.14` | Canvas visual authoring lane | Validated at `1.13.0` on Drupal CMS `2.2.10` / core `11.4.14` (raises the 1.2.0 `<1.6` cap because Drupal CMS `2.2.10` requires `drupal/canvas ^1.11`; the new floor also excludes every version affected by `SA-CONTRIB-2026-065`/`066`). Minor range remains capped — see `docs/LIMITATIONS.md`. |
| `drupal/mercury` | `>=1.0.5 <1.1` | Public frontend theme; its SDCs are the components the shipped Canvas page trees use | Floor is 1.0.5 (the committed trees and shipped `canvas.component.*` configs encode 1.0.5 prop schemas, e.g. the required CTA `overlay_opacity`). Minor range capped — raising it requires re-export and re-validation. |
| `drupal/paragraphs` | `^1.20` | Paragraphs structured-node authoring lane | 8.x-1.20 metadata supports Drupal `^10.3 \|\| ^11` and depends on Entity Reference Revisions. |
| `drupal/entity_reference_revisions` | `^1.14` | Revisioned Paragraph references | 8.x-1.14 metadata supports Drupal `^10.2 \|\| ^11`; composer metadata conflicts with Drush `<12.5.1`. |
| `drupal/geo_starter_jsonld` | `^1.2` | Companion module emitting schema.org JSON-LD from the recipe's content model (a recipe cannot bundle a module, so it ships as its own package) | Published 1.2.0 adds display/access parity hardening and reads the visible Article publication-date field. The clean release proof resolved its Drupal.org dist zip without a path repository or stability override. |
| `drupal/office_hours` | `^1.29` | Structured opening-hours field on the contact panel (`field_section_hours`), the source for JSON-LD `hoursAvailable` | Added in `1.0.0-alpha4`; the module reads it defensively (recipe-side requirement only). |
| `drupal/simple_sitemap` | `^4.2` | XML sitemap for crawler/agent discoverability; indexes the four canonical node types + Canvas pages | Added at beta1 (WS-F). Sitemap populates on the first cron run — recipes cannot generate it at install time. |

## Canvas Module Dependencies Reflected In `recipe.yml`

Canvas (1.11–1.13) lists these core/module dependencies that are relevant to the recipe install list:

- `block`
- `ckeditor5`
- `datetime`
- `editor`
- `file`
- `filter`
- `image`
- `link`
- `media_library`
- `options`
- `path`
- `text`

## Paragraphs Dependencies Reflected In `recipe.yml`

Paragraphs 8.x-1.20 lists:

- `entity_reference_revisions`
- `file`

Entity Reference Revisions lists:

- `field`

## Release Checks

Before each public release:

1. Verify current release status on Drupal.org and resolve it through a clean
   Composer project using the packages.drupal.org repository. Do not infer
   Composer availability from the paginated api-d7 endpoint alone.
2. Re-check `.info.yml` and `composer.json` metadata from Drupal GitLab for direct required packages.
3. Confirm no required package is dev, alpha, beta, or RC.
4. Confirm no dependency patches are needed.
5. Confirm the target Drupal CMS project resolves all constraints at the default `stable` floor.
6. If the Canvas or Mercury cap moves: re-export the shipped `canvas.component.*` configs and re-validate the committed Canvas trees before widening the constraint.
7. Rerun the released-artifact install/apply validation (`docs/VALIDATION.md`).

Use Drupal GitLab metadata directly when checking modules that are not yet installed in the local Composer project.
