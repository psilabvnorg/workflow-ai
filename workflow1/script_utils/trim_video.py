#!/usr/bin/env python3
"""
Script to trim video from start time to end time.
Requires: ffmpeg
"""

import os
import sys
import subprocess
from pathlib import Path

def trim_video(input_file, output_file, start_time, end_time):
    """
    Trim video from start_time to end_time.
    
    Args:
        input_file: Path to input video file
        output_file: Path to output trimmed video file
        start_time: Start time in seconds
        end_time: End time in seconds
    """
    try:
        # Calculate duration
        duration = end_time - start_time
        
        print(f"Trimming video: {input_file}")
        print(f"From {start_time}s to {end_time}s (duration: {duration}s)")
        
        # FFmpeg command to trim video
        command = [
            "ffmpeg",
            "-i", input_file,
            "-ss", str(start_time),
            "-t", str(duration),
            "-c:v", "libx264",
            "-c:a", "aac",
            "-y",  # Overwrite output file
            output_file
        ]
        
        # Run the command
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        
        print(f"✅ Trimming complete!")
        print(f"Output saved to: {output_file}")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error trimming video: {e}")
        print(f"Error output: {e.stderr}")
        sys.exit(1)
    except FileNotFoundError:
        print("❌ Error: ffmpeg not found. Please install it:")
        print("   sudo apt install ffmpeg")
        sys.exit(1)

def main():
    if len(sys.argv) < 5:
        print("Usage: python trim_video.py <input_file> <output_file> <start_time> <end_time>")
        print("\nArguments:")
        print("  input_file  : Path to input video file")
        print("  output_file : Path to output trimmed video file")
        print("  start_time  : Start time in seconds")
        print("  end_time    : End time in seconds")
        print("\nExample:")
        print("   python script_utils/trim_video.py input/video.mp4 output/trimmed.mp4 5 20")
        print("   (This will trim from 5 seconds to 20 seconds)")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    start_time = float(sys.argv[3])
    end_time = float(sys.argv[4])
    
    # Validate times
    if start_time < 0:
        print("❌ Error: start_time must be >= 0")
        sys.exit(1)
    
    if end_time <= start_time:
        print("❌ Error: end_time must be greater than start_time")
        sys.exit(1)
    
    # Check if input file exists
    if not Path(input_file).exists():
        print(f"❌ Error: Input file not found: {input_file}")
        sys.exit(1)
    
    # Create output directory if needed
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    trim_video(input_file, output_file, start_time, end_time)

if __name__ == "__main__":
    main()

# Example usage:
# python script_utils/trim_video.py temp/le.mp4 temp/qua.mp4 10 20