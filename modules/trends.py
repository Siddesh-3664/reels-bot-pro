
from pytrends.request import TrendReq
import time
from typing import List, Optional
import random

# Cache for trending topics to avoid excessive API calls
_trends_cache = {}
_cache_duration = 3600  # 1 hour in seconds

# Fallback trending topics if API fails
FALLBACK_TOPICS = [
    "AI and Technology",
    "Climate Change",
    "Health and Wellness",
    "Entertainment News",
    "Sports Updates",
    "Travel Tips",
    "Food and Recipes",
    "Fashion Trends",
    "Business News",
    "Education Tips",
    "Fitness Motivation",
    "Tech Reviews",
    "Movie Releases",
    "Music Trends",
    "Gaming News"
]

# Supported regions
SUPPORTED_REGIONS = {
    'india': 'india',
    'united_states': 'united_states',
    'united_kingdom': 'united_kingdom',
    'canada': 'canada',
    'australia': 'australia',
    'germany': 'germany',
    'france': 'france',
    'japan': 'japan',
    'brazil': 'brazil',
    'mexico': 'mexico',
    'spain': 'spain',
    'italy': 'italy',
    'south_korea': 'south_korea',
    'indonesia': 'indonesia',
    'philippines': 'philippines'
}


def get_trending_topics(
    n: int = 5,
    region: str = 'india',
    use_cache: bool = True,
    timeout: int = 10
) -> List[str]:
    """
    Get trending search terms from Google Trends with error handling and caching.
    
    Args:
        n: Number of trending topics to return
        region: Region for trending topics (default: 'india')
        use_cache: Whether to use cached results (default: True)
        timeout: API timeout in seconds (default: 10)
    
    Returns:
        List of trending topic strings
    """
    # Validate region
    if region not in SUPPORTED_REGIONS:
        print(f"⚠ Unsupported region '{region}', using 'india' instead")
        region = 'india'
    
    # Check cache
    cache_key = f"{region}_{n}"
    if use_cache and cache_key in _trends_cache:
        cached_data, cached_time = _trends_cache[cache_key]
        if time.time() - cached_time < _cache_duration:
            print(f"✓ Using cached trending topics for {region} ({len(cached_data)} topics)")
            return cached_data
    
    # Try to fetch from Google Trends
    try:
        print(f"📊 Fetching trending topics from Google Trends ({region})...")
        
        # Initialize TrendReq with retry settings
        pytrends = TrendReq(
            hl='en-US',
            tz=360,
            timeout=timeout,
            retries=3,
            backoff_factor=0.5
        )
        
        # Get trending searches
        df = pytrends.trending_searches(pn=region)
        
        if df is None or df.empty:
            raise ValueError("No trending topics returned from API")
        
        # Extract topics
        terms = df.values.flatten().tolist()
        
        # Filter out empty or invalid topics
        valid_terms = [str(term).strip() for term in terms if term and str(term).strip()]
        
        if not valid_terms:
            raise ValueError("No valid trending topics found")
        
        # Limit to requested number
        result = valid_terms[:n]
        
        # Cache the results
        _trends_cache[cache_key] = (result, time.time())
        
        print(f"✓ Fetched {len(result)} trending topics from Google Trends")
        return result
        
    except Exception as e:
        print(f"⚠ Failed to fetch trending topics: {e}")
        print(f"→ Using fallback topics...")
        
        # Use fallback topics
        return get_fallback_topics(n)


def get_fallback_topics(n: int = 5) -> List[str]:
    """
    Get fallback trending topics when API fails.
    
    Args:
        n: Number of topics to return
    
    Returns:
        List of fallback topic strings
    """
    # Shuffle for variety
    shuffled = FALLBACK_TOPICS.copy()
    random.shuffle(shuffled)
    
    result = shuffled[:n]
    print(f"✓ Using {len(result)} fallback topics")
    return result


def clear_cache():
    """Clear the trending topics cache."""
    global _trends_cache
    _trends_cache = {}
    print("✓ Trending topics cache cleared")


def get_supported_regions() -> List[str]:
    """
    Get list of supported regions.
    
    Returns:
        List of region names
    """
    return list(SUPPORTED_REGIONS.keys())


def search_interest_over_time(
    keywords: List[str],
    timeframe: str = 'today 3-m',
    region: str = 'india'
) -> Optional[dict]:
    """
    Get search interest over time for specific keywords.
    
    Args:
        keywords: List of keywords to search
        timeframe: Time period (e.g., 'today 3-m', 'today 12-m', 'all')
        region: Region code
    
    Returns:
        Dictionary with interest data or None if failed
    """
    try:
        pytrends = TrendReq(hl='en-US', tz=360, timeout=10, retries=2)
        pytrends.build_payload(keywords, cat=0, timeframe=timeframe, geo=region.upper())
        
        interest_df = pytrends.interest_over_time()
        
        if interest_df is None or interest_df.empty:
            return None
        
        # Convert to dictionary
        result = interest_df.to_dict('index')
        return result
        
    except Exception as e:
        print(f"⚠ Failed to get interest over time: {e}")
        return None


def get_related_queries(keyword: str, region: str = 'india') -> Optional[dict]:
    """
    Get related queries for a specific keyword.
    
    Args:
        keyword: Keyword to search
        region: Region code
    
    Returns:
        Dictionary with related queries or None if failed
    """
    try:
        pytrends = TrendReq(hl='en-US', tz=360, timeout=10, retries=2)
        pytrends.build_payload([keyword], cat=0, timeframe='today 3-m', geo=region.upper())
        
        related = pytrends.related_queries()
        return related
        
    except Exception as e:
        print(f"⚠ Failed to get related queries: {e}")
        return None


# Example usage and testing
if __name__ == '__main__':
    print("="*60)
    print("TRENDING TOPICS MODULE - TEST")
    print("="*60 + "\n")
    
    # Test basic trending topics
    topics = get_trending_topics(5, region='india')
    print(f"\nTop 5 Trending Topics (India):")
    for i, topic in enumerate(topics, 1):
        print(f"  {i}. {topic}")
    
    # Test different region
    print(f"\n" + "-"*60)
    us_topics = get_trending_topics(3, region='united_states')
    print(f"\nTop 3 Trending Topics (United States):")
    for i, topic in enumerate(us_topics, 1):
        print(f"  {i}. {topic}")
    
    # Test cache
    print(f"\n" + "-"*60)
    print("\nTesting cache...")
    cached_topics = get_trending_topics(5, region='india', use_cache=True)
    
    # Show supported regions
    print(f"\n" + "-"*60)
    print(f"\nSupported Regions ({len(get_supported_regions())}):")
    for region in get_supported_regions()[:10]:
        print(f"  - {region}")
    
    print("\n" + "="*60)
