#!/usr/bin/env python3
"""Lint the recipe's content/ dependency graph.

Four invariants, enforced at authoring time (run from the repo root or pass
the content dir as the first argument):

1. Completeness — every `entity: <uuid>` reference inside a file's field
   values must be declared in that file's `_meta.depends`. A missing edge
   imports in arbitrary filesystem order and may resolve to NULL.
2. Acyclicity — the depends digraph must have no cycles. Core's
   DefaultContent importer has no cycle detection: with a cycle, at least
   one reference silently imports as NULL in *every* order
   (core Importer::setFieldValues() passes the unresolved NULL straight to
   setValue()), and when the broken edge is an entity_reference_revisions
   field the import crashes outright (ERR onChange() calls getRevisionId()
   on NULL — entity_reference_revisions 1.14, line 230). Found 2026-06-07:
   service -> section_card_grid paragraph -> answer -> service. Which edge
   breaks depends on directory iteration order, so green installs do not
   prove the graph is sound — this lint does.
3. Component-config coverage — every `component_id` placed by any shipped
   content file (canvas_page today; the gate is shape-based, not
   entity-type-based) or a canvas.page_region.* config must ship a matching
   config/canvas.component.<id>.yml. Canvas's component-config
   auto-generation is install-stack-dependent and, on current Drupal CMS
   stacks, runs after recipe content import (it also skips some SDCs
   entirely — canvas #3591658), so a missing shipped config fails
   canvas_page import validation with "config does not exist"
   (1.0.0-beta1 defect #2, found 2026-06-07).
4. Resolvability & type agreement — every UUID declared in `_meta.depends`
   must resolve to a shipped file in content/ whose `_meta.entity_type`
   matches the declared type, unless its declared type is in EXTERNAL_TYPES
   (core-provided entities such as `user`). Duplicate `_meta.uuid` values
   across files also fail loudly.

Dev-only tool: not executed by `drush recipe` / `site:install`.
Exit 0 = clean; exit 1 = violations printed.
"""
import glob
import os
import sys

import yaml

# Core-provided entity types that legitimately exist outside content/
# (for example, user 0/1 created by site:install).
EXTERNAL_TYPES = frozenset({'user'})

root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(__file__), '..', 'content')
root = os.path.abspath(root)

graph = {}
depends_meta = {}
entity_types = {}
labels = {}
problems = []


def iter_entity_refs(value):
    """Yield every uuid used as an `entity:` reference inside field values."""
    if isinstance(value, dict):
        ref = value.get('entity')
        if isinstance(ref, str) and len(ref) == 36:
            yield ref
        for v in value.values():
            yield from iter_entity_refs(v)
    elif isinstance(value, list):
        for v in value:
            yield from iter_entity_refs(v)


def iter_component_ids(value):
    """Yield every `component_id` placed inside a Canvas component tree."""
    if isinstance(value, dict):
        cid = value.get('component_id')
        if isinstance(cid, str):
            yield cid
        for v in value.values():
            yield from iter_component_ids(v)
    elif isinstance(value, list):
        for v in value:
            yield from iter_component_ids(v)


repo = os.path.dirname(root)
component_refs = {}  # component_id -> set of repo-relative referencing files

for path in sorted(glob.glob(root + '/**/*.yml', recursive=True)):
    with open(path, encoding='utf-8') as fh:
        data = yaml.safe_load(fh)
    if not isinstance(data, dict) or '_meta' not in data:
        continue
    meta = data['_meta']
    rel = os.path.relpath(path, root)
    uuid = meta.get('uuid') if isinstance(meta, dict) else None
    if not isinstance(uuid, str) or not uuid:
        problems.append(f"MISSING UUID: {rel} does not declare a string _meta.uuid")
        continue
    if uuid in graph:
        problems.append(
            f"DUPLICATE UUID: {rel} declares _meta.uuid {uuid}, "
            f"already declared by {labels[uuid]}")
        continue
    depends = (meta.get('depends') or {})
    graph[uuid] = set(depends)
    depends_meta[uuid] = dict(depends)
    entity_types[uuid] = meta.get('entity_type')
    labels[uuid] = rel
    for ref in iter_entity_refs(data.get('default', {})):
        if ref not in depends:
            problems.append(
                f"MISSING DEPENDS: {labels[uuid]} references {ref} "
                f"in a field value but does not declare it in _meta.depends")
    # Gate on the tree shape, not the entity type: canvas_page is merely the
    # current carrier of component trees, and a future carrier added to
    # content/ must not dodge invariant 3 silently.
    for cid in iter_component_ids(data.get('default', {})):
        component_refs.setdefault(cid, set()).add(
            os.path.relpath(path, repo))

