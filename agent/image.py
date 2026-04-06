"""
agent/image.py — v2
Generates 5 reference images for the 3-scene 12-sec Reel:
  macro_a, macro_b, macro_c — extreme close-up flash cuts
  reveal                     — low angle rising reveal
  hero                       — Veo 3 reference image (money shot)

Auth: Vertex AI service account.
"""
import os
import time
from pathlib import Path

from google import genai
from google.genai import types as genai_types

_client: genai.Client | None = None

OUTPUT_DIR = Path(__file__).parent.parent / "output" / "images"


def _get_client() -> genai.Client:
    global _client
    if _client is None:
        _client = genai.Client(
            vertexai=True,
            project=os.getenv("GOOGLE_CLOUD_PROJECT"),
            location=os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1"),
        )
    return _client


def _generate_single_image(prompt: str, scene_label: str, timestamp: str) -> str:
    """Generate one image via Imagen 3, save to output/images/, return local path."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for attempt in range(3):
        try:
            response = _get_client().models.generate_images(
                model="imagen-3.0-generate-002",
                prompt=prompt,
                config=genai_types.GenerateImagesConfig(
                    number_of_images=1,
                    aspect_ratio="9:16",
                    person_generation="DONT_ALLOW",
                ),
            )
            if not response.generated_images:
                raise RuntimeError(f"No image returned for {scene_label}")

            path = OUTPUT_DIR / f"{timestamp}_{scene_label}.jpg"
            response.generated_images[0].image.save(str(path))
            print(f"  [IMAGE] {scene_label} -> {path.name}")
            return str(path)

        except Exception as exc:
            if attempt == 2:
                raise RuntimeError(
                    f"Image gen failed for {scene_label} after 3 attempts: {exc}"
                ) from exc
            print(f"  [IMAGE] {scene_label} attempt {attempt + 1} failed: {exc} — retrying...")
            time.sleep(2 ** attempt)

    raise RuntimeError("unreachable")


def generate_images(brief: dict, timestamp: str) -> dict[str, str]:
    """Generate all 5 scene images. Returns dict: scene_label -> local_file_path."""
    scenes = {
        "macro_a": brief["macro_a"]["image_prompt"],
        "macro_b": brief["macro_b"]["image_prompt"],
        "macro_c": brief["macro_c"]["image_prompt"],
        "reveal": brief["reveal"]["image_prompt"],
        "hero": brief["hero"]["image_prompt"],
    }

    images: dict[str, str] = {}
    for scene_label, prompt in scenes.items():
        images[scene_label] = _generate_single_image(prompt, scene_label, timestamp)
        time.sleep(15)  # Avoid 429 RESOURCE_EXHAUSTED

    return images
