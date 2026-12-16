"""Custom CSS and visual styling for MovieMind AI Movie Review Analyzer."""

CINEMA_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
  --bg-void: #05030c;
  --bg-deep-purple: #120929;
  --bg-deep-blue: #091534;
  --card-bg: rgba(16, 13, 36, 0.78);
  --card-border: rgba(139, 92, 246, 0.24);
  --text-primary: #f8fafc;
  --text-secondary: #cbd5e1;
  --text-muted: #94a3b8;
  --accent-purple: #8b5cf6;
  --accent-violet: #a855f7;
  --accent-blue: #3b82f6;
  --accent-gold: #fbbf24;
  --pos-green: #22c55e;
  --neg-red: #ef4444;
}

html {
  scroll-behavior: smooth;
}

/* Global App Background with Cinematic Spotlights */
[data-testid="stAppViewContainer"] {
  background-color: var(--bg-void);
  background-image:
    radial-gradient(ellipse 80% 50% at 15% -5%, rgba(124, 58, 237, 0.28), transparent 60%),
    radial-gradient(ellipse 70% 45% at 88% 8%, rgba(37, 99, 235, 0.26), transparent 60%),
    radial-gradient(ellipse 65% 50% at 50% 95%, rgba(109, 40, 217, 0.20), transparent 65%),
    linear-gradient(160deg, #04020a 0%, #0d0720 46%, #07122c 100%);
  background-attachment: fixed;
  color: var(--text-primary);
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

[data-testid="stHeader"] {
  background: rgba(5, 3, 12, 0.55);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid rgba(139, 92, 246, 0.12);
}

#MainMenu, footer {
  visibility: hidden;
}

.block-container {
  max-width: 1180px;
  padding-top: 1.5rem;
  padding-bottom: 3.5rem;
}

/* Top Navigation / Status Strip */
.top-bar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  padding: 0.75rem 1.2rem;
  margin-bottom: 1.4rem;
  border-radius: 16px;
  background: rgba(15, 11, 34, 0.75);
  border: 1px solid rgba(139, 92, 246, 0.22);
  backdrop-filter: blur(14px);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
}

.brand-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.55rem;
  font-weight: 700;
  font-size: 0.95rem;
  letter-spacing: 0.04em;
  color: #f8fafc;
}

.brand-badge {
  background: linear-gradient(135deg, #7c3aed, #2563eb);
  padding: 0.22rem 0.6rem;
  border-radius: 999px;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #ffffff;
}

.status-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.35rem 0.85rem;
  border-radius: 999px;
  font-size: 0.82rem;
  font-weight: 600;
}

.status-online {
  background: rgba(34, 197, 94, 0.14);
  border: 1px solid rgba(34, 197, 94, 0.42);
  color: #86efac;
}

.status-offline {
  background: rgba(239, 68, 68, 0.14);
  border: 1px solid rgba(239, 68, 68, 0.42);
  color: #fca5a5;
}

.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  display: inline-block;
}

.status-online .status-dot {
  background: #22c55e;
  box-shadow: 0 0 10px #22c55e;
}

.status-offline .status-dot {
  background: #ef4444;
  box-shadow: 0 0 10px #ef4444;
}

/* Cinema Hero Section */
.hero-shell {
  position: relative;
  overflow: hidden;
  border-radius: 26px;
  padding: 2.8rem 2.5rem 2.5rem;
  margin-bottom: 1.8rem;
  background:
    radial-gradient(circle at 85% 20%, rgba(168, 85, 247, 0.24), transparent 45%),
    radial-gradient(circle at 12% 85%, rgba(59, 130, 246, 0.22), transparent 48%),
    linear-gradient(135deg, rgba(18, 12, 42, 0.92) 0%, rgba(10, 17, 44, 0.94) 100%);
  border: 1px solid rgba(167, 139, 250, 0.28);
  box-shadow:
    0 28px 70px rgba(0, 0, 0, 0.6),
    inset 0 1px 0 rgba(255, 255, 255, 0.08);
}

