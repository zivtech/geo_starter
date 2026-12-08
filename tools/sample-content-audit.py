#!/usr/bin/env python3
"""Static audit of shipped sample content in content/.

Enforces five sample-content quality invariants:
1. Reachability — every published node and Canvas page is reachable from
   /geo-starter via Canvas links, internal links, or entity references
   (including attached paragraphs), with no duplicate aliases.
2. Non-leaf navigation — every published non-evidence_source page links out to
   at least one other shipped page (evidence_source nodes are terminal
   citation endpoints by design).
3. Semantic HTML table — at least one published sample node (or attached
   paragraph) includes a content_format-compliant <table> (with <caption>,
   <thead>, <tbody>, <th>, <td> per table block, and without stripped
   <th scope=...>).
4. Audience-first copy — rejects CMS/demo meta-narration anti-patterns in
   visitor-facing fields (while allowing "Demo City" names and the single
   explicit demo-notice banner component on the campaign Canvas page).
5. Media alt text — every shipped image media item declares a non-empty
   field_media_image with non-empty alt text.

Exit 0 = clean; exit 1 = violations printed.
"""

from __future__ import annotations

import glob
import os
import posixpath
import re
import sys

import yaml

ROOT = os.path.abspath(
    sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "content")
)

# Targeted CMS/demo meta-narration anti-patterns (allows "Demo City" and the
# single explicit demo-notice banner component on the campaign Canvas page).
META_NARRATION = re.compile(
    r"\bfictional\s+(?:demo|checklist|policy|program|source|faq|article|service|request|community)\b"
    r"|\bdemonstrat(?:es?|ing)\s+(?:how|audience|the|visible|procedural|accommodation)\b"
    r"|\billustrat(?:es?|ing)\s+how\b"
    r"|\bused\s+to\s+demonstrate\b"
    r"|\b(?:the|this|a)\s+sample\s+(?:page|service|answer|article|governance)\b"
    r"|\bthe\s+starter\s+avoids\b",
    re.IGNORECASE,
)

# Single intentional top-of-page demo disclosure component UUID on the
# campaign Canvas page (content/canvas_page/45000000-...004.yml).
DEMO_DISCLOSURE_COMPONENT_UUIDS = frozenset({
    "c4000000-0000-4000-8000-000000000002",
})

TABLE_BLOCK = re.compile(r"<table\b[^>]*>.*?</table>", re.IGNORECASE | re.DOTALL)
REQUIRED_TABLE_TAGS = (
    ("<caption>", re.compile(r"<caption\b", re.IGNORECASE)),
    ("<thead>", re.compile(r"<thead\b", re.IGNORECASE)),
    ("<tbody>", re.compile(r"<tbody\b", re.IGNORECASE)),
    ("<th>", re.compile(r"<th\b", re.IGNORECASE)),
    ("<td>", re.compile(r"<td\b", re.IGNORECASE)),
)
STRIPPED_TH_SCOPE = re.compile(r"<th\b[^>]*\bscope\s*=", re.IGNORECASE)
HREF_INTERNAL = re.compile(r'href=["\'](/[^"\'#?]+)', re.IGNORECASE)


def is_published(data: dict) -> bool:
    status = data.get("default", {}).get("status")
    if isinstance(status, list) and status:
        return bool(status[0].get("value", False))
    return True


def iter_strings(obj, skip_component_uuids: frozenset[str] = frozenset()):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        if obj.get("uuid") in skip_component_uuids:
            return
        for v in obj.values():
            yield from iter_strings(v, skip_component_uuids)
    elif isinstance(obj, list):
        for item in obj:
            yield from iter_strings(item, skip_component_uuids)


