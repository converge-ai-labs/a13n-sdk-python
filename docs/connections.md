# Connections and authentication

Use a workspace API key for applications. Reuse one async client for related operations and close it at the end of that scope.

```python
from a13n import Client

async with Client() as client:
    print(await client.ready())
```

## Connect with a workspace API key

`Client()` requires `A13N_SERVICE_URL` and `A13N_API_KEY`. To configure both in code, use `Client(service_url=url, api_key=key)`. An explicit URL requires an explicit key; this prevents a key from the environment from being sent to a different server. Use `Client.public(url)` for anonymous operations.

## Use a private certificate authority

Pass `ca_bundle="/path/to/ca.pem"` when your Service uses a private CA. The SDK-created transport ignores proxy and CA settings from the HTTP environment. Use a Service base URL such as `https://service.example`.

## Use an existing login session

```python
async with await Client.login_session(url, email=email, password=password) as login:
    user = await login.users.me.get()
    scoped = login.with_options(workspace=workspace_id)
    agents = await scoped.agents.list()
```

`login_session` signs in and retains the login cookies and CSRF token. `with_options(workspace=...)` returns a scoped view that shares those credentials and the HTTP connection pool. It selects the workspace only on routes that use the login workspace header. API keys already carry their workspace scope.

## Client lifetime and request limits

The `timeout` constructor option sets the ordinary request deadline (30 seconds by default). Observation deadlines such as `agent.run(..., timeout=...)` are independent. An injected `httpx.AsyncClient` remains caller-owned. Pass `transport=httpx.MockTransport(handler)` to mock the SDK-owned HTTP client in tests.

## Diagnose a connection problem

Check the Service URL with `Client.public(url).health()` inside a client context. A protected operation returning `AuthenticationError` or `PermissionDeniedError` requires valid credentials with the expected scope. Inspect [errors and recovery](errors-and-recovery.md) for useful diagnostic fields.
