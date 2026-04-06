"""
agent/editor.py — v2 NEW FILE
Beat-synced 12-second Reel assembler.

Pipeline:
1. Pick audio track from audio_library/ matching brief mood
2. librosa detects beat timestamps in 0-12s window
3. Map 5 scenes to beat timestamps
4. Assemble: 3 flash cuts + reveal + hero cuts -> 12-sec video
5. Speed ramp at beat drop (slow -> snap = viral car edit signature)
6. Mix audio: Veo ambient (40%) + music track (100%)
7. Freeze frame + fade to black at 12s
8. Export H.264 1080x1920 30fps
"""
import os
import random
from pathlib import Path

import librosa
import numpy as np
from moviepy import (
    AudioFileClip,
    CompositeAudioClip,
    ImageClip,
    VideoFileClip,
    VideoClip,
    afx,
    concatenate_videoclips,
    vfx,
)
from PIL import Image as PILImage

REEL_DURATION = float(os.getenv("REEL_DURATION", "12"))
FPS = 30


# -- AUDIO -----------------------------------------------------------------

def _pick_audio_track(mood: str) -> str:
    """Select an MP3/WAV from audio_library/ matching the brief mood."""
    audio_dir = Path(__file__).parent.parent / "audio_library"
    mood_keywords = {
        "phonk": "phonk", "dark_trap": "trap",
        "cinematic": "cinematic", "lofi": "lofi",
    }
    keyword = mood_keywords.get(mood, "phonk")

    matches = (
        list(audio_dir.glob(f"*{keyword}*.mp3"))
        + list(audio_dir.glob(f"*{keyword}*.wav"))
    )
    if not matches:
        matches = list(audio_dir.glob("*.mp3")) + list(audio_dir.glob("*.wav"))
    if not matches:
        raise FileNotFoundError(
            f"No audio files in {audio_dir}. "
            "Add phonk/dark_trap/cinematic MP3s to audio_library/ before running."
        )
    return str(random.choice(matches))


def _detect_beats(audio_path: str, duration: float = REEL_DURATION) -> list[float]:
    """Return beat timestamps (seconds) within 0-duration using librosa."""
    y, sr = librosa.load(audio_path, duration=duration + 2.0)

    _, beat_frames = librosa.beat.beat_track(y=y, sr=sr)
    beat_times = librosa.frames_to_time(beat_frames, sr=sr).tolist()

    onset_frames = librosa.onset.onset_detect(y=y, sr=sr, wait=1, delta=0.1)
    onset_times = librosa.frames_to_time(onset_frames, sr=sr).tolist()

    all_times = sorted({round(t, 3) for t in beat_times + onset_times if t <= duration})

    # Collapse times within 0.15s of each other
    merged: list[float] = []
    prev = -1.0
    for t in all_times:
        if t - prev > 0.15:
            merged.append(t)
            prev = t

    print(f"  [BEATS] {len(merged)} beats detected in {duration}s")
    return merged


def _assign_cuts(beats: list[float]) -> dict[str, float]:
    """Map the 12-sec structure to actual beat timestamps."""

    def nearest(target: float, min_gap: float = 0.0) -> float:
        candidates = [b for b in beats if b >= target - 0.3 and b >= min_gap]
        return min(candidates, key=lambda b: abs(b - target)) if candidates else target

    cuts = {
        "flash_1": 0.0,
        "flash_2": nearest(0.25, 0.15),
        "flash_3": nearest(0.50, 0.35),
        "reveal": nearest(0.75, 0.60),
        "drop_1": nearest(3.50, 1.50),
        "drop_2": nearest(6.00, 5.00),
        "final": nearest(9.00, 7.50),
        "end": REEL_DURATION,
    }
    print(f"  [CUTS] {cuts}")
    return cuts


# -- CLIP BUILDERS ---------------------------------------------------------

def _flash_clip(image_path: str, duration: float) -> ImageClip:
    """Ultra-short image flash for macro scenes."""
    return (
        ImageClip(image_path)
        .with_duration(max(duration, 0.08))
        .resized(height=1920)
        .cropped(x_center=540, width=1080)
    )


def _ken_burns(image_path: str, duration: float,
               zoom_start: float = 1.0, zoom_end: float = 1.12) -> ImageClip:
    """Animated still image — slow zoom simulates camera movement."""
    img = PILImage.open(image_path).convert("RGB")
    w, h = img.size

    def make_frame(t: float) -> np.ndarray:
        progress = t / max(duration, 0.001)
        zoom = zoom_start + (zoom_end - zoom_start) * progress
        nw = int(w / zoom)
        nh = int(h / zoom)
        x0 = (w - nw) // 2
        y0 = (h - nh) // 2
        cropped = img.crop((x0, y0, x0 + nw, y0 + nh))
        return np.array(cropped.resize((1080, 1920), PILImage.LANCZOS))

    return VideoClip(make_frame, duration=duration).with_fps(FPS)


