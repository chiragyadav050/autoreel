"""
agent/video.py — v2
Generates Veo 3.1 clips for the 12-sec Reel.

VEO_CLIPS=1 (default, budget mode):
  - Only generates hero clip (8s, $2.80)
  - reveal scene uses image with Ken Burns animation in editor.py

VEO_CLIPS=2 (full quality):
  - Generates reveal clip (4s, $1.40) + hero clip (8s, $2.80) = $4.20 total

Auth: Vertex AI service account.
"""
import os
import re
import time
from pathlib import Path

from google import genai
from google.genai import types as genai_types

from agent.memory import log_spend
from utils.gcs import upload_to_gcs, download_from_gcs

POLL_INTERVAL_SECONDS = 15
TIMEOUT_SECONDS = 600
COST_PER_SEC_USD = 0.35
MAX_ATTEMPTS = 3

# Words that commonly trigger Veo's RAI filter
_RAI_BLOCKLIST = re.compile(
    r"\b(speed(?:ing|s)?|race|racing|drift(?:ing|s)?|burnout|exhaust|smoke|"
    r"aggressive|reckless|chase|crash|danger(?:ous)?|fire|flame|explosion|"
    r"weapon|gun|destroy|attack|kill|blood|death|illegal|street\s*racing)\b",
    re.IGNORECASE,
)

_FALLBACK_PROMPTS = [
    "Slow cinematic dolly shot around a stationary luxury car, soft ambient lighting, shallow depth of field, gentle atmospheric haze, editorial automotive photography",
    "Very slow push-in on a parked luxury automobile, soft natural light, still and calm atmosphere, professional car photography",
]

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


def _sanitize_prompt(prompt: str) -> str:
    """Remove words that commonly trigger Veo's RAI safety filter."""
    cleaned = _RAI_BLOCKLIST.sub("", prompt)
    return re.sub(r"\s{2,}", " ", cleaned).strip()


def _submit_and_poll(prompt: str, image_gcs_uri: str, bucket: str, duration: int = 8) -> object:
    """Submit a Veo job and poll until completion."""
    operation = _get_client().models.generate_videos(
        model="veo-3.1-generate-001",
        prompt=prompt,
        config=genai_types.GenerateVideosConfig(
            reference_images=[
                genai_types.VideoGenerationReferenceImage(
                    image=genai_types.Image(gcs_uri=image_gcs_uri, mime_type="image/jpeg"),
                    reference_type="ASSET",
                )
            ],
            aspect_ratio="9:16",
            duration_seconds=duration,
            output_gcs_uri=f"gs://{bucket}/clips/",
            number_of_videos=1,
        ),
    )

    elapsed = 0
    print(f"  [VEO] Job submitted. Polling every {POLL_INTERVAL_SECONDS}s (timeout {TIMEOUT_SECONDS}s)...")
    while True:
        time.sleep(POLL_INTERVAL_SECONDS)
        elapsed += POLL_INTERVAL_SECONDS
        try:
            operation = _get_client().operations.get(operation)
        except Exception as poll_err:
            print(f"  [VEO] Poll error at {elapsed}s (retrying): {poll_err}")
            continue
        print(f"  [VEO] Polling... {elapsed}s elapsed | done={operation.done}")
        if operation.done:
            break
        if elapsed >= TIMEOUT_SECONDS:
            raise TimeoutError(f"Veo job exceeded {TIMEOUT_SECONDS}s timeout")

    return operation


def _generate_one_clip(
    image_path: str,
    motion_prompt: str,
    clip_label: str,
    timestamp: str,
    duration_seconds: int = 8,
) -> str:
    """Generate one Veo clip with RAI-safe retry. Returns local MP4 path."""
    bucket = os.getenv("GCS_BUCKET_NAME", "")
    if not bucket:
        raise EnvironmentError("GCS_BUCKET_NAME must be set")

    output_dir = Path(__file__).parent.parent / "output" / "clips"
    output_dir.mkdir(parents=True, exist_ok=True)

    image_gcs_uri = upload_to_gcs(image_path, f"inputs/{timestamp}_{clip_label}.jpg")

    prompts = [_sanitize_prompt(motion_prompt)] + _FALLBACK_PROMPTS
    last_error = None

    for attempt, prompt in enumerate(prompts[:MAX_ATTEMPTS], 1):
        print(f"  [VEO] {clip_label} attempt {attempt}/{MAX_ATTEMPTS} — {prompt[:80]}...")
        try:
            operation = _submit_and_poll(prompt, image_gcs_uri, bucket, duration_seconds)
        except TimeoutError:
            last_error = TimeoutError(f"Attempt {attempt} timed out")
            print(f"  [VEO] {clip_label} attempt {attempt} timed out")
            continue

        result = operation.result
        if result is None:
            error_info = getattr(operation, "error", None)
            last_error = RuntimeError(f"Veo returned None result: {error_info}")
            print(f"  [VEO] {clip_label} attempt {attempt} — result is None: {error_info}")
            continue

        rai_count = getattr(result, "rai_media_filtered_count", 0) or 0
        if rai_count > 0:
            reasons = getattr(result, "rai_media_filtered_reasons", [])
            last_error = RuntimeError(f"RAI filtered: {reasons}")
            print(f"  [VEO] {clip_label} attempt {attempt} — RAI filtered: {reasons}")
            continue

        if not result.generated_videos:
            last_error = RuntimeError("No videos in result")
            print(f"  [VEO] {clip_label} attempt {attempt} — no videos")
            continue

        video = result.generated_videos[0]
        video_uri = video.video.uri if hasattr(video, "video") and video.video else None
        if not video_uri:
            last_error = RuntimeError(f"No URI in video: {video}")
            continue

        local_path = str(output_dir / f"{timestamp}_{clip_label}.mp4")
        download_from_gcs(video_uri, local_path)

        cost = duration_seconds * COST_PER_SEC_USD
        log_spend(cost)
        print(f"  [VEO] {clip_label} done -> {Path(local_path).name} (${cost:.2f})")
        return local_path

    raise RuntimeError(f"All {MAX_ATTEMPTS} attempts failed for {clip_label}: {last_error}")


def generate_clips(brief: dict, images: dict[str, str], timestamp: str) -> dict[str, str]:
    """Generate Veo clips. Returns dict: clip_label -> local MP4 path."""
    veo_clips = int(os.getenv("VEO_CLIPS", "1"))
    clips: dict[str, str] = {}

    if veo_clips >= 2:
        reveal_prompt = (
            "Low angle cinematic rising reveal from ground level, "
            "dark wet tarmac, dramatic atmospheric lighting, no people, "
            "camera slowly rises to reveal car silhouette, 4K cinematic"
        )
        clips["reveal"] = _generate_one_clip(
            image_path=images["reveal"],
            motion_prompt=reveal_prompt,
            clip_label="reveal",
            timestamp=timestamp,
            duration_seconds=4,
        )

    clips["hero"] = _generate_one_clip(
        image_path=images["hero"],
        motion_prompt=brief["hero"]["motion_prompt"],
        clip_label="hero",
        timestamp=timestamp,
        duration_seconds=8,
    )

    return clips
