"""
Configuration file for the workflow
Modify these settings for different videos and voice models
"""

# YouTube video to process
YOUTUBE_URL = "https://www.youtube.com/watch?v=7wXpodWF3GA"

# Voice model selection: "tran_ha_linh" or "kha_banh" or other
VOICE_MODEL = "thoi_su"

# Voice model configurations
VOICE_CONFIGS = {
    "tran_ha_linh": {
        "ref_audio": "/home/psilab/F5-TTS-Vietnamese/original_voice_ref/tran_ha_linh/tran_ha_linh_trimmed.wav",
        "ref_text": "công khai điểm luôn, hồi đó là toán tám phẩy năm, văn sau phẩy năm, tiếng anh chín phẩy bao nhiêu ấy, còn lịch sử cũng chín phẩy bao nhiêu luôn, được chưa, vô đê lên coi, có bảng điểm trên thớt đó",
        "ref_image": "/home/psilab/LIP-SYNC-float-fast/assets/thl2.PNG",
        "seed": 15
    },
    "chi_phien": {
        "ref_audio": "/home/psilab/F5-TTS-Vietnamese/original_voice_ref/chi_phien/chi_phien_trimmed.wav",
        "ref_text": "cả năm nay chị đã rất điêu đứng rồi, cho nên hãy yêu thương chị đi, để kết thúc mọi chuyện, chị sẽ tặng em một câu nói, bằng bốn thứ tiếng",
        "ref_image": "/home/psilab/LIP-SYNC-float-fast/assets/chi_phien.PNG",
        "seed": 69
    },
    "thoi_su": {
        "ref_audio": "/home/psilab/F5-TTS-Vietnamese/original_voice_ref/thoi_su_nam_ha_noi/thoi_su_nam1_trimmed.wav",
        "ref_text": "kính chào quý vị mời quý vị cùng theo dõi bản tin, bão ca mơ ghi khoảng đêm nay rạng sáng mai sẽ đi vào biển đông, trở thành cơn bão số mười ba trong năm nay, dự báo bão rất mạnh ở",
        "ref_image": "/home/psilab/LIP-SYNC-float-fast/assets/thoi_su.PNG",
        "seed": 69
    },    
    "kha_banh": {
        "ref_audio": "/home/psilab/F5-TTS-Vietnamese/original_voice_ref/kha_banh/kha_banh.wav",
        "ref_text": "đang khai trương ở quế võ thì à hôm đấy đi ăn, đi ăn thì uống rượu say ở quế võ rồi, thế xong là anh em ở quế võ lại rủ lên ba quê võ, thì là đến lúc nó đi lên ba",
        "ref_image": "/home/psilab/LIP-SYNC-float-fast/assets/kha_banh.jpg",
        "seed": 20
    }
}

# Project directories (usually don't need to change)
WHISPER_DIR = "/home/psilab/TRANSCRIBE-AUDIO-TO-TEXT-WHISPER"
F5_TTS_DIR = "/home/psilab/F5-TTS-Vietnamese"
LIPSYNC_DIR = "/home/psilab/LIP-SYNC-float-fast"
VIDEO_TOOL_DIR = "/home/psilab/VIDEO_EDIT_TOOL_BOX"
WORKFLOW_DIR = "/home/psilab/WORKFLOW-AI/workflow1"

# Virtual environment paths (auto-activated by workflow)
WHISPER_VENV = f"{WHISPER_DIR}/venv"
F5_TTS_VENV = f"{F5_TTS_DIR}/venv"
LIPSYNC_VENV = f"{LIPSYNC_DIR}/venv"
