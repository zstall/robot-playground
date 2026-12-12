"""
Robot Playground: run it on this computer.

Run it with:   python3 robot.py
Then open:     http://localhost:8000

The whole playground lives in the docs/ folder (that's also what GitHub
Pages publishes). Your code runs in the browser itself, so this little
server only hands the files to the browser.

The robot commands are in docs/robot_commands.py. Take a look!
"""

import functools
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PORT = 8000
DOCS = Path(__file__).parent / "docs"


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")  # always show the newest version
        super().end_headers()

    def log_message(self, *args):
        pass  # keep the terminal quiet


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", PORT),
                                 functools.partial(Handler, directory=str(DOCS)))
    url = f"http://localhost:{PORT}"
    print(f"🤖 Robot Playground is running at {url}")
    print("   Press Ctrl+C to stop.")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nBye! 👋")
