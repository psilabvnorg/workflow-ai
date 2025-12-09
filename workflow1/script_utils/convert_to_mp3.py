import subprocess
import os
import sys

def convert_mp4_to_mp3(input_file, output_file=None):
    """
    Convert MP4 video file to MP3 audio file using ffmpeg
    
    Args:
        input_file (str): Path to input MP4 file
        output_file (str): Path to output MP3 file (optional)
    """
    
    # Check if input file exists
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found!")
        return False
    
    # Generate output filename if not provided
    if output_file is None:
        base_name = os.path.splitext(input_file)[0]
        output_file = f"{base_name}.mp3"
    
    # FFmpeg command to extract audio
    command = [
        'ffmpeg',
        '-i', input_file,           # Input file
        '-vn',                      # Disable video
        '-acodec', 'mp3',          # Audio codec
        '-ab', '192k',             # Audio bitrate
        '-ar', '44100',            # Audio sample rate
        '-y',                      # Overwrite output file if exists
        output_file
    ]
    
    try:
        print(f"Converting {input_file} to {output_file}...")
        
        # Run ffmpeg command
        result = subprocess.run(command, 
                              capture_output=True, 
                              text=True, 
                              check=True)
        
        print(f"Successfully converted to: {output_file}")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"Error during conversion: {e}")
        print(f"FFmpeg error output: {e.stderr}")
        return False
    except FileNotFoundError:
        print("Error: ffmpeg not found. Please install ffmpeg and add it to your PATH.")
        return False

if __name__ == "__main__":
    # Convert sample2.mp4 to mp3
    input_video = "sample/sample2.mp4"
    
    # You can specify a custom output name or let it auto-generate
    output_audio = "sample/sample2.mp3"  # or None for auto-generation
    
    success = convert_mp4_to_mp3(input_video, output_audio)
    
    if success:
        print("Conversion completed successfully!")
    else:
        print("Conversion failed!")
        sys.exit(1)