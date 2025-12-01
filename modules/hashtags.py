
import re
from typing import List, Set
from collections import Counter

# Common stopwords to exclude from hashtags
STOPWORDS = {
    'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'her', 'was', 'one',
    'our', 'out', 'day', 'get', 'has', 'him', 'his', 'how', 'man', 'new', 'now', 'old',
    'see', 'two', 'way', 'who', 'boy', 'did', 'its', 'let', 'put', 'say', 'she', 'too',
    'use', 'will', 'about', 'after', 'also', 'back', 'been', 'before', 'being', 'both',
    'come', 'could', 'down', 'each', 'even', 'first', 'from', 'give', 'good', 'have',
    'here', 'into', 'just', 'know', 'like', 'look', 'made', 'make', 'many', 'more',
    'most', 'much', 'only', 'other', 'over', 'said', 'same', 'some', 'such', 'take',
    'than', 'that', 'them', 'then', 'there', 'these', 'they', 'this', 'time', 'very',
    'want', 'well', 'were', 'what', 'when', 'where', 'which', 'with', 'would', 'your',
    'about', 'because', 'through', 'during', 'before', 'after', 'above', 'below', 'between',
    'under', 'again', 'further', 'once', 'here', 'there', 'when', 'where', 'why', 'how',
    'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such', 'only', 'own', 'same',
    'than', 'too', 'very', 'should', 'would', 'could', 'might', 'must', 'shall', 'will'
}

# Trending Instagram hashtags by category
TRENDING_HASHTAGS = {
    'general': ['#trending', '#viral', '#reels', '#explore', '#fyp', '#foryou', '#instagood'],
    'tech': ['#technology', '#tech', '#innovation', '#ai', '#artificialintelligence', '#future'],
    'lifestyle': ['#lifestyle', '#motivation', '#inspiration', '#success', '#goals'],
    'entertainment': ['#entertainment', '#fun', '#amazing', '#awesome', '#cool'],
    'educational': ['#education', '#learning', '#knowledge', '#facts', '#didyouknow'],
    'news': ['#news', '#breaking', '#update', '#latest', '#current']
}


def clean_word(word: str) -> str:
    """
    Clean and normalize a word for hashtag use.
    
    Args:
        word: Raw word from text
    
    Returns:
        Cleaned word suitable for hashtag
    """
    # Remove special characters, keep only alphanumeric
    word = re.sub(r'[^a-zA-Z0-9]', '', word)
    # Convert to lowercase
    word = word.lower()
    return word


def is_valid_hashtag_word(word: str, min_length: int = 3, max_length: int = 20) -> bool:
    """
    Check if a word is valid for use as a hashtag.
    
    Args:
        word: Word to validate
        min_length: Minimum word length
        max_length: Maximum word length
    
    Returns:
        True if valid, False otherwise
    """
    if not word:
        return False
    
    # Check length
    if len(word) < min_length or len(word) > max_length:
        return False
    
    # Check if it's a stopword
    if word.lower() in STOPWORDS:
        return False
    
    # Check if it's all numbers
    if word.isdigit():
        return False
    
    # Must contain at least one letter
    if not any(c.isalpha() for c in word):
        return False
    
    return True


def extract_keywords(text: str, max_keywords: int = 10) -> List[str]:
    """
    Extract relevant keywords from text using frequency analysis.
    
    Args:
        text: Input text
        max_keywords: Maximum number of keywords to extract
    
    Returns:
        List of keywords sorted by relevance
    """
    # Extract all words
    words = re.findall(r'\b\w+\b', text.lower())
    
    # Clean and filter words
    valid_words = []
    for word in words:
        cleaned = clean_word(word)
        if is_valid_hashtag_word(cleaned):
            valid_words.append(cleaned)
    
    # Count frequency
    word_freq = Counter(valid_words)
    
    # Get most common words
    keywords = [word for word, count in word_freq.most_common(max_keywords)]
    
    return keywords


