
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class Handler(SimpleHTTPRequestHandler):

    def end_headers(self):
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        super().end_headers()


Handler.extensions_map[".wasm"] = "application/wasm"
Handler.extensions_map[".mjs"] = "text/javascript"

print("Mashell is running at http://localhost:8000  (press Ctrl+C to stop)")
ThreadingHTTPServer(("", 8000), Handler).serve_forever()
