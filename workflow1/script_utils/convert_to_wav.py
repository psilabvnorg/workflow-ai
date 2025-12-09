import subprocess
import os
import sys

def convert_mp3_to_wav(input_file, output_file=None):
    """
    Convert MP3 audio file to WAV audio file using ffmpeg
    
    Args:
        input_file (str): Path to input MP3 file
        output_file (str): Path to output WAV file (optional)
    """
    
    # Check if input file exists
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found!")
        return False
    
    # Generate output filename if not provided
    if output_file is None:
        base_name = os.path.splitext(input_file)[0]
        output_file = f"{base_name}.wav"
    
    # FFmpeg command to convert MP3 to WAV
    command = [
        'ffmpeg',
        '-i', input_file,           # Input file
        '-acodec', 'pcm_s16le',    # Audio codec (16-bit PCM)
        '-ar', '16000',            # Audio sample rate (16kHz for Wav2Lip)
        '-ac', '1',                # Mono audio (1 channel)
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
        print(f"Audio format: 16kHz, mono, 16-bit PCM WAV (optimized for Wav2Lip)")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"Error during conversion: {e}")
        print(f"FFmpeg error output: {e.stderr}")
        return False
    except FileNotFoundError:
        print("Error: ffmpeg not found. Please install ffmpeg and add it to your PATH.")
        return False

if __name__ == "__main__":
    # Convert sample/xe_dien.mp3 to wav
    input_audio = "sample/xe_dien.mp3"
    
    # You can specify a custom output name or let it auto-generate
    output_audio = "sample/xe_dien.wav"  # or None for auto-generation
    
    success = convert_mp3_to_wav(input_audio, output_audio)
    
    if success:
        print("Conversion completed successfully!")
        print("The WAV file is ready for use with Wav2Lip!")
    else:
        print("Conversion failed!")
        sys.exit(1)