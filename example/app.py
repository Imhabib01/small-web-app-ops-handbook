"""A small web server with liveness and readiness checks.

Uses only the Python standard library. This is a teaching example,
not a production server.
"""

import json
import os
import sqlite3
import sys
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

VERSION = os.environ.get("APP_VERSION", "dev")
DB_PATH = os.environ.get("DB_PATH", "app.db")
PORT = int(os.environ.get("PORT", "8000"))


def log(level, event, **fields):
    """Write one JSON object per line, so the log is easy to search."""
    entry = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "level": level,
        "version": VERSION,
        "event": event,
        **fields,
    }
    print(json.dumps(entry), file=sys.stdout, flush=True)


def database_ok(path):
    """Return True if the database answers a simple read within 2 seconds."""
    try:
        connection = sqlite3.connect(path, timeout=2)
        try:
            connection.execute("SELECT 1").fetchone()
        finally:
            connection.close()
        return True
    except sqlite3.Error as error:
        # The detail goes to the log, never to the public response.
        log("error", "readiness_failed", check="database", detail=str(error))
        return False


def respond_to(path, db_path):
    """Return (status code, body) for a request path."""
    if path == "/livez":
        return 200, {"status": "ok", "version": VERSION}

    if path == "/readyz":
        ready = database_ok(db_path)
        return (200 if ready else 503), {
            "status": "ok" if ready else "unavailable",
            "version": VERSION,
            "checks": {"database": "ok" if ready else "failed"},
        }

    return 404, {"status": "not found"}


class Handler(BaseHTTPRequestHandler):
    db_path = DB_PATH

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        status, body = respond_to(path, self.db_path)
        data = json.dumps(body).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)
        log("info", "request", path=path, status=status)

    def log_message(self, *args):
        """Silence the default log; do_GET writes its own line."""


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    log("info", "started", port=PORT)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        log("info", "stopped")
    finally:
        server.server_close()
