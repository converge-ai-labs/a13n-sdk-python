# Pinned Service contract

`source.json` records the upstream Service repository, commit, and source paths. `service-100-contract/` holds the byte-exact OpenAPI document, Thread and Session SSE schemas, realtime WebSocket schema, and relevant Service semantics. `sdk-overlay.json` is the byte-exact Service overlay. Its public resource paths and pagination shapes are checked against OpenAPI operation coverage, statuses, write preconditions, and replay admission.

`service-100-contract/item-patches.json` is the cross-language Stream Protocol fixture from the same commit. The Python tests replay every patch from every checkpoint and compare with the saved projections.

Use `make generate`, `make check-generated`, and `make check-all` after importing a contract. See [Service contract updates](../CONTRIBUTING.md#service-contract-updates) for local and automated imports.
