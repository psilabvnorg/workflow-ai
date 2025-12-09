import argparse
import numpy as np
import noisereduce as nr
from scipy.io import wavfile
import os

def clean_audio_noise(input_file, output_file=None, noise_reduce_strength=0.5):
    """
    Remove noise from audio file using spectral gating.
    
    Args:
        input_file: Path to input WAV file
        output_file: Path to output WAV file (optional)
        noise_reduce_strength: Strength of noise reduction (0.0 to 1.0)
    """
    # Read the audio file
    print(f"Reading audio from: {input_file}")
    sample_rate, audio_data = wavfile.read(input_file)
    
    # Convert to float for processing
    if audio_data.dtype == np.int16:
        audio_data = audio_data.astype(np.float32) / 32768.0
    elif audio_data.dtype == np.int32:
        audio_data = audio_data.astype(np.float32) / 2147483648.0
    
    print(f"Sample rate: {sample_rate} Hz")
    print(f"Audio shape: {audio_data.shape}")
    
    # Handle stereo audio by processing each channel separately
    if len(audio_data.shape) == 2:
        print(f"Stereo audio detected ({audio_data.shape[1]} channels)")
        print(f"Applying noise reduction with strength: {noise_reduce_strength}")
        
        # Process each channel independently
        reduced_channels = []
        for i in range(audio_data.shape[1]):
            print(f"  Processing channel {i+1}/{audio_data.shape[1]}...")
            channel_data = audio_data[:, i]
            reduced_channel = nr.reduce_noise(
                y=channel_data,
                sr=sample_rate,
                stationary=True,
                prop_decrease=noise_reduce_strength
            )
            reduced_channels.append(reduced_channel)
        
        # Combine channels back
        reduced_noise = np.stack(reduced_channels, axis=1)
    else:
        print(f"Mono audio detected")
        print(f"Applying noise reduction with strength: {noise_reduce_strength}")
        
        # Process mono audio directly
        reduced_noise = nr.reduce_noise(
            y=audio_data,
            sr=sample_rate,
            stationary=True,
            prop_decrease=noise_reduce_strength
        )
    
    # Normalize volume to match original loudness
    print("Normalizing volume...")
    original_max = np.abs(audio_data).max()
    reduced_max = np.abs(reduced_noise).max()
    
    if reduced_max > 0:
        # Scale to match original peak level
        normalization_factor = original_max / reduced_max
        reduced_noise = reduced_noise * normalization_factor
    
    # Convert back to int16 for saving
    reduced_noise = np.clip(reduced_noise, -1.0, 1.0)
    reduced_noise = (reduced_noise * 32767).astype(np.int16)
    
    # Determine output filename
    if output_file is None:
        base, ext = os.path.splitext(input_file)
        output_file = f"{base}_cleaned{ext}"
    
    # Save the cleaned audio
    print(f"Saving cleaned audio to: {output_file}")
    wavfile.write(output_file, sample_rate, reduced_noise)
    print("Done!")
    
    return output_file

def main():
    parser = argparse.ArgumentParser(
        description='Remove noise from audio file',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python clean_noise.py input.wav
  python clean_noise.py input.wav output.wav
  python clean_noise.py input.wav output.wav --strength 0.7
        """
    )
    
    parser.add_argument(
        'input_file',
        help='Path to input WAV file'
    )
    
    parser.add_argument(
        'output_file',
        nargs='?',
        default=None,
        help='Path to output WAV file (default: input_cleaned.wav)'
    )
    
    parser.add_argument(
        '--strength',
        type=float,
        default=0.5,
        help='Noise reduction strength (0.0 to 1.0, default: 0.5)'
    )
    
    args = parser.parse_args()
    
    # Validate strength parameter
    if not 0.0 <= args.strength <= 1.0:
        parser.error("Strength must be between 0.0 and 1.0")
    
    # Check if input file exists
    if not os.path.exists(args.input_file):
        print(f"Error: Input file '{args.input_file}' not found!")
        return 1
    
    # Clean the audio
    clean_audio_noise(args.input_file, args.output_file, args.strength)
    
    return 0

if __name__ == "__main__":
    exit(main())


# python script_utils/clean_noise.py temp/qua.wav 
