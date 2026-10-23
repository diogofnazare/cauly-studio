#!/usr/bin/env python3
"""Preview local: python engine/serve.py [porta]  → abra os links no navegador (play, pause, scrub, ←/→ no carrossel).
Para ver um brief específico: http://localhost:8000/templates/post-animado/index.html?data=/briefs/X.json"""
import functools, http.server, socketserver, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
with socketserver.TCPServer(("127.0.0.1", port), handler) as httpd:
    print(f"Cauly preview em http://localhost:{port}")
    for t in sorted((ROOT / "templates").glob("*/index.html")):
        print(f"  http://localhost:{port}/{t.relative_to(ROOT).as_posix()}")
    httpd.serve_forever()
