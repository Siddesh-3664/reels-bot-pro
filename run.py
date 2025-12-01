
import os
import time
import subprocess
from dotenv import load_dotenv
load_dotenv()

from modules.trends import get_trending_topics
from modules.generator import generate_reel_script
from modules.tts import generate_voice
from modules.video_builder import build_reel
from modules.thumbnail import create_thumbnail
from modules.hashtags import suggest_hashtags
from modules.uploader import start_local_server, start_ngrok, get_ngrok_public_url, publish_to_instagram
from modules.analytics import init_db, log_post, log_performance_metric, print_stats_report

# Configuration
TEMP = os.getenv('TEMP_DIR', './tmp')
os.makedirs(TEMP, exist_ok=True)
OUTPUT_DIR = './output'
os.makedirs(OUTPUT_DIR, exist_ok=True)

IG_USER_ID = os.getenv('IG_USER_ID')
IG_ACCESS_TOKEN = os.getenv('IG_ACCESS_TOKEN')
AI_PROVIDER = os.getenv('AI_PROVIDER', 'openai')
VOICE_PRESET = os.getenv('ELEVEN_VOICE_PRESET', 'energetic')
VIDEO_DURATION = int(os.getenv('VIDEO_DURATION', '50'))


def prepare_caption(script_text, tags):
    """Prepare Instagram caption from script and hashtags."""
    caption = script_text + "\n\n" + ' '.join(tags[:10])
    return caption[:2200]


def track_step(post_id, step_name, func, *args, **kwargs):
    """
    Execute a function and track its performance.
    
    Args:
        post_id: Post ID for logging
        step_name: Name of the step
        func: Function to execute
        *args, **kwargs: Arguments for the function
    
    Returns:
        Result of the function
    """
    start_time = time.time()
    success = True
    result = None
    
    try:
        result = func(*args, **kwargs)
        return result
    except Exception as e:
        success = False
        raise
    finally:
        duration = time.time() - start_time
        if post_id:
            log_performance_metric(post_id, step_name, duration, success)


