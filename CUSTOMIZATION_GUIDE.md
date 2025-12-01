# 🎨 Quick Customization Guide

This guide shows you how to quickly customize the Reels Bot Pro for your specific needs.

---

## 🤖 Switching AI Providers

### Use Grok (X.AI) instead of OpenAI

**Step 1**: Get Grok API key from https://console.x.ai/

**Step 2**: Update `.env`:
```bash
AI_PROVIDER=grok
GROK_API_KEY=your_grok_api_key_here
```

**Step 3**: Run the bot - it will automatically use Grok!

### Customize AI Prompts

Edit `modules/generator.py`, line ~40:

```python
prompt = f"""Create a highly engaging, viral Instagram Reels script about: {topic}

Requirements:
- YOUR CUSTOM REQUIREMENTS HERE
- Add your own style guidelines
- Specify tone, length, format
...
"""
```

---

## 🎙️ Customizing Voice

### Change Voice Preset

Edit `.env`:
```bash
# Options: energetic, professional, calm, storyteller, youthful, deep
ELEVEN_VOICE_PRESET=professional
```

### Use Custom ElevenLabs Voice

**Step 1**: Get voice ID from ElevenLabs dashboard

**Step 2**: Edit `.env`:
```bash
ELEVEN_VOICE_PRESET=your_voice_id_here
```

### Adjust Local TTS Settings

Edit `modules/tts.py`, line ~95:

```python
if voice_style == 'energetic':
    engine.setProperty('rate', 200)      # Change speed (default: 180)
    engine.setProperty('volume', 1.0)    # Change volume (0.0-1.0)
```

---

## 🎥 Customizing Video Style

### Change Background Colors

Edit `modules/video_builder.py`, line ~95:

```python
# Current: Dark purple to black gradient
r = (12 + gradient * 30).astype('uint8')   # Red channel
g = (12 + gradient * 20).astype('uint8')   # Green channel
b = (40 + gradient * 60).astype('uint8')   # Blue channel

# Example: Blue gradient
r = (10 + gradient * 20).astype('uint8')
g = (30 + gradient * 50).astype('uint8')
b = (60 + gradient * 100).astype('uint8')
```

### Adjust Text Size and Style

Edit `modules/video_builder.py`, line ~165:

```python
txtc = TextClip(
    txt,
    fontsize=60,                # Change size (default: 52)
    font='Impact',              # Change font (default: Arial-Bold)
    color='yellow',             # Change color (default: white)
    stroke_color='black',       # Outline color
    stroke_width=3,             # Outline thickness (default: 2)
    ...
)
```

### Change Animation Speed

Edit `modules/video_builder.py`, line ~50:

```python
# Slide-in animation duration (default: 0.3 seconds)
if t < start + 0.5:  # Change to 0.5 for slower animation
```

### Adjust Zoom Effect

Edit `modules/video_builder.py`, line ~30:

```python
def create_zoom_effect(clip, zoom_ratio=1.3):  # Change from 1.2 to 1.3 for more zoom
```

### Change Text Positions

Edit `modules/video_builder.py`, line ~175:

```python
if i % 3 == 0:
    y_pos = H * 0.25  # Change from 0.35 (higher on screen)
elif i % 3 == 1:
    y_pos = H * 0.50  # Middle
else:
    y_pos = H * 0.75  # Change from 0.65 (lower on screen)
```

---

## 🎵 Customizing Background Music

### Add Your Music

