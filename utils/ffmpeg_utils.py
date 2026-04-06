import subprocess


def _run_ffmpeg(args: list[str]) -> None:
    result = subprocess.run(
        ["ffmpeg", "-y", *args],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {result.stderr}")


def crop_to_portrait(input_path: str, output_path: str) -> str:
    """Crop video to 9:16 aspect ratio. Returns output_path."""
    _run_ffmpeg([
        "-i", input_path,
        "-vf", "crop=ih*9/16:ih",
        "-c:a", "copy",
        output_path,
    ])
    return output_path


def resize_image(input_path: str, output_path: str, width: int = 1080, height: int = 1350) -> str:
    """Resize/crop image to 4:5 portrait for feed thumbnail. Returns output_path."""
    _run_ffmpeg([
        "-i", input_path,
        "-vf", f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height}",
        output_path,
    ])
    return output_path


def extract_first_frame(video_path: str, output_path: str) -> str:
    """Extract first frame as JPEG for cover image. Returns output_path."""
    _run_ffmpeg([
        "-i", video_path,
        "-vframes", "1",
        "-q:v", "2",
        output_path,
    ])
    return output_path


def check_ffmpeg_installed() -> bool:
    """Return True if ffmpeg is available on PATH."""
    try:
        subprocess.run(
            ["ffmpeg", "-version"],
            capture_output=True,
            check=True,
        )
        return True
    except (FileNotFoundError, subprocess.CalledProcessError):
        return False
