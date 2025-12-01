
# 🎬 Reels Bot Pro - Automated Instagram Reels Creator

**Professional-grade, fully automated Instagram Reels bot for Windows**

## ✨ Features

### 🤖 AI-Powered Content Generation
- **Dual AI Support**: Choose between OpenAI (GPT-4) or Grok (X.AI)
- **Trending Topics**: Automatic scraping from Google Trends
- **Viral Script Generation**: AI-optimized scripts with hooks, CTAs, and emotional triggers
- **Smart Hashtag Suggestions**: Context-aware hashtag generation

### 🎙️ Professional Voice Generation
- **ElevenLabs Integration**: Premium AI voices with 6 presets
  - Energetic (Rachel) - Perfect for viral content
  - Professional (Adam) - Educational content
  - Calm (Bella) - Relaxing content
  - Storyteller (Antoni) - Narrative content
  - Youthful (Elli) - Trendy content
  - Deep (Arnold) - Dramatic content
- **Local TTS Fallback**: Automatic fallback to pyttsx3 if API unavailable
- **Voice Customization**: Configurable speech rate, volume, and style

### 🎥 Advanced Video Production
- **Dynamic Animations**:
  - Smooth zoom effects on background
  - Slide-in text animations (left, right, bottom)
  - Crossfade transitions
  - Vignette overlay effects
- **Professional Styling**:
  - Gradient backgrounds (customizable colors)
  - Text stroke/outline for readability
  - Dynamic caption positioning
  - Multiple text positions for visual variety
- **Background Music**:
  - Automatic music loading from assets folder
  - Music looping for any duration
  - **Volume Ducking**: Auto-reduces music when voice plays
  - Seamless audio mixing

### 📸 Eye-Catching Thumbnails
- Gradient backgrounds with modern styling
- Text wrapping and stroke effects
- Trending badges and emojis
- High-quality output (95% JPEG quality)

### 📤 Automated Publishing
- **Instagram Graph API**: Direct upload to Instagram Business accounts
- **Ngrok Integration**: Free public URL hosting
- **Local Server**: Built-in HTTP server for video hosting
- **SQLite Analytics**: Track all posts and performance

### ⏰ Smart Scheduling
- **Auto-Detect Python**: No manual path configuration needed
- **Silent Installation**: Creates Windows Task Scheduler task automatically
- **Hourly Execution**: Fully automated posting
- **Admin Privilege Check**: Ensures proper permissions
- **Easy Management**: Simple commands to enable/disable/delete

## 🚀 Quick Start

### Prerequisites
- Windows 10/11
- Python 3.10+ (auto-detected by installer)
- FFmpeg (must be in PATH)
- Instagram Business Account

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd reels_bot_pro
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   # Copy .env.example to .env
   copy .env.example .env
   
   # Edit .env with your API keys
   notepad .env
   ```

4. **Add background music (optional)**
   - Download royalty-free music from:
     - [YouTube Audio Library](https://www.youtube.com/audiolibrary)
     - [Pixabay Music](https://pixabay.com/music/)
     - [Incompetech](https://incompetech.com/music/royalty-free/)
   - Save as `assets/background_music.mp3`

5. **Run manually (test)**
   ```bash
   python run.py
   ```

6. **Setup automatic scheduling**
   ```bash
   # Right-click install_scheduler.bat → Run as Administrator
   install_scheduler.bat
   ```

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `AI_PROVIDER` | AI provider: `openai` or `grok` | `openai` |
| `OPENAI_API_KEY` | OpenAI API key | - |
| `GROK_API_KEY` | Grok (X.AI) API key | - |
| `ELEVENLABS_API_KEY` | ElevenLabs API key | - |
| `ELEVEN_VOICE_PRESET` | Voice preset name | `energetic` |
| `IG_USER_ID` | Instagram Business User ID | - |
| `IG_ACCESS_TOKEN` | Instagram Access Token | - |
| `PORT` | Local server port | `8000` |
| `NGROK_PATH` | Path to ngrok executable | `ngrok` |
| `TEMP_DIR` | Temporary files directory | `./tmp` |

### Voice Presets

Choose your voice style in `.env`:

```bash
# Options: energetic, professional, calm, storyteller, youthful, deep
ELEVEN_VOICE_PRESET=energetic
```

### AI Provider Selection

Switch between OpenAI and Grok:

```bash
# Use OpenAI (GPT-4o-mini)
AI_PROVIDER=openai

# Use Grok (X.AI)
AI_PROVIDER=grok
```

## 📁 Project Structure

```
reels_bot_pro/
├── assets/                    # Background music and assets
│   ├── background_music.mp3   # Your royalty-free music
│   └── README.md              # Music sources guide
├── modules/                   # Core modules
│   ├── analytics.py           # SQLite analytics tracking
│   ├── generator.py           # AI script generation (OpenAI/Grok)
│   ├── hashtags.py            # Hashtag suggestion
│   ├── thumbnail.py           # Thumbnail creation
│   ├── trends.py              # Google Trends scraping
│   ├── tts.py                 # Voice generation (ElevenLabs/local)
│   ├── uploader.py            # Instagram upload + ngrok
│   └── video_builder.py       # Video composition with effects
├── output/                    # Generated videos and thumbnails
├── tmp/                       # Temporary files
├── .env.example               # Environment template
├── install_scheduler.bat      # Auto-install scheduler
├── requirements.txt           # Python dependencies
├── run.py                     # Main execution script
└── README.md                  # This file
```

## 🎨 Customization

### Change Video Style

Edit `modules/video_builder.py`:
- Modify gradient colors
- Adjust animation speeds
- Change text positioning
- Customize zoom ratios

### Adjust Voice Settings

Edit `modules/tts.py`:
- Modify voice stability/similarity
- Change speech rate
- Adjust volume levels

### Customize Script Generation

Edit `modules/generator.py`:
- Modify AI prompts
- Change temperature for creativity
- Adjust max tokens

## 📊 Analytics

View your posting history:

```python
import sqlite3
conn = sqlite3.connect('analytics.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM posts ORDER BY ts DESC LIMIT 10')
for row in cursor.fetchall():
    print(row)
```

## 🔧 Troubleshooting

### Video rendering fails
- Ensure FFmpeg is installed and in PATH
- Check that all dependencies are installed
- Verify Python version (3.10+)

### Voice generation fails
- Check ElevenLabs API key and quota
- Fallback to local TTS is automatic
- Verify internet connection

### Instagram upload fails
- Verify Instagram Business account
- Check access token validity
- Ensure ngrok is running
- Video must be publicly accessible

### Scheduler not working
- Run `install_scheduler.bat` as Administrator
- Check Task Scheduler (taskschd.msc)
- Verify Python path is correct

## 📝 License

See LICENSE file for details.

## ⚠️ Important Notes

- **Never commit `.env`** - Contains sensitive API keys
- **Use royalty-free music** - Avoid copyright issues
- **Instagram API limits** - Respect rate limits
- **FFmpeg required** - Must be in system PATH
- **Business account needed** - Personal accounts won't work with Graph API

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📧 Support

For issues and questions, please open a GitHub issue.

---

**Made with ❤️ for content creators**
