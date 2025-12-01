
import os
from dotenv import load_dotenv
load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
GROK_API_KEY = os.getenv('GROK_API_KEY')
AI_PROVIDER = os.getenv('AI_PROVIDER', 'openai').lower()  # 'openai' or 'grok'

# Initialize clients
_openai_client = None
_grok_client = None

try:
    from openai import OpenAI
    
    # OpenAI client
    if OPENAI_API_KEY:
        _openai_client = OpenAI(api_key=OPENAI_API_KEY)
    
    # Grok client (uses OpenAI-compatible API)
    if GROK_API_KEY:
        _grok_client = OpenAI(
            api_key=GROK_API_KEY,
            base_url="https://api.x.ai/v1"
        )
except Exception as e:
    print(f"Warning: Failed to initialize AI clients: {e}")

def generate_reel_script(topic, duration_seconds=50, provider=None):
    """
    Generate a viral Instagram Reels script using AI.
    
    Args:
        topic: The topic/trend to create content about
        duration_seconds: Target duration of the reel
        provider: 'openai', 'grok', or None (uses AI_PROVIDER env var)
    
    Returns:
        Generated script text
    """
    # Determine which provider to use
    if provider is None:
        provider = AI_PROVIDER
    
    # Enhanced prompt for viral content
    prompt = f"""Create a highly engaging, viral Instagram Reels script about: {topic}

Requirements:
- Duration: ~{duration_seconds} seconds when spoken
- Start with a POWERFUL HOOK in the first 3 seconds that stops scrolling
- Use short, punchy sentences (max 10-12 words each)
- Include emotional triggers (curiosity, surprise, FOMO)
- Add 2-3 call-to-action moments
- End with a strong conclusion or cliffhanger
- Format each line separately for easy caption display
- Keep language conversational and energetic
- Include trending phrases if relevant

Output format:
[Line 1 - HOOK]
[Line 2]
[Line 3]
...
[Final line - CTA]

TAGS: #tag1 #tag2 #tag3 (suggest 5-8 relevant hashtags)
"""

    # Try selected provider first
    if provider == 'grok' and _grok_client:
        try:
            print("Using Grok AI for script generation...")
            resp = _grok_client.chat.completions.create(
                model='grok-beta',
                messages=[
                    {'role': 'system', 'content': 'You are a viral content creator specializing in short-form video scripts for Instagram Reels and TikTok.'},
                    {'role': 'user', 'content': prompt}
                ],
                max_tokens=500,
                temperature=0.8  # Higher creativity for viral content
            )
            text = resp.choices[0].message.content.strip()
            return text
        except Exception as e:
            print(f"Grok API failed: {e}, falling back to OpenAI...")
    
    # Fallback to OpenAI
    if _openai_client:
        try:
            print("Using OpenAI for script generation...")
            resp = _openai_client.chat.completions.create(
                model='gpt-4o-mini',
                messages=[
                    {'role': 'system', 'content': 'You are a viral content creator specializing in short-form video scripts for Instagram Reels and TikTok.'},
                    {'role': 'user', 'content': prompt}
                ],
                max_tokens=500,
                temperature=0.8
            )
            text = resp.choices[0].message.content.strip()
            return text
        except Exception as e:
            print(f"OpenAI API failed: {e}, using fallback template...")
    
    # Ultimate fallback - simple template
    print("Warning: No AI provider available, using template...")
    return f"""🔥 {topic} - You WON'T Believe This!

Did you know about {topic}?

Here's what everyone's talking about...

This changes EVERYTHING!

Follow for more trending content!

TAGS: #trending #viral #reels #explore #{topic.replace(' ', '').lower()}"""
