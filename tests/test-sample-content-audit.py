#!/usr/bin/env python3
"""Synthetic positive and negative fixture tests for tools/sample-content-audit.py."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import tempfile

import yaml

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "tools/sample-content-audit.py"

UUID_HOME = "10000000-0000-4000-8000-000000000001"
UUID_SVC = "10000000-0000-4000-8000-000000000002"
UUID_EVID = "10000000-0000-4000-8000-000000000003"
UUID_ORPHAN = "10000000-0000-4000-8000-000000000004"
UUID_PARA = "10000000-0000-4000-8000-000000000005"
UUID_MEDIA = "10000000-0000-4000-8000-000000000006"
UUID_CAMP = "10000000-0000-4000-8000-000000000007"
BANNER_UUID = "c4000000-0000-4000-8000-000000000002"

GOOD_TABLE = (
    '<table><caption>Schedule</caption>'
    '<thead><tr><th colspan="2">Window</th></tr></thead>'
    '<tbody><tr><td>Food</td><td rowspan="1">2 days</td></tr></tbody></table>'
)


def write_yaml(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")


def write_valid_site(content_dir: Path, table_html: str = GOOD_TABLE) -> None:
    write_yaml(
        content_dir / "canvas_page" / f"{UUID_HOME}.yml",
        {
            "_meta": {"version": "1.0", "entity_type": "canvas_page", "uuid": UUID_HOME},
            "default": {
                "status": [{"value": True}],
                "path": [{"alias": "/geo-starter"}],
                "components": [
                    {"uuid": "c1", "inputs": {"url": "/service-one#top"}},
                    {"uuid": BANNER_UUID, "inputs": {"text": "<p>This campaign is fictional sample content.</p>"}},
                ],
            },
        },
    )
    write_yaml(
        content_dir / "node" / f"{UUID_EVID}.yml",
        {
            "_meta": {"version": "1.0", "entity_type": "node", "bundle": "evidence_source", "uuid": UUID_EVID},
            "default": {
                "status": [{"value": True}],
                "path": [{"alias": "/policy-guide"}],
                "field_credibility_note": [{"value": "Published municipal benefits guide."}],
            },
        },
    )
    write_yaml(
        content_dir / "node" / f"{UUID_SVC}.yml",
        {
            "_meta": {"version": "1.0", "entity_type": "node", "bundle": "service", "uuid": UUID_SVC},
            "default": {
                "status": [{"value": True}],
                "path": [{"alias": "/service-one"}],
                "field_eligibility": [{"value": f"<p>Open to residents.</p>{table_html}"}],
                "field_evidence_sources": [{"entity": UUID_EVID}],
            },
        },
    )
    write_yaml(
        content_dir / "media" / f"{UUID_MEDIA}.yml",
        {
            "_meta": {"version": "1.0", "entity_type": "media", "bundle": "image", "uuid": UUID_MEDIA},
            "default": {"field_media_image": [{"alt": "Diagram of service relationships."}]},
        },
    )


def assert_audit(content_dir: Path, expected_code: int, expected_substring: str, label: str) -> None:
    result = subprocess.run(
        [sys.executable, str(AUDIT), str(content_dir)],
        capture_output=True,
        text=True,
        check=False,
    )
    output = result.stdout + result.stderr
    if result.returncode != expected_code or expected_substring not in output:
        raise AssertionError(
            f"{label}: expected exit={expected_code} containing {expected_substring!r}; "
            f"got exit={result.returncode}\n{output}"
        )


def test_valid_site_with_colspan_table_and_banner_exemption() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        c = Path(tmp) / "content"
        write_valid_site(c)
        assert_audit(c, 0, "sample-content-audit: OK", "valid site with colspan table & banner exemption")


def test_unreachable_page_fails() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        c = Path(tmp) / "content"
        write_valid_site(c)
        write_yaml(
            c / "node" / f"{UUID_ORPHAN}.yml",
            {
                "_meta": {"version": "1.0", "entity_type": "node", "bundle": "article", "uuid": UUID_ORPHAN},
                "default": {
                    "status": [{"value": True}],
                    "path": [{"alias": "/orphan-article"}],
                    "body": [{"value": '<p>See <a href="/service-one">service</a>.</p>'}],
                },
            },
        )
        assert_audit(c, 1, "UNREACHABLE PAGE:", "unreachable article")


def test_dead_end_non_evidence_leaf_fails() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        c = Path(tmp) / "content"
        write_valid_site(c)
        write_yaml(
            c / "node" / f"{UUID_ORPHAN}.yml",
            {
                "_meta": {"version": "1.0", "entity_type": "node", "bundle": "article", "uuid": UUID_ORPHAN},
                "default": {
                    "status": [{"value": True}],
                    "path": [{"alias": "/dead-end"}],
                    "body": [{"value": "<p>No links here.</p>"}],
                },
            },
        )
        # Link to it from home so it's reachable but still a dead-end leaf.
        home_path = c / "canvas_page" / f"{UUID_HOME}.yml"
        home = yaml.safe_load(home_path.read_text(encoding="utf-8"))
        home["default"]["components"].append({"uuid": "c2", "inputs": {"url": "/dead-end"}})
        write_yaml(home_path, home)
        assert_audit(c, 1, "DEAD-END LEAF:", "dead-end non-evidence leaf")


def test_broken_table_inside_attached_paragraph_fails() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        c = Path(tmp) / "content"
        write_valid_site(c)
        write_yaml(
            c / "paragraph" / f"{UUID_PARA}.yml",
            {
                "_meta": {"version": "1.0", "entity_type": "paragraph", "bundle": "geo_starter_section", "uuid": UUID_PARA},
                "default": {
                    "field_section_body": [{"value": "<table><tr><td>Bare cell</td></tr></table>"}],
                },
            },
        )
        svc_path = c / "node" / f"{UUID_SVC}.yml"
        svc = yaml.safe_load(svc_path.read_text(encoding="utf-8"))
        svc["default"]["field_sections"] = [{"entity": UUID_PARA}]
        write_yaml(svc_path, svc)
        assert_audit(c, 1, "TABLE SEMANTICS:", "broken table in attached paragraph")


def test_stripped_th_scope_fails() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        c = Path(tmp) / "content"
        bad_table = (
            '<table><caption>X</caption><thead><tr><th scope="col">A</th></tr></thead>'
            '<tbody><tr><td>1</td></tr></tbody></table>'
        )
        write_valid_site(c, table_html=bad_table)
        assert_audit(c, 1, "TABLE FORMAT:", "stripped th scope attribute")


def test_meta_narration_outside_banner_component_fails() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        c = Path(tmp) / "content"
        write_valid_site(c)
        write_yaml(
            c / "canvas_page" / f"{UUID_CAMP}.yml",
            {
                "_meta": {"version": "1.0", "entity_type": "canvas_page", "uuid": UUID_CAMP},
                "default": {
                    "status": [{"value": True}],
                    "path": [{"alias": "/campaign"}],
                    "components": [
                        {"uuid": "c999", "inputs": {"text": "<p>This fictional demo service demonstrates how pages work.</p>", "url": "/service-one"}},
                    ],
                },
            },
        )
        home_path = c / "canvas_page" / f"{UUID_HOME}.yml"
        home = yaml.safe_load(home_path.read_text(encoding="utf-8"))
        home["default"]["components"].append({"uuid": "c2", "inputs": {"url": "/campaign"}})
        write_yaml(home_path, home)
        assert_audit(c, 1, "META-NARRATION:", "meta-narration outside banner UUID")


def test_empty_image_media_field_fails() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        c = Path(tmp) / "content"
        write_valid_site(c)
        write_yaml(
            c / "media" / f"{UUID_MEDIA}.yml",
            {
                "_meta": {"version": "1.0", "entity_type": "media", "bundle": "image", "uuid": UUID_MEDIA},
                "default": {"field_media_image": []},
            },
        )
        assert_audit(c, 1, "MISSING ALT TEXT:", "empty field_media_image list")


def test_duplicate_alias_fails() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        c = Path(tmp) / "content"
        write_valid_site(c)
        write_yaml(
            c / "node" / f"{UUID_ORPHAN}.yml",
            {
                "_meta": {"version": "1.0", "entity_type": "node", "bundle": "article", "uuid": UUID_ORPHAN},
                "default": {
                    "status": [{"value": True}],
                    "path": [{"alias": "/service-one"}],
                    "body": [{"value": '<p><a href="/policy-guide">Guide</a></p>'}],
                },
            },
        )
        assert_audit(c, 1, "DUPLICATE ALIAS:", "duplicate alias across published pages")


def main() -> None:
    test_valid_site_with_colspan_table_and_banner_exemption()
    test_unreachable_page_fails()
    test_dead_end_non_evidence_leaf_fails()
    test_broken_table_inside_attached_paragraph_fails()
    test_stripped_th_scope_fails()
    test_meta_narration_outside_banner_component_fails()
    test_empty_image_media_field_fails()
    test_duplicate_alias_fails()
    print("test-sample-content-audit: all 8 fixture tests passed")


if __name__ == "__main__":
    main()
