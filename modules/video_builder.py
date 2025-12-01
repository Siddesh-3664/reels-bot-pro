
import os
from moviepy.editor import *
from moviepy.video.fx.all import crop
from pathlib import Path
import numpy as np

TMP = Path(os.getenv('TEMP_DIR','./tmp'))
TMP.mkdir(parents=True, exist_ok=True)

ASSETS_DIR = Path(__file__).parent.parent / 'assets'
BG_MUSIC_FILE = ASSETS_DIR / 'background_music.mp3'

def split_lines(script_text, total_seconds=50):
    """Split script into timed lines for captions."""
    lines = [l.strip() for l in script_text.splitlines() if l.strip()]
    if not lines:
        lines = [script_text]
    n = len(lines)
    per = max(1, total_seconds / max(1, n))
    out = []
    cur = 0
    for i, l in enumerate(lines):
        out.append({'text': l, 'start': cur, 'duration': per})
        cur += per
    return out

def create_zoom_effect(clip, zoom_ratio=1.2):
    """Create smooth zoom-in effect."""
    def zoom(t):
        # Progressive zoom from 1.0 to zoom_ratio
        zoom_factor = 1 + (zoom_ratio - 1) * (t / clip.duration)
        return zoom_factor
    
    return clip.resize(lambda t: zoom(t))

def create_slide_in_text(txt, start, duration, position, direction='left'):
    """Create text with slide-in animation."""
    W = 720
    
    if direction == 'left':
        # Slide from left
        pos_func = lambda t: (max(-200, -200 + (position[0] + 200) * (t - start) / 0.3) if t < start + 0.3 else position[0], position[1])
    elif direction == 'right':
        # Slide from right
        pos_func = lambda t: (min(W + 200, W + 200 - (W + 200 - position[0]) * (t - start) / 0.3) if t < start + 0.3 else position[0], position[1])
    else:  # bottom
        # Slide from bottom
        pos_func = lambda t: (position[0], min(1280, 1280 - (1280 - position[1]) * (t - start) / 0.3) if t < start + 0.3 else position[1])
    
    return txt.set_start(start).set_duration(duration).set_position(pos_func)

def apply_volume_ducking(voice_audio, bg_music, duck_amount=0.3):
    """
    Apply volume ducking: reduce background music volume when voice is playing.
    
    Args:
        voice_audio: Voice AudioClip
        bg_music: Background music AudioClip
        duck_amount: Volume reduction factor (0.3 = reduce to 30% volume)
    
    Returns:
        Mixed audio with ducking applied
    """
    if voice_audio is None or bg_music is None:
        return voice_audio or bg_music
    
    # Reduce background music volume during voice
    def volume_envelope(t):
        # Check if voice is playing at time t
        if t < voice_audio.duration:
            return duck_amount  # Ducked volume
        else:
            return 1.0  # Full volume
    
    # Apply volume envelope to background music
    ducked_bg = bg_music.volumex(lambda t: volume_envelope(t))
    
    # Mix voice and ducked background
    return CompositeAudioClip([voice_audio, ducked_bg])