.filmstrip-top {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 10px;
  background-image: repeating-linear-gradient(
    90deg,
    rgba(255, 255, 255, 0.14) 0px,
    rgba(255, 255, 255, 0.14) 14px,
    transparent 14px,
    transparent 26px
  );
  border-bottom: 1px solid rgba(139, 92, 246, 0.25);
}

.hero-eyebrow {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  padding: 0.35rem 0.9rem;
  border-radius: 999px;
  background: rgba(139, 92, 246, 0.18);
  border: 1px solid rgba(167, 139, 250, 0.38);
  color: #ddd6fe;
  font-size: 0.8rem;
  font-weight: 600;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  margin-bottom: 1rem;
}

.hero-title {
  font-family: 'Cinzel', 'Plus Jakarta Sans', serif;
  font-size: clamp(2rem, 4.2vw, 3.15rem);
  font-weight: 800;
  line-height: 1.15;
  margin: 0 0 0.9rem 0;
  background: linear-gradient(120deg, #ffffff 10%, #ddd6fe 52%, #93c5fd 95%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  letter-spacing: 0.01em;
}

.hero-subtitle {
  font-size: clamp(1.02rem, 1.8vw, 1.25rem);
  line-height: 1.6;
  color: #cbd5e1;
  max-width: 760px;
  margin: 0 0 1.25rem 0;
}

.hero-welcome {
  font-size: 0.97rem;
  line-height: 1.65;
  color: #94a3b8;
  max-width: 780px;
  margin: 0 0 1.7rem 0;
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 1rem;
}

.hero-cta {
  display: inline-flex;
  align-items: center;
  gap: 0.6rem;
  padding: 0.85rem 1.7rem;
  border-radius: 14px;
  background: linear-gradient(135deg, #7c3aed 0%, #4f46e5 55%, #2563eb 100%);
  color: #ffffff !important;
  text-decoration: none !important;
  font-weight: 700;
  font-size: 1rem;
  letter-spacing: 0.02em;
  box-shadow: 0 12px 30px rgba(99, 102, 241, 0.42);
  transition: transform 0.25s ease, box-shadow 0.25s ease, filter 0.25s ease;
}

.hero-cta:hover {
  transform: translateY(-3px);
  box-shadow: 0 18px 40px rgba(124, 58, 237, 0.58);
  filter: brightness(1.08);
}

.hero-secondary-tag {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  padding: 0.72rem 1.15rem;
  border-radius: 12px;
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid rgba(148, 163, 184, 0.22);
  color: #e2e8f0;
  font-size: 0.9rem;
  font-weight: 500;
}

/* Section Headers */
.section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.6rem;
  margin: 2.1rem 0 1rem 0;
}

.section-title {
  font-size: 1.38rem;
  font-weight: 700;
  color: #f8fafc;
  margin: 0;
  display: flex;
  align-items: center;
  gap: 0.55rem;
}

.section-caption {
  font-size: 0.92rem;
  color: #94a3b8;
  margin: 0.15rem 0 0 0;
}

/* Glass Cards */
.cinema-card {
  background: linear-gradient(155deg, rgba(22, 16, 46, 0.82), rgba(10, 16, 38, 0.88));
  border: 1px solid rgba(139, 92, 246, 0.22);
  border-radius: 18px;
  padding: 1.35rem 1.4rem;
  box-shadow: 0 14px 36px rgba(0, 0, 0, 0.38);
  backdrop-filter: blur(12px);
  transition: transform 0.28s ease, border-color 0.28s ease, box-shadow 0.28s ease;
  height: 100%;
}

.cinema-card:hover {
  transform: translateY(-4px);
  border-color: rgba(167, 139, 250, 0.52);
  box-shadow: 0 22px 46px rgba(88, 28, 135, 0.28);
}

.step-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 38px;
  height: 38px;
  border-radius: 11px;
  background: linear-gradient(135deg, rgba(139, 92, 246, 0.3), rgba(59, 130, 246, 0.3));
  border: 1px solid rgba(167, 139, 250, 0.4);
  font-size: 1.15rem;
  margin-bottom: 0.8rem;
}

