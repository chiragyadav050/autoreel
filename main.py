import os
import sys
import time
import traceback
from datetime import datetime

import schedule
from dotenv import load_dotenv

load_dotenv()

from agent.brief import generate_brief
from agent.image import generate_images
from agent.quality import score_content
from agent.video import generate_clips
from agent.editor import edit_reel
from agent.post import post_reel
from agent.memory import (
    log_post,
    get_total_spend,
    get_agent_state,
    set_agent_state,
    increment_hashtag_batch,
)
from utils.ffmpeg_utils import check_ffmpeg_installed
from utils.scheduler import get_post_times, get_timezone, ist_to_utc_hhmm

MONTHLY_BUDGET = 300.00
BUDGET_HARD_STOP = 280.00
MAX_DAILY_POSTS = 3
MAX_QUALITY_RETRIES = 3
QUALITY_THRESHOLD = 7


def startup_checks() -> None:
    """Verify environment and dependencies before running."""
    required_env = [
        "GOOGLE_CLOUD_PROJECT",
        "GCS_BUCKET_NAME",
        "TELEGRAM_BOT_TOKEN",
        "TELEGRAM_CHAT_ID",
        "SUPABASE_URL",
        "SUPABASE_KEY",
    ]

    missing = []
    for var in required_env:
        val = os.getenv(var)
        if not val or "REPLACE_WITH" in val:
            missing.append(var)

    if missing:
        print(f"[ERROR] Missing or unconfigured environment variables: {', '.join(missing)}")
        print("Please fill in the keys in your .env file.")
        sys.exit(1)

    gac = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    if gac and not os.path.isfile(gac):
        print(f"[ERROR] GOOGLE_APPLICATION_CREDENTIALS file not found: {gac}")
        sys.exit(1)

    if not check_ffmpeg_installed():
        print("[ERROR] ffmpeg is not installed. Run: brew install ffmpeg")
        sys.exit(1)

    print("[AGENT] Startup checks passed.")


def run_agent_cycle() -> None:
    """Full v2 pipeline: brief -> images -> quality -> clips -> edit_reel -> post -> log."""
    tz = get_timezone()
    now = datetime.now(tz)
    timestamp = now.strftime("%Y%m%d_%H%M%S")
    print(f"\n[AGENT] Starting cycle at {now.strftime('%Y-%m-%d %H:%M:%S %Z')}")

    # Budget check
    total_spend = get_total_spend()
    if total_spend >= BUDGET_HARD_STOP:
        print(f"[AGENT] Budget hard-stop reached (${total_spend:.2f} / ${BUDGET_HARD_STOP:.2f}). Skipping.")
        return

    # Daily post count check
    today_key = f"posts_today_{now.strftime('%Y%m%d')}"
    posts_today = int(get_agent_state(today_key) or 0)
    if posts_today >= MAX_DAILY_POSTS and "--test" not in sys.argv:
        print(f"[AGENT] Daily limit reached ({posts_today}/{MAX_DAILY_POSTS}). Skipping.")
        return

    # Step 1: Generate 3-scene brief
    print("[AGENT] Step 1/7: Generating 3-scene brief...")
    brief = generate_brief()
    print(f"[AGENT] Brief: {brief['car_model']} — {brief.get('vibe', '')}")

    # Step 2: Generate 5 images (macro_a, macro_b, macro_c, reveal, hero)
    print("[AGENT] Step 2/7: Generating 5 scene images...")
    images = generate_images(brief, timestamp)
    print(f"[AGENT] Images ready: {list(images.keys())}")

    # Step 3: Quality gate — score representative images
    print("[AGENT] Step 3/7: Quality scoring...")
    score_candidates = [images["macro_a"], images["reveal"], images["hero"]]
    best_path, best_score = score_content(score_candidates)

    if best_score < QUALITY_THRESHOLD:
        print(f"[AGENT] Quality too low ({best_score}/10). Skipping cycle.")
        return
    print(f"[AGENT] Quality passed: {best_score}/10")

    # Step 4: Generate Veo clip(s)
    print("[AGENT] Step 4/7: Generating Veo 3.1 clip(s)...")
    clips = generate_clips(brief, images, timestamp)
    print(f"[AGENT] Clips ready: {list(clips.keys())}")

    # Step 5: Beat-sync edit -> 12-sec Reel
    print("[AGENT] Step 5/7: Assembling 12-sec beat-synced Reel...")
    reel_path, audio_path, cuts = edit_reel(images, clips, brief, timestamp)
    print(f"[AGENT] Reel ready: {reel_path}")

    # Step 6: Post to Telegram
    print("[AGENT] Step 6/7: Posting to Telegram...")
    result = post_reel(reel_path, brief["caption"], brief["hashtags"])
    print(f"[AGENT] Posted successfully.")

    # Step 7: Log to Supabase
    print("[AGENT] Step 7/7: Logging to database...")
    post_id = log_post(brief, reel_path, result, best_score, timestamp, audio_path, cuts)
    increment_hashtag_batch()
    set_agent_state(today_key, posts_today + 1)
    print(f"[AGENT] Cycle complete. Post ID: {post_id}")


def safe_run() -> None:
    """Wrap cycle in try/except — never crash the scheduler."""
    try:
        run_agent_cycle()
    except Exception:
        print(f"[ERROR] Cycle failed:\n{traceback.format_exc()}")


def main() -> None:
    startup_checks()
    
    if "--test" in sys.argv:
        print("[AGENT] Test mode enabled. Starting manual cycle...")
        safe_run()
        print("[AGENT] Test complete. Shuting down...")
        sys.exit(0)

    post_times = get_post_times()
    for post_time in post_times:
        utc_time = ist_to_utc_hhmm(post_time)
        schedule.every().day.at(utc_time).do(safe_run)

    tz = get_timezone()
    print(f"[AGENT] Scheduler running. Post times ({tz}): {post_times} (UTC-converted for schedule)")
    print("[AGENT] Press Ctrl+C to stop.\n")

    while True:
        schedule.run_pending()
        time.sleep(60)


if __name__ == "__main__":
    main()
