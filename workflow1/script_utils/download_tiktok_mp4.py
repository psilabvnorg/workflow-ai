#!/usr/bin/env python3
"""
Script to download video from TikTok URL and save as MP4 file in temp folder.
Requires: yt-dlp, ffmpeg
Install: pip install yt-dlp
"""

import os
import sys
import subprocess
from pathlib import Path

def download_tiktok_video(url, output_dir="temp"):
    """
    Download video from TikTok URL as MP4 format.
    
    Args:
        url: TikTok video URL
        output_dir: Directory to save the video file (default: "temp")
    """
    # Create output directory if it doesn't exist
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Output template for the video file
    output_template = str(output_path / "%(title)s_%(id)s.%(ext)s")
    
    try:
        print(f"Downloading video from: {url}")
        
        # yt-dlp command to download MP4 video
        command = [
            "yt-dlp",
            "-f", "mp4",  # Download MP4 format
            "--merge-output-format", "mp4",  # Merge to MP4
            "-o", output_template,  # Output template
            url
        ]  
        # Run the command
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        
        print("✅ Download complete!")
        print(f"Video saved to: {output_dir}/")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error downloading video: {e}")
        print(f"Error output: {e.stderr}")
        sys.exit(1)
    except FileNotFoundError:
        print("❌ Error: yt-dlp not found. Please install it:")
        print("   pip install yt-dlp")
        sys.exit(1)

def main():
    if len(sys.argv) < 2:
        print("Usage: python download_tiktok_mp4.py <tiktok_url> [output_dir]")
        print("\nExample:")
        print("   python download_tiktok_mp4.py https://www.tiktok.com/@user/video/1234567890")
        print("   python download_tiktok_mp4.py https://www.tiktok.com/@user/video/1234567890 temp")
        sys.exit(1)
    
    url = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "temp"
    
    download_tiktok_video(url, output_dir)

if __name__ == "__main__":
    main()

# Example usage:

# python script_utils/download_tiktok_mp4.py "https://www.tiktok.com/@_halinhtran_/video/7518711153669819655?_r=1&_t=ZS-91r1IG4SNgf" "temp"