if not graph:
    problems.append(f"EMPTY CONTENT DIR: no entities found in {root}")

# Resolvability & type agreement (invariant 4).
for uuid in sorted(depends_meta):
    for dep_uuid, dep_type in sorted(depends_meta[uuid].items()):
        if dep_uuid not in graph:
            if dep_type in EXTERNAL_TYPES:
                continue
            problems.append(
                f"UNRESOLVED DEPENDS: {labels[uuid]} declares _meta.depends "
                f"{dep_uuid} ({dep_type}) which does not exist in {root}")
        elif entity_types[dep_uuid] != dep_type:
            problems.append(
                f"DEPENDS TYPE MISMATCH: {labels[uuid]} declares {dep_uuid} "
                f"as '{dep_type}' but {labels[dep_uuid]} has entity_type "
                f"'{entity_types[dep_uuid]}'")

# Component-config coverage (invariant 3).
config_dir = os.path.join(repo, 'config')
if os.path.isdir(config_dir):
    for path in sorted(glob.glob(config_dir + '/canvas.page_region.*.yml')):
        with open(path, encoding='utf-8') as fh:
            region_data = yaml.safe_load(fh)
        for cid in iter_component_ids(region_data):
            component_refs.setdefault(cid, set()).add(
                os.path.relpath(path, repo))
    for cid in sorted(component_refs):
        if not os.path.isfile(
                os.path.join(config_dir, f'canvas.component.{cid}.yml')):
            for src in sorted(component_refs[cid]):
                problems.append(
                    f"MISSING COMPONENT CONFIG: {src} places component "
                    f"'{cid}' but config/canvas.component.{cid}.yml is not "
                    f"shipped — canvas_page import will fail validation "
                    f"(auto-generation runs after content import)")
else:
    print(f"content-graph-lint: NOTE — no config/ dir next to {root}; "
          "component-config coverage not checked.")

# Cycle detection (iterative DFS, three-color).
WHITE, GRAY, BLACK = 0, 1, 2
color = {u: WHITE for u in graph}
for start in graph:
    if color[start] != WHITE:
        continue
    stack = [(start, iter(sorted(graph[start])))]
    color[start] = GRAY
    trail = [start]
    while stack:
        node, children = stack[-1]
        advanced = False
        for child in children:
            if child not in graph:
                continue  # external dep (e.g., user 1); importer handles it
            if color[child] == GRAY:
                cycle = trail[trail.index(child):] + [child]
                problems.append(
                    'CYCLE: ' + ' -> '.join(labels[u] for u in cycle))
            elif color[child] == WHITE:
                color[child] = GRAY
                stack.append((child, iter(sorted(graph[child]))))
                trail.append(child)
                advanced = True
                break
        if not advanced:
            color[node] = BLACK
            stack.pop()
            trail.pop()

if problems:
    print(f"content-graph-lint: {len(problems)} problem(s) in {root}")
    for p in problems:
        print('  ' + p)
    sys.exit(1)

print(f"content-graph-lint: OK — {len(graph)} entities, "
      f"{sum(len(v) for v in graph.values())} depends edges, no cycles, "
      "all field entity-refs declared, all depends resolved, "
      f"{len(component_refs)} placed components all have shipped configs.")