.card-heading {
  font-size: 1.05rem;
  font-weight: 700;
  color: #f8fafc;
  margin: 0 0 0.45rem 0;
}

.card-body {
  font-size: 0.91rem;
  line-height: 1.6;
  color: #cbd5e1;
  margin: 0;
}

/* Sentiment Showcase Cards */
.sentiment-guide-pos {
  background: linear-gradient(145deg, rgba(6, 78, 59, 0.38), rgba(9, 20, 38, 0.9));
  border: 1px solid rgba(34, 197, 94, 0.38);
  border-radius: 18px;
  padding: 1.35rem 1.45rem;
  box-shadow: 0 14px 36px rgba(0, 0, 0, 0.35);
  transition: transform 0.28s ease, border-color 0.28s ease, box-shadow 0.28s ease;
}

.sentiment-guide-pos:hover {
  transform: translateY(-4px);
  border-color: rgba(74, 222, 128, 0.72);
  box-shadow: 0 20px 44px rgba(22, 163, 74, 0.2);
}

.sentiment-guide-neg {
  background: linear-gradient(145deg, rgba(127, 29, 29, 0.38), rgba(14, 15, 36, 0.9));
  border: 1px solid rgba(239, 68, 68, 0.38);
  border-radius: 18px;
  padding: 1.35rem 1.45rem;
  box-shadow: 0 14px 36px rgba(0, 0, 0, 0.35);
  transition: transform 0.28s ease, border-color 0.28s ease, box-shadow 0.28s ease;
}

.sentiment-guide-neg:hover {
  transform: translateY(-4px);
  border-color: rgba(248, 113, 113, 0.72);
  box-shadow: 0 20px 44px rgba(220, 38, 38, 0.2);
}

.guide-quote {
  margin-top: 0.8rem;
  padding: 0.65rem 0.85rem;
  border-radius: 10px;
  background: rgba(0, 0, 0, 0.28);
  font-size: 0.86rem;
  font-style: italic;
  color: #e2e8f0;
}

/* Analyzer Panel Wrapper */
.analyzer-banner {
  background: linear-gradient(135deg, rgba(24, 17, 52, 0.85), rgba(11, 18, 43, 0.88));
  border: 1px solid rgba(139, 92, 246, 0.3);
  border-radius: 20px;
  padding: 1.35rem 1.5rem 1.1rem;
  margin-bottom: 1rem;
  box-shadow: 0 18px 42px rgba(0, 0, 0, 0.42);
}

/* Streamlit TextArea Styling */
div[data-testid="stTextArea"] textarea {
  background: rgba(9, 7, 22, 0.88) !important;
  color: #f8fafc !important;
  border: 1.5px solid rgba(139, 92, 246, 0.34) !important;
  border-radius: 16px !important;
  padding: 1rem 1.15rem !important;
  font-size: 1rem !important;
  line-height: 1.65 !important;
  box-shadow: inset 0 4px 16px rgba(0, 0, 0, 0.45) !important;
  transition: border-color 0.25s ease, box-shadow 0.25s ease !important;
}

div[data-testid="stTextArea"] textarea:focus {
  border-color: #a855f7 !important;
  box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.26), inset 0 4px 16px rgba(0, 0, 0, 0.45) !important;
}

div[data-testid="stTextArea"] textarea::placeholder {
  color: #64748b !important;
}

/* Streamlit Buttons */
div.stButton > button {
  border-radius: 13px !important;
  font-weight: 600 !important;
  padding: 0.62rem 1.25rem !important;
  border: 1px solid rgba(139, 92, 246, 0.32) !important;
  background: rgba(24, 19, 52, 0.85) !important;
  color: #f1f5f9 !important;
  transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease, background 0.2s ease !important;
}

