import argparse
import os
import sys
from typing import Dict, Any, Optional, cast

try:
    from yt_dlp import YoutubeDL  # type: ignore
except ImportError:  # Graceful hint if dependency is missing
    print("Dependency missing: yt-dlp. Please install with: pip install yt-dlp", file=sys.stderr)
    sys.exit(1)

# Help the type checker by treating YoutubeDL as Any
YoutubeDL = cast(Any, YoutubeDL)


def humanize(path: str) -> str:
    try:
        return os.path.abspath(path)
    except Exception:
        return path


def make_outtmpl(output_dir: str, filename: Optional[str]) -> str:
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    if filename:
        return os.path.join(output_dir, f"{filename}.%(ext)s")
    return os.path.join(output_dir, "%(title)s.%(ext)s")


def progress_hook(d: Dict[str, Any]):
    status = d.get('status')
    if status == 'downloading':
        percent = d.get('_percent_str', '').strip()
        speed = d.get('_speed_str', '').strip()
        eta = d.get('_eta_str', '').strip()
        line = f"Downloading... {percent:>6}"
        if speed:
            line += f" at {speed}"
        if eta:
            line += f" ETA {eta}"
        print(f"\r{line}", end='', flush=True)
    elif status == 'finished':
        print("\nDownload complete. Post-processing...", flush=True)


def build_ydl_opts(url: str, output_dir: str, fmt: str, filename: Optional[str]) -> Dict[str, Any]:
    return {
        'format': fmt,
        'outtmpl': make_outtmpl(output_dir, filename),
        'noplaylist': True,
        'quiet': True,
        'no_warnings': True,
        'merge_output_format': 'mp4',  # ensure mp4 output when merging
        'progress_hooks': [progress_hook],
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description='Download a YouTube video with progress display (yt-dlp)')
    parser.add_argument('url', nargs='?', help='YouTube video URL')
    parser.add_argument('-o', '--output', default='downloads', help='Output directory (default: downloads)')
    # Prefer single-file formats by default to avoid requiring ffmpeg; fall back to merge if desired
    parser.add_argument('-f', '--format', dest='fmt', default='best[ext=mp4]/best/bestvideo[ext=mp4]+bestaudio[ext=m4a]',
                        help='yt-dlp format selector (default prefers single MP4; can merge best video+audio if available)')
    parser.add_argument('--filename', help='Custom filename without extension (optional)')
    return parser.parse_args()


def main():
    args = parse_args()
    try:
        url = args.url or input('Enter YouTube URL: ').strip()
    except (KeyboardInterrupt, EOFError):
        print('\nCancelled.', file=sys.stderr)
        sys.exit(130)
    if not url:
        print('Error: URL is required.', file=sys.stderr)
        sys.exit(2)

    output_dir = args.output
    ydl_opts = build_ydl_opts(url, output_dir, args.fmt, args.filename)

    try:
        with YoutubeDL(ydl_opts) as ydl:  # type: ignore[misc]
            ydl = cast(Any, ydl)
            info_any = ydl.extract_info(url, download=True)
            info = cast(Dict[str, Any], info_any or {})
            # Compute final path as printed by yt-dlp
            filename_any = ydl.prepare_filename(info)
            filename_str = str(filename_any)
            print(f"Saved to: {humanize(filename_str)}")
    except KeyboardInterrupt:
        print('\nDownload cancelled.', file=sys.stderr)
        sys.exit(130)
    except Exception as e:
        print(f"Download failed: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
