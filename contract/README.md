# Pinned Service contract

`source.json` records the Service repository, full source SHA and original paths of the seven byte-exact upstream files under `service-080-contract/`. Service owns the HTTP wire shapes, SSE envelopes, and API behavior. Keep these copies unchanged when formatting or changing SDK code.

`sdk-overlay.json` records the public Python location, method name, response cardinality, preconditions and replay policy for every OpenAPI operation. Generation checks the source pin, full operation coverage, schema expectations and collisions. Review the overlay whenever the source contract changes: an endpoint can retain its shape while its retry or authorization rules change.

Use `make generate` and `make check-all` after importing a contract. A pin change requires a matching, reviewed overlay before generation succeeds. See [Service contract updates](../CONTRIBUTING.md#service-contract-updates) for the local import and automatic proposal workflows.