div.stButton > button:hover {
  transform: translateY(-2px);
  border-color: rgba(167, 139, 250, 0.7) !important;
  background: rgba(38, 29, 78, 0.95) !important;
  box-shadow: 0 8px 22px rgba(99, 102, 241, 0.25) !important;
}

div.stButton > button[kind="primary"] {
  background: linear-gradient(135deg, #7c3aed 0%, #4f46e5 55%, #2563eb 100%) !important;
  border: none !important;
  color: #ffffff !important;
  box-shadow: 0 10px 26px rgba(109, 40, 217, 0.42) !important;
}

div.stButton > button[kind="primary"]:hover {
  filter: brightness(1.08);
  box-shadow: 0 14px 34px rgba(124, 58, 237, 0.56) !important;
}

/* Prediction Result Cards */
.result-card {
  border-radius: 22px;
  padding: 1.8rem 1.9rem;
  margin-top: 1rem;
  margin-bottom: 1.2rem;
  backdrop-filter: blur(14px);
  animation: fadeSlideUp 0.38s ease-out;
}

@keyframes fadeSlideUp {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.result-positive {
  background: linear-gradient(145deg, rgba(6, 78, 59, 0.55) 0%, rgba(7, 25, 34, 0.92) 100%);
  border: 1.5px solid rgba(34, 197, 94, 0.62);
  box-shadow: 0 22px 55px rgba(22, 163, 74, 0.22);
}

.result-negative {
  background: linear-gradient(145deg, rgba(127, 29, 29, 0.55) 0%, rgba(22, 11, 28, 0.92) 100%);
  border: 1.5px solid rgba(239, 68, 68, 0.62);
  box-shadow: 0 22px 55px rgba(220, 38, 38, 0.22);
}

.result-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 1rem;
}

.result-title-wrap {
  display: flex;
  align-items: center;
  gap: 0.9rem;
}

.result-emoji {
  font-size: 2.7rem;
  line-height: 1;
}

.result-label {
  font-size: 1.55rem;
  font-weight: 800;
  letter-spacing: 0.04em;
  margin: 0;
}

.result-positive .result-label {
  color: #4ade80;
}

.result-negative .result-label {
  color: #f87171;
}

.result-sub {
  font-size: 0.98rem;
  color: #e2e8f0;
  margin: 0.25rem 0 0 0;
}

.confidence-chip {
  padding: 0.55rem 1.05rem;
  border-radius: 14px;
  background: rgba(0, 0, 0, 0.35);
  border: 1px solid rgba(255, 255, 255, 0.14);
  text-align: right;
}

.confidence-chip-label {
  font-size: 0.72rem;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #94a3b8;
}

.confidence-chip-val {
  font-family: 'JetBrains Mono', monospace;
  font-size: 1.4rem;
  font-weight: 700;
  color: #ffffff;
}

.gauge-track {
  width: 100%;
  height: 13px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.1);
  overflow: hidden;
  margin-top: 1.25rem;
}

