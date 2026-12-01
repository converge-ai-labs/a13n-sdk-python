# a13n Python SDK specification

The SDK provides typed async access to the pinned public Service API. Start with the [guide](../docs/README.md) for runnable workflows and the [pinned contract](../contract/README.md) for Service wire evidence.

## Specification catalog

| Document                                                             | Owning contract                                           |
| -------------------------------------------------------------------- | --------------------------------------------------------- |
| [Architecture](00-overview.md)                                       | Boundaries and completion points                          |
| [Resources and client lifetime](01-resources-and-client-lifetime.md) | Scope, authentication, ownership and calls                |
| [Interaction and control](02-interaction-and-control.md)             | Submission, waiting, tools and native continuation        |
| [Observation and data access](03-observation-and-data-access.md)     | Streams, readback, pagination, realtime and webhooks      |
| [Resource management](04-resource-management.md)                     | Management scope, preconditions, Assets and Memory        |
| [Protocol and compatibility](05-protocol-and-compatibility.md)       | Wire fidelity, errors, replay, generation and conformance |
