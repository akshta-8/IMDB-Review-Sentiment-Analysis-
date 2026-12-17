"""Reusable HTML rendering components for MovieMind Streamlit frontend."""

from __future__ import annotations

import html
import streamlit as st

from frontend.api_client import PredictionHistoryItem, PredictionResult


SAMPLE_REVIEWS: list[dict[str, str]] = [
    {
        "title": "Masterpiece Sci-Fi Experience",
        "label": "positive",
        "text": "This movie was absolutely amazing. I loved the acting and storyline! The cinematography and haunting soundtrack kept me hooked until the final credits.",
    },
    {
        "title": "Heartfelt & Brilliant Direction",
        "label": "positive",
        "text": "An unforgettable cinematic gem with sharp dialogue, emotional depth, and career-best performances from the entire cast. Truly worth watching twice.",
    },
    {
        "title": "Thrilling Blockbuster",
        "label": "positive",
        "text": "Fast-paced, visually stunning, and surprisingly funny. The action sequences felt grounded and the ending delivered a deeply satisfying payoff.",
    },
    {
        "title": "Complete Waste of Time",
        "label": "negative",
        "text": "The movie was boring, poorly directed and a complete waste of time. Wooden acting and a predictable plot made two hours feel like an eternity.",
    },
    {
        "title": "Disappointing Sequel",
        "label": "negative",
        "text": "Terrible pacing, cringe-worthy dialogue, and zero character development. Even the special effects could not save this lifeless script.",
    },
    {
        "title": "Uninspired & Forgettable",
        "label": "negative",
        "text": "A messy, incoherent storyline full of clichés. I struggled to stay awake in the theater and would not recommend this film to anyone.",
    },
]


def render_html(markup: str) -> None:
    """Render HTML safely without accidental Markdown code-block indentation."""
    cleaned = "\n".join(line.lstrip() for line in markup.strip().splitlines())
    st.markdown(cleaned, unsafe_allow_html=True)


def render_top_bar(is_online: bool, status_message: str, api_url: str) -> None:
    """Render top brand bar with live FastAPI connection indicator."""
    status_cls = "status-online" if is_online else "status-offline"
    status_text = "FastAPI Online" if is_online else "FastAPI Offline"
    safe_msg = html.escape(status_message)
    safe_url = html.escape(api_url)
    render_html(
        f"""
        <div class="top-bar">
          <div class="brand-pill">
            <span>🎞️ MovieMind Studio</span>
            <span class="brand-badge">AI Sentiment Engine</span>
          </div>
          <div class="status-pill {status_cls}" title="{safe_msg} ({safe_url})">
            <span class="status-dot"></span>
            <span>{status_text}</span>
          </div>
        </div>
        """
    )


def render_hero_section() -> None:
    """Render the welcome hero section and primary CTA."""
    render_html(
        """
        <section class="hero-shell">
          <div class="filmstrip-top"></div>
          <div class="hero-eyebrow">🍿 Powered by FastAPI &amp; Trained NLP Classifier</div>
          <h1 class="hero-title">🎬 MovieMind – AI Movie Review Analyzer</h1>
          <p class="hero-subtitle">
            "Discover the emotions behind every movie review with AI-powered sentiment analysis."
          </p>
          <p class="hero-welcome">
            Welcome to MovieMind — an intelligent cinema review studio built on real IMDB movie review data.
            Paste any critic write-up or audience reaction below to instantly uncover whether the sentiment leans
            positive or negative, backed by real-time probability confidence from our FastAPI machine learning service.
          </p>
          <div class="hero-actions">
            <a class="hero-cta" href="#review-analyzer">✨ Analyze Your Review</a>
            <span class="hero-secondary-tag">⚡ TF-IDF Vectorizer + ML Model</span>
            <span class="hero-secondary-tag">🎯 Real-Time Confidence Score</span>
          </div>
        </section>
        """
    )


def render_how_it_works() -> None:
    """Render the 3-step explanation cards for sentiment analysis."""
    render_html(
        """
        <div class="section-header">
          <div>
            <h2 class="section-title">🧠 How Sentiment Analysis Works</h2>
            <p class="section-caption">From raw audience opinions to clear emotional insight in milliseconds.</p>
          </div>
        </div>
        """
    )
    col1, col2, col3 = st.columns(3, gap="medium")
    with col1:
        render_html(
            """
            <div class="cinema-card">
              <div class="step-badge">📝</div>
              <h3 class="card-heading">1. Review Vectorization</h3>
              <p class="card-body">
                Your movie review is sent to the FastAPI backend and transformed into weighted numerical features
                using the trained <strong>TF-IDF Vectorizer</strong>, capturing key emotional words and phrases.
              </p>
            </div>
            """
        )
    with col2:
        render_html(
            """
            <div class="cinema-card">
              <div class="step-badge">🤖</div>
              <h3 class="card-heading">2. ML Classification</h3>
              <p class="card-body">
                Our trained <strong>scikit-learn</strong> sentiment classifier evaluates patterns learned from thousands
                of real IMDB reviews to distinguish praise from harsh criticism.
              </p>
            </div>
            """
        )
    with col3:
        render_html(
            """
            <div class="cinema-card">
              <div class="step-badge">📊</div>
              <h3 class="card-heading">3. Confidence Scoring</h3>
              <p class="card-body">
                Along with the Positive or Negative verdict, the API computes class probabilities so you can see
                exactly how confident the model is in its prediction.
              </p>
            </div>
            """
        )


