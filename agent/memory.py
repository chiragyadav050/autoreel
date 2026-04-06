import os
from typing import Any

from supabase import create_client, Client

_supabase: Client | None = None


def _get_client() -> Client:
    global _supabase
    if _supabase is None:
        url = os.getenv("SUPABASE_URL", "")
        key = os.getenv("SUPABASE_KEY", "")
        if not url or not key:
            raise EnvironmentError("SUPABASE_URL and SUPABASE_KEY must be set")
        _supabase = create_client(url, key)
    return _supabase


def log_post(
    brief: dict,
    reel_path: str,
    post_result: dict,
    quality_score: float,
    timestamp: str,
    audio_path: str,
    cuts: dict,
) -> str:
    """Insert v2 post record. Returns post UUID."""
    row = {
        "car_model": brief.get("car_model"),
        "image_prompt": brief.get("hero", {}).get("image_prompt", "")[:500],
        "motion_prompt": brief.get("hero", {}).get("motion_prompt", "")[:500],
        "caption": brief.get("caption"),
        "video_path": reel_path,
        "quality_score": quality_score,
        "ayrshare_post_id": str(post_result.get("message_id", post_result.get("id", ""))),
        "scene_a_prompt": brief.get("macro_a", {}).get("image_prompt", "")[:500],
        "scene_b_prompt": brief.get("macro_b", {}).get("image_prompt", "")[:500],
        "scene_c_prompt": brief.get("macro_c", {}).get("image_prompt", "")[:500],
        "audio_track": os.path.basename(audio_path),
        "reel_duration": 12.0,
        "beat_cut_points": cuts,
    }
    result = _get_client().table("posts").insert(row).execute()
    return result.data[0]["id"]


def get_recent_posts(limit: int = 5) -> list[dict]:
    """Get last N posts ordered by created_at desc."""
    result = (
        _get_client()
        .table("posts")
        .select("*")
        .order("created_at", desc=True)
        .limit(limit)
        .execute()
    )
    return result.data


def get_last_car_model() -> str | None:
    """Get the car_model of the most recent post."""
    posts = get_recent_posts(limit=1)
    if posts:
        return posts[0].get("car_model")
    return None


def get_agent_state(key: str) -> Any:
    """Read from agent_state table."""
    result = (
        _get_client()
        .table("agent_state")
        .select("value")
        .eq("key", key)
        .execute()
    )
    if result.data:
        return result.data[0]["value"]
    return None


def set_agent_state(key: str, value: Any) -> None:
    """Upsert into agent_state table."""
    _get_client().table("agent_state").upsert(
        {"key": key, "value": value},
        on_conflict="key",
    ).execute()


def get_hashtag_batch_index() -> int:
    """Get current hashtag batch rotation index."""
    val = get_agent_state("last_hashtag_batch")
    return int(val) if val is not None else 0


def increment_hashtag_batch() -> None:
    """Advance hashtag batch index (mod 10)."""
    current = get_hashtag_batch_index()
    set_agent_state("last_hashtag_batch", (current + 1) % 10)


def get_total_spend() -> float:
    """Sum all video generation costs from agent_state."""
    val = get_agent_state("total_spend")
    return float(val) if val is not None else 0.0


def log_spend(amount: float) -> None:
    """Record a cost entry by incrementing total spend."""
    current = get_total_spend()
    set_agent_state("total_spend", current + amount)
