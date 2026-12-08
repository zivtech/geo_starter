# Draft Article handoff

`draft-article.schema.json` defines a local review artifact for one new GEO
Starter Article. It is not a JSON:API payload or a publishing API: its only
permitted moderation value is `draft`, and it rejects `status`, `publish`,
`operation`, and every other unknown key.

The contract requires an Article UUID, visible publication and reviewed dates,
at least one Evidence Source UUID, and one or more absolute HTTP(S) review
links. Its JSON input is capped at 256 KiB and 32 nesting levels; title/author
strings, rich text, reference lists, and links are bounded; duplicate UUIDs are
rejected. Optional attribution strings (`field_author_name` and
`field_reviewed_by_name`) must be non-empty when present — omit the key rather
than sending blank text. `body.summary` may be omitted or `""` (matching
Drupal's `text_with_summary` export convention), but whitespace-only non-empty
summaries are rejected. Rich text must use the recipe's `content_format`.
`reviewLinks` is handoff metadata for reviewers; it is deliberately not written
into Drupal. The remaining field names map to the Article content model.

## Schema annotations vs runtime enforcement

JSON Schema Draft 2020-12 treats `format` keywords (`date`, `uuid`) as
annotations by default unless the validator enables format assertion, and has
no keyword for raw JSON nesting depth, byte size, or RFC 8259 unpaired UTF-16
surrogates. External consumers validating against `draft-article.schema.json`
alone must enable format assertion (`date`) or enforce real calendar dates
(rejecting e.g. `2026-02-30` and year `0000`). The local PHP reader and
validator (`tools/draft-article-contract.php`) enforce all of these directly at
runtime: 256 KiB byte cap, nesting depth 32 (`JSON_ERROR_DEPTH`), unpaired
UTF-16 surrogate rejection (`JSON_ERROR_UTF16`), Unicode code-point lengths,
real calendar dates, and canonical duplicate detection on `reviewLinks`.

UUID collections and `reviewLinks` must be JSON arrays, never objects keyed by
labels. Review URLs use a conservative ASCII HTTP(S) subset: no embedded
credentials, ports are canonical decimal values from 1 through 65535, and each
percent escape must contain two hexadecimal digits.

Paragraph sections are intentionally excluded. They need their own nested
artifact contract because a bare Paragraph UUID does not prove revision ownership
or safely express component composition.

The shipped valid example is a contract fixture, not content to import as-is.
Replace its demo values, generate a fresh lowercase RFC 4122 `entityUuid`, and
resolve all reference UUIDs against the installed site before dry-run.

Validate an artifact without changing anything:

```bash
php tools/validate-draft-article.php docs/api/examples/draft-article.valid.json
```

Run the local fixture gate:

```bash
bash tests/draft-article-contract.sh
```

On a Drupal site installed from this recipe, the companion Drush script also
revalidates the artifact, resolves all supplied UUID references to their allowed
bundles, and defaults to a no-mutation dry run:

```bash
drush php:script /path/to/geo_starter/tools/import-draft-article.php -- --artifact=/absolute/path/article.json --actor-uid=<editor-uid>
drush php:script /path/to/geo_starter/tools/import-draft-article.php -- --artifact=/absolute/path/article.json --actor-uid=<editor-uid> --apply
```

Both modes require `--actor-uid` to identify an active Drupal editor with
`create article content` and access to `content_format`; dry-run runs the same
create, `content_format`, reference-access, and in-memory entity/moderation
validation checks as apply without mutating the database. The UID is explicit attribution, not CLI authentication: whoever runs
this script already has trusted Drush/server access and can act as Drupal. It
creates exactly one new unpublished Article revision in `draft`, owned by that
editor; it refuses an existing UUID and never updates, publishes, archives, or
deletes content. It resolves every supplied reference, rejects wrong bundles,
and rejects references the selected editor cannot view. The revision log stores
the artifact UUID and a SHA-256 fingerprint of the exact bytes parsed, never
raw prompt/content. The command returns that hash with the node ID and UUID.
Preserve the imported artifact unchanged and record the review decision in a
separate ticket/log. A successful import still needs a human editorial review
and an explicit Drupal workflow transition before publication.

The separate generated `content-model.schema.json` is version `1.1.0`, first
shipped by recipe `1.2.0`; recipe and model versions are intentionally
independent. Both schema `$id` values use the immutable recipe `1.3.0` tag. The
Article publication date is an additive model change introduced in `1.2.0`.
