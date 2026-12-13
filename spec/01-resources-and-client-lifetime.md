# Resources and client lifetime

## Resource roles

`Client` exposes the overlay's named resource collections. Calling a collection binds a selector without performing I/O. Handles share the underlying client and transport. Returned data objects have no transport, session, or implicit navigation authority.

## Results and low-level access

The default surface returns typed parsed values or a dual-protocol cursor paginator. `with_raw_response` exposes the corresponding status, headers, request ID, ETag, parsed value and bytes for finite calls. Stream operations return context managers whose lifetime owns the local response.

## Authentication

`Client()` requires both `A13N_SERVICE_URL` and `A13N_API_KEY`. An explicit URL never falls back to the environment API key. `Client.public(url)` selects anonymous access and `Client.login_session(url, email=..., password=...)` selects cookie and CSRF authentication. Only login sessions can bind a workspace with `with_workspace(workspace)` or `with_options(workspace=...)`; bound views share cookies, CSRF and transport. The generated route scope determines which requests carry a workspace header. Native pairing claim and recognition take a separate `device_credential` and send it without the client's API key or login session credentials.

Injected clients remain caller-owned. The SDK owns clients created from an optional injected transport. Closing an owning SDK client releases its HTTP resources; local cancellation does not change remote state.

## Public call shapes

Data models are exposed through the lazy `a13n.types` namespace. Input and output models retain their native representations. Pairing requires an explicit Service overlay entry. Omitted fields are absent; explicit `None` sends JSON null when the schema permits it. Raw controlled operations accept native bodies where a high-level convenience accepts application-level values.
