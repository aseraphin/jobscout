"""Job description ingestion: URL, file path, or stdin."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/125.0 Safari/537.36"
)


def fetch_text(source: str) -> str:
    """Return JD text from a URL, a file path, or '-' for stdin."""
    if source == "-":
        return sys.stdin.read()
    if source.startswith(("http://", "https://")):
        return _fetch_url(source)
    path = Path(source).expanduser()
    if not path.exists():
        raise FileNotFoundError(
            f"{source} is not a URL, an existing file, or '-'. "
            "Tip: many job boards block scraping; paste the JD into a file instead."
        )
    return path.read_text(encoding="utf-8")


def _fetch_url(url: str) -> str:
    resp = requests.get(url, headers={"User-Agent": UA}, timeout=20)
    if resp.status_code in (401, 403, 999):
        raise RuntimeError(
            f"{url} returned {resp.status_code} (bot-blocked). "
            "Paste the JD text into a file and pass the file path instead."
        )
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()
    text = soup.get_text(separator="\n")
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = "\n".join(line.strip() for line in text.splitlines())
    if len(text.strip()) < 200:
        raise RuntimeError(
            f"Fetched {url} but extracted only {len(text.strip())} chars — "
            "likely a JavaScript-rendered page. Paste the JD into a file instead."
        )
    return text.strip()
