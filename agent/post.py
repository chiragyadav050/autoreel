"""
agent/post.py — Telegram delivery (high-quality, formatted).

Sends the Reel as an uncompressed document (preserves full video quality)
followed by a formatted caption message ready to copy-paste to Instagram.
"""

import os
import time
from pathlib import Path

import requests

TELEGRAM_API = "https://api.telegram.org/bot{token}"


def _get_config() -> tuple[str, str]:
    token = os.getenv("TELEGRAM_BOT_TOKEN", "")
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "")
    if not token or not chat_id:
        raise EnvironmentError("TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID must be set")
    return token, chat_id


def _format_caption(caption: str, hashtags: list[str]) -> str:
    """Build a clean, copy-paste-ready Instagram caption.

    Format:
      <caption text>

      .
      .
      .

      #tag1 #tag2 ... #tag15
      #tag16 #tag17 ... #tag30
    """
    # Split hashtags into 2 rows of ~15 for readability
    mid = len(hashtags) // 2
    row1 = " ".join(hashtags[:mid])
    row2 = " ".join(hashtags[mid:])

    # Dot spacers push hashtags below the fold on Instagram
    return f"{caption}\n\n.\n.\n.\n\n{row1}\n{row2}"


def post_reel(video_local_path: str, caption: str, hashtags: list[str]) -> dict:
    """Send high-quality video + formatted caption to Telegram.

    1. Sends the video as a document (no Telegram re-encoding).
    2. Replies with a formatted text message (caption + hashtags) for copy-paste.

    Returns dict with message IDs.
    """
    token, chat_id = _get_config()
    base_url = TELEGRAM_API.format(token=token)
    filename = Path(video_local_path).name

    # --- Step 1: Send video as document (full quality, no compression) ---
    video_msg = _send_with_retry(
        url=f"{base_url}/sendDocument",
        chat_id=chat_id,
        video_path=video_local_path,
        filename=filename,
        caption=f"🎬 {filename}",
    )
    video_message_id = video_msg["message_id"]

    # --- Step 2: Reply with formatted caption (copy-paste ready) ---
    formatted = _format_caption(caption, hashtags)

    # Telegram message limit is 4096 chars
    if len(formatted) > 4096:
        formatted = formatted[:4093] + "..."

    caption_resp = requests.post(
        f"{base_url}/sendMessage",
        json={
            "chat_id": chat_id,
            "text": formatted,
            "reply_to_message_id": video_message_id,
            "parse_mode": "HTML",
            "disable_web_page_preview": True,
        },
        timeout=30,
    )
    caption_result = caption_resp.json()
    caption_message_id = ""
    if caption_result.get("ok"):
        caption_message_id = str(caption_result["result"]["message_id"])

    print(f"[POST] Sent to Telegram. Video msg: {video_message_id}, Caption msg: {caption_message_id}")
    return {
        "id": str(video_message_id),
        "message_id": str(video_message_id),
        "caption_message_id": caption_message_id,
        "chat_id": str(chat_id),
        "ok": True,
    }


def _send_with_retry(
    url: str,
    chat_id: str,
    video_path: str,
    filename: str,
    caption: str,
) -> dict:
    """Send document to Telegram with one retry on failure. Returns the message dict."""
    for attempt in range(2):
        try:
            with open(video_path, "rb") as f:
                resp = requests.post(
                    url,
                    data={
                        "chat_id": chat_id,
                        "caption": caption,
                    },
                    files={
                        "document": (filename, f, "video/mp4"),
                    },
                    timeout=300,
                )

            result = resp.json()
            if not result.get("ok"):
                raise RuntimeError(f"Telegram error: {result.get('description', 'unknown')}")

            return result["result"]

        except Exception as e:
            if attempt == 0:
                print(f"[WARN] Telegram send failed, retrying in 30s: {e}")
                time.sleep(30)
            else:
                print(f"[ERROR] Telegram send failed after retry: {e}")
                raise

    raise RuntimeError("unreachable")
