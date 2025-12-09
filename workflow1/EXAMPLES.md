# Example usage of the workflow

## Run complete workflow
```bash
cd /home/psilab/WORKFLOW-AI/workflow1
python main_workflow.py
```

## Or use the shortcut
```bash
bash run_workflow.sh
```

## Test individual steps

### Test Step 1: Download YouTube video
```bash
python test_steps.py step1
```

### Test Step 2: Transcribe audio (after step 1)
```bash
python test_steps.py step2 /path/to/audio.wav
```

### Test Step 3: F5-TTS voice cloning
```bash
python test_steps.py step3 "your text here"
```

### Test Step 3.5: Adjust video speed
```bash
python test_steps.py step3_5 /path/to/video.mp4 781
```

### Test Step 4: Lip sync
```bash
python test_steps.py step4 /path/to/audio.wav
```

### Test Step 5: Combine videos
```bash
python test_steps.py step5 /path/to/top_video.mp4 /path/to/bottom_video.mp4
```

## Change configuration

Edit `config.py`:

```python
# Change YouTube URL
YOUTUBE_URL = "https://www.youtube.com/watch?v=NEW_VIDEO_ID"

# Change voice model (tran_ha_linh, kha_banh, etc)
VOICE_MODEL = "tran_ha_linh"
```

## Output files

- `temp/` - Intermediate files (downloads, transcriptions)
- `output/lipsync/` - Lip-synced videos
- `output/combined_TIMESTAMP.mp4` - Final combined video

## Typical workflow time

- Step 1: 1-3 minutes (download)
- Step 2: 1-5 minutes (transcription)
- Step 3: 2-10 minutes (TTS generation)
- Step 3.5: 1-3 minutes (video speed adjustment)
- Step 4: 5-15 minutes (lip sync)
- Step 5: 1-2 minutes (video combine)

Total: 11-38 minutes depending on video length
