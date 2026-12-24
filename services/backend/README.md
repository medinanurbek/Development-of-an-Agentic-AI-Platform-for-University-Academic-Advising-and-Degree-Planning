# Planned shared backend

The [PA2 architecture](../../docs/pa2/architecture.md) and [proposed interfaces](../../docs/pa2/architecture-map.md) define the ten-week web release. The original diploma design below includes features that remain deferred for this release.

Python/FastAPI will separate API/access, profiles/import, calculations, audit/validation, CP-SAT planning, evidence retrieval, master's preparation, source administration, model gateway and durable jobs/storage. See [architecture](../../docs/architecture.md) and [ADR](../../docs/adr/0001-modular-backend.md).

The [local PoC](poc/README.md) includes FastAPI routes, pinned dependencies, offline tests and a local model experiment. Production services remain planned. Prototype checks do not establish backend acceptance.