**Step 1**: Download royalty-free music from:
- [YouTube Audio Library](https://www.youtube.com/audiolibrary)
- [Pixabay Music](https://pixabay.com/music/)
- [Incompetech](https://incompetech.com/music/royalty-free/)

**Step 2**: Save as `assets/background_music.mp3`

**Step 3**: Bot will automatically use it!

### Adjust Music Volume

Edit `modules/video_builder.py`, line ~135:

```python
# Reduce background music volume (default: 30%)
bg_music = bg_music.volumex(0.2)  # Change to 0.2 for quieter music
```

### Adjust Volume Ducking

Edit `modules/video_builder.py`, line ~145:

```python
# Volume ducking amount (default: 20% during voice)
final_audio = apply_volume_ducking(voice_audio, bg_music, duck_amount=0.15)
# Lower = quieter music during voice
```

---

## 📸 Customizing Thumbnails

### Change Thumbnail Colors

Edit `modules/thumbnail.py`, line ~25:

```python
# Gradient colors
r = int(18 + (30 - 18) * (y / H))   # Red
g = int(18 + (20 - 18) * (y / H))   # Green
b = int(40 + (60 - 40) * (y / H))   # Blue

# Example: Red gradient
r = int(100 + (200 - 100) * (y / H))
g = int(20 + (40 - 20) * (y / H))
b = int(20 + (40 - 20) * (y / H))
```

### Change Subtitle Text

Edit `modules/thumbnail.py`, line ~70:

```python
subtitle = "🔥 TRENDING NOW"  # Change to your text
```

### Adjust Font Sizes

Edit `modules/thumbnail.py`, line ~30:

```python
font_title = ImageFont.truetype('arial.ttf', 80)      # Change from 72
font_subtitle = ImageFont.truetype('arial.ttf', 40)   # Change from 36
```

---

## ⏰ Customizing Schedule

### Change Posting Frequency

Edit `install_scheduler.bat`, line ~95:

```bash
# Current: Every hour
schtasks /Create /SC HOURLY /MO 1 ...

# Every 2 hours
schtasks /Create /SC HOURLY /MO 2 ...

# Every 30 minutes
schtasks /Create /SC MINUTE /MO 30 ...

# Daily at 9 AM
schtasks /Create /SC DAILY /ST 09:00 ...
```

---

## 🌍 Customizing Trending Topics

### Change Region

Edit `run.py`, line ~32:

```python
topics = get_trending_topics(5, region='united_states')  # Change from 'india'
```

Available regions:
- `united_states`
- `united_kingdom`
- `india`
- `canada`
- `australia`
- `germany`
- `france`
- `japan`
- etc.

### Change Number of Topics

Edit `run.py`, line ~32:

```python
topics = get_trending_topics(10, region='india')  # Get 10 instead of 5
```

---

## 📊 Customizing Video Settings

### Change Video Duration

Edit `run.py`, line ~52:

```python
build_reel(script, voice_path, out_path=video_out, duration=60)  # 60 seconds instead of 50
```

### Change Video Quality

Edit `modules/video_builder.py`, line ~230:

```python
final.write_videofile(
    out_path,
    fps=60,              # Higher FPS (default: 30)
    bitrate='8000k',     # Higher bitrate (default: 5000k)
    preset='slow',       # Better quality, slower render (default: medium)
    ...
)
```

### Change Video Resolution

Edit `modules/video_builder.py`, line ~75:

```python
W, H = 1080, 1920  # Full HD (default: 720, 1280)
```

---

## 🎯 Quick Presets

### Preset 1: High Energy Viral Content
```bash
# .env
AI_PROVIDER=grok
ELEVEN_VOICE_PRESET=energetic
```

```python
# video_builder.py - Bright colors
r = (50 + gradient * 100).astype('uint8')
g = (30 + gradient * 80).astype('uint8')
b = (100 + gradient * 150).astype('uint8')
```

### Preset 2: Professional Educational Content
```bash
# .env
AI_PROVIDER=openai
ELEVEN_VOICE_PRESET=professional
```

```python
# video_builder.py - Clean dark blue
r = (10 + gradient * 20).astype('uint8')
g = (20 + gradient * 40).astype('uint8')
b = (40 + gradient * 80).astype('uint8')
```

### Preset 3: Calm Relaxing Content
```bash
# .env
AI_PROVIDER=openai
ELEVEN_VOICE_PRESET=calm
```

```python
# video_builder.py - Soft purple
r = (30 + gradient * 50).astype('uint8')
g = (20 + gradient * 40).astype('uint8')
b = (50 + gradient * 80).astype('uint8')
```

---

## 🔧 Advanced Customizations

### Add Custom Fonts

**Step 1**: Download font file (e.g., `Impact.ttf`)

**Step 2**: Place in project root or specify full path

**Step 3**: Edit `modules/video_builder.py`:
```python
txtc = TextClip(
    txt,
    fontsize=52,
    font='Impact',  # or 'C:/Windows/Fonts/impact.ttf'
    ...
)
```

### Add Logo/Watermark

Edit `modules/video_builder.py`, after line ~210:

```python
# Add logo
from moviepy.editor import ImageClip
logo = ImageClip('assets/logo.png').set_duration(duration)
logo = logo.resize(height=50).set_position(('right', 'bottom'))
logo = logo.set_opacity(0.7)

# Add to composition
final = CompositeVideoClip([bg, vignette_overlay, *txt_clips, logo])
```

### Multiple Background Music Tracks

Edit `modules/video_builder.py`, line ~125:

```python
import random
import glob

# Get all music files
music_files = glob.glob('assets/*.mp3')
if music_files:
    music_file = random.choice(music_files)
    bg_music = AudioFileClip(music_file)
```

---

## 💡 Tips

1. **Test changes locally** before scheduling:
   ```bash
   python run.py
   ```

2. **Backup your .env** before making changes

3. **Start with small adjustments** to see effects

4. **Check FFmpeg** if video rendering fails

5. **Monitor API quotas** for ElevenLabs and AI providers

---

## 🆘 Need Help?

- Check `OPTIMIZATION_SUMMARY.md` for detailed documentation
- Review `README.md` for troubleshooting
- Open a GitHub issue for bugs

---

**Happy Customizing! 🎨**
