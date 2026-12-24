# Planned shared backend

The [PA2 architecture](../../docs/pa2/architecture.md) and [proposed interfaces](../../docs/pa2/architecture-map.md) define the ten-week web release. The original diploma design below includes features that remain deferred for this release.

Python/FastAPI will separate API/access, profiles/import, calculations, audit/validation, CP-SAT planning, evidence retrieval, master's preparation, source administration, model gateway and durable jobs/storage. See [architecture](../../docs/architecture.md) and [ADR](../../docs/adr/0001-modular-backend.md).

No backend code or dependency lock exists yet. Add tested dependency definitions, migrations and executable setup/tests with the first working slice. Prototype checks do not establish backend acceptance.