def main() -> int:
    pages: dict[str, dict] = {}
    alias_to_uuid: dict[str, str] = {}
    paragraphs: dict[str, dict] = {}
    media_items: list[tuple[str, dict]] = []
    problems: list[str] = []

    for path in sorted(glob.glob(os.path.join(ROOT, "**", "*.yml"), recursive=True)):
        with open(path, encoding="utf-8") as fh:
            data = yaml.safe_load(fh)
        if not isinstance(data, dict) or "_meta" not in data:
            continue
        meta = data["_meta"]
        rel = posixpath.normpath(os.path.relpath(path, ROOT).replace(os.sep, "/"))
        et = meta.get("entity_type")
        uuid = meta.get("uuid")
        if et == "paragraph":
            paragraphs[uuid] = data
        elif et == "media":
            media_items.append((rel, data))
        elif et in ("node", "canvas_page") and is_published(data):
            path_items = data.get("default", {}).get("path") or []
            alias = path_items[0].get("alias") if path_items else None
            pages[uuid] = {
                "rel": rel,
                "entity_type": et,
                "bundle": meta.get("bundle", et),
                "alias": alias,
                "data": data,
            }
            if alias:
                if alias in alias_to_uuid:
                    other = pages[alias_to_uuid[alias]]["rel"]
                    problems.append(
                        f"DUPLICATE ALIAS: {rel} and {other} both claim alias {alias}"
                    )
                else:
                    alias_to_uuid[alias] = uuid

        # Invariant 4: audience-first copy (scoping exemption strictly to the
        # explicit demo-notice banner component UUID).
        if et in ("node", "paragraph", "canvas_page"):
            for text in iter_strings(data.get("default", {}), DEMO_DISCLOSURE_COMPONENT_UUIDS):
                match = META_NARRATION.search(text)
                if match:
                    problems.append(
                        f"META-NARRATION: {rel} contains '{match.group(0)}' in visitor copy"
                    )

    def extract_targets(obj, seen_paragraphs: set[str]) -> set[str]:
        out: set[str] = set()
        if isinstance(obj, dict):
            ent = obj.get("entity")
            if isinstance(ent, str):
                if ent in pages:
                    out.add(ent)
                elif ent in paragraphs and ent not in seen_paragraphs:
                    seen_paragraphs.add(ent)
                    out.update(extract_targets(paragraphs[ent].get("default", {}), seen_paragraphs))
            for k, v in obj.items():
                if k in ("url", "href", "uri") and isinstance(v, str):
                    candidate = v.removeprefix("internal:").split("#", 1)[0].split("?", 1)[0]
                    if candidate in alias_to_uuid:
                        out.add(alias_to_uuid[candidate])
                else:
                    out.update(extract_targets(v, seen_paragraphs))
        elif isinstance(obj, list):
            for item in obj:
                out.update(extract_targets(item, seen_paragraphs))
        elif isinstance(obj, str):
            for match in HREF_INTERNAL.findall(obj):
                if match in alias_to_uuid:
                    out.add(alias_to_uuid[match])
        return out

    def iter_rendered_strings(obj, seen_paragraphs: set[str]):
        if isinstance(obj, str):
            yield obj
        elif isinstance(obj, dict):
            ent = obj.get("entity")
            if isinstance(ent, str) and ent in paragraphs and ent not in seen_paragraphs:
                seen_paragraphs.add(ent)
                yield from iter_rendered_strings(paragraphs[ent].get("default", {}), seen_paragraphs)
            for v in obj.values():
                yield from iter_rendered_strings(v, seen_paragraphs)
        elif isinstance(obj, list):
            for item in obj:
                yield from iter_rendered_strings(item, seen_paragraphs)

    adj = {
        uuid: extract_targets(info["data"].get("default", {}), set()) - {uuid}
        for uuid, info in pages.items()
    }

    home = alias_to_uuid.get("/geo-starter")
    if not home:
        problems.append("MISSING HOME: /geo-starter Canvas page not found in content/")
    else:
        visited = {home}
        queue = [home]
        while queue:
            cur = queue.pop(0)
            for nxt in sorted(adj[cur]):
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append(nxt)
        for uuid, info in sorted(pages.items(), key=lambda kv: kv[1]["rel"]):
            if uuid not in visited:
                problems.append(
                    f"UNREACHABLE PAGE: {info['rel']} ({info['alias']}) is not reachable from /geo-starter"
                )

    for uuid, info in sorted(pages.items(), key=lambda kv: kv[1]["rel"]):
        if info["bundle"] != "evidence_source" and not adj[uuid]:
            problems.append(
                f"DEAD-END LEAF: {info['rel']} ({info['alias']}) has no outbound internal links"
            )

    # Invariant 3: semantic HTML table within content_format allowed tags
    # (covering both node fields and attached paragraphs, per table block).
    table_count = 0
    for uuid, info in sorted(pages.items(), key=lambda kv: kv[1]["rel"]):
        if info["entity_type"] != "node":
            continue
        for text in iter_rendered_strings(info["data"].get("default", {}), set()):
            blocks = TABLE_BLOCK.findall(text)
            if "<table" in text.lower() and not blocks:
                problems.append(f"TABLE SEMANTICS: {info['rel']} has an unclosed <table> tag")
            for block in blocks:
                table_count += 1
                for label, pattern in REQUIRED_TABLE_TAGS:
                    if not pattern.search(block):
                        problems.append(
                            f"TABLE SEMANTICS: {info['rel']} <table> is missing {label}"
                        )
                if STRIPPED_TH_SCOPE.search(block):
                    problems.append(
                        f"TABLE FORMAT: {info['rel']} uses <th scope=...> which content_format strips"
                    )
    if table_count < 1:
        problems.append("MISSING TABLE: no published sample node contains a semantic HTML <table>")

    # Invariant 5: descriptive alt text on image media items.
    image_media_count = 0
    for rel, data in media_items:
        bundle = data.get("_meta", {}).get("bundle")
        image_field = data.get("default", {}).get("field_media_image")
        if bundle == "image":
            image_media_count += 1
            if not isinstance(image_field, list) or not image_field:
                problems.append(f"MISSING ALT TEXT: {rel} omits field_media_image items")
                continue
        if isinstance(image_field, list):
            for item in image_field:
                alt = str(item.get("alt") or "").strip()
                if not alt:
                    problems.append(f"MISSING ALT TEXT: {rel} has an empty image alt attribute")

    if problems:
        print(f"sample-content-audit: {len(problems)} problem(s) in {ROOT}")
        for problem in problems:
            print("  " + problem)
        return 1

    print(
        f"sample-content-audit: OK — {len(pages)} published pages all reachable from /geo-starter, "
        f"0 non-evidence dead-end leaves, {table_count} content_format-compliant <table>, "
        f"{image_media_count} image media item(s) with alt text, 0 meta-narration hits."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
