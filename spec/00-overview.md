# Python SDK architecture

## Design position

The Python SDK exposes the async Service resource hierarchy with typed native request and response models. Generated methods bind paths, serialization and response parsing to the pinned Service contract. Authored helpers compose those methods with explicit local waiting and stream lifetimes.

## Boundaries

| Owner         | Responsibility                                                                                                |
| ------------- | ------------------------------------------------------------------------------------------------------------- |
| Service       | Authorization, idempotency, persisted resource facts, runs and tool decisions                                 |
| Generated SDK | Operation names, input serialization, response parsing, preconditions and replay binding                      |
| Client        | Transport ownership, explicit credentials, errors, diagnostics and safe retry                                 |
| Application   | Agent selection, local tool opt-in, durable progress, platform-specific UI and webhook delivery deduplication |

The SDK has no local Agent engine. Resource handles bind selectors; returned data models are snapshots.

## Submission and observation

The submission receipt identifies an inbox entry. A consumed entry binds the exact incorporating Run. Live stream frames are preview data; the detailed saved Run determines the result. An application may persist identifiers and resume local observation in another process.
