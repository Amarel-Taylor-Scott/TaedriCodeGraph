---
name: taedri-codegraph
description: Evidence-backed Python CodeGraph engine with canonical-CBOR sidecar identities, non-executing AST ingestion, immutable published epochs, SQLite FTS5/LSH/graph retrieval, and digest-bound primitive capsules.
---

# taedri-codegraph

Analyze Python packages and repositories without importing or executing target code, producing immutable epochs of canonical-CBOR sidecar identities, AST symbol occurrences, provenance-bearing relation assertions, and replaceable SQLite exact/FTS5/LSH/adjacency projections.

## CLI & Verification Quickstart

```bash
python3 -m pip install -e .

tcg analyze path ./src --store .tcg --publish
tcg search "extension registry" --store .tcg
tcg context "find an extension registry" --store .tcg
tcg edge search --predicate uceg.predicate.calls_may --store .tcg
tcg primitive validate examples/primitives/casefold-text
```

```bash
ulimit -n 65536
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 -m compileall -q src tests
```

## CodeGraph + DocGraph -> org-brain-generator v0.8.0 Multi-Silo Pipeline

- `TaedriCodeGraph` acts as the provenance-preserving **CodeGraph** silo alongside **DocGraph** extractors (`mdextract`, `hybrid-graph-mapper`) feeding `org-brain-generator` `v0.8.0` Multi-Silo Org Brain workspaces.
- Canonical identity keys stay purely deterministic and digest-verified, while disposable retrieval and cross-silo alignment projections emit continuous `0-100%` (`0-100`) Analog Confidence, Signal Strength, and Contention scores.
- Parallel assertions and cross-document/code contradictions are preserved rather than overwritten, and downstream Multi-Silo Org Brain queries apply **`70%` (`70/100`) Default Usable Confidence** (`default_usable_confidence_0_100 = 70`), keeping sub-`70%` candidate nominations in the analog manifold with their exact `0-100` score instead of discarding them binarily.

## Guardrails

- Never import or execute analyzed package code inside syntax analyzers.
- Keep canonical sidecar identity keys separate from disposable search projections, embeddings, or analog confidence scores (`AGENTS.md`).
- Preserve parallel assertions, missing-as-unknown semantics, and immutable epoch boundaries.
