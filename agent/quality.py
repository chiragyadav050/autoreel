import base64
import json
import os

from google import genai
from google.genai import types

_client: genai.Client | None = None

QUALITY_PROMPT = """You are a luxury car content quality controller for a premium Instagram brand.
Score this image 1-10 on:
1. Visual quality (sharpness, lighting, composition)
2. Brand fit (dark luxury aesthetic, cinematic feel)
3. Instagram hook strength (would someone stop scrolling?)

Respond ONLY with JSON: {"score": X, "reason": "one line", "approve": true/false}
Approve if score >= 7. Reject if < 7."""


def _get_client() -> genai.Client:
    global _client
    if _client is None:
        _client = genai.Client(
            vertexai=True,
            project=os.getenv("GOOGLE_CLOUD_PROJECT"),
            location=os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1"),
        )
    return _client


def score_single_image(image_path: str) -> dict:
    """Send image to Gemini Vision. Returns {"score": X, "reason": "...", "approve": bool}."""
    with open(image_path, "rb") as f:
        image_data = f.read()

    ext = os.path.splitext(image_path)[1].lower()
    media_type = "image/jpeg" if ext in (".jpg", ".jpeg") else "image/png"

    response = _get_client().models.generate_content(
        model="gemini-2.5-pro",
        contents=[
            types.Part.from_bytes(data=image_data, mime_type=media_type),
            QUALITY_PROMPT,
        ],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
        ),
    )

    try:
        return json.loads(response.text)
    except json.JSONDecodeError:
        # Fallback if Gemini doesn't return clean JSON
        text = response.text.strip()
        if text.startswith("```"):
            text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()
        return json.loads(text)


def score_content(image_paths: list[str]) -> tuple[str, float]:
    """Score all image variants. Returns (best_image_path, best_score)."""
    if not image_paths:
        raise ValueError("score_content requires at least one image path")

    best_path = image_paths[0]
    best_score = 0.0

    for path in image_paths:
        try:
            result = score_single_image(path)
            score = float(result.get("score", 0))
            print(f"[QUALITY] {os.path.basename(path)}: {score}/10 — {result.get('reason', '')}")
            if score > best_score:
                best_score = score
                best_path = path
        except Exception as e:
            print(f"[ERROR] Quality scoring failed for {path}: {e}")

    return best_path, best_score
