"""Export compiled slides to PDF using a local Chromium-based browser."""

import argparse
import functools
import os
import shutil
import subprocess
import sys
import threading
from pathlib import Path

from scripts.dev import (
    DEFAULT_DIST,
    DEFAULT_SLIDE,
    ROOT_DIR,
    _QuietHandler,
    _ReusableServer,
    build_slides,
)

DEFAULT_OUTPUT = ROOT_DIR / "dist" / "talk.pdf"

_BROWSER_CANDIDATES = (
    "chromium",
    "chromium-browser",
    "google-chrome",
    "google-chrome-stable",
    "microsoft-edge",
    "msedge",
)

_STATIC_BROWSER_PATHS = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/mnt/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
    "/mnt/c/Program Files/Microsoft/Edge/Application/msedge.exe",
    "/mnt/c/Program Files/Google/Chrome/Application/chrome.exe",
)


def find_browser(explicit: str | None = None) -> str | None:
    """Locate an installed Chromium-based browser executable."""
    if explicit:
        return shutil.which(explicit) or (explicit if Path(explicit).exists() else None)
    for name in _BROWSER_CANDIDATES:
        found = shutil.which(name)
        if found:
            return found
    for path in _STATIC_BROWSER_PATHS:
        if Path(path).exists():
            return path
    return None


def _browser_output_arg(browser: str, output_path: Path) -> str:
    """Convert WSL paths to Windows paths when invoking a .exe browser."""
    if browser.lower().endswith(".exe"):
        return subprocess.check_output(["wslpath", "-w", str(output_path)], text=True).strip()
    return str(output_path)


def export_pdf(browser: str, output_path: Path) -> None:
    """Serve slides/dist on an ephemeral port and print ?print-pdf to PDF."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    handler = functools.partial(_QuietHandler, directory=str(DEFAULT_DIST))

    with _ReusableServer(("127.0.0.1", 0), handler) as httpd:
        port = httpd.server_address[1]
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        try:
            url = f"http://127.0.0.1:{port}/?print-pdf"
            out_arg = _browser_output_arg(browser, output_path)
            cmd = [
                browser,
                "--headless",
                "--disable-gpu",
                "--no-pdf-header-footer",
                "--virtual-time-budget=8000",
                f"--print-to-pdf={out_arg}",
            ]
            if os.environ.get("CI"):
                cmd.append("--no-sandbox")
            cmd.append(url)
            subprocess.run(cmd, check=True)
        finally:
            httpd.shutdown()


def main() -> int:
    parser = argparse.ArgumentParser(description="Export compiled slides to PDF.")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Output PDF path (default: {DEFAULT_OUTPUT.relative_to(ROOT_DIR)})",
    )
    parser.add_argument("--no-build", action="store_true", help="Skip building slides before export")
    parser.add_argument("--browser", help="Explicit path or command for Chromium/Chrome/Edge")
    args = parser.parse_args()

    browser = find_browser(args.browser)
    if not browser:
        print(
            "[!] 未检测到 Chromium / Chrome / Edge，无法无头导出 PDF。\n"
            "    请安装 chromium，或运行 `uv run dev` 后在浏览器打开 http://127.0.0.1:8000/?print-pdf 手动打印。",
            file=sys.stderr,
        )
        return 1

    if not args.no_build or not (DEFAULT_DIST / "index.html").exists():
        build_slides(DEFAULT_SLIDE)

    out_path = args.output.resolve()
    export_pdf(browser, out_path)
    print(f"[ok] 已导出 PDF: {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
