"""MovieMind – AI Movie Review Analyzer Streamlit Frontend."""

from __future__ import annotations

from datetime import datetime
import html

import streamlit as st

from frontend.api_client import (
    DEFAULT_API_URL,
    BackendError,
    analyze_review,
    check_backend_health,
)
from frontend.components import (
    SAMPLE_REVIEWS,
    render_hero_section,
    render_history_section,
    render_how_it_works,
    render_html,
    render_prediction_result,
    render_sentiment_cards,
    render_top_bar,
)
from frontend.styles import CINEMA_CSS


st.set_page_config(
    page_title="MovieMind – AI Movie Review Analyzer",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def init_session_state() -> None:
    """Initialize required Streamlit session state keys."""
    defaults = {
        "review_input": "",
        "last_result": None,
        "history": [],
        "api_url": DEFAULT_API_URL,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def clear_review_callback() -> None:
    """Clear the review input box and latest displayed prediction."""
    st.session_state.review_input = ""
    st.session_state.last_result = None


def insert_sample_callback(sample_text: str) -> None:
    """Populate the review input box with a selected sample review."""
    st.session_state.review_input = sample_text


def clear_history_callback() -> None:
    """Reset the session's recent analyses list."""
    st.session_state.history = []


def render_analyzer_section(api_url: str) -> None:
    """Render the interactive review input form and live prediction output."""
    render_html('<div id="review-analyzer"></div>')
    render_html(
        """
        <div class="section-header">
          <div>
            <h2 class="section-title">🎥 Analyze a Movie Review</h2>
            <p class="section-caption">
              Enter any movie review below to run real-time sentiment prediction through the FastAPI backend.
            </p>
          </div>
        </div>
        """
    )

    with st.container():
        st.text_area(
            label="Movie Review",
            placeholder="Write your movie experience here...",
            height=175,
            key="review_input",
            label_visibility="collapsed",
        )

        current_text = st.session_state.review_input.strip()
        char_count = len(current_text)
        word_count = len(current_text.split()) if current_text else 0
        st.caption(f"✍️ {word_count} words · {char_count} characters")

        btn_col1, btn_col2, btn_spacer = st.columns([1.4, 1.0, 2.6])
        with btn_col1:
            analyze_clicked = st.button(
                "🔍 Analyze Sentiment",
                type="primary",
                use_container_width=True,
            )
        with btn_col2:
            st.button(
                "🧹 Clear Review",
                on_click=clear_review_callback,
                use_container_width=True,
            )

    if analyze_clicked:
        if not current_text:
            st.warning("⚠️ Please enter a movie review before clicking Analyze Sentiment.")
        else:
            try:
                with st.spinner("🎬 Contacting FastAPI AI engine and analyzing sentiment..."):
                    result = analyze_review(current_text, api_url=api_url)
                st.session_state.last_result = result
                st.session_state.history.insert(
                    0,
                    {
                        "review": result.review,
                        "sentiment": result.sentiment,
                        "confidence": result.confidence,
                        "timestamp": datetime.now().strftime("%H:%M:%S"),
                    },
                )
            except BackendError as exc:
                st.error(f"🚨 {exc}")

    if st.session_state.last_result is not None:
        result = st.session_state.last_result
        render_prediction_result(result)
        with st.expander("📡 View Raw FastAPI Response"):
            st.json(result.raw_response)


def render_examples_section() -> None:
    """Render positive and negative example review cards with insert buttons."""
    render_html(
        """
        <div class="section-header">
          <div>
            <h2 class="section-title">🍿 Example Movie Reviews</h2>
            <p class="section-caption">
              Try a curated positive or negative review—click any button below to load it into the analyzer.
            </p>
          </div>
        </div>
        """
    )

    pos_samples = [s for s in SAMPLE_REVIEWS if s["label"] == "positive"]
    neg_samples = [s for s in SAMPLE_REVIEWS if s["label"] == "negative"]

    col_pos, col_neg = st.columns(2, gap="large")

    with col_pos:
        render_html('<h4 style="color:#4ade80; margin-bottom:0.75rem;">😊 Positive Samples</h4>')
        for idx, sample in enumerate(pos_samples):
            render_html(
                f"""
                <div class="sample-card">
                  <span class="sample-tag-pos">Positive · {html.escape(sample["title"])}</span>
                  <p class="sample-text">"{html.escape(sample["text"])}"</p>
                </div>
                """
            )
            st.button(
                f"📥 Insert Positive Sample {idx + 1}",
                key=f"sample_pos_{idx}",
                on_click=insert_sample_callback,
                args=(sample["text"],),
                use_container_width=True,
            )

    with col_neg:
        render_html('<h4 style="color:#f87171; margin-bottom:0.75rem;">😞 Negative Samples</h4>')
        for idx, sample in enumerate(neg_samples):
            render_html(
                f"""
                <div class="sample-card">
                  <span class="sample-tag-neg">Negative · {html.escape(sample["title"])}</span>
                  <p class="sample-text">"{html.escape(sample["text"])}"</p>
                </div>
                """
            )
            st.button(
                f"📥 Insert Negative Sample {idx + 1}",
                key=f"sample_neg_{idx}",
                on_click=insert_sample_callback,
                args=(sample["text"],),
                use_container_width=True,
            )


def render_recent_analyses_section() -> None:
    """Render the session history section."""
    header_col, action_col = st.columns([4, 1])
    with header_col:
        render_html(
            """
            <div class="section-header" style="margin-bottom: 0.4rem;">
              <div>
                <h2 class="section-title">🕘 Recent Analyses</h2>
                <p class="section-caption">
                  Session history of movie reviews analyzed during this session.
                </p>
              </div>
            </div>
            """
        )
    with action_col:
        if st.session_state.history:
            st.markdown("<div style='height: 2.1rem;'></div>", unsafe_allow_html=True)
            st.button(
                "🗑️ Clear History",
                on_click=clear_history_callback,
                use_container_width=True,
            )

    if not st.session_state.history:
        render_html(
            """
            <div class="cinema-card" style="text-align:center; padding: 1.6rem;">
              <p class="card-body" style="color: #94a3b8;">
                🎞️ No reviews analyzed yet in this session. Submit a review above or insert a sample review to begin!
              </p>
            </div>
            """
        )
    else:
        render_history_section(st.session_state.history)


def main() -> None:
    """Application entry point."""
    init_session_state()
    st.markdown(CINEMA_CSS, unsafe_allow_html=True)

    is_online, status_message = check_backend_health(st.session_state.api_url)
    render_top_bar(is_online, status_message, st.session_state.api_url)

    if not is_online:
        st.warning(
            f"FastAPI backend is currently unreachable at `{st.session_state.api_url}`. "
            "Start the backend from the project folder with: `uvicorn api.main:app --reload`"
        )

    with st.expander("⚙️ Backend API Configuration", expanded=False):
        configured_url = st.text_input(
            "FastAPI Base URL",
            value=st.session_state.api_url,
            help="Base URL of your running FastAPI sentiment service (default: http://127.0.0.1:8000).",
        ).strip()
        if configured_url and configured_url.rstrip("/") != st.session_state.api_url:
            st.session_state.api_url = configured_url.rstrip("/")
            st.rerun()
        st.caption(f"Endpoint: `POST {st.session_state.api_url}/predict` · Health: `GET {st.session_state.api_url}/`")

    render_hero_section()
    render_how_it_works()
    render_sentiment_cards()
    render_analyzer_section(st.session_state.api_url)
    render_examples_section()
    render_recent_analyses_section()

    render_html(
        """
        <div class="footer-note">
          🎬 <strong>MovieMind</strong> · AI Movie Review Sentiment Analysis · Built with Streamlit &amp; FastAPI
        </div>
        """
    )


if __name__ == "__main__":
    main()

