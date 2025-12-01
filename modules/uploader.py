
import os
import time
import requests
import subprocess
from dotenv import load_dotenv
from typing import Optional, Dict
import json

load_dotenv()

NGROK_PATH = os.getenv('NGROK_PATH', 'ngrok')
PORT = os.getenv('PORT', '8000')
INSTAGRAM_API_VERSION = 'v18.0'  # Latest stable version


def start_local_server() -> subprocess.Popen:
    """
    Start a local HTTP server to serve video files.
    
    Returns:
        Subprocess handle for the server
    """
    try:
        print(f"🌐 Starting local HTTP server on port {PORT}...")
        server = subprocess.Popen(
            ['python', '-m', 'http.server', PORT],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        time.sleep(1)  # Give server time to start
        print(f"✓ Local server started on port {PORT}")
        return server
    except Exception as e:
        print(f"❌ Failed to start local server: {e}")
        raise


def start_ngrok() -> subprocess.Popen:
    """
    Start ngrok tunnel to expose local server publicly.
    
    Returns:
        Subprocess handle for ngrok
    """
    try:
        print(f"🔗 Starting ngrok tunnel...")
        ngrok = subprocess.Popen(
            [NGROK_PATH, 'http', PORT],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        time.sleep(2)  # Give ngrok time to establish tunnel
        print(f"✓ Ngrok tunnel started")
        return ngrok
    except Exception as e:
        print(f"❌ Failed to start ngrok: {e}")
        raise


def get_ngrok_public_url(retries: int = 15, wait: float = 1.0) -> Optional[str]:
    """
    Get the public URL from ngrok's local API with retry logic.
    
    Args:
        retries: Number of retry attempts
        wait: Wait time between retries in seconds
    
    Returns:
        Public URL string or None if failed
    """
    print(f"🔍 Retrieving ngrok public URL...")
    
    for attempt in range(1, retries + 1):
        try:
            response = requests.get('http://127.0.0.1:4040/api/tunnels', timeout=3)
            
            if response.status_code == 200:
                data = response.json()
                tunnels = data.get('tunnels', [])
                
                if tunnels:
                    # Prefer HTTPS URL
                    for tunnel in tunnels:
                        public_url = tunnel.get('public_url', '')
                        if public_url.startswith('https://'):
                            print(f"✓ Ngrok public URL: {public_url}")
                            return public_url
                    
                    # Fallback to first URL
                    public_url = tunnels[0].get('public_url')
                    if public_url:
                        print(f"✓ Ngrok public URL: {public_url}")
                        return public_url
            
            print(f"⏳ Attempt {attempt}/{retries}: Waiting for ngrok tunnel...")
            time.sleep(wait)
            
        except requests.exceptions.ConnectionError:
            if attempt < retries:
                print(f"⏳ Attempt {attempt}/{retries}: Ngrok API not ready...")
                time.sleep(wait)
            else:
                print(f"❌ Failed to connect to ngrok API after {retries} attempts")
        except Exception as e:
            print(f"⚠ Error getting ngrok URL (attempt {attempt}/{retries}): {e}")
            time.sleep(wait)
    
    return None


def check_instagram_api_health(access_token: str) -> bool:
    """
    Check if Instagram API access token is valid.
    
    Args:
        access_token: Instagram access token
    
    Returns:
        True if token is valid, False otherwise
    """
    try:
        url = f'https://graph.facebook.com/{INSTAGRAM_API_VERSION}/me'
        params = {'access_token': access_token}
        
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 200:
            print("✓ Instagram API token is valid")
            return True
        else:
            print(f"⚠ Instagram API token validation failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"⚠ Failed to check Instagram API health: {e}")
        return False


def publish_to_instagram(
    ig_user_id: str,
    access_token: str,
    video_public_url: str,
    caption: str,
    max_retries: int = 3,
    retry_delay: int = 5
) -> Dict:
    """
    Publish a video to Instagram Reels with retry logic.
    
    Args:
        ig_user_id: Instagram user ID
        access_token: Instagram access token
        video_public_url: Public URL of the video
        caption: Caption for the reel
        max_retries: Maximum number of retry attempts
        retry_delay: Delay between retries in seconds
    
    Returns:
        Response dictionary from Instagram API
    
    Raises:
        RuntimeError: If publishing fails after all retries
    """
    if not ig_user_id or not access_token:
        raise ValueError("Instagram credentials not configured")
    
    if not video_public_url:
        raise ValueError("Video URL is required")
    
    print(f"📱 Publishing to Instagram Reels...")
    print(f"   Video URL: {video_public_url}")
    print(f"   Caption length: {len(caption)} characters")
    
    last_error = None
    
    for attempt in range(1, max_retries + 1):
        try:
            # Step 1: Create media container
            print(f"\n📦 Attempt {attempt}/{max_retries}: Creating media container...")
            
            create_url = f'https://graph.facebook.com/{INSTAGRAM_API_VERSION}/{ig_user_id}/media'
            create_data = {
                'media_type': 'REELS',
                'video_url': video_public_url,
                'caption': caption,
                'access_token': access_token,
                'share_to_feed': True  # Also share to main feed
            }
            
            create_response = requests.post(create_url, data=create_data, timeout=60)
            create_response.raise_for_status()
            creation = create_response.json()
            
            if 'id' not in creation:
                raise RuntimeError(f"No container ID in response: {creation}")
            
            creation_id = creation['id']
            print(f"✓ Media container created: {creation_id}")
            
            # Step 2: Wait for video processing
            print(f"⏳ Waiting for Instagram to process video...")
            time.sleep(10)  # Give Instagram time to process
            
            # Step 3: Publish the media
            print(f"📤 Publishing media container...")
            
            publish_url = f'https://graph.facebook.com/{INSTAGRAM_API_VERSION}/{ig_user_id}/media_publish'
            publish_data = {
                'creation_id': creation_id,
                'access_token': access_token
            }
            
            publish_response = requests.post(publish_url, data=publish_data, timeout=60)
            publish_response.raise_for_status()
            result = publish_response.json()
            
            if 'id' not in result:
                raise RuntimeError(f"No media ID in publish response: {result}")
            
            media_id = result['id']
            print(f"✅ Successfully published to Instagram!")
            print(f"   Media ID: {media_id}")
            
            return result
            
        except requests.exceptions.Timeout as e:
            last_error = f"Request timeout: {e}"
            print(f"⚠ {last_error}")
            
        except requests.exceptions.HTTPError as e:
            last_error = f"HTTP error: {e.response.status_code} - {e.response.text}"
            print(f"⚠ {last_error}")
            
            # Don't retry on client errors (4xx)
            if 400 <= e.response.status_code < 500:
                print(f"❌ Client error - not retrying")
                raise RuntimeError(last_error)
            
        except Exception as e:
            last_error = str(e)
            print(f"⚠ Error: {last_error}")
        
        # Wait before retry
        if attempt < max_retries:
            print(f"⏳ Retrying in {retry_delay} seconds...")
            time.sleep(retry_delay)
    
    # All retries failed
    error_msg = f"Failed to publish after {max_retries} attempts. Last error: {last_error}"
    print(f"❌ {error_msg}")
    raise RuntimeError(error_msg)


def get_media_insights(media_id: str, access_token: str) -> Optional[Dict]:
    """
    Get insights/analytics for a published media.
    
    Args:
        media_id: Instagram media ID
        access_token: Instagram access token
    
    Returns:
        Dictionary with insights or None if failed
    """
    try:
        url = f'https://graph.facebook.com/{INSTAGRAM_API_VERSION}/{media_id}/insights'
        params = {
            'metric': 'impressions,reach,likes,comments,shares,saves',
            'access_token': access_token
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        return response.json()
        
    except Exception as e:
        print(f"⚠ Failed to get media insights: {e}")
        return None


def cleanup_processes(*processes):
    """
    Safely cleanup subprocess handles.
    
    Args:
        *processes: Variable number of subprocess handles
    """
    for proc in processes:
        if proc:
            try:
                proc.kill()
                proc.wait(timeout=5)
            except Exception as e:
                print(f"⚠ Error killing process: {e}")


# Example usage and testing
if __name__ == '__main__':
    print("="*60)
    print("UPLOADER MODULE - TEST")
    print("="*60 + "\n")
    
    # Test server and ngrok
    try:
        server = start_local_server()
        ngrok = start_ngrok()
        
        public_url = get_ngrok_public_url(retries=15)
        
        if public_url:
            print(f"\n✅ Setup successful!")
            print(f"   Public URL: {public_url}")
        else:
            print(f"\n❌ Failed to get public URL")
        
        # Cleanup
        print(f"\n🧹 Cleaning up...")
        cleanup_processes(server, ngrok)
        print(f"✓ Cleanup complete")
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
    
    print("\n" + "="*60)
