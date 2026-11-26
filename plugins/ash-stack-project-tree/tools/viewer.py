"""Serve only the bundled viewer and the chosen map on IPv4 loopback."""

import json
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from tree import MAP_PATH, STATUSES, TYPES, Conflict, change, read

WEB = Path(__file__).resolve().with_name("web")
ASSETS = {
    "/": ("index.html", "text/html"),
    "/style.css": ("style.css", "text/css"),
    "/app.js": ("app.js", "text/javascript"),
    "/canvas.js": ("canvas.js", "text/javascript"),
    "/handoff.js": ("handoff.js", "text/javascript"),
}


class Viewer(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send(self, status, data, content_type="application/json"):
        if content_type == "application/json":
            data = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def local(self):
        host = f"127.0.0.1:{self.server.server_port}"
        if self.headers.get("Host") == host and self.headers.get("Origin") in (None, f"http://{host}"):
            return True
        self.send(403, {"error": "Open the viewer at the loopback URL printed by the launcher."})
        return False

    def payload(self, document, revision):
        return {
            "map": document, "revision": revision, "mapPath": str(self.server.map_path),
            "relativePath": str(MAP_PATH), "types": TYPES, "statuses": STATUSES,
        }

    def do_GET(self):
        if not self.local():
            return
        if self.path == "/api/map":
            try:
                self.send(200, self.payload(*read(self.server.map_path)))
            except (OSError, ValueError) as error:
                self.send(422, {"error": str(error)})
        elif self.path in ASSETS:
            name, content_type = ASSETS[self.path]
            self.send(200, (WEB / name).read_bytes(), content_type)
        else:
            self.send(404, {"error": "Page unavailable."})

    def do_POST(self):
        if not self.local():
            return
        if self.path != "/api/map":
            self.send(404, {"error": "Page unavailable."})
            return
        if self.headers.get_content_type() != "application/json":
            self.send(415, {"error": "Expected JSON."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 10_000_000:
                raise ValueError("Invalid request size.")
            command = json.loads(self.rfile.read(length))
            if not isinstance(command, dict):
                raise ValueError("Expected a map action object.")
            document, revision, node_id = change(
                self.server.map_path, command.get("revision"), command.get("action"), command
            )
            self.send(200, {**self.payload(document, revision), "id": node_id})
        except Conflict as error:
            self.send(409, {"error": str(error)})
        except ValueError as error:
            self.send(422, {"error": str(error)})
        except OSError as error:
            self.send(500, {"error": str(error)})


def run(path, port, open_browser):
    read(path)
    with ThreadingHTTPServer(("127.0.0.1", port), Viewer) as server:
        server.map_path = path
        url = f"http://127.0.0.1:{server.server_port}/"
        print(f"Project Tree: {url}", flush=True)
        if open_browser:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
