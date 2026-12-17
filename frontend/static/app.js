(function () {
  'use strict';

  const config = window.REELREVIEW_CONFIG || {};
 const configuredApiUrl = config.apiUrl || '';

function resolveBrowserApiUrl(rawUrl) {
  if (!rawUrl || rawUrl === '/') {
    return window.location.origin;
  }

  try {
    const parsed = new URL(rawUrl, window.location.origin);

    if (
      parsed.hostname === 'backend' ||
      parsed.hostname === 'localhost' ||
      parsed.hostname === '127.0.0.1'
    ) {
      return window.location.origin;
    }

    return parsed.origin;
  } catch (_err) {
    return window.location.origin;
  }
}

const API_BASE_URL = resolveBrowserApiUrl(configuredApiUrl);
const PREDICT_ENDPOINT = API_BASE_URL + '/predict';

  const mobileMenuBtn = document.getElementById('mobile-menu-btn');
  const mobileNav = document.getElementById('mobile-nav');
  const siteHeader = document.querySelector('header');
  const reviewInput = document.getElementById('review-input');
  const charCounter = document.getElementById('char-counter');
  const inputError = document.getElementById('input-error');
  const reviewForm = document.getElementById('review-form');
  const btnSamplePositive = document.getElementById('btn-sample-positive');
  const btnSampleNegative = document.getElementById('btn-sample-negative');
  const btnClear = document.getElementById('btn-clear');
  const btnAnalyze = document.getElementById('btn-analyze');
  const btnAnalyzeLabel = document.getElementById('btn-analyze-label');
  const btnAnalyzeSpinner = document.getElementById('btn-analyze-spinner');
  const resultRegion = document.getElementById('result-region');
  const resultPositive = document.getElementById('result-positive');
  const resultNegative = document.getElementById('result-negative');
  const resultError = document.getElementById('result-error');
  const resultErrorMessage = document.getElementById('result-error-message');
  const positiveConfidence = document.getElementById('positive-confidence');
  const negativeConfidence = document.getElementById('negative-confidence');
  const recentEmpty = document.getElementById('recent-empty');
  const recentList = document.getElementById('recent-list');

  const SAMPLE_POSITIVE = 'The movie was fantastic. The acting and storyline were amazing!';
  const SAMPLE_NEGATIVE = 'The movie was boring and a complete waste of time.';

  let isSubmitting = false;

  if (mobileMenuBtn && mobileNav) {
    mobileMenuBtn.addEventListener('click', function () {
      const isHidden = mobileNav.hasAttribute('hidden');
      if (isHidden) {
        mobileNav.removeAttribute('hidden');
        mobileMenuBtn.setAttribute('aria-expanded', 'true');
      } else {
        mobileNav.setAttribute('hidden', '');
        mobileMenuBtn.setAttribute('aria-expanded', 'false');
      }
    });

    mobileNav.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        mobileNav.setAttribute('hidden', '');
        mobileMenuBtn.setAttribute('aria-expanded', 'false');
      });
    });
  }

  function scrollToSection(targetId) {
    if (targetId === 'home') {
      window.scrollTo({ top: 0, behavior: 'smooth' });
      return;
    }

    const target = document.getElementById(targetId);
    if (!target) {
      return;
    }

    const headerOffset = siteHeader ? siteHeader.offsetHeight : 0;
    const targetTop = target.getBoundingClientRect().top + window.scrollY - headerOffset;
    window.scrollTo({
      top: Math.max(0, targetTop),
      behavior: 'smooth',
    });

    if (targetId === 'analyze' && reviewInput) {
      setTimeout(function () {
        try {
          reviewInput.focus({ preventScroll: true });
        } catch (_err) {
          reviewInput.focus();
        }
      }, 250);
    }
  }

  document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
    anchor.addEventListener('click', function (e) {
      const href = anchor.getAttribute('href');
      if (!href || href === '#') {
        return;
      }
      const targetId = href.slice(1);
      const target = document.getElementById(targetId);
      if (!target) {
        return;
      }
      e.preventDefault();
      scrollToSection(targetId);
    });
  });

  function updateCharCounter() {
    const len = reviewInput.value.length;
    charCounter.textContent = len === 1 ? '1 character' : len + ' characters';
    if (reviewInput.value.trim().length > 0) {
      inputError.setAttribute('hidden', '');
      reviewInput.removeAttribute('aria-invalid');
    }
  }

  function hideResults() {
    resultPositive.setAttribute('hidden', '');
    resultNegative.setAttribute('hidden', '');
    if (resultError) {
      resultError.setAttribute('hidden', '');
    }
    positiveConfidence.setAttribute('hidden', '');
    positiveConfidence.textContent = '';
    negativeConfidence.setAttribute('hidden', '');
    negativeConfidence.textContent = '';
  }

  function showBackendError(message) {
    hideResults();
    if (resultError && resultErrorMessage) {
      resultErrorMessage.textContent = message;
      resultError.removeAttribute('hidden');
    }
  }

  function setLoadingState(loading) {
    isSubmitting = loading;
    if (resultRegion) {
      resultRegion.setAttribute('aria-busy', loading ? 'true' : 'false');
    }
    if (btnAnalyze) {
      btnAnalyze.disabled = loading;
      btnAnalyze.classList.toggle('opacity-75', loading);
      btnAnalyze.classList.toggle('cursor-not-allowed', loading);
    }
    if (btnAnalyzeLabel) {
      btnAnalyzeLabel.textContent = loading ? 'Analyzing...' : 'Analyze Sentiment';
    }
    if (btnAnalyzeSpinner) {
      if (loading) {
        btnAnalyzeSpinner.removeAttribute('hidden');
      } else {
        btnAnalyzeSpinner.setAttribute('hidden', '');
      }
    }
  }

  function addRecentEntry(text, sentiment, confidence) {
    recentEmpty.setAttribute('hidden', '');
    recentList.removeAttribute('hidden');

    const li = document.createElement('li');
    li.className = 'rounded-md bg-dark-surface-container-low border border-dark-outline-variant p-gutter-md flex flex-col sm:flex-row sm:items-center justify-between gap-gutter-md';

    const textEl = document.createElement('p');
    textEl.className = 'font-body text-body-md text-dark-on-surface flex-1 text-pretty';
    textEl.setAttribute('data-design-text-token', 'body-md');
    textEl.textContent = text;

    const metaWrap = document.createElement('div');
    metaWrap.className = 'flex items-center gap-gutter-sm shrink-0';

    const badge = document.createElement('span');
    const isPos = sentiment === 'Positive';
    badge.setAttribute('data-component-id', isPos ? 'badge-positive' : 'badge-negative');
    badge.setAttribute('data-component-type', 'badge');
    badge.setAttribute('data-component-variant', isPos ? 'success' : 'error');
    badge.setAttribute('role', 'status');
    badge.className = isPos
      ? 'inline-flex items-center gap-gutter-xs px-2.5 py-1 rounded-sm bg-positive-container text-on-positive-container border border-positive/30'
      : 'inline-flex items-center gap-gutter-xs px-2.5 py-1 rounded-sm bg-negative-container text-on-negative-container border border-negative/30';

    const icon = document.createElement('span');
    icon.className = isPos
      ? 'material-symbols-outlined text-label-lg text-positive'
      : 'material-symbols-outlined text-label-lg text-negative';
    icon.setAttribute('aria-hidden', 'true');
    icon.textContent = isPos ? 'sentiment_satisfied' : 'sentiment_dissatisfied';

    const label = document.createElement('span');
    label.className = 'font-label text-label-sm';
    label.setAttribute('data-design-text-token', 'label-sm');
    label.textContent = sentiment;

    badge.appendChild(icon);
    badge.appendChild(label);
    metaWrap.appendChild(badge);

    if (typeof confidence === 'number' && Number.isFinite(confidence)) {
      const confEl = document.createElement('span');
      confEl.className = 'font-mono text-mono-md text-dark-on-surface-variant tabular-nums';
      confEl.setAttribute('data-design-text-token', 'mono-md');
      confEl.textContent = confidence.toFixed(2) + '%';
      metaWrap.appendChild(confEl);
    }

    li.appendChild(textEl);
    li.appendChild(metaWrap);
    recentList.insertBefore(li, recentList.firstChild);
  }

  async function predictSentiment(text) {
    const controller = new AbortController();
    const timeoutId = setTimeout(function () {
      controller.abort();
    }, 15000);

    try {
      const response = await fetch(PREDICT_ENDPOINT, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ review: text }),
        signal: controller.signal,
      });

      let payload;
      try {
        payload = await response.json();
      } catch (_jsonErr) {
        throw new Error('The prediction server returned an invalid response.');
      }

      if (!response.ok) {
        const detail = payload && (payload.detail || payload.error);
        throw new Error(detail ? String(detail) : 'Prediction request failed with status ' + response.status + '.');
      }

      if (payload && payload.error) {
        throw new Error(String(payload.error));
      }

      const rawSentiment = payload && typeof payload.sentiment === 'string'
        ? payload.sentiment.trim().toLowerCase()
        : '';

      if (rawSentiment !== 'positive' && rawSentiment !== 'negative') {
        throw new Error('Unexpected sentiment response from backend.');
      }

      const hasConfidence = payload && typeof payload.confidence === 'number' && Number.isFinite(payload.confidence);
      const confidence = hasConfidence ? payload.confidence : null;

      return {
        review: payload && typeof payload.review === 'string' ? payload.review : text,
        sentiment: rawSentiment === 'positive' ? 'Positive' : 'Negative',
        confidence: confidence,
      };
    } catch (err) {
      if (err && err.name === 'AbortError') {
        throw new Error('The backend took too long to respond. Please try again.');
      }
      if (err instanceof TypeError) {
        throw new Error('Unable to connect to the ML backend at ' + API_BASE_URL + '. Please ensure the FastAPI server is running.');
      }
      throw err;
    } finally {
      clearTimeout(timeoutId);
    }
  }

  reviewInput.addEventListener('input', updateCharCounter);

  btnSamplePositive.addEventListener('click', function () {
    reviewInput.value = SAMPLE_POSITIVE;
    updateCharCounter();
    hideResults();
    reviewInput.focus();
  });

  btnSampleNegative.addEventListener('click', function () {
    reviewInput.value = SAMPLE_NEGATIVE;
    updateCharCounter();
    hideResults();
    reviewInput.focus();
  });

  btnClear.addEventListener('click', function () {
    reviewInput.value = '';
    updateCharCounter();
    hideResults();
    inputError.setAttribute('hidden', '');
    reviewInput.removeAttribute('aria-invalid');
    reviewInput.focus();
  });

  reviewForm.addEventListener('submit', async function (e) {
    e.preventDefault();
    if (isSubmitting) {
      return;
    }

    const text = reviewInput.value.trim();
    if (!text) {
      inputError.removeAttribute('hidden');
      reviewInput.setAttribute('aria-invalid', 'true');
      hideResults();
      reviewInput.focus();
      return;
    }

    inputError.setAttribute('hidden', '');
    reviewInput.removeAttribute('aria-invalid');
    hideResults();
    setLoadingState(true);

    try {
      const result = await predictSentiment(text);

      if (result.sentiment === 'Positive') {
        if (result.confidence !== null) {
          positiveConfidence.textContent = 'Confidence: ' + result.confidence.toFixed(2) + '%';
          positiveConfidence.removeAttribute('hidden');
        }
        resultPositive.removeAttribute('hidden');
      } else {
        if (result.confidence !== null) {
          negativeConfidence.textContent = 'Confidence: ' + result.confidence.toFixed(2) + '%';
          negativeConfidence.removeAttribute('hidden');
        }
        resultNegative.removeAttribute('hidden');
      }

      addRecentEntry(result.review, result.sentiment, result.confidence);
    } catch (err) {
      const msg = err && err.message ? err.message : 'Unable to analyze review right now.';
      showBackendError(msg);
    } finally {
      setLoadingState(false);
    }
  });
})();

