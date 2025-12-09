#!/usr/bin/env python3
"""
Run individual workflow steps for testing/debugging
"""

import sys
from main_workflow import *
import config

def test_step1():
    """Test YouTube download only"""
    print("Testing Step 1: Download YouTube video")
    video, audio = step1_download_youtube(
        config.YOUTUBE_URL, 
        "temp/downloads"
    )
    print(f"\nVideo: {video}")
    print(f"Audio: {audio}")

def test_step2(audio_file):
    """Test transcription only"""
    print("Testing Step 2: Transcribe audio")
    text, json_file = step2_transcribe(audio_file)
    print(f"\nText: {text}")
    print(f"JSON: {json_file}")

def test_step3(json_file):
    """Test F5-TTS only"""
    print("Testing Step 3: F5-TTS voice cloning")
    voice_config = config.VOICE_CONFIGS[config.VOICE_MODEL]
    output = f"test_tts_output.wav"
    audio_file, duration = step3_f5_tts(
        json_file,
        voice_config['ref_audio'],
        voice_config['ref_text'],
        output
    )
    print(f"\nGenerated: {audio_file}")
    print(f"Duration: {duration:.2f}s")

def test_step3_5(video_file, target_duration):
    """Test video speed adjustment only"""
    print("Testing Step 3.5: Adjust video speed")
    output_dir = str(OUTPUT_DIR / "test_adjust")
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    adjusted = step3_5_adjust_video_speed(video_file, target_duration, output_dir)
    print(f"\nAdjusted: {adjusted}")

def test_step4(audio_file):
    """Test lip sync only"""
    print("Testing Step 4: Lip sync")
    voice_config = config.VOICE_CONFIGS[config.VOICE_MODEL]
    output_dir = str(OUTPUT_DIR / "test_lipsync")
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    video = step4_lip_sync(
        voice_config['ref_image'],
        audio_file,
        output_dir,
        voice_config.get('seed', 15)
    )
    print(f"\nVideo: {video}")

def test_step5(top_video, bottom_video):
    """Test video combination only"""
    print("Testing Step 5: Combine videos")
    output = str(OUTPUT_DIR / "test_combined.mp4")
    result = step5_combine_videos(top_video, bottom_video, output)
    print(f"\nCombined: {result}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python test_steps.py step1")
        print("  python test_steps.py step2 <audio_file>")
        print("  python test_steps.py step3 <json_file>")
        print("  python test_steps.py step3_5 <video_file> <target_duration>")
        print("  python test_steps.py step4 <audio_file>")
        print("  python test_steps.py step5 <top_video> <bottom_video>")
        sys.exit(1)
    
    step = sys.argv[1]
    
    if step == "step1":
        test_step1()
    elif step == "step2":
        if len(sys.argv) < 3:
            print("ERROR: Need audio file path")
            sys.exit(1)
        test_step2(sys.argv[2])
    elif step == "step3":
        if len(sys.argv) < 3:
            print("ERROR: Need JSON file path")
            sys.exit(1)
        test_step3(sys.argv[2])
    elif step == "step3_5":
        if len(sys.argv) < 4:
            print("ERROR: Need video_file and target_duration")
            sys.exit(1)
        test_step3_5(sys.argv[2], float(sys.argv[3]))
    elif step == "step4":
        if len(sys.argv) < 3:
            print("ERROR: Need audio file path")
            sys.exit(1)
        test_step4(sys.argv[2])
    elif step == "step5":
        if len(sys.argv) < 4:
            print("ERROR: Need top_video and bottom_video paths")
            sys.exit(1)
        test_step5(sys.argv[2], sys.argv[3])
    else:
        print(f"ERROR: Unknown step '{step}'")
        sys.exit(1)
