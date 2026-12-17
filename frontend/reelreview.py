"""Loader and renderer for the ReelReview HTML/CSS/JS frontend."""

from __future__ import annotations

import json
from pathlib import Path

from frontend.api_client import DEFAULT_API_URL

FRONTEND_DIR = Path(__file__).resolve().parent
TEMPLATE_PATH = FRONTEND_DIR / "templates" / "index.html"
STYLES_PATH = FRONTEND_DIR / "static" / "styles.css"
SCRIPT_PATH = FRONTEND_DIR / "static" / "app.js"


def build_reelreview_html(api_url: str = DEFAULT_API_URL) -> str:
    """Assemble the complete ReelReview HTML document with separated CSS and JS."""
    html_template = TEMPLATE_PATH.read_text(encoding="utf-8")
    css_source = STYLES_PATH.read_text(encoding="utf-8")
    js_source = SCRIPT_PATH.read_text(encoding="utf-8")

    config_json = json.dumps({"apiUrl": api_url.rstrip("/")})

    rendered = html_template.replace("/*__REELREVIEW_CSS__*/", css_source)
    rendered = rendered.replace("/*__REELREVIEW_CONFIG__*/ {}", config_json)
    rendered = rendered.replace("/*__REELREVIEW_JS__*/", js_source)
    return rendered

