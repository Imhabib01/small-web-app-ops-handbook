# Logs after a deploy

The site worked, you deployed, and now it does not. Read the logs in the order the app starts up. The first error is usually more useful than the loudest one.

## 1. Confirm which version is running

Compare the version on your health endpoint with the one you deployed. If they differ, the new code may never have started, and you should be reading the build log.

## 2. Read the build log

Look at the end first, then scroll up to the first error. Common causes:

- A dependency could not be installed.
- The build needed a variable that exists only at run time.
- The build ran out of memory.

## 3. Read the first lines after start

If the build passed, read the application log from the moment the process started.

| What you see | Where to look |
|---|---|
| The same start message again and again | The process exits; find the last line before each restart |
| "Address already in use" | Another process still holds the port |
| A missing variable or empty setting | The environment of the new release |
| "Connection refused" to the database | Database address, port and network access |
| "Permission denied" | The user the app runs as, and file ownership |
| No errors, but the proxy returns 502 | The port and address the app listens on |

If the app listens only on `127.0.0.1` inside a container, a proxy outside that container cannot reach it.

## 4. Follow one failing request

If the app starts but some pages fail, make one request yourself, note the time, and find it in the proxy log and then in the application log. If the proxy has the request and the app does not, the problem sits between them.

## 5. Check the database

Look for failed migrations, refused connections and slow or blocked queries. A migration waiting for a lock can look like an app that hangs.

## Make the next time easier

One JSON object per line is easy to search. Include at least these fields:

```json
{"time": "2026-01-14T09:30:12Z", "level": "error", "version": "2026-01-14.1", "event": "readiness_failed", "check": "database"}
```

Add a request ID if you can, and pass it from the proxy to the app.

Never log passwords, tokens, full cookies or complete request bodies. Logs are copied into chats and tickets, so treat them as something other people will read.

Save the log before you restart or redeploy. On some platforms, the old log disappears with the old process.