def _ensure_916(clip):
    """Crop to 9:16 portrait if needed."""
    if hasattr(clip, "size"):
        w, h = clip.size
        if abs(w / h - 9 / 16) > 0.02:
            target_w = int(h * 9 / 16)
            return clip.cropped(x_center=w // 2, width=target_w)
    return clip


def _speed_ramp(clip: VideoFileClip, slow_duration: float) -> VideoFileClip:
    """Speed ramp: 0.3x speed then snap to 1x — viral car edit signature."""
    slow_end = min(slow_duration, clip.duration * 0.6)
    slow = clip.subclipped(0, slow_end).with_effects([vfx.MultiplySpeed(0.3)])
    rest_start = slow_end
    if rest_start < clip.duration:
        rest = clip.subclipped(rest_start)
        return concatenate_videoclips([slow, rest])
    return slow


# -- MAIN ASSEMBLER --------------------------------------------------------

def edit_reel(images: dict[str, str], clips: dict[str, str],
              brief: dict, timestamp: str) -> tuple[str, str, dict]:
    """
    Assemble the final 12-second beat-synced Reel.
    Returns (local path of final .mp4, audio path, beat cuts mapping).
    """
    print("[EDITOR] Starting 12-sec beat-sync assembly...")

    audio_path = _pick_audio_track(brief.get("audio_mood", "phonk"))
    print(f"  [EDITOR] Audio: {Path(audio_path).name}")

    beats = _detect_beats(audio_path)
    cuts = _assign_cuts(beats)

    # -- Flash cuts (0 -> reveal) --
    flash_durations = [
        cuts["flash_2"] - cuts["flash_1"],
        cuts["flash_3"] - cuts["flash_2"],
        cuts["reveal"] - cuts["flash_3"],
    ]
    flash_clips = [
        _ensure_916(_flash_clip(images[scene], dur))
        for scene, dur in zip(["macro_a", "macro_b", "macro_c"], flash_durations)
    ]

    # -- Reveal (reveal -> drop_1) --
    reveal_duration = cuts["drop_1"] - cuts["reveal"]
    if "reveal" in clips:
        reveal_clip = _ensure_916(
            VideoFileClip(clips["reveal"]).subclipped(0, min(reveal_duration, 4.0))
        )
    else:
        reveal_clip = _ken_burns(images["reveal"], reveal_duration)

    # -- Hero clip — load once, slice into three sections --
    hero = VideoFileClip(clips["hero"])
    hero_dur = hero.duration

    # Section drop_1 -> drop_2: speed ramp
    drop1_dur = cuts["drop_2"] - cuts["drop_1"]
    hero_drop1_raw = hero.subclipped(0, min(drop1_dur * 2, hero_dur))
    hero_drop1 = _speed_ramp(hero_drop1_raw, slow_duration=0.8).subclipped(0, drop1_dur)
    hero_drop1 = _ensure_916(hero_drop1)

    # Section drop_2 -> final: middle of hero
    drop2_dur = cuts["final"] - cuts["drop_2"]
    mid_start = min(hero_dur * 0.35, hero_dur - drop2_dur)
    hero_drop2 = _ensure_916(
        hero.subclipped(mid_start, min(mid_start + drop2_dur, hero_dur))
        .with_effects([vfx.MultiplyColor(0.88)])
    )

    # Section final -> end: slow-mo impact
    final_dur = cuts["end"] - cuts["final"]
    final_start = max(0.0, hero_dur - final_dur / 0.7 - 0.3)
    hero_final = (
        hero.subclipped(min(final_start, hero_dur - 0.5))
        .with_effects([vfx.MultiplySpeed(0.7)])
        .subclipped(0, final_dur)
    )
    hero_final = _ensure_916(hero_final)

    # -- Assemble --
    all_clips = flash_clips + [reveal_clip, hero_drop1, hero_drop2, hero_final]
    video = concatenate_videoclips(all_clips, method="compose").subclipped(0, REEL_DURATION)

    # -- Freeze frame + fade to black --
    freeze = (
        video.to_ImageClip(t=REEL_DURATION - 0.1)
        .with_duration(0.5)
        .with_effects([vfx.FadeOut(0.5)])
    )
    video = concatenate_videoclips([video, freeze])

    # -- Audio mix --
    music = AudioFileClip(audio_path).subclipped(0, video.duration).with_effects([afx.AudioFadeOut(1.0)])

    if "hero" in clips:
        try:
            veo_audio = AudioFileClip(clips["hero"]).subclipped(0, video.duration).with_effects([afx.MultiplyVolume(0.4)])
            final_audio = CompositeAudioClip([music, veo_audio])
        except Exception:
            final_audio = music
    else:
        final_audio = music

    video = video.with_audio(final_audio)

    # -- Export --
    output_dir = Path(__file__).parent.parent / "output" / "reels"
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = str(output_dir / f"{timestamp}_reel.mp4")

    video.write_videofile(
        output_path,
        fps=FPS,
        codec="libx264",
        audio_codec="aac",
        bitrate="8000k",
        audio_bitrate="192k",
        preset="fast",
        ffmpeg_params=["-profile:v", "high", "-level", "4.0", "-pix_fmt", "yuv420p"],
        logger=None,
    )

    # Cleanup
    hero.close()
    for c in all_clips:
        try:
            c.close()
        except Exception:
            pass

    print(f"[EDITOR] Done -> {Path(output_path).name}")
    return output_path, audio_path, cuts
