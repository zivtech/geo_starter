#!/usr/bin/env python3
"""Synthetic negative and positive fixture tests for tools/content-graph-lint.py."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import tempfile

import yaml

ROOT = Path(__file__).resolve().parents[1]
LINT = ROOT / "tools/content-graph-lint.py"

UUID_A = "10000000-0000-4000-8000-000000000001"
UUID_B = "10000000-0000-4000-8000-000000000002"
UUID_C = "10000000-0000-4000-8000-000000000003"
UUID_USER = "10000000-0000-4000-8000-000000000099"
UUID_PHANTOM = "10000000-0000-4000-8000-000000000404"


def write_yaml(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")


def run_lint(repo_dir: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(LINT), str(repo_dir / "content")],
        capture_output=True,
        text=True,
        check=False,
    )


def assert_lint(
    repo_dir: Path,
    expected_code: int,
    expected_substring: str,
    label: str,
) -> None:
    result = run_lint(repo_dir)
    output = result.stdout + result.stderr
    if result.returncode != expected_code or expected_substring not in output:
        raise AssertionError(
            f"{label}: expected exit={expected_code} containing {expected_substring!r}; "
            f"got exit={result.returncode}\n{output}"
        )


def test_valid_graph_and_external_user() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        write_yaml(
            repo / "config/canvas.component.sdc.mercury.text.yml",
            {"id": "sdc.mercury.text"},
        )
        write_yaml(
            repo / "content/taxonomy_term" / f"{UUID_B}.yml",
            {
                "_meta": {"version": "1.0", "entity_type": "taxonomy_term", "uuid": UUID_B},
                "default": {"name": [{"value": "Benefits"}]},
            },
        )
        write_yaml(
            repo / "content/node" / f"{UUID_A}.yml",
            {
                "_meta": {
                    "version": "1.0",
                    "entity_type": "node",
                    "uuid": UUID_A,
                    "depends": {UUID_B: "taxonomy_term", UUID_USER: "user"},
                },
                "default": {
                    "field_topic": [{"entity": UUID_B}],
                    "components": [{"component_id": "sdc.mercury.text"}],
                },
            },
        )
        assert_lint(repo, 0, "content-graph-lint: OK", "valid graph + external user dep")


def test_missing_depends_invariant_1() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        (repo / "config").mkdir()
        write_yaml(
            repo / "content/taxonomy_term" / f"{UUID_B}.yml",
            {"_meta": {"version": "1.0", "entity_type": "taxonomy_term", "uuid": UUID_B}, "default": {}},
        )
        write_yaml(
            repo / "content/node" / f"{UUID_A}.yml",
            {
                "_meta": {"version": "1.0", "entity_type": "node", "uuid": UUID_A},
                "default": {"field_topic": [{"entity": UUID_B}]},
            },
        )
        assert_lint(repo, 1, "MISSING DEPENDS:", "invariant 1 missing depends")


def test_cycle_invariant_2() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        (repo / "config").mkdir()
        write_yaml(
            repo / "content/node" / f"{UUID_A}.yml",
            {
                "_meta": {
                    "version": "1.0",
                    "entity_type": "node",
                    "uuid": UUID_A,
                    "depends": {UUID_B: "node"},
                },
                "default": {"field_related": [{"entity": UUID_B}]},
            },
        )
        write_yaml(
            repo / "content/node" / f"{UUID_B}.yml",
            {
                "_meta": {
                    "version": "1.0",
                    "entity_type": "node",
                    "uuid": UUID_B,
                    "depends": {UUID_A: "node"},
                },
                "default": {"field_related": [{"entity": UUID_A}]},
            },
        )
        assert_lint(repo, 1, "CYCLE:", "invariant 2 cycle")


def test_missing_component_config_invariant_3() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        (repo / "config").mkdir()
        write_yaml(
            repo / "content/canvas_page" / f"{UUID_A}.yml",
            {
                "_meta": {"version": "1.0", "entity_type": "canvas_page", "uuid": UUID_A},
                "default": {"components": [{"component_id": "sdc.mercury.unshipped"}]},
            },
        )
        assert_lint(repo, 1, "MISSING COMPONENT CONFIG:", "invariant 3 missing component")


def test_unresolved_phantom_depends_invariant_4() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        (repo / "config").mkdir()
        write_yaml(
            repo / "content/node" / f"{UUID_A}.yml",
            {
                "_meta": {
                    "version": "1.0",
                    "entity_type": "node",
                    "uuid": UUID_A,
                    "depends": {UUID_PHANTOM: "taxonomy_term"},
                },
                "default": {},
            },
        )
        assert_lint(repo, 1, "UNRESOLVED DEPENDS:", "invariant 4 unresolved phantom")


def test_depends_type_mismatch_invariant_4() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        (repo / "config").mkdir()
        write_yaml(
            repo / "content/taxonomy_term" / f"{UUID_B}.yml",
            {"_meta": {"version": "1.0", "entity_type": "taxonomy_term", "uuid": UUID_B}, "default": {}},
        )
        write_yaml(
            repo / "content/node" / f"{UUID_A}.yml",
            {
                "_meta": {
                    "version": "1.0",
                    "entity_type": "node",
                    "uuid": UUID_A,
                    "depends": {UUID_B: "node"},
                },
                "default": {"field_topic": [{"entity": UUID_B}]},
            },
        )
        assert_lint(repo, 1, "DEPENDS TYPE MISMATCH:", "invariant 4 dep_type mismatch")


def test_duplicate_uuid() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        (repo / "config").mkdir()
        write_yaml(
            repo / "content/node" / f"{UUID_A}.yml",
            {"_meta": {"version": "1.0", "entity_type": "node", "uuid": UUID_A}, "default": {}},
        )
        write_yaml(
            repo / "content/node" / f"{UUID_C}.yml",
            {"_meta": {"version": "1.0", "entity_type": "node", "uuid": UUID_A}, "default": {}},
        )
        assert_lint(repo, 1, "DUPLICATE UUID:", "duplicate _meta.uuid")


def test_empty_content_dir() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        (repo / "config").mkdir()
        (repo / "content").mkdir()
        assert_lint(repo, 1, "EMPTY CONTENT DIR:", "empty content dir")


def test_missing_page_region_component_invariant_3() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        write_yaml(
            repo / "content/node" / f"{UUID_A}.yml",
            {"_meta": {"version": "1.0", "entity_type": "node", "uuid": UUID_A}, "default": {}},
        )
        write_yaml(
            repo / "config/canvas.page_region.mercury.header.yml",
            {"component_tree": [{"component_id": "sdc.mercury.missing_header"}]},
        )
        assert_lint(repo, 1, "MISSING COMPONENT CONFIG:", "invariant 3 page_region component")


def test_diamond_dag_passes() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        (repo / "config").mkdir()
        write_yaml(
            repo / "content/taxonomy_term" / f"{UUID_C}.yml",
            {"_meta": {"version": "1.0", "entity_type": "taxonomy_term", "uuid": UUID_C}, "default": {}},
        )
        write_yaml(
            repo / "content/node" / f"{UUID_B}.yml",
            {
                "_meta": {
                    "version": "1.0",
                    "entity_type": "node",
                    "uuid": UUID_B,
                    "depends": {UUID_C: "taxonomy_term"},
                },
                "default": {"field_topic": [{"entity": UUID_C}]},
            },
        )
        write_yaml(
            repo / "content/node" / f"{UUID_A}.yml",
            {
                "_meta": {
                    "version": "1.0",
                    "entity_type": "node",
                    "uuid": UUID_A,
                    "depends": {UUID_B: "node", UUID_C: "taxonomy_term"},
                },
                "default": {
                    "field_related": [{"entity": UUID_B}],
                    "field_topic": [{"entity": UUID_C}],
                },
            },
        )
        assert_lint(repo, 0, "content-graph-lint: OK", "diamond DAG passes")


def test_missing_uuid() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        (repo / "config").mkdir()
        write_yaml(
            repo / "content/node/no-uuid.yml",
            {"_meta": {"version": "1.0", "entity_type": "node"}, "default": {}},
        )
        assert_lint(repo, 1, "MISSING UUID:", "missing _meta.uuid")


def main() -> None:
    test_valid_graph_and_external_user()
    test_missing_depends_invariant_1()
    test_cycle_invariant_2()
    test_missing_component_config_invariant_3()
    test_unresolved_phantom_depends_invariant_4()
    test_depends_type_mismatch_invariant_4()
    test_duplicate_uuid()
    test_empty_content_dir()
    test_missing_page_region_component_invariant_3()
    test_diamond_dag_passes()
    test_missing_uuid()
    print("test-content-graph-lint: all 11 fixture tests passed")


if __name__ == "__main__":
    main()
