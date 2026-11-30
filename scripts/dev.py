"""Dev server for compiled jyyslide-md output."""

import argparse
import functools
import http.server
import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_SLIDE = ROOT_DIR / "slides" / "talk.md"
DEFAULT_DIST = ROOT_DIR / "slides" / "dist"
JYYSLIDE_MAIN = ROOT_DIR / "tools" / "jyyslide-md" / "main.py"


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP handler without noisy traceback on client disconnect."""

    def log_message(self, format: str, *args: object) -> None:  # noqa: A002
        super().log_message(format, *args)


class _ReusableServer(http.server.ThreadingHTTPServer):
    allow_reuse_address = True


def build_slides(slide_path: Path) -> None:
    """Compile the Markdown slide deck with jyyslide-md."""
    subprocess.run(
        [sys.executable, str(JYYSLIDE_MAIN), str(slide_path)],
        check=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build and serve compiled slides from slides/dist."
    )
    parser.add_argument("--host", default="127.0.0.1", help="Bind address (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="Port to listen on (default: 8000)")
    parser.add_argument("--no-build", action="store_true", help="Skip building slides before serving")
    args = parser.parse_args()

    if not args.no_build or not (DEFAULT_DIST / "index.html").exists():
        build_slides(DEFAULT_SLIDE)

    handler = functools.partial(_QuietHandler, directory=str(DEFAULT_DIST))
    with _ReusableServer((args.host, args.port), handler) as httpd:
        url = f"http://{args.host}:{args.port}"
        print(f"Serving {DEFAULT_DIST} at {url}")
        print(f"PDF export view: {url}/?print-pdf")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()
