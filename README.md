# YouTube Video Downloader (yt-dlp)

A simple Python CLI to download a single YouTube video while showing real-time progress (percentage, speed, and ETA), powered by yt-dlp.

## Features and use cases
- Download a single YouTube video with a clean progress display
- Choose output folder and custom filename
- Reasonable default format that prefers single MP4; can merge best video+audio when available
- Cross-platform (Windows, macOS, Linux) with Python 3.11+

Common use cases:
- Save a tutorial or your own uploaded content for offline viewing
- Archive your own channel’s videos
- Collect reference clips you have the rights to use

## Disclaimer
Only download content that you own or have permission to download. Respect copyright laws and YouTube’s Terms of Service.

## Prerequisites
- Python 3.11+ (current yt-dlp releases require Python 3.11 or newer; on older Python, pip installs an outdated yt-dlp that may no longer work with YouTube)
- pip
- ffmpeg (optional but recommended if merging video+audio is needed)

## Install
1) Create a virtual environment (recommended):
- Windows: `python -m venv venv && venv\Scripts\activate`
- macOS/Linux: `python3 -m venv venv && source venv/bin/activate`

2) Install dependencies:
- `pip install -r requirements.txt`

## How to use
Basic download (prompts for URL if omitted):
- `python main.py <YOUTUBE_URL>`
- `python main.py`

Choose output folder:
- `python main.py <YOUTUBE_URL> -o "C:/Videos"`

Custom filename (without extension):
- `python main.py <YOUTUBE_URL> --filename "my_video"`

Select format (yt-dlp syntax):
- `python main.py <YOUTUBE_URL> -f "best[ext=mp4]/best/bestvideo[ext=mp4]+bestaudio[ext=m4a]"`

Notes:
- This script downloads a single video (`noplaylist=True`).
- If yt-dlp merges best video+audio, ensure ffmpeg is installed and available on PATH.

## Examples (Windows)
- Using the venv Python directly:
  - `"C:/Users/Administrator/Desktop/yt downloader/venv/Scripts/python.exe" main.py https://www.youtube.com/watch?v=VIDEO_ID`
  - `"C:/Users/Administrator/Desktop/yt downloader/venv/Scripts/python.exe" main.py https://www.youtube.com/watch?v=VIDEO_ID -o "C:/Videos" --filename "my_video"`

## Troubleshooting
- ffmpeg not found: Install ffmpeg and add it to PATH if you need merging.
- Permission denied: Try an output folder you have write access to.
- Age-restricted/region-locked videos may require additional yt-dlp options or authentication.

## Acknowledgments
- Built on top of the excellent open-source project yt-dlp: https://github.com/yt-dlp/yt-dlp
