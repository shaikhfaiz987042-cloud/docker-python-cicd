"""Tiny stdlib-only web app for a DevOps basics portfolio project.

Endpoints:
  GET /        -> service info JSON
  GET /health  -> health check JSON (used by Docker HEALTHCHECK / CI smoke test)
No external dependencies, so the Docker image stays small and builds anywhere.
"""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

SERVICE = os.environ.get("SERVICE_NAME", "faiz-devops-demo")
VERSION = os.environ.get("APP_VERSION", "1.0.0")


def health_payload():
    return {"status": "ok", "service": SERVICE, "version": VERSION}


def root_payload():
    return {
        "message": "Hello from a Dockerized Python app with CI/CD",
        "service": SERVICE,
        "version": VERSION,
        "endpoints": ["/", "/health"],
    }


class Handler(BaseHTTPRequestHandler):
    def _send_json(self, payload, code=200):
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send_json(health_payload())
        elif self.path == "/":
            self._send_json(root_payload())
        else:
            self._send_json({"error": "not found"}, code=404)

    def log_message(self, fmt, *args):  # keep container logs clean
        print("%s - %s" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"{SERVICE} v{VERSION} listening on port {port}")
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
