"""HTTP client helpers for integrating MovieMind with the FastAPI backend."""

from __future__ import annotations

import os
import time
from dataclasses import dataclass
from typing import Optional

import requests

DEFAULT_API_URL = os.getenv("MOVIEMIND_API_URL", "http://127.0.0.1:8000").rstrip("/")


class BackendError(Exception):
    """Raised when the FastAPI backend is unreachable or returns an error."""


@dataclass
class PredictionResult:
    """Structured response returned by the FastAPI /predict endpoint."""

    review: str
    sentiment: str
    confidence: Optional[float]
    latency_ms: float
    raw_response: dict


def check_backend_health(api_url: str = DEFAULT_API_URL, timeout: float = 2.5) -> tuple[bool, str]:
    """Check whether the FastAPI backend root endpoint is reachable."""
    base_url = api_url.rstrip("/")
    try:
        response = requests.get(f"{base_url}/", timeout=timeout)
        response.raise_for_status()
        payload = response.json()
        message = payload.get("message", "FastAPI backend is online")
        return True, str(message)
    except requests.exceptions.ConnectionError:
        return False, f"Cannot connect to FastAPI server at {base_url}"
    except requests.exceptions.Timeout:
        return False, f"Connection to {base_url} timed out"
    except requests.exceptions.RequestException as exc:
        return False, f"Backend error: {exc}"
    except ValueError:
        return False, "Backend returned non-JSON health response"


def analyze_review(review: str, api_url: str = DEFAULT_API_URL, timeout: float = 10.0) -> PredictionResult:
    """Send a movie review to the FastAPI POST /predict endpoint."""
    base_url = api_url.rstrip("/")
    endpoint = f"{base_url}/predict"
    start = time.perf_counter()

    try:
        response = requests.post(
            endpoint,
            json={"review": review},
            headers={"Content-Type": "application/json"},
            timeout=timeout,
        )
    except requests.exceptions.ConnectionError as exc:
        raise BackendError(
            f"Unable to reach the FastAPI backend at `{base_url}`. "
            "Please ensure the FastAPI server is running (`uvicorn api.main:app --reload`)."
        ) from exc
    except requests.exceptions.Timeout as exc:
        raise BackendError(
            "The FastAPI backend took too long to respond. Please try again."
        ) from exc
    except requests.exceptions.RequestException as exc:
        raise BackendError(f"Request to FastAPI failed: {exc}") from exc

    latency_ms = round((time.perf_counter() - start) * 1000, 1)

    if response.status_code != 200:
        raise BackendError(
            f"FastAPI returned HTTP {response.status_code}: {response.text[:250]}"
        )

    try:
        payload = response.json()
    except ValueError as exc:
        raise BackendError("FastAPI returned an invalid JSON response.") from exc

    if "error" in payload:
        raise BackendError(str(payload["error"]))

    sentiment = str(payload.get("sentiment", "")).strip().lower()
    if sentiment not in {"positive", "negative"}:
        raise BackendError(f"Unexpected sentiment value from API: {payload}")

    confidence_raw = payload.get("confidence")
    confidence: Optional[float] = None
    if confidence_raw is not None:
        try:
            confidence = float(confidence_raw)
        except (TypeError, ValueError):
            confidence = None

    return PredictionResult(
        review=str(payload.get("review", review)),
        sentiment=sentiment,
        confidence=confidence,
        latency_ms=latency_ms,
        raw_response=payload,
    )

