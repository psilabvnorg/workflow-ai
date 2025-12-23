Refer to repo:

# YouTube to Lip-Synced Idol Video Workflow

Simple workflow to create lip-synced videos from YouTube content with TikTok idol voices.

## What it does

1. **Downloads YouTube video** - Gets MP4 video and WAV audio
2. **Transcribes audio** - Converts speech to text using PhoWhisper
https://github.com/psilabvnorg/whisper-transcribe-Vietnamese
3. **Voice cloning** - Generates new audio with idol voice using F5-TTS
https://github.com/psilabvnorg/F5-TTS-Vietnamese
4. **Adjusts video speed** - Matches original video duration to TTS audio
5. **Lip sync** - Creates video with idol face and lip movements
https://github.com/psilabvnorg/lip-sync-float-Vietnamese
https://github.com/psilabvnorg/lip-sync-latent-sync-Vietnamese
6. **Combines videos** - Stacks lip-sync video on top of adjusted original video
https://github.com/psilabvnorg/video-edit-tool-box

## Usage

### Quick Start

```bash
cd /home/psilab/WORKFLOW-AI/workflow1
python main_workflow.py
```

### Configure

Edit `config.py` to change settings:

```python
# Change YouTube URL
YOUTUBE_URL = "https://www.youtube.com/watch?v=YOUR_VIDEO_ID"

# Change voice model
VOICE_MODEL = "tran_ha_linh"  # or "kha_banh"
```

### Output

Final video will be saved in `output/combined_TIMESTAMP.mp4`

## Requirements

All dependencies should already be installed in the other project folders:
- TRANSCRIBE-AUDIO-TO-TEXT-WHISPER (with venv)
- F5-TTS-Vietnamese (with venv)
- LIP-SYNC-float-fast (with venv)
- VIDEO_EDIT_TOOL_BOX

**Note:** The workflow automatically activates the correct virtual environment for each step, so you don't need to manually activate them.

## Files

- `main_workflow.py` - Main workflow script
- `config.py` - Configuration settings
- `temp/` - Temporary files (downloads, transcriptions)
- `output/` - Final videos

## Notes

- Simple error handling - script stops on first error
- Progress printed for each step
- All intermediate files saved for debugging
- Uses GPU acceleration where available (FFmpeg encoding, lip sync)


