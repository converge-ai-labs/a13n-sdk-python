# Protocol and compatibility

## Wire fidelity

The SDK preserves the successful response shape, status, meaningful headers and transport errors; absent and nullable properties retain separate wire representations. Requests forward caller intent to Service for business validation. Redacted model representations do not change serialization of credential fields.

## Errors and replay

`A13nError` is the common base. `APIStatusError` preserves the Service reason, request ID and details when available. `UnknownOutcomeError` reports write outcomes that cannot be established locally and includes the replay key when supplied. Replays require an overlay-authorized method and replayable body; keyed requests preserve the original key. The default maximum is two retries.

The `a13n` logger and HTTP hooks expose operational metadata and omit credentials, URL bodies and request or response payloads. Raw access is opt-in application data.

## Contract inputs and generation

The pinned Service inputs are copied byte-for-byte. OpenAPI owns wire paths, success statuses, write preconditions, replay admission, and `Retry-After` metadata. The Service overlay owns SDK method placement and pagination and is checked against OpenAPI. Generation verifies coverage of all 433 operations, including four explicitly excluded ingress operations, and rejects duplicate public methods.

## Compatibility and validation

The public 0.9 interface is async-only and targets the Service 0.9 contract. Source checks exercise typed models, navigation, request shaping and protocol vectors. A separate installed-artifact acceptance program exercises the SDK against a disposable Service fixture.
