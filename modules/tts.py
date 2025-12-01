
import os, requests
from dotenv import load_dotenv
load_dotenv()

ELEVEN_KEY = os.getenv('ELEVENLABS_API_KEY')
ELEVEN_VOICE_PRESET = os.getenv('ELEVEN_VOICE_PRESET', 'energetic')  # energetic, professional, calm, storyteller

# ElevenLabs Voice Presets (Voice IDs)
VOICE_PRESETS = {
    'energetic': '21m00Tcm4TlvDq8ikWAM',      # Rachel - energetic female
    'professional': 'pNInz6obpgDQGcFmaJgB',   # Adam - professional male
    'calm': 'EXAVITQu4vr4xnSDxMaL',          # Bella - calm female
    'storyteller': 'ErXwobaYiN019PkySvjV',   # Antoni - storyteller male
    'youthful': 'MF3mGyEYCl7XYWbV9V6O',      # Elli - youthful female
    'deep': 'VR6AewLTigWG4xSOukaG',          # Arnold - deep male
}

def eleven_tts(text, voice_preset='energetic', out_path='voice.mp3'):
    """
    Generate voice using ElevenLabs API.
    
    Args:
        text: Text to convert to speech
        voice_preset: Voice preset name or direct voice ID
        out_path: Output file path
    
    Returns:
        Path to generated audio file
    """
    if not ELEVEN_KEY:
        raise RuntimeError('ElevenLabs API key not configured.')
    
    # Get voice ID from preset or use direct ID
    voice_id = VOICE_PRESETS.get(voice_preset, voice_preset)
    
    url = f'https://api.elevenlabs.io/v1/text-to-speech/{voice_id}'
    headers = {
        'xi-api-key': ELEVEN_KEY,
        'Content-Type': 'application/json'
    }
    
    # Enhanced voice settings for better quality
    data = {
        'text': text,
        'model_id': 'eleven_multilingual_v2',  # Latest model
        'voice_settings': {
            'stability': 0.5,           # Balance between consistency and expressiveness
            'similarity_boost': 0.75,   # Voice similarity
            'style': 0.5,               # Style exaggeration
            'use_speaker_boost': True   # Enhance clarity
        }
    }
    
    try:
        r = requests.post(url, json=data, headers=headers, stream=True, timeout=30)
        if r.status_code == 200:
            with open(out_path, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
            print(f"✓ ElevenLabs voice generated: {voice_preset} ({voice_id})")
            return out_path
        else:
            raise RuntimeError(f'ElevenLabs error: {r.status_code} {r.text}')
    except requests.exceptions.Timeout:
        raise RuntimeError('ElevenLabs API timeout - try again or use local TTS')
    except Exception as e:
        raise RuntimeError(f'ElevenLabs request failed: {str(e)}')

def local_tts(text, out_path='voice.wav', voice_style='energetic'):
    """
    Generate voice using local pyttsx3 engine (fallback).
    
    Args:
        text: Text to convert to speech
        out_path: Output file path
        voice_style: 'energetic', 'calm', or 'professional'
    
    Returns:
        Path to generated audio file
    """
    try:
        import pyttsx3
    except Exception as e:
        raise RuntimeError('pyttsx3 not installed or unavailable: ' + str(e))
    
    engine = pyttsx3.init()
    
    # Customize voice based on style
    voices = engine.getProperty('voices')
    
    if voice_style == 'energetic':
        engine.setProperty('rate', 180)      # Faster speech
        engine.setProperty('volume', 1.0)    # Full volume
        # Try to use female voice if available
        for voice in voices:
            if 'female' in voice.name.lower() or 'zira' in voice.name.lower():
                engine.setProperty('voice', voice.id)
                break
    elif voice_style == 'calm':
        engine.setProperty('rate', 150)      # Slower speech
        engine.setProperty('volume', 0.9)
    else:  # professional
        engine.setProperty('rate', 165)      # Normal speed
        engine.setProperty('volume', 0.95)
    
    engine.save_to_file(text, out_path)
    engine.runAndWait()
    print(f"✓ Local TTS voice generated: {voice_style}")
    return out_path

def generate_voice(text, prefer='eleven', voice_preset=None, out_path='voice.mp3'):
    """
    Generate voice using preferred TTS engine with automatic fallback.
    
    Args:
        text: Text to convert to speech
        prefer: 'eleven' or 'local'
        voice_preset: Voice preset name (uses env var if None)
        out_path: Output file path
    
    Returns:
        Path to generated audio file
    """
    if voice_preset is None:
        voice_preset = ELEVEN_VOICE_PRESET
    
    # Try ElevenLabs first if preferred and key available
    if prefer == 'eleven' and ELEVEN_KEY:
        try:
            return eleven_tts(text, voice_preset=voice_preset, out_path=out_path)
        except Exception as e:
            print(f'⚠ ElevenLabs failed: {e}')
            print('→ Falling back to local TTS...')
    
    # Fallback to local TTS
    # Convert .mp3 extension to .wav for pyttsx3
    if out_path.endswith('.mp3'):
        out_path = out_path.replace('.mp3', '.wav')
    
    return local_tts(text, out_path=out_path, voice_style=voice_preset)
