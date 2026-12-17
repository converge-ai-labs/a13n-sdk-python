# Protocol and compatibility

## Wire fidelity

The SDK preserves the successful response shape, status, meaningful headers and transport errors. An omitted PATCH field preserves the stored value. Passing `None` for a nullable request field serializes it as JSON `null`; a non-nullable request field excludes `None` from its type. When cleared, a description with a non-null string response type reads back as empty text. Requests forward caller intent to Service for business validation. Redacted model representations do not change serialization of credential fields.

## Errors and replay

`A13nError` is the common base. `APIStatusError` preserves the HTTP status, headers and available request ID, including when the error body is non-JSON, unreadable, or exceeds the 1 MiB parsing limit. `retry_after` exposes the original `Retry-After` header or `None`. A Service error envelope supplies the reason and details; `field_issues` exposes validated `details.fields` entries.

`UnknownOutcomeError` reports write outcomes that cannot be established locally and includes the replay key when supplied. Replays require an overlay-authorized method and replayable body; keyed requests preserve the original key. The default maximum is two retries.

The `a13n` logger and HTTP hooks expose operational metadata and omit credentials, URL bodies and request or response payloads. Raw access is opt-in application data.

## Contract inputs and generation

The pinned Service inputs are copied byte-for-byte. OpenAPI owns wire paths, success statuses, write preconditions, replay admission, and `Retry-After` metadata. The Service overlay owns SDK method placement and pagination and is checked against OpenAPI. Generation verifies coverage of all 468 operations, including four explicitly excluded ingress operations, and rejects duplicate public methods.

## Compatibility and validation

The public interface is async-only and targets the contract identified in the [source manifest](../contract/source.json). Source checks exercise typed models, navigation, request shaping and protocol vectors. A separate installed-artifact acceptance program exercises the SDK against a disposable Service fixture.