def main():
    """Main execution function for Reels Bot Pro."""
    print('\n' + '='*60)
    print('🎬 REELS BOT PRO - STARTING')
    print('='*60 + '\n')
    
    # Initialize database
    init_db()
    
    # Variables for tracking
    post_id = None
    topic = None
    video_url = None
    video_out = None
    thumb = None
    server = None
    ngrok_proc = None
    
    try:
        # ========================================
        # STEP 1: Get Trending Topic
        # ========================================
        print('📊 [1/9] Fetching trending topics...')
        start = time.time()
        topics = get_trending_topics(5, region='india')
        topic = topics[0]
        print(f'✓ Topic selected: {topic} ({time.time()-start:.2f}s)')
        
        # Create initial post record
        post_id = log_post(
            topic=topic,
            status='pending',
            ai_provider=AI_PROVIDER,
            voice_preset=VOICE_PRESET,
            duration=VIDEO_DURATION
        )
        
        # ========================================
        # STEP 2: Generate Script with AI
        # ========================================
        print(f'\n🤖 [2/9] Generating script with {AI_PROVIDER.upper()}...')
        start = time.time()
        script = generate_reel_script(topic)
        duration = time.time() - start
        print(f'✓ Script generated ({duration:.2f}s)')
        log_performance_metric(post_id, 'ai_generation', duration, True)
        
        # ========================================
        # STEP 3: Generate Voice
        # ========================================
        print(f'\n🎙️ [3/9] Generating voice ({VOICE_PRESET})...')
        voice_path = os.path.join(TEMP, 'voice.mp3')
        start = time.time()
        
        try:
            generate_voice(script, voice_preset=VOICE_PRESET, out_path=voice_path)
            duration = time.time() - start
            print(f'✓ Voice generated: {voice_path} ({duration:.2f}s)')
            log_performance_metric(post_id, 'voice_generation', duration, True)
        except Exception as e:
            duration = time.time() - start
            print(f'⚠ Voice generation failed: {e}')
            log_performance_metric(post_id, 'voice_generation', duration, False)
            voice_path = None
        
        # ========================================
        # STEP 4: Build Video
        # ========================================
        print(f'\n🎥 [4/9] Building video ({VIDEO_DURATION}s)...')
        ts = int(time.time())
        video_out = os.path.join(OUTPUT_DIR, f'reel_{ts}.mp4')
        start = time.time()
        
        build_reel(script, voice_path, out_path=video_out, duration=VIDEO_DURATION)
        duration = time.time() - start
        print(f'✓ Video created: {video_out} ({duration:.2f}s)')
        log_performance_metric(post_id, 'video_building', duration, True)
        
        # ========================================
        # STEP 5: Create Thumbnail
        # ========================================
        print(f'\n📸 [5/9] Creating thumbnail...')
        thumb = os.path.join(OUTPUT_DIR, f'thumb_{ts}.jpg')
        start = time.time()
        
        create_thumbnail(topic, out_path=thumb)
        duration = time.time() - start
        print(f'✓ Thumbnail created: {thumb} ({duration:.2f}s)')
        log_performance_metric(post_id, 'thumbnail_creation', duration, True)
        
        # ========================================
        # STEP 6: Start Server & Ngrok
        # ========================================
        print(f'\n🌐 [6/9] Starting local server & ngrok...')
        start = time.time()
        
        server = start_local_server()
        ngrok_proc = start_ngrok()
        
        public = None
        for i in range(12):
            public = get_ngrok_public_url()
            if public:
                break
            time.sleep(1)
        
        if not public:
            raise RuntimeError('Failed to get ngrok public URL')
        
        video_url = f"{public}/{video_out.replace('\\', '/')}.replace('//output', '/output')"
        duration = time.time() - start
        print(f'✓ Public URL: {video_url} ({duration:.2f}s)')
        log_performance_metric(post_id, 'ngrok_setup', duration, True)
        
        # ========================================
        # STEP 7: Generate Hashtags
        # ========================================
        print(f'\n#️⃣ [7/9] Generating hashtags...')
        start = time.time()
        
        tags = suggest_hashtags(script)
        caption = prepare_caption(script, tags)
        hashtags_str = ','.join(tags[:10])
        
        duration = time.time() - start
        print(f'✓ Hashtags: {hashtags_str} ({duration:.2f}s)')
        log_performance_metric(post_id, 'hashtag_generation', duration, True)
        
        # ========================================
        # STEP 8: Publish to Instagram
        # ========================================
        print(f'\n📱 [8/9] Publishing to Instagram...')
        start = time.time()
        
        try:
            res = publish_to_instagram(IG_USER_ID, IG_ACCESS_TOKEN, video_url, caption)
            duration = time.time() - start
            print(f'✓ Published successfully! ({duration:.2f}s)')
            print(f'   Response: {res}')
            log_performance_metric(post_id, 'instagram_publish', duration, True)
            
            # Update post with success
            log_post(
                topic=topic,
                video_url=video_url,
                status='posted',
                video_path=video_out,
                thumbnail_path=thumb,
                ai_provider=AI_PROVIDER,
                voice_preset=VOICE_PRESET,
                duration=VIDEO_DURATION,
                hashtags=hashtags_str,
                caption_length=len(caption)
            )
            
        except Exception as e:
            duration = time.time() - start
            error_msg = str(e)
            print(f'❌ Publish failed: {error_msg} ({duration:.2f}s)')
            log_performance_metric(post_id, 'instagram_publish', duration, False)
            
            # Update post with error
            log_post(
                topic=topic,
                video_url=video_url,
                status='error',
                video_path=video_out,
                thumbnail_path=thumb,
                ai_provider=AI_PROVIDER,
                voice_preset=VOICE_PRESET,
                duration=VIDEO_DURATION,
                hashtags=hashtags_str,
                caption_length=len(caption),
                error_message=error_msg
            )
        
        # ========================================
        # STEP 9: Cleanup
        # ========================================
        print(f'\n🧹 [9/9] Cleaning up...')
        if server:
            server.kill()
        if ngrok_proc:
            ngrok_proc.kill()
        print('✓ Cleanup complete')
        
        # ========================================
        # Summary
        # ========================================
        print('\n' + '='*60)
        print('✅ REELS BOT PRO - COMPLETED SUCCESSFULLY')
        print('='*60)
        print(f'   Topic: {topic}')
        print(f'   Video: {video_out}')
        print(f'   Thumbnail: {thumb}')
        print(f'   AI Provider: {AI_PROVIDER}')
        print(f'   Voice: {VOICE_PRESET}')
        print('='*60 + '\n')
        
    except Exception as e:
        # Handle any unexpected errors
        print(f'\n❌ FATAL ERROR: {e}')
        
        if post_id and topic:
            log_post(
                topic=topic,
                video_url=video_url,
                status='error',
                video_path=video_out,
                thumbnail_path=thumb,
                ai_provider=AI_PROVIDER,
                voice_preset=VOICE_PRESET,
                duration=VIDEO_DURATION,
                error_message=str(e)
            )
        
        # Cleanup on error
        if server:
            server.kill()
        if ngrok_proc:
            ngrok_proc.kill()
        
        print('\n' + '='*60)
        print('❌ REELS BOT PRO - FAILED')
        print('='*60 + '\n')
        raise


if __name__ == '__main__':
    try:
        main()
        
        # Print analytics report after successful run
        print('\n📊 Generating analytics report...\n')
        print_stats_report(days=7)
        
    except KeyboardInterrupt:
        print('\n\n⚠ Interrupted by user')
    except Exception as e:
        print(f'\n\n❌ Execution failed: {e}')
        exit(1)
