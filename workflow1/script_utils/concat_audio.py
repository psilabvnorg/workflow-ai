#!/usr/bin/env python3
"""
Concatenate Audio Files

Combine multiple audio files into a single output file.
"""

import argparse
import sys
from pathlib import Path
from pydub import AudioSegment


def concat_audio_files(audio_files, output_file, crossfade_ms=0, silence_ms=0):
    """
    Concatenate multiple audio files into one.
    
    Args:
        audio_files: List of audio file paths
        output_file: Output file path
        crossfade_ms: Crossfade duration in milliseconds (default: 0)
        silence_ms: Silence duration between files in milliseconds (default: 0)
    
    Returns:
        str: Path to output file
    """
    if len(audio_files) < 2:
        print("Error: Need at least 2 audio files to concatenate")
        sys.exit(1)
    
    print(f"Concatenating {len(audio_files)} audio files...")
    if silence_ms > 0:
        print(f"Adding {silence_ms}ms silence between files")
    
    # Load first audio
    print(f"  Loading: {audio_files[0]}")
    combined = AudioSegment.from_wav(audio_files[0])
    
    # Create silence if needed
    silence = AudioSegment.silent(duration=silence_ms) if silence_ms > 0 else None
    
    # Append remaining audio files
    for i, audio_file in enumerate(audio_files[1:], start=2):
        print(f"  Loading: {audio_file}")
        audio = AudioSegment.from_wav(audio_file)
        
        if crossfade_ms > 0:
            print(f"    Crossfading {crossfade_ms}ms")
            combined = combined.append(audio, crossfade=crossfade_ms)
        else:
            # Add silence between files if specified
            if silence:
                combined = combined + silence
            combined = combined + audio
    
    # Export combined audio
    print(f"\nExporting to: {output_file}")
    combined.export(output_file, format="wav")
    
    # Print info
    duration = len(combined) / 1000.0
    print(f"Total duration: {duration:.2f}s")
    print("Done!")
    
    return output_file


def main():
    parser = argparse.ArgumentParser(
        description='Concatenate multiple audio files',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Concatenate two audio files
  python script_utils/concat_audio.py file1.wav file2.wav -o output.wav
  
  # Concatenate with crossfade
  python script_utils/concat_audio.py file1.wav file2.wav file3.wav -o output.wav --crossfade 500
  
  # Concatenate with silence between files
  python script_utils/concat_audio.py file1.wav file2.wav -o output.wav --silence 500
  
  # Concatenate kha_banh files
  python script_utils/concat_audio.py temp/kha_banhx_trimmed.wav temp/kha_banhx_trimmed1.wav -o temp/kha_banh_combined.wav
        """
    )
    
    parser.add_argument(
        'audio_files',
        nargs='+',
        help='Audio files to concatenate (in order)'
    )
    
    parser.add_argument(
        '-o', '--output',
        required=True,
        help='Output audio file path'
    )
    
    parser.add_argument(
        '--crossfade',
        type=int,
        default=0,
        help='Crossfade duration in milliseconds (default: 0)'
    )
    
    parser.add_argument(
        '--silence',
        type=int,
        default=0,
        help='Silence duration between files in milliseconds (default: 0)'
    )
    
    args = parser.parse_args()
    
    # Validate input files
    for audio_file in args.audio_files:
        if not Path(audio_file).exists():
            print(f"Error: Audio file not found: {audio_file}")
            sys.exit(1)
    
    # Create output directory if needed
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Concatenate
    concat_audio_files(args.audio_files, args.output, args.crossfade, args.silence)


if __name__ == "__main__":
    main()



# With crossfade (smooth transition)
# python script_utils/concat_audio.py temp/kha_banhx_trimmed1.wav temp/kha_banhx_trimmed.wav -o temp/kha_banh_combined.wav

# With silence between files
# python script_utils/concat_audio.py temp/kha_banhx_trimmed1.wav temp/kha_banhx_trimmed.wav -o temp/kha_banh_combined.wav --silence 500 