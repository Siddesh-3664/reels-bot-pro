# 🔄 Reels Bot Pro - Complete Workflow

```
┌─────────────────────────────────────────────────────────────────────┐
│                    REELS BOT PRO - WORKFLOW                         │
└─────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────┐
│ STEP 1: TRENDING TOPIC DISCOVERY                                     │
├──────────────────────────────────────────────────────────────────────┤
│  📊 Google Trends API                                                │
│      ↓                                                               │
│  🌍 Get trending topics for region (India, US, etc.)                │
│      ↓                                                               │
│  ✅ Select top trending topic                                        │
└──────────────────────────────────────────────────────────────────────┘
                              ↓
┌──────────────────────────────────────────────────────────────────────┐
│ STEP 2: AI SCRIPT GENERATION                                         │
├──────────────────────────────────────────────────────────────────────┤
│  🤖 AI Provider Selection (from .env)                                │
│      ├─→ Grok (X.AI) - grok-beta model                              │
│      └─→ OpenAI - gpt-4o-mini model                                 │
│                                                                      │
│  📝 Enhanced Viral Prompt:                                           │
│      • Powerful hook (first 3 seconds)                              │
│      • Emotional triggers (curiosity, FOMO)                         │
│      • Call-to-action moments                                       │
│      • Short punchy lines                                           │
│      • Trending phrases                                             │
│                                                                      │
│  ✅ Generated Script Output                                          │
│      • Hook line                                                    │
│      • Body content (5-8 lines)                                     │
│      • CTA line                                                     │
│      • Hashtag suggestions                                          │
└──────────────────────────────────────────────────────────────────────┘
                              ↓
┌──────────────────────────────────────────────────────────────────────┐
│ STEP 3: VOICE GENERATION                                             │
├──────────────────────────────────────────────────────────────────────┤
│  🎙️ ElevenLabs API (Primary)                                        │
│      ├─→ Voice Preset Selection:                                    │
│      │    • energetic (Rachel) - Viral content                      │
│      │    • professional (Adam) - Educational                       │
│      │    • calm (Bella) - Relaxing                                 │
│      │    • storyteller (Antoni) - Narrative                        │
│      │    • youthful (Elli) - Trendy                                │
│      │    • deep (Arnold) - Dramatic                                │
│      │                                                              │
│      ├─→ Voice Settings:                                            │
│      │    • Model: eleven_multilingual_v2                           │
│      │    • Stability: 0.5                                          │
│      │    • Similarity: 0.75                                        │
│      │    • Style: 0.5                                              │
│      │    • Speaker Boost: Enabled                                  │
│      │                                                              │
│      └─→ Output: voice.mp3                                          │
│                                                                      │
│  🔄 Fallback: Local TTS (pyttsx3)                                    │
│      ├─→ Auto voice selection (male/female)                         │
│      ├─→ Customized rate & volume per style                         │
│      └─→ Output: voice.wav                                          │
└──────────────────────────────────────────────────────────────────────┘
                              ↓
┌──────────────────────────────────────────────────────────────────────┐
│ STEP 4: VIDEO COMPOSITION                                            │
├──────────────────────────────────────────────────────────────────────┤
│  🎨 Background Creation                                              │
│      ├─→ Gradient generation (dark purple → black)                  │
│      ├─→ Smooth zoom effect (1.0x → 1.1x)                           │
│      └─→ Vignette overlay (30% opacity)                             │
│                                                                      │
│  🎵 Audio Processing                                                 │
│      ├─→ Load voice audio                                           │
│      ├─→ Load background music (assets/background_music.mp3)        │
│      ├─→ Loop music if needed                                       │
│      ├─→ Apply volume ducking:                                      │
│      │    • Music at 30% volume                                     │
│      │    • Ducked to 20% during voice                              │
│      │    • Back to 100% after voice                                │
│      └─→ Mix audio tracks                                           │
│                                                                      │
│  ✍️ Text Animation                                                   │
│      ├─→ Split script into timed segments                           │
│      ├─→ For each line:                                             │
│      │    • Create text clip (52px, white, black stroke)            │
│      │    • Apply slide-in animation (0.3s)                         │
│      │    • Position dynamically (top/middle/bottom)                │
│      │    • Add crossfade in/out (0.2s)                             │
│      └─→ Skip TAGS lines                                            │
│                                                                      │
│  🎬 Final Composition                                                │
│      ├─→ Layer order:                                               │
│      │    1. Gradient background (with zoom)                        │
│      │    2. Vignette overlay                                       │
│      │    3. Animated text clips                                    │
│      │                                                              │
│      └─→ Render Settings:                                           │
│           • Resolution: 720x1280 (9:16)                             │
│           • FPS: 30                                                 │
│           • Codec: libx264                                          │
│           • Bitrate: 5000k                                          │
│           • Audio: AAC                                              │
│           • Duration: 50 seconds                                    │
│                                                                      │
│  ✅ Output: output/reel_[timestamp].mp4                             │
└──────────────────────────────────────────────────────────────────────┘
                              ↓
┌──────────────────────────────────────────────────────────────────────┐
│ STEP 5: THUMBNAIL GENERATION                                         │
├──────────────────────────────────────────────────────────────────────┤
│  🖼️ Thumbnail Creation                                              │
│      ├─→ Gradient background (1280x720)                             │
│      ├─→ Wrap title text (30 chars max)                             │
│      ├─→ Add text stroke (3px black)                                │
│      ├─→ Center main title (72px, white)                            │
│      ├─→ Add subtitle "🔥 TRENDING NOW" (36px, gold)               │
│      └─→ Save high quality (95% JPEG)                               │
│                                                                      │
│  ✅ Output: output/thumb_[timestamp].jpg                            │
└──────────────────────────────────────────────────────────────────────┘
                              ↓
┌──────────────────────────────────────────────────────────────────────┐
│ STEP 6: PUBLIC URL HOSTING                                           │
├──────────────────────────────────────────────────────────────────────┤
│  🌐 Local HTTP Server                                                │
│      ├─→ Start: python -m http.server 8000                          │
│      └─→ Serves: Project root directory                             │
│                                                                      │
│  🔗 Ngrok Tunnel                                                     │
│      ├─→ Start: ngrok http 8000                                     │
│      ├─→ Wait for tunnel creation                                   │
│      ├─→ Query: http://127.0.0.1:4040/api/tunnels                   │
│      └─→ Get public URL: https://[random].ngrok.io                  │
│                                                                      │
│  ✅ Video URL: https://[random].ngrok.io/output/reel_[ts].mp4       │
└──────────────────────────────────────────────────────────────────────┘
                              ↓
┌──────────────────────────────────────────────────────────────────────┐
│ STEP 7: HASHTAG GENERATION                                           │
├──────────────────────────────────────────────────────────────────────┤
│  #️⃣ Smart Hashtag Extraction                                        │
│      ├─→ Extract words from script (5+ chars)                       │
│      ├─→ Count word frequency                                       │
│      ├─→ Sort by frequency                                          │
│      ├─→ Take top 8 words                                           │
│      ├─→ Add defaults: #trending #reels #viral                      │
│      └─→ Format as hashtags                                         │
│                                                                      │
│  📝 Caption Creation                                                 │
│      ├─→ Combine: script + hashtags                                 │
│      └─→ Limit: 2200 characters                                     │
└──────────────────────────────────────────────────────────────────────┘
                              ↓
┌──────────────────────────────────────────────────────────────────────┐
│ STEP 8: INSTAGRAM PUBLISHING                                         │
├──────────────────────────────────────────────────────────────────────┤
│  📱 Instagram Graph API                                              │
│      ├─→ Create Media Container:                                    │
│      │    POST /v17.0/{user_id}/media                               │
│      │    • media_type: REELS                                       │
│      │    • video_url: [ngrok URL]                                  │
│      │    • caption: [script + hashtags]                            │
│      │    • access_token: [from .env]                               │
│      │                                                              │
│      ├─→ Wait for processing                                        │
│      │                                                              │
│      └─→ Publish Media:                                             │
│           POST /v17.0/{user_id}/media_publish                       │
│           • creation_id: [from step 1]                              │
│           • access_token: [from .env]                               │
│                                                                      │
│  ✅ Published to Instagram!                                          │
└──────────────────────────────────────────────────────────────────────┘
                              ↓
┌──────────────────────────────────────────────────────────────────────┐
│ STEP 9: ANALYTICS LOGGING                                            │
├──────────────────────────────────────────────────────────────────────┤
│  📊 SQLite Database                                                  │
│      ├─→ Table: posts                                               │
│      ├─→ Insert record:                                             │
│      │    • id: auto-increment                                      │
│      │    • topic: trending topic                                   │
│      │    • video_url: ngrok URL                                    │
│      │    • ts: Unix timestamp                                      │
│      │    • status: 'posted' or 'error: [msg]'                      │
│      └─→ Commit to analytics.db                                     │
│                                                                      │
│  ✅ Analytics saved!                                                 │
└──────────────────────────────────────────────────────────────────────┘
                              ↓
┌──────────────────────────────────────────────────────────────────────┐
│ STEP 10: CLEANUP                                                     │
├──────────────────────────────────────────────────────────────────────┤
│  🧹 Resource Cleanup                                                 │
│      ├─→ Kill local HTTP server                                     │
│      ├─→ Kill ngrok process                                         │
│      └─→ Keep: video, thumbnail, analytics                          │
│                                                                      │
│  ✅ Done! Ready for next run.                                        │
└──────────────────────────────────────────────────────────────────────┘


═══════════════════════════════════════════════════════════════════════
                        AUTOMATION SCHEDULE
═══════════════════════════════════════════════════════════════════════

Windows Task Scheduler (install_scheduler.bat):

┌─────────────────────────────────────────────────────────────────────┐
│  ⏰ HOURLY EXECUTION                                                 │
│                                                                     │
│  Every hour:                                                        │
│    1. Auto-detect Python path                                      │
│    2. Run: python run.py                                           │
│    3. Complete full workflow (Steps 1-10)                          │
│    4. Post new reel to Instagram                                   │
│    5. Wait for next hour                                           │
│                                                                     │
│  Task Name: ReelsBotHourly                                         │
│  Privilege: HIGHEST (Administrator)                                │
│  Status: Enabled                                                   │
└─────────────────────────────────────────────────────────────────────┘


═══════════════════════════════════════════════════════════════════════
                        ERROR HANDLING
═══════════════════════════════════════════════════════════════════════

Automatic Fallbacks:

🤖 AI Generation:
   Grok fails → OpenAI → Template

🎙️ Voice Generation:
   ElevenLabs fails → Local TTS (pyttsx3)

🎵 Background Music:
   File not found → Video without music

📱 Instagram Upload:
   API fails → Log error, continue next hour


═══════════════════════════════════════════════════════════════════════
                        FILE OUTPUTS
═══════════════════════════════════════════════════════════════════════

Generated Files:

📁 tmp/
   └── voice.mp3 (or voice.wav)     # Temporary voice file

📁 output/
   ├── reel_[timestamp].mp4         # Final video
   └── thumb_[timestamp].jpg        # Thumbnail

📁 Root/
   └── analytics.db                 # SQLite database


═══════════════════════════════════════════════════════════════════════
                        CONFIGURATION FILES
═══════════════════════════════════════════════════════════════════════

📄 .env                              # Your API keys (DO NOT COMMIT!)
📄 .env.example                      # Template with documentation
📄 requirements.txt                  # Python dependencies
📄 README.md                         # Full documentation
📄 OPTIMIZATION_SUMMARY.md           # This optimization guide
📄 CUSTOMIZATION_GUIDE.md            # Quick customization tips


═══════════════════════════════════════════════════════════════════════
                        PERFORMANCE METRICS
═══════════════════════════════════════════════════════════════════════

Typical Execution Time:

⏱️ Step 1 (Trends):           ~5 seconds
⏱️ Step 2 (AI Script):        ~10 seconds
⏱️ Step 3 (Voice):            ~15 seconds (ElevenLabs) / ~5s (local)
⏱️ Step 4 (Video):            ~60-120 seconds (depends on duration)
⏱️ Step 5 (Thumbnail):        ~2 seconds
⏱️ Step 6 (Ngrok):            ~5 seconds
⏱️ Step 7 (Hashtags):         ~1 second
⏱️ Step 8 (Instagram):        ~10 seconds
⏱️ Step 9 (Analytics):        ~1 second
⏱️ Step 10 (Cleanup):         ~1 second

📊 Total: ~2-3 minutes per reel


═══════════════════════════════════════════════════════════════════════
                        RESOURCE USAGE
═══════════════════════════════════════════════════════════════════════

💾 Disk Space:
   • Per video: ~5-15 MB
   • Per hour: ~15 MB
   • Per day: ~360 MB
   • Per month: ~10 GB

🌐 API Calls (per reel):
   • Google Trends: 1 request
   • AI (Grok/OpenAI): 1 request (~500 tokens)
   • ElevenLabs: 1 request (~200 characters)
   • Instagram: 2 requests (create + publish)
   • Ngrok: Unlimited (free tier)

💰 Estimated Costs (per month, 24 reels/day):
   • OpenAI: ~$5-10
   • Grok: ~$5-10
   • ElevenLabs: ~$10-20 (or free tier)
   • Instagram: Free
   • Ngrok: Free


═══════════════════════════════════════════════════════════════════════
                        QUICK COMMANDS
═══════════════════════════════════════════════════════════════════════

# Run once manually
python run.py

# Install scheduler (as Admin)
install_scheduler.bat

# Check task status
schtasks /Query /TN "ReelsBotHourly"

# Disable task
schtasks /Change /TN "ReelsBotHourly" /DISABLE

# Enable task
schtasks /Change /TN "ReelsBotHourly" /ENABLE

# Delete task
schtasks /Delete /TN "ReelsBotHourly" /F

# View analytics
python -c "import sqlite3; c=sqlite3.connect('analytics.db'); print(c.execute('SELECT * FROM posts ORDER BY ts DESC LIMIT 5').fetchall())"


═══════════════════════════════════════════════════════════════════════
                        SUCCESS! 🎉
═══════════════════════════════════════════════════════════════════════

Your Reels Bot Pro is now fully optimized and ready to create
professional, viral Instagram Reels automatically!

Features Implemented:
✅ Grok AI Integration
✅ ElevenLabs Voice Presets (6 options)
✅ Background Music with Volume Ducking
✅ Advanced Animations (zoom, slide, vignette)
✅ Auto-Detect Python Scheduler
✅ Professional Documentation

Next Steps:
1. Configure .env with your API keys
2. Add background music to assets/
3. Run manually to test: python run.py
4. Install scheduler: install_scheduler.bat
5. Let it run automatically!

Happy Creating! 🚀
```