def build_reel(script_text, voice_file, out_path='output/reel_final.mp4', duration=50):
    """
    Build a professional Instagram Reel with animations, music, and effects.
    
    Args:
        script_text: Script text for captions
        voice_file: Path to voice audio file
        out_path: Output video file path
        duration: Target duration in seconds
    
    Returns:
        Path to generated video file
    """
    W, H = 720, 1280
    
    # Create gradient background (dark gradient)
    def make_gradient_frame(t):
        """Create a vertical gradient background."""
        gradient = np.linspace(0, 1, H).reshape(H, 1)
        gradient = np.repeat(gradient, W, axis=1)
        
        # Dark purple to black gradient
        r = (12 + gradient * 30).astype('uint8')
        g = (12 + gradient * 20).astype('uint8')
        b = (40 + gradient * 60).astype('uint8')
        
        frame = np.stack([r, g, b], axis=2)
        return frame
    
    bg = VideoClip(make_gradient_frame, duration=duration)
    
    # Apply subtle zoom to background
    bg = create_zoom_effect(bg, zoom_ratio=1.1)
    
    # Load voice audio
    voice_audio = None
    try:
        if voice_file and os.path.exists(voice_file):
            voice_audio = AudioFileClip(voice_file)
            # Ensure voice doesn't exceed duration
            if voice_audio.duration > duration:
                voice_audio = voice_audio.subclip(0, duration)
    except Exception as e:
        print(f"⚠ Failed to load voice audio: {e}")
        voice_audio = None
    
    # Load background music
    bg_music = None
    try:
        if BG_MUSIC_FILE.exists():
            bg_music = AudioFileClip(str(BG_MUSIC_FILE))
            
            # Loop music if it's shorter than video
            if bg_music.duration < duration:
                loops_needed = int(np.ceil(duration / bg_music.duration))
                bg_music = concatenate_audioclips([bg_music] * loops_needed)
            
            # Trim to video duration
            bg_music = bg_music.subclip(0, duration)
            
            # Reduce background music volume (30% of original)
            bg_music = bg_music.volumex(0.3)
            
            print(f"✓ Background music loaded: {BG_MUSIC_FILE.name}")
        else:
            print(f"ℹ No background music found at {BG_MUSIC_FILE}")
    except Exception as e:
        print(f"⚠ Failed to load background music: {e}")
        bg_music = None
    
    # Apply volume ducking if both voice and music exist
    if voice_audio and bg_music:
        final_audio = apply_volume_ducking(voice_audio, bg_music, duck_amount=0.2)
        print("✓ Volume ducking applied")
    else:
        final_audio = voice_audio or bg_music
    
    # Create animated text clips
    parts = split_lines(script_text, total_seconds=duration)
    txt_clips = []
    
    for i, p in enumerate(parts):
        txt = p['text']
        dur = p['duration']
        start = p['start']
        
        # Skip empty or tag lines
        if not txt or txt.startswith('TAGS:'):
            continue
        
        # Create text clip with better styling
        try:
            txtc = TextClip(
                txt,
                fontsize=52,
                font='Arial-Bold',
                color='white',
                stroke_color='black',
                stroke_width=2,
                method='caption',
                size=(W - 100, None),
                align='center'
            )
            
            # Alternate positions for visual variety
            if i % 3 == 0:
                y_pos = H * 0.35  # Top third
                direction = 'left'
            elif i % 3 == 1:
                y_pos = H * 0.50  # Middle
                direction = 'right'
            else:
                y_pos = H * 0.65  # Bottom third
                direction = 'bottom'
            
            # Apply slide-in animation and fade
            txtc = create_slide_in_text(
                txtc,
                start,
                dur,
                ('center', y_pos),
                direction=direction
            )
            txtc = txtc.crossfadein(0.2).crossfadeout(0.2)
            
            txt_clips.append(txtc)
        except Exception as e:
            print(f"⚠ Failed to create text clip for '{txt[:30]}...': {e}")
    
    # Add a subtle overlay effect (vignette)
    def make_vignette(t):
        """Create vignette overlay."""
        y, x = np.ogrid[:H, :W]
        center_y, center_x = H / 2, W / 2
        
        # Distance from center
        dist = np.sqrt((x - center_x)**2 + (y - center_y)**2)
        max_dist = np.sqrt(center_x**2 + center_y**2)
        
        # Vignette effect (darker at edges)
        vignette = 1 - (dist / max_dist) * 0.4
        vignette = np.clip(vignette, 0, 1)
        
        # Convert to RGB
        frame = np.stack([vignette * 255] * 3, axis=2).astype('uint8')
        return frame
    
    vignette_overlay = VideoClip(make_vignette, duration=duration).set_opacity(0.3)
    
    # Compose final video
    final = CompositeVideoClip([bg, vignette_overlay, *txt_clips])
    
    # Set audio
    if final_audio:
        final = final.set_audio(final_audio)
    
    # Set final duration
    final = final.set_duration(duration)
    
    # Write video file with optimized settings
    print(f"🎬 Rendering video to {out_path}...")
    final.write_videofile(
        out_path,
        fps=30,  # Higher FPS for smoother animations
        codec='libx264',
        audio_codec='aac',
        preset='medium',  # Balance between speed and quality
        bitrate='5000k',  # Higher bitrate for better quality
        threads=4
    )
    
    print(f"✓ Video created successfully: {out_path}")
    return out_path