def detect_category(text: str) -> str:
    """
    Detect content category based on keywords.
    
    Args:
        text: Input text
    
    Returns:
        Category name
    """
    text_lower = text.lower()
    
    # Category keywords
    categories = {
        'tech': ['technology', 'tech', 'ai', 'artificial intelligence', 'robot', 'software', 
                 'computer', 'digital', 'innovation', 'future', 'automation'],
        'educational': ['learn', 'education', 'tutorial', 'how to', 'guide', 'tips', 
                       'facts', 'knowledge', 'study', 'teach'],
        'entertainment': ['fun', 'funny', 'comedy', 'entertainment', 'laugh', 'joke', 
                         'amazing', 'awesome', 'cool', 'wow'],
        'news': ['news', 'breaking', 'update', 'latest', 'today', 'current', 'report'],
        'lifestyle': ['lifestyle', 'life', 'motivation', 'inspiration', 'success', 
                     'goals', 'fitness', 'health', 'wellness']
    }
    
    # Count matches per category
    category_scores = {}
    for category, keywords in categories.items():
        score = sum(1 for keyword in keywords if keyword in text_lower)
        category_scores[category] = score
    
    # Get category with highest score
    if max(category_scores.values()) > 0:
        return max(category_scores, key=category_scores.get)
    
    return 'general'


def get_trending_tags_for_category(category: str, count: int = 5) -> List[str]:
    """
    Get trending hashtags for a specific category.
    
    Args:
        category: Content category
        count: Number of tags to return
    
    Returns:
        List of trending hashtags
    """
    tags = TRENDING_HASHTAGS.get(category, TRENDING_HASHTAGS['general'])
    return tags[:count]


def suggest_hashtags(
    script_text: str,
    max_tags: int = 15,
    include_trending: bool = True,
    include_category: bool = True
) -> List[str]:
    """
    Generate smart hashtags from script text with NLP and trending tags.
    
    Args:
        script_text: Script text to analyze
        max_tags: Maximum number of hashtags to return
        include_trending: Include trending hashtags
        include_category: Include category-specific hashtags
    
    Returns:
        List of hashtags sorted by relevance
    """
    hashtags = []
    
    # Extract keywords from script
    keywords = extract_keywords(script_text, max_keywords=8)
    keyword_tags = [f"#{word}" for word in keywords]
    hashtags.extend(keyword_tags)
    
    # Detect category and add category-specific tags
    if include_category:
        category = detect_category(script_text)
        category_tags = get_trending_tags_for_category(category, count=4)
        hashtags.extend(category_tags)
    
    # Add general trending tags
    if include_trending:
        general_tags = TRENDING_HASHTAGS['general'][:3]
        hashtags.extend(general_tags)
    
    # Remove duplicates while preserving order
    seen = set()
    unique_hashtags = []
    for tag in hashtags:
        tag_lower = tag.lower()
        if tag_lower not in seen:
            seen.add(tag_lower)
            unique_hashtags.append(tag)
    
    # Limit to max_tags
    result = unique_hashtags[:max_tags]
    
    print(f"✓ Generated {len(result)} hashtags (category: {detect_category(script_text)})")
    return result


def format_hashtags_for_caption(hashtags: List[str], max_per_line: int = 5) -> str:
    """
    Format hashtags for Instagram caption with line breaks.
    
    Args:
        hashtags: List of hashtags
        max_per_line: Maximum hashtags per line
    
    Returns:
        Formatted hashtag string
    """
    lines = []
    for i in range(0, len(hashtags), max_per_line):
        line = ' '.join(hashtags[i:i+max_per_line])
        lines.append(line)
    
    return '\n'.join(lines)


# Example usage
if __name__ == '__main__':
    # Test with sample script
    sample_script = """
    🔥 AI Revolution - You WON'T Believe This!
    
    Did you know about artificial intelligence?
    
    Here's what everyone's talking about in technology...
    
    This changes EVERYTHING!
    
    Follow for more trending tech content!
    """
    
    tags = suggest_hashtags(sample_script, max_tags=15)
    print(f"\nGenerated Hashtags ({len(tags)}):")
    print(format_hashtags_for_caption(tags))
    
    print(f"\nCategory: {detect_category(sample_script)}")
