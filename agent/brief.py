"""
agent/brief.py — v2
Generates a 3-scene brief for a 12-second beat-synced luxury car Reel.
Auth: Vertex AI service account.
"""
import json
import os

from google import genai

from agent.memory import get_recent_posts

_client: genai.Client | None = None


def _get_client() -> genai.Client:
    global _client
    if _client is None:
        _client = genai.Client(
            vertexai=True,
            project=os.getenv("GOOGLE_CLOUD_PROJECT"),
            location=os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1"),
        )
    return _client


def generate_brief() -> dict:
    """Generate a 3-scene brief for a 12-second beat-synced Reel."""
    recent = get_recent_posts(limit=5)
    last_cars = [p.get("car_model", "") for p in recent]

    prompt = f"""
You are an autonomous content director for a viral luxury car Instagram Reels account.
Generate a brief for a 12-second beat-synced Reel.

The Reel has this fixed structure — generate image + motion prompts for each:

MACRO_A — extreme macro close-up (flash cut 0.25s)
  Subject: one tiny car detail (exhaust tip end, chrome badge edge, brake disc surface,
  tyre sidewall lettering, carbon fibre weave, cooling duct mesh)

MACRO_B — extreme macro close-up (flash cut 0.25s)
  Subject: different tiny detail from MACRO_A (headlight projector lens, diffuser fin
  edge, door shut line, intake trumpet, wheel centre cap, splitter lip)

MACRO_C — extreme macro close-up (flash cut 0.25s)
  Subject: interior detail (steering wheel centre logo area, gear shift paddle back,
  instrument cluster glass, seat bolster stitching, door pull recess)

REVEAL — low angle rising reveal (2.75 seconds)
  The car reveals itself from ground level upward. Dark, atmospheric, editorial.

HERO — the main money shot (8 seconds, this is the Veo 3 clip)
  Best possible angle for this car. Slow cinematic push-in or low orbit.
  Veo 3 will generate audio automatically — include audio cues in motion_prompt.

RULES:
- Same car model across ALL scenes — perfect visual consistency
- Dark cinematic luxury aesthetic throughout — no daylight, no bright colours
- No people in any scene (avoids Veo content policy issues)
- Audio mood: phonk / dark_trap / cinematic (pick one that fits the car)
- Do NOT use these recently posted cars: {last_cars}
- Output ONLY valid JSON. Zero markdown. Zero explanation. No ```json fences.

{{
  "car_model": "exact full model name e.g. Lamborghini Urus Performante",
  "color": "specific finish e.g. matte carbon black",
  "vibe": "single mood word e.g. menacing",
  "audio_mood": "phonk",

  "macro_a": {{
    "detail": "what specific part e.g. exhaust tip end",
    "image_prompt": "150+ word extreme macro photography prompt — f/1.2 bokeh, ring flash, carbon detail, 4K..."
  }},
  "macro_b": {{
    "detail": "",
    "image_prompt": ""
  }},
  "macro_c": {{
    "detail": "",
    "image_prompt": ""
  }},
  "reveal": {{
    "image_prompt": "low angle front 3/4 rising reveal — dark wet tarmac, dramatic lighting, 4K..."
  }},
  "hero": {{
    "image_prompt": "hero shot reference for Veo 3 — best cinematic angle, dark luxury editorial...",
    "motion_prompt": "Veo 3 motion: e.g. slow dramatic push-in toward front grille, wet asphalt reflections, exhaust vapour, deep engine rumble audio"
  }},

  "caption": "hook line\\n\\n2 body lines\\n\\nSave this for your dream garage 🖤",
  "hashtags": ["array of exactly 30 hashtags — mix mega/mid/niche for luxury car edits"]
}}
"""

    response = _get_client().models.generate_content(
        model="gemini-2.5-pro",
        contents=prompt,
    )

    text = response.text.strip()
    if text.startswith("```"):
        text = text.split("```")[1]
        if text.startswith("json"):
            text = text[4:]
    text = text.strip()

    try:
        brief = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Gemini returned non-JSON: {text[:300]!r}") from exc

    _validate_brief(brief)
    return brief


def _validate_brief(brief: dict) -> None:
    """Validate and truncate all LLM-returned fields."""
    required = [
        "car_model", "color", "vibe", "audio_mood",
        "macro_a", "macro_b", "macro_c", "reveal", "hero",
        "caption", "hashtags",
    ]
    for key in required:
        if key not in brief:
            raise ValueError(f"Brief missing required key: {key!r}")

    max_lengths = {
        "car_model": 100, "color": 100, "vibe": 50,
        "audio_mood": 50, "caption": 600,
    }
    for key, max_len in max_lengths.items():
        if key in brief and isinstance(brief[key], str):
            brief[key] = brief[key][:max_len]

    for scene in ("macro_a", "macro_b", "macro_c"):
        if not isinstance(brief.get(scene), dict):
            raise ValueError(f"Brief field {scene!r} must be a dict")
        brief[scene]["image_prompt"] = str(brief[scene].get("image_prompt", ""))[:2000]

    if not isinstance(brief.get("reveal"), dict):
        raise ValueError("Brief field 'reveal' must be a dict")
    brief["reveal"]["image_prompt"] = str(brief["reveal"].get("image_prompt", ""))[:2000]

    if not isinstance(brief.get("hero"), dict):
        raise ValueError("Brief field 'hero' must be a dict")
    brief["hero"]["image_prompt"] = str(brief["hero"].get("image_prompt", ""))[:2000]
    brief["hero"]["motion_prompt"] = str(brief["hero"].get("motion_prompt", ""))[:500]

    hashtags = brief.get("hashtags", [])
    if not isinstance(hashtags, list):
        raise ValueError("hashtags must be a list")
    brief["hashtags"] = [str(h)[:50] for h in hashtags[:30]]