.gauge-fill-pos {
  height: 100%;
  border-radius: 999px;
  background: linear-gradient(90deg, #16a34a, #4ade80, #86efac);
  box-shadow: 0 0 14px rgba(74, 222, 128, 0.65);
}

.gauge-fill-neg {
  height: 100%;
  border-radius: 999px;
  background: linear-gradient(90deg, #dc2626, #f87171, #fca5a5);
  box-shadow: 0 0 14px rgba(248, 113, 113, 0.65);
}

.result-metrics {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0.8rem;
  margin-top: 1.15rem;
}

.mini-metric {
  background: rgba(0, 0, 0, 0.28);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  padding: 0.65rem 0.9rem;
}

.mini-metric-label {
  font-size: 0.74rem;
  color: #94a3b8;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.mini-metric-val {
  font-family: 'JetBrains Mono', monospace;
  font-size: 1rem;
  font-weight: 600;
  color: #f8fafc;
  margin-top: 0.18rem;
}

/* Sample Review Cards */
.sample-card {
  background: rgba(16, 13, 36, 0.76);
  border: 1px solid rgba(139, 92, 246, 0.22);
  border-radius: 16px;
  padding: 1rem 1.1rem;
  margin-bottom: 0.6rem;
  transition: transform 0.22s ease, border-color 0.22s ease;
}

.sample-card:hover {
  transform: translateY(-2px);
  border-color: rgba(167, 139, 250, 0.48);
}

.sample-tag-pos {
  display: inline-block;
  font-size: 0.72rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.07em;
  color: #4ade80;
  background: rgba(34, 197, 94, 0.14);
  border: 1px solid rgba(34, 197, 94, 0.35);
  padding: 0.18rem 0.55rem;
  border-radius: 999px;
  margin-bottom: 0.45rem;
}

.sample-tag-neg {
  display: inline-block;
  font-size: 0.72rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.07em;
  color: #f87171;
  background: rgba(239, 68, 68, 0.14);
  border: 1px solid rgba(239, 68, 68, 0.35);
  padding: 0.18rem 0.55rem;
  border-radius: 999px;
  margin-bottom: 0.45rem;
}

.sample-text {
  font-size: 0.9rem;
  line-height: 1.55;
  color: #e2e8f0;
  margin: 0;
}

/* History Cards */
.history-card {
  border-radius: 16px;
  padding: 1rem 1.2rem;
  margin-bottom: 0.85rem;
  background: rgba(14, 11, 32, 0.82);
  transition: transform 0.22s ease, box-shadow 0.22s ease;
}

.history-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 28px rgba(0, 0, 0, 0.42);
}

.history-card-pos {
  border: 1px solid rgba(34, 197, 94, 0.34);
  border-left: 4px solid #22c55e;
}

.history-card-neg {
  border: 1px solid rgba(239, 68, 68, 0.34);
  border-left: 4px solid #ef4444;
}

.history-top {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.6rem;
  margin-bottom: 0.55rem;
}

.history-badge-pos {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  padding: 0.24rem 0.72rem;
  border-radius: 999px;
  background: rgba(34, 197, 94, 0.16);
  color: #4ade80;
  font-size: 0.78rem;
  font-weight: 700;
}

.history-badge-neg {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  padding: 0.24rem 0.72rem;
  border-radius: 999px;
  background: rgba(239, 68, 68, 0.16);
  color: #f87171;
  font-size: 0.78rem;
  font-weight: 700;
}

.history-meta {
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.8rem;
  color: #94a3b8;
}

.history-review {
  font-size: 0.94rem;
  line-height: 1.55;
  color: #e2e8f0;
  margin: 0;
}

.stats-strip {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0.85rem;
  margin-bottom: 1rem;
}

.stat-tile {
  background: rgba(16, 13, 36, 0.78);
  border: 1px solid rgba(139, 92, 246, 0.22);
  border-radius: 14px;
  padding: 0.85rem 1.05rem;
}

.stat-label {
  font-size: 0.78rem;
  color: #94a3b8;
  text-transform: uppercase;
  letter-spacing: 0.06em;
}

.stat-value {
  font-family: 'JetBrains Mono', monospace;
  font-size: 1.35rem;
  font-weight: 700;
  color: #f8fafc;
  margin-top: 0.18rem;
}

.footer-note {
  text-align: center;
  color: #64748b;
  font-size: 0.84rem;
  margin-top: 2.5rem;
  padding-top: 1.2rem;
  border-top: 1px solid rgba(139, 92, 246, 0.16);
}

@media (max-width: 768px) {
  .hero-shell {
    padding: 2rem 1.35rem 1.75rem;
  }
  .result-metrics,
  .stats-strip {
    grid-template-columns: 1fr;
  }
  .confidence-chip {
    text-align: left;
  }
}
</style>
"""

