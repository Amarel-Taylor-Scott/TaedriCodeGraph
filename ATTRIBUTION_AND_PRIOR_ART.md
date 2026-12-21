# Attribution and Prior Art

`TaedriCodeGraph` (`taedri_codegraph`) is a clean-room Python standard-library core implementation of an evidence-backed code-knowledge and primitive-capsule graph engine. No third-party source code is vendored in the graph core. See [README.md](README.md) for current repository licensing posture.

## Foundational Standards and Literature

1. **Deterministic Binary Serialization (Canonical CBOR):**
   Carsten Bormann and Paul Hoffman, *Concise Binary Object Representation (CBOR)*, IETF RFC 8949, Section 4.2 (*Deterministically Encoded CBOR*) (2020), used as the basis for digest-verified canonical sidecar identity keys.
2. **Non-Executing Abstract Syntax Tree (AST) Analysis:**
   Syntax-only Python entity, occurrence, and call/import relation extraction built directly on Python's standard-library `ast` module without importing or executing target packages.
3. **Probabilistic Lexical Retrieval (Okapi BM25 & SQLite FTS5):**
   Stephen Robertson and Hugo Zaragoza, *"The Probabilistic Relevance Framework: BM25 and Beyond"*, *Foundations and Trends in Information Retrieval*, 3(4), 333-389 (2009), projected over immutable epoch facts via SQLite FTS5.
4. **Locality-Sensitive Hashing (SimHash & MinHash):**
   - Moses S. Charikar, *"Similarity estimation techniques from rounding algorithms"*, *Proceedings of the 34th Annual ACM Symposium on Theory of Computing (STOC)*, 380-388 (2002).
   - Andrei Z. Broder, *"On the resemblance and containment of documents"*, *Proceedings of Compression and Complexity of SEQUENCES*, IEEE, 21-29 (1997).
5. **Content-Addressed Revision DAGs:**
   Digest-bound capsule trees, immutable revision histories, and role-selective thin packs draw conceptual inspiration from Merkle directed acyclic graphs (Ralph C. Merkle, *CRYPTO '87*) and Git content-addressable storage.

## Clean-Room Implementation Scope

All canonical-CBOR encoders, AST analyzers, SQLite ledger and disposable projection builders, LSH blocking indexes, route planners, capsule registries, control-plane services (`src/taedri_codegraph/`), and unit/integration/architecture verification suites (`tests/`) were authored from scratch.
