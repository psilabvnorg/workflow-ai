#!/usr/bin/env python3
"""
Main workflow to create lip-synced video from YouTube content
Chains: YouTube download -> Transcribe -> F5-TTS -> Lip Sync -> Video Combine
"""

import os
import sys
import json
import subprocess
from pathlib import Path
from datetime import datetime
import config

# Project paths
WHISPER_DIR = config.WHISPER_DIR
F5_TTS_DIR = config.F5_TTS_DIR
LIPSYNC_DIR = config.LIPSYNC_DIR
VIDEO_TOOL_DIR = config.VIDEO_TOOL_DIR
WORKFLOW_DIR = config.WORKFLOW_DIR

# Output directories
TEMP_DIR = Path(WORKFLOW_DIR) / "temp"
OUTPUT_DIR = Path(WORKFLOW_DIR) / "output"

def run_command(cmd, cwd=None, venv_path=None, stream_output=False):
    """Run command and print output, optionally with venv activated
    
    Args:
        cmd: Command to run (list of strings)
        cwd: Working directory
        venv_path: Path to virtual environment
        stream_output: If True, show real-time output instead of capturing
    """
    print(f"Running: {' '.join(cmd)}")
    
    if venv_path:
        # Run command with venv activated using bash -c
        venv_activate = f"source {venv_path}/bin/activate"
        full_cmd = f"{venv_activate} && {' '.join(cmd)}"
        
        if stream_output:
            # Stream output in real-time
            result = subprocess.run(
                ["bash", "-c", full_cmd],
                cwd=cwd,
                text=True
            )
        else:
            result = subprocess.run(
                ["bash", "-c", full_cmd],
                cwd=cwd,
                capture_output=True,
                text=True
            )
    else:
        if stream_output:
            result = subprocess.run(cmd, cwd=cwd, text=True)
        else:
            result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    
    if result.returncode != 0:
        if not stream_output and hasattr(result, 'stderr'):
            print(f"ERROR: {result.stderr}")
        sys.exit(1)
    
    return result.stdout if not stream_output else ""

