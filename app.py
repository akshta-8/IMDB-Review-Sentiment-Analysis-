"""ReelReview – Movie Review Sentiment Analyzer Streamlit Entrypoint."""

from __future__ import annotations

import streamlit as st

from frontend.api_client import DEFAULT_API_URL
from frontend.reelreview import build_reelreview_html

st.set_page_config(
    page_title="ReelReview — Movie Review Sentiment Analyzer",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

STREAMLIT_SHELL_RESET_CSS = """
<style>
html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
  background-color: #16130F !important;
  margin: 0 !important;
  padding: 0 !important;
  overflow: hidden !important;
}

[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"],
#MainMenu,
footer {
  display: none !important;
}

[data-testid="stMainBlockContainer"],
.block-container {
  padding: 0 !important;
  margin: 0 !important;
  max-width: 100% !important;
}

iframe[title="st.iframe"],
[data-testid="stIFrame"] iframe,
[data-testid="stHtml"] iframe,
section[data-testid="stMain"] iframe {
  position: fixed !important;
  inset: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  border: none !important;
  margin: 0 !important;
  padding: 0 !important;
  z-index: 99999 !important;
  background-color: #16130F !important;
}
</style>
"""


def main() -> None:
    """Render the full-viewport ReelReview frontend."""
    st.markdown(STREAMLIT_SHELL_RESET_CSS, unsafe_allow_html=True)
    reelreview_html = build_reelreview_html(api_url=DEFAULT_API_URL)
    st.iframe(reelreview_html, width="stretch", height=900)


if __name__ == "__main__":
    main()
