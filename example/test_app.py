import json
import os
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import urlopen

import app


class HealthCheckTests(unittest.TestCase):
    def start(self, db_path):
        handler = type("TestHandler", (app.Handler,), {"db_path": db_path})
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        return f"http://127.0.0.1:{server.server_port}"

    def get(self, url):
        try:
            with urlopen(url, timeout=5) as response:
                return response.status, response.headers, json.load(response)
        except HTTPError as error:
            with error:
                return error.code, error.headers, json.load(error)

    def test_ready_when_database_opens(self):
        with tempfile.TemporaryDirectory() as folder:
            base = self.start(os.path.join(folder, "app.db"))
            status, headers, body = self.get(base + "/readyz")
        self.assertEqual(status, 200)
        self.assertEqual(body["checks"]["database"], "ok")
        self.assertEqual(headers["Cache-Control"], "no-store")

    def test_not_ready_but_still_alive_without_database(self):
        with tempfile.TemporaryDirectory() as folder:
            missing = os.path.join(folder, "missing", "app.db")
            base = self.start(missing)
            ready_status, _, ready_body = self.get(base + "/readyz")
            live_status, _, _ = self.get(base + "/livez")
        self.assertEqual(ready_status, 503)
        self.assertEqual(live_status, 200)
        self.assertNotIn(missing, json.dumps(ready_body))

    def test_unknown_path(self):
        base = self.start(":memory:")
        self.assertEqual(self.get(base + "/nope")[0], 404)


if __name__ == "__main__":
    unittest.main()
