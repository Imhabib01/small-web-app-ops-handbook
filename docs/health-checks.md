# Health checks

A health check is a URL that answers one question: can this app do its job right now? A page that always says "OK" cannot answer it.

## Use two endpoints

| Endpoint | Question | Tests | If it fails |
|---|---|---|---|
| `/livez` | Is the process responding? | Nothing external | Restarting may help |
| `/readyz` | Can it serve real requests? | Things every request needs, such as the database | Stop sending traffic and investigate |

Keep them apart. Suppose one endpoint tests the database and your platform restarts the app whenever that endpoint fails. A short database outage then becomes a restart loop, and restarting the app does not repair a database.

## What to return

Use the status code for machines and the body for people:

- `200` when the app can serve requests.
- `503` when it cannot.

A useful body is small:

```json
{
  "status": "unavailable",
  "version": "2026-01-14.1",
  "checks": {
    "database": "failed"
  }
}
```

The version matters more than it looks. After a deploy, it proves which code is answering.

## What to leave out

The endpoint is often public, so do not return error messages, hostnames, connection strings or environment variables. Write the details to the log and return only `failed`.

## Rules for the checks

- **Set a timeout.** A check that hangs is worse than one that fails.
- **Read, do not write.** A simple query such as `SELECT 1` proves the connection works.
- **Test only what every request needs.** If an email provider is down but pages still load, the app is ready. Track that problem separately.
- **Turn off caching.** Send `Cache-Control: no-store`, so a proxy cannot serve an old answer.

## Test the failure

A health check that has never failed is unproven. In a test environment, stop the database and confirm that:

1. `/readyz` changes to `503` within your timeout.
2. `/livez` stays at `200`.
3. Your monitoring sends an alert.
4. `/readyz` recovers after the database returns, without a restart.

The `example/` folder in the repository has a small server that behaves this way.
