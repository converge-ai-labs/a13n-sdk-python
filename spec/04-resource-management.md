# Resource management

## Scope and authority

The [overlay](../contract/sdk-overlay.json) owns the Python hierarchy and per-operation resource placement. The pinned [Service contract](../contract/README.md) owns all authorization and management lifecycles. Workspace-scoped operations use the principal's workspace; administrative endpoints that name an owner retain their explicit selectors.

## Typed models and mutation preconditions

The SDK exposes the native management and configuration models through `a13n.types`. Computed `.etag` matches the Service identity/version rule, including the Model key and nested Memory File identity/version. For mutations, `if_match` follows the overlay's required or conditional contract without fetching an implicit version on behalf of the caller.

## Assets and Memory

The Asset upload helper sends bytes as a native upload, then creates an Asset with the resulting upload ID. The caller may pass an idempotency key; the upload receives its deterministic `:upload` sub-key. Asset creation uses the Service's native `(upload_id, name)` replay behavior. An Asset can appear directly in high-level conversation input.

Memory files are addressed by logical path. A file handle exposes `read`, replacement, retained revisions and the other native operations supported by the contract. Memory Spaces and mounts retain their distinct ownership and configuration.
