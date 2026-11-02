#!/usr/bin/env python3
"""Launch a local HTTP preview for St. John A.M.E. Church.
Serves this directory on localhost only; no uploads or external services.
The YouTube documentary itself loads from YouTube only after clicking Play.
"""
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
import webbrowser
import sys

ROOT = Path(__file__).resolve().parent
Handler = partial(SimpleHTTPRequestHandler, directory=str(ROOT))
try:
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
except OSError as exc:
    print("Unable to start local preview:", exc)
    sys.exit(1)
url = f"http://127.0.0.1:{server.server_address[1]}/index.html"
print("St. John A.M.E. Church local website preview")
print("Opening:", url)
print("The page must say http://127.0.0.1, NOT file://")
print("Click the documentary's Play button to test in-page YouTube playback.")
print("Press Control+C here to stop the preview server.
")
webbrowser.open(url)
try:
    server.serve_forever()
except KeyboardInterrupt:
    pass
finally:
    server.server_close()
