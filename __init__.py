"""
Voice Module - Unified Text-to-Speech Interface

Supports both local (Piper) and cloud (ElevenLabs) TTS backends.

Quick Start:
    from voice import speak, speak_async

    # Speak with current backend (local by default)
    speak("Hello world")

    # Speak asynchronously
    speak_async("This won't block")

    # Use ElevenLabs
    speak("Natural voice", backend="elevenlabs")

    # Switch default backend
    from voice import set_backend
    set_backend("elevenlabs")

Configuration:
    # Via environment variables:
    ELEVENLABS_API_KEY=your-key
    ELEVENLABS_VOICE_ID=voice-id

    # Or programmatically:
    from voice import configure_elevenlabs
    configure_elevenlabs(api_key="your-key")
"""

from .voice import (
    # Main API
    speak,
    speak_async,
    say,
    say_async,
    announce,

    # Backend management
    get_backend,
    set_backend,
    is_backend_available,

    # Mute control
    is_muted,
    set_muted,
    mute,
    unmute,
    toggle_mute,

    # Sound effects
    play_beep,
    play_startup_chime,

    # Local TTS
    is_local_tts_available,

    # ElevenLabs
    elevenlabs_generate_to_file,
    configure_elevenlabs,

    # Status
    get_status,
)

from .config import (
    VOICES,
    MODELS,
    VOICE_PRESETS,
    PIPER_VOICES,
)

__version__ = "1.0.0"
__all__ = [
    # Main API
    "speak",
    "speak_async",
    "say",
    "say_async",
    "announce",

    # Backend management
    "get_backend",
    "set_backend",
    "is_backend_available",

    # Mute control
    "is_muted",
    "set_muted",
    "mute",
    "unmute",
    "toggle_mute",

    # Sound effects
    "play_beep",
    "play_startup_chime",

    # Local TTS
    "is_local_tts_available",

    # ElevenLabs
    "elevenlabs_generate_to_file",
    "configure_elevenlabs",

    # Status
    "get_status",

    # Config
    "VOICES",
    "MODELS",
    "VOICE_PRESETS",
    "PIPER_VOICES",
]