def render_sentiment_cards() -> None:
    """Render Positive and Negative sentiment showcase cards."""
    render_html(
        """
        <div class="section-header">
          <div>
            <h2 class="section-title">🎭 Sentiment Spectrum</h2>
            <p class="section-caption">How MovieMind interprets audience reactions across every genre.</p>
          </div>
        </div>
        """
    )
    col1, col2 = st.columns(2, gap="medium")
    with col1:
        render_html(
            """
            <div class="sentiment-guide-pos">
              <h3 class="card-heading" style="color: #4ade80; font-size: 1.15rem;">
                😊 Positive Sentiment
              </h3>
              <p class="card-body">
                Captures enthusiastic praise, compelling storytelling, standout acting, emotional resonance,
                and strong recommendations to watch the film.
              </p>
              <div class="guide-quote">
                "This movie was absolutely amazing. I loved the acting and storyline!"
              </div>
            </div>
            """
        )
    with col2:
        render_html(
            """
            <div class="sentiment-guide-neg">
              <h3 class="card-heading" style="color: #f87171; font-size: 1.15rem;">
                😞 Negative Sentiment
              </h3>
              <p class="card-body">
                Identifies disappointment, dull pacing, weak direction, unconvincing performances,
                and overall dissatisfaction with the viewing experience.
              </p>
              <div class="guide-quote">
                "The movie was boring, poorly directed and a complete waste of time."
              </div>
            </div>
            """
        )


def render_prediction_result(result: PredictionResult) -> None:
    """Render the Positive or Negative prediction result card with confidence gauge."""
    is_positive = result.sentiment == "positive"
    card_cls = "result-positive" if is_positive else "result-negative"
    emoji = "😊" if is_positive else "😞"
    title = "POSITIVE SENTIMENT" if is_positive else "NEGATIVE SENTIMENT"
    message = (
        "Great! This review expresses a positive opinion about the movie."
        if is_positive
        else "This review expresses a negative opinion about the movie."
    )
    fill_cls = "gauge-fill-pos" if is_positive else "gauge-fill-neg"

    if result.confidence is not None:
        conf_pct = max(0.0, min(100.0, result.confidence))
        conf_display = f"{conf_pct:.2f}%"
    else:
        conf_pct = 0.0
        conf_display = "N/A"

    word_count = len(result.review.split())

    render_html(
        f"""
        <div class="result-card {card_cls}">
          <div class="result-header">
            <div class="result-title-wrap">
              <div class="result-emoji">{emoji}</div>
              <div>
                <h3 class="result-label">{title}</h3>
                <p class="result-sub">{message}</p>
              </div>
            </div>
            <div class="confidence-chip">
              <div class="confidence-chip-label">Model Confidence</div>
              <div class="confidence-chip-val">{conf_display}</div>
            </div>
          </div>
          <div class="gauge-track" title="Confidence Score: {conf_display}">
            <div class="{fill_cls}" style="width: {conf_pct:.2f}%;"></div>
          </div>
          <div class="result-metrics">
            <div class="mini-metric">
              <div class="mini-metric-label">Predicted Label</div>
              <div class="mini-metric-val">{html.escape(result.sentiment.upper())}</div>
            </div>
            <div class="mini-metric">
              <div class="mini-metric-label">Words Analyzed</div>
              <div class="mini-metric-val">{word_count}</div>
            </div>
            <div class="mini-metric">
              <div class="mini-metric-label">API Latency</div>
              <div class="mini-metric-val">{result.latency_ms} ms</div>
            </div>
          </div>
        </div>
        """
    )


def render_history_section(
    history: list[PredictionHistoryItem],
    total_predictions: int | None,
) -> None:
    """Render database-backed review history with summary metrics and sentiment cards."""
    total = len(history)
    pos_count = sum(1 for item in history if item.sentiment == "positive")
    neg_count = total - pos_count
    total_display = str(total_predictions) if total_predictions is not None else "N/A"

    render_html(
        f"""
        <div class="stats-strip">
          <div class="stat-tile">
            <div class="stat-label">Reviews Analyzed</div>
            <div class="stat-value">{total_display}</div>
          </div>
          <div class="stat-tile">
            <div class="stat-label">Positive 😊</div>
            <div class="stat-value" style="color: #4ade80;">{pos_count}</div>
          </div>
          <div class="stat-tile">
            <div class="stat-label">Negative 😞</div>
            <div class="stat-value" style="color: #f87171;">{neg_count}</div>
          </div>
        </div>
        """
    )

    for item in history:
        sentiment = item.sentiment
        is_pos = sentiment == "positive"
        card_cls = "history-card-pos" if is_pos else "history-card-neg"
        badge_cls = "history-badge-pos" if is_pos else "history-badge-neg"
        badge_text = "😊 POSITIVE" if is_pos else "😞 NEGATIVE"
        conf = item.confidence
        conf_text = f"{conf:.2f}% confidence" if isinstance(conf, (int, float)) else "Confidence N/A"
        timestamp = html.escape(item.created_at.strftime("%b %d, %Y · %I:%M %p"))
        review_safe = html.escape(item.review)

        render_html(
            f"""
            <div class="history-card {card_cls}">
              <div class="history-top">
                <span class="{badge_cls}">#{item.id} · {badge_text}</span>
                <span class="history-meta">{conf_text} · {timestamp}</span>
              </div>
              <p class="history-review">{review_safe}</p>
            </div>
            """
        )