def get_audio_duration(audio_file):
    """Get audio duration in seconds using ffprobe"""
    cmd = [
        'ffprobe',
        '-v', 'error',
        '-show_entries', 'format=duration',
        '-of', 'default=noprint_wrappers=1:nokey=1',
        audio_file
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR getting audio duration: {result.stderr}")
        sys.exit(1)
    
    duration = float(result.stdout.strip())
    return duration

def step1_download_youtube(url, output_dir):
    """Download YouTube video and extract audio"""
    print("\n" + "="*80)
    print("STEP 1: Download YouTube video")
    print("="*80)
    
    cmd = [
        "python", "scripts/download_youtube_video.py",
        url,
        "--output", output_dir
    ]
    run_command(cmd, cwd=WHISPER_DIR, venv_path=f"{WHISPER_DIR}/venv")
    
    # Find the latest download directory
    output_path = Path(WHISPER_DIR) / output_dir
    dirs = sorted(output_path.glob("*"), key=os.path.getmtime, reverse=True)
    if not dirs:
        print("ERROR: No download directory found")
        sys.exit(1)
    
    download_dir = dirs[0]
    video_file = download_dir / "video.mp4"
    audio_file = download_dir / "audio.wav"
    
    print(f"✓ Video: {video_file}")
    print(f"✓ Audio: {audio_file}")
    
    return str(video_file), str(audio_file)

def step2_transcribe(audio_file):
    """Transcribe audio to text using PhoWhisper"""
    print("\n" + "="*80)
    print("STEP 2: Transcribe audio")
    print("="*80)
    
    cmd = [
        "python", "scripts/transcribe_phowhisper.py",
        audio_file,
        "--model", "phowhisper"
    ]
    run_command(cmd, cwd=WHISPER_DIR, venv_path=f"{WHISPER_DIR}/venv")
    
    # Output JSON file
    audio_path = Path(audio_file)
    json_file = audio_path.parent / f"{audio_path.stem}_transcription.json"
    
    # Read transcription
    with open(json_file, 'r', encoding='utf-8') as f:
        transcription = json.load(f)
    
    text = transcription['text']
    print(f"✓ Transcription: {text[:100]}...")
    
    return text, str(json_file)

def step3_f5_tts(json_file, ref_audio, ref_text, output_file):
    """Convert text to speech using F5-TTS with voice cloning"""
    print("\n" + "="*80)
    print("STEP 3: Generate speech with F5-TTS")
    print("="*80)
    
    # Read text from JSON file
    with open(json_file, 'r', encoding='utf-8') as f:
        transcription = json.load(f)
    text = transcription['text']
    
    # Clean up text: remove "unk" tokens and extra whitespace
    import re
    import shlex
    cleaned_text = re.sub(r'\bunk\b', '', text)  # Remove "unk" words
    cleaned_text = re.sub(r'\s+', ' ', cleaned_text)  # Normalize whitespace
    cleaned_text = cleaned_text.strip()  # Remove leading/trailing spaces
    
    print(f"JSON file: {json_file}")
    print(f"Original text length: {len(text)} chars")
    print(f"Cleaned text length: {len(cleaned_text)} chars")
    
    # Print first and last few words for preview
    words = cleaned_text.split()
    if len(words) > 20:
        preview = ' '.join(words[:10]) + ' ... ' + ' '.join(words[-10:])
    else:
        preview = cleaned_text
    print(f"Text preview: {preview}")
    
    # Set environment variables for HuggingFace cache
    env = os.environ.copy()
    env['HF_HOME'] = "/home/psilab/.cache/huggingface"
    env['HF_HUB_CACHE'] = "/home/psilab/.cache/huggingface/hub"
    
    # Build command with properly escaped text
    cmd_parts = [
        "f5-tts_infer-cli",
        "--model", "F5TTS_Base",
        "--ref_audio", shlex.quote(ref_audio),
        "--ref_text", shlex.quote(ref_text),
        "--gen_text", shlex.quote(cleaned_text),
        "--speed", "1.0",
        "--vocoder_name", "vocos",
        "--vocab_file", shlex.quote(f"{F5_TTS_DIR}/model/vocab.txt"),
        "--ckpt_file", shlex.quote(f"{F5_TTS_DIR}/model/model_last.pt"),
        "--output_dir", shlex.quote(f"{F5_TTS_DIR}/output"),
        "--output_file", shlex.quote(output_file)
    ]
    
    # Use bash to activate venv and run command with env vars
    venv_activate = f"source {F5_TTS_DIR}/venv/bin/activate"
    export_env = f"export HF_HOME={env['HF_HOME']} && export HF_HUB_CACHE={env['HF_HUB_CACHE']}"
    full_cmd = f"{venv_activate} && {export_env} && {' '.join(cmd_parts)}"
    
    result = subprocess.run(
        ["bash", "-c", full_cmd],
        cwd=F5_TTS_DIR,
        capture_output=True,
        text=True
    )
    if result.returncode != 0:
        print(f"ERROR: {result.stderr}")
        sys.exit(1)
    
    output_path = Path(F5_TTS_DIR) / "output" / output_file
    print(f"✓ Generated audio: {output_path}")
    
    # Get audio duration
    duration = get_audio_duration(str(output_path))
    print(f"✓ Audio duration: {duration:.2f}s ({int(duration//60)}m {int(duration%60)}s)")
    
    return str(output_path), duration

def step3_5_adjust_video_speed(original_video, target_duration, output_dir):
    """Adjust original video speed to match TTS audio duration"""
    print("\n" + "="*80)
    print("STEP 3.5: Adjust video speed to match audio")
    print("="*80)
    
    output_video = Path(output_dir) / "adjusted_video.mp4"
    
    cmd = [
        "python", "scripts/adjust_speed_video.py",
        original_video,
        str(output_video),
        "--target-duration", str(int(target_duration))
    ]
    run_command(cmd, cwd=WHISPER_DIR, venv_path=f"{WHISPER_DIR}/venv")
    
    print(f"✓ Adjusted video: {output_video}")
    return str(output_video)

def step4_lip_sync(ref_image, audio_file, output_dir, seed=15, chunk_duration=60, emotion="neutral"):
    """Generate lip-synced video using batch processing"""
    print("\n" + "="*80)
    print("STEP 4: Generate lip-synced video")
    print("="*80)
    
    cmd = [
        "python", "generate_batch.py",
        "--ref_path", ref_image,
        "--aud_path", audio_file,
        "--chunk_duration", str(chunk_duration),
        "--seed", str(seed),
        "--a_cfg_scale", "2",
        "--e_cfg_scale", "1",
        "--ckpt_path", "./checkpoints/float.pth",
        "--emo", emotion
    ]
    run_command(cmd, cwd=LIPSYNC_DIR, venv_path=f"{LIPSYNC_DIR}/venv", stream_output=True)
    
    # Find the generated video (latest mp4 in results)
    results_dir = Path(LIPSYNC_DIR) / "results"
    videos = sorted(results_dir.glob("*.mp4"), key=os.path.getmtime, reverse=True)
    if not videos:
        print("ERROR: No video generated")
        sys.exit(1)
    
    video_file = videos[0]
    print(f"✓ Lip-sync video: {video_file}")
    
    return str(video_file)

def step5_combine_videos(top_video, bottom_video, output_file):
    """Combine two videos vertically using FFmpeg"""
    print("\n" + "="*80)
    print("STEP 5: Combine videos")
    print("="*80)
    
    cmd = [
        "ffmpeg", "-y",
        "-i", top_video,
        "-i", bottom_video,
        "-filter_complex",
        "[0:v]scale=1080:960:force_original_aspect_ratio=increase,crop=1080:960[v0];"
        "[1:v]scale=1080:960:force_original_aspect_ratio=increase,crop=1080:960[v1];"
        "[v0][v1]vstack=inputs=2[vout]",
        "-map", "[vout]",
        "-map", "0:a",
        "-c:v", "h264_nvenc",
        "-preset", "p4",
        "-b:v", "2.5M",
        "-maxrate", "3M",
        "-bufsize", "5M",
        "-c:a", "aac",
        "-b:a", "128k",
        output_file
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR: {result.stderr}")
        sys.exit(1)
    
    print(f"✓ Combined video: {output_file}")
    
    return output_file

def main():
    """Main workflow"""
    print("\n" + "="*80)
    print("YOUTUBE VIDEO TO LIP-SYNCED IDOL VIDEO WORKFLOW")
    print("="*80)
    
    # Configuration from config.py
    youtube_url = config.YOUTUBE_URL
    voice_model = config.VOICE_MODEL
    
    if voice_model not in config.VOICE_CONFIGS:
        print(f"ERROR: Voice model '{voice_model}' not found in config")
        sys.exit(1)
    
    voice_config = config.VOICE_CONFIGS[voice_model]
    ref_audio = voice_config['ref_audio']
    ref_text = voice_config['ref_text']
    ref_image = voice_config['ref_image']
    seed = voice_config.get('seed', 15)
    
    # Create output directories
    TEMP_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Step 1: Download YouTube video
    original_video, audio_file = step1_download_youtube(youtube_url, "temp/downloads")
    
    # Step 2: Transcribe audio
    transcription_text, transcription_json = step2_transcribe(audio_file)
    
    # Step 3: F5-TTS voice cloning
    tts_output = f"workflow1_output_{timestamp}.wav"
    tts_audio, tts_duration = step3_f5_tts(transcription_json, ref_audio, ref_text, tts_output)
    
    # Step 3.5: Adjust original video speed to match TTS audio
    adjusted_video = step3_5_adjust_video_speed(original_video, tts_duration, TEMP_DIR)
    
    # Step 4: Lip sync
    lipsync_output_dir = str(OUTPUT_DIR / "lipsync")
    Path(lipsync_output_dir).mkdir(parents=True, exist_ok=True)
    lipsync_video = step4_lip_sync(ref_image, tts_audio, lipsync_output_dir, seed)
    
    # Step 5: Combine videos
    final_output = str(OUTPUT_DIR / f"combined_{timestamp}.mp4")
    combined_video = step5_combine_videos(lipsync_video, adjusted_video, final_output)
    
    print("\n" + "="*80)
    print("✓ WORKFLOW COMPLETED SUCCESSFULLY!")
    print("="*80)
    print(f"Final video: {combined_video}")
    print("="*80 + "\n")

if __name__ == "__main__":
    main()
