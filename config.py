"""
Voice Module Configuration

Environment variables:
    ELEVENLABS_API_KEY - Your ElevenLabs API key
    ELEVENLABS_VOICE_ID - Voice ID to use (default: Jarnathan)
    ELEVENLABS_MODEL_ID - Model to use (default: eleven_v3)

You can also configure programmatically:
    from voice import configure_elevenlabs
    configure_elevenlabs(api_key="your-key", voice_id="voice-id")
"""

# ElevenLabs Voice IDs (some popular options)
VOICES = {
    # Default voice
    "jarnathan": "c6SfcYrb2t09NHXiT80T",

    # Standard voices (these are example IDs - get your own from ElevenLabs)
    "rachel": "21m00Tcm4TlvDq8ikWAM",
    "adam": "pNInz6obpgDQGcFmaJgB",
    "arnold": "VR6AewLTigWG4xSOukaG",
    "bella": "EXAVITQu4vr4xnSDxMaL",
    "domi": "AZnzlk1XvdvUeBnXmlld",
    "elli": "MF3mGyEYCl7XYWbV9V6O",
    "josh": "TxGEqnHWrfWFTfGW9XjX",
    "sam": "yoZ06aMxZJJ28mfd3POQ",
}

# ElevenLabs Models
MODELS = {
    "v3": "eleven_v3",  # Latest, most natural
    "v2": "eleven_multilingual_v2",  # Multilingual support
    "turbo": "eleven_turbo_v2",  # Faster, lower latency
    "v1": "eleven_monolingual_v1",  # Original English model
}

# Voice Settings Presets
VOICE_PRESETS = {
    "conversational": {
        "stability": 0.5,
        "similarity_boost": 0.75,
        "style": 0.4,
        "use_speaker_boost": True
    },
    "narration": {
        "stability": 0.7,
        "similarity_boost": 0.8,
        "style": 0.3,
        "use_speaker_boost": True
    },
    "expressive": {
        "stability": 0.3,
        "similarity_boost": 0.7,
        "style": 0.7,
        "use_speaker_boost": True
    },
    "stable": {
        "stability": 0.9,
        "similarity_boost": 0.9,
        "style": 0.1,
        "use_speaker_boost": False
    },
}

# Piper Voice Models (local TTS)
PIPER_VOICES = {
    "male": {
        "danny_low": "en/en_US/danny/low/en_US-danny-low.onnx",
        "ryan_low": "en/en_US/ryan/low/en_US-ryan-low.onnx",
        "arctic_low": "en/en_US/arctic/low/en_US-arctic-low.onnx",
    },
    "female": {
        "amy_low": "en/en_US/amy/low/en_US-amy-low.onnx",
        "ljspeech_low": "en/en_US/ljspeech/low/en_US-ljspeech-low.onnx",
    }
}
