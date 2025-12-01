# 📊 Analytics Module - Complete Guide

## Overview

The **analytics.py** module provides comprehensive tracking, performance monitoring, and reporting capabilities for Reels Bot Pro. It uses SQLite for efficient local storage and includes advanced features like performance metrics, error tracking, and statistical analysis.

---

## 🎯 Key Features

### ✅ **Comprehensive Data Tracking**
- Post metadata (topic, URLs, paths, status)
- AI provider and voice preset usage
- Video duration and caption details
- Error messages and timestamps

### ⚡ **Performance Monitoring**
- Step-by-step execution timing
- Success/failure tracking per step
- Average performance metrics
- Bottleneck identification

### 📈 **Statistical Analysis**
- Success rate calculation
- Top trending topics
- AI provider usage statistics
- Voice preset popularity
- Error frequency analysis

### 🗄️ **Database Optimization**
- Context managers for safe connections
- Automatic rollback on errors
- Indexed queries for fast retrieval
- Automatic cleanup of old records

---

## 📁 Database Schema

### **posts** Table

| Column | Type | Description |
|--------|------|-------------|
| `id` | INTEGER PRIMARY KEY | Auto-increment post ID |
| `topic` | TEXT NOT NULL | Trending topic used |
| `video_url` | TEXT | Public ngrok URL |
| `video_path` | TEXT | Local video file path |
| `thumbnail_path` | TEXT | Local thumbnail path |
| `ts` | INTEGER NOT NULL | Unix timestamp |
| `status` | TEXT NOT NULL | 'posted', 'error', 'pending' |
| `ai_provider` | TEXT | 'openai' or 'grok' |
| `voice_preset` | TEXT | Voice preset name |
| `duration` | INTEGER | Video duration (seconds) |
| `hashtags` | TEXT | Comma-separated hashtags |
| `caption_length` | INTEGER | Caption character count |
| `error_message` | TEXT | Error details if failed |
| `created_at` | DATETIME | Auto-generated timestamp |

### **performance_metrics** Table

| Column | Type | Description |
|--------|------|-------------|
| `id` | INTEGER PRIMARY KEY | Auto-increment metric ID |
| `post_id` | INTEGER | Foreign key to posts |
| `step_name` | TEXT NOT NULL | Step identifier |
| `duration_seconds` | REAL NOT NULL | Execution time |
| `success` | BOOLEAN NOT NULL | Success status |
| `ts` | INTEGER NOT NULL | Unix timestamp |

### **Indexes**
- `idx_posts_ts` - Fast time-based queries
- `idx_posts_status` - Filter by status
- `idx_posts_topic` - Search by topic
- `idx_metrics_post_id` - Performance lookup

---

## 🔧 API Reference

### **Database Management**

#### `init_db()`
Initialize the database with tables and indexes.

```python
from modules.analytics import init_db

init_db()
# Output: ✓ Analytics database initialized
```

#### `get_db_connection()`
Context manager for safe database connections.

```python
from modules.analytics import get_db_connection

with get_db_connection() as conn:
    cur = conn.cursor()
    cur.execute('SELECT * FROM posts LIMIT 5')
    results = cur.fetchall()
```

---

### **Logging Functions**

#### `log_post(...)`
Log a post with comprehensive metadata.

**Parameters:**
- `topic` (str, required): Trending topic
- `video_url` (str, optional): Public video URL
- `status` (str, default='posted'): Post status
- `video_path` (str, optional): Local video path
- `thumbnail_path` (str, optional): Local thumbnail path
- `ai_provider` (str, optional): AI provider used
- `voice_preset` (str, optional): Voice preset used
- `duration` (int, optional): Video duration
- `hashtags` (str, optional): Comma-separated tags
- `caption_length` (int, optional): Caption length
- `error_message` (str, optional): Error details

**Returns:** Post ID (int) or None

**Example:**
```python
from modules.analytics import log_post

post_id = log_post(
    topic="AI Revolution",
    video_url="https://abc.ngrok.io/output/reel_123.mp4",
    status="posted",
    video_path="./output/reel_123.mp4",
    thumbnail_path="./output/thumb_123.jpg",
    ai_provider="grok",
    voice_preset="energetic",
    duration=50,
    hashtags="#ai,#trending,#viral",
    caption_length=250
)
# Output: ✓ Post logged: ID=1, Status=posted
```

#### `log_performance_metric(...)`
Log performance metrics for a specific step.

**Parameters:**
- `post_id` (int, required): Post ID
- `step_name` (str, required): Step identifier
- `duration_seconds` (float, required): Execution time
- `success` (bool, default=True): Success status

**Example:**
```python
from modules.analytics import log_performance_metric
import time

start = time.time()
# ... perform operation ...
duration = time.time() - start

log_performance_metric(
    post_id=1,
    step_name="ai_generation",
    duration_seconds=duration,
    success=True
)
```

**Standard Step Names:**
- `ai_generation` - Script generation
- `voice_generation` - TTS generation
- `video_building` - Video composition
- `thumbnail_creation` - Thumbnail generation
- `ngrok_setup` - Server & ngrok setup
- `hashtag_generation` - Hashtag extraction
- `instagram_publish` - Instagram upload

---

### **Query Functions**

#### `get_recent_posts(limit=10)`
Get recent posts with all metadata.

**Parameters:**
- `limit` (int, default=10): Number of posts

**Returns:** List of post dictionaries

**Example:**
```python
from modules.analytics import get_recent_posts

posts = get_recent_posts(5)
for post in posts:
    print(f"{post['id']}: {post['topic']} - {post['status']}")
```

#### `get_post_by_id(post_id)`
Get a specific post by ID.

**Parameters:**
- `post_id` (int): Post ID

**Returns:** Post dictionary or None

**Example:**
```python
from modules.analytics import get_post_by_id

post = get_post_by_id(1)
if post:
    print(f"Topic: {post['topic']}")
    print(f"Status: {post['status']}")
    print(f"AI Provider: {post['ai_provider']}")
```

#### `get_stats(days=7)`
Get comprehensive statistics for a period.

**Parameters:**
- `days` (int, default=7): Analysis period

**Returns:** Statistics dictionary

**Example:**
```python
from modules.analytics import get_stats

stats = get_stats(days=7)
print(f"Total Posts: {stats['total_posts']}")
print(f"Success Rate: {stats['success_rate']}%")
print(f"Top Topics: {stats['top_topics']}")
print(f"AI Usage: {stats['ai_provider_usage']}")
print(f"Voice Usage: {stats['voice_preset_usage']}")
print(f"Performance: {stats['performance_metrics']}")
```

**Output Structure:**
```python
{
    'period_days': 7,
    'total_posts': 42,
    'successful_posts': 38,
    'failed_posts': 4,
    'success_rate': 90.5,
    'top_topics': [
        {'topic': 'AI Revolution', 'count': 5},
        {'topic': 'Climate Change', 'count': 3}
    ],
    'ai_provider_usage': {'grok': 25, 'openai': 17},
    'voice_preset_usage': {'energetic': 30, 'professional': 12},
    'performance_metrics': [
        {
            'step': 'ai_generation',
            'avg_duration': 8.5,
            'count': 42,
            'success_rate': 100.0
        }
    ]
}
```

#### `get_error_summary(days=7)`
Get error summary for a period.

**Parameters:**
- `days` (int, default=7): Analysis period

**Returns:** List of error dictionaries

**Example:**
```python
from modules.analytics import get_error_summary

errors = get_error_summary(days=7)
for error in errors:
    print(f"{error['error']}: {error['count']}x")
    print(f"Last: {error['last_occurrence']}")
```

---

### **Maintenance Functions**

#### `cleanup_old_records(days=30)`
Delete records older than specified days.

**Parameters:**
- `days` (int, default=30): Retention period

**Returns:** Number of records deleted (int)

**Example:**
```python
from modules.analytics import cleanup_old_records

deleted = cleanup_old_records(days=30)
# Output: ✓ Cleaned up 150 old records (posts: 50, metrics: 100)
```

#### `print_stats_report(days=7)`
Print formatted statistics report to console.

**Parameters:**
- `days` (int, default=7): Analysis period

**Example:**
```python
from modules.analytics import print_stats_report

print_stats_report(days=7)
```

**Output:**
```
============================================================
📊 REELS BOT PRO - ANALYTICS REPORT (7 days)
============================================================

📈 OVERVIEW:
  Total Posts:      42
  Successful:       38 (90.5%)
  Failed:           4

🔥 TOP TOPICS:
  1. AI Revolution (5 posts)
  2. Climate Change (3 posts)
  3. Tech Trends (3 posts)

🤖 AI PROVIDER USAGE:
  grok: 25 posts
  openai: 17 posts

🎙️ VOICE PRESET USAGE:
  energetic: 30 posts
  professional: 12 posts

⚡ PERFORMANCE METRICS:
  ai_generation: 8.5s avg (100.0% success)
  voice_generation: 12.3s avg (95.2% success)
  video_building: 65.2s avg (100.0% success)
  instagram_publish: 8.7s avg (90.5% success)

❌ ERROR SUMMARY:
  Instagram API timeout... (3x, last: 2025-12-01 15:30:22)
  ElevenLabs quota exceeded... (1x, last: 2025-12-01 14:15:10)

============================================================
```

---

## 💡 Usage Examples

### **Example 1: Basic Logging**

```python
from modules.analytics import init_db, log_post

# Initialize database
init_db()

# Log a successful post
post_id = log_post(
    topic="Tech Trends 2025",
    video_url="https://example.ngrok.io/reel.mp4",
    status="posted",
    ai_provider="grok",
    voice_preset="energetic"
)
```

### **Example 2: Performance Tracking**

```python
from modules.analytics import log_post, log_performance_metric
import time

# Create post
post_id = log_post(topic="AI News", status="pending")

# Track AI generation
start = time.time()
# ... generate script ...
log_performance_metric(post_id, "ai_generation", time.time() - start, True)

# Track voice generation
start = time.time()
try:
    # ... generate voice ...
    log_performance_metric(post_id, "voice_generation", time.time() - start, True)
except Exception as e:
    log_performance_metric(post_id, "voice_generation", time.time() - start, False)
```

### **Example 3: Analytics Dashboard**

```python
from modules.analytics import get_stats, get_recent_posts, get_error_summary

# Get statistics
stats = get_stats(days=30)
print(f"Success Rate: {stats['success_rate']}%")

# Show recent posts
recent = get_recent_posts(10)
for post in recent:
    print(f"{post['topic']}: {post['status']}")

# Show errors
errors = get_error_summary(days=7)
for error in errors:
    print(f"{error['error']}: {error['count']} occurrences")
```

### **Example 4: Database Maintenance**

```python
from modules.analytics import cleanup_old_records

# Clean up records older than 60 days
deleted = cleanup_old_records(days=60)
print(f"Deleted {deleted} old records")
```

---

## 🔍 Advanced Queries

### **Custom SQL Queries**

```python
from modules.analytics import get_db_connection

# Get posts by AI provider
with get_db_connection() as conn:
    cur = conn.cursor()
    cur.execute('''
        SELECT topic, status, ts
        FROM posts
        WHERE ai_provider = ?
        ORDER BY ts DESC
        LIMIT 10
    ''', ('grok',))
    
    for row in cur.fetchall():
        print(dict(row))

# Get average performance by step
with get_db_connection() as conn:
    cur = conn.cursor()
    cur.execute('''
        SELECT 
            step_name,
            AVG(duration_seconds) as avg_time,
            MIN(duration_seconds) as min_time,
            MAX(duration_seconds) as max_time
        FROM performance_metrics
        WHERE success = 1
        GROUP BY step_name
    ''')
    
    for row in cur.fetchall():
        print(f"{row['step_name']}: {row['avg_time']:.2f}s (min: {row['min_time']:.2f}s, max: {row['max_time']:.2f}s)")
```

---

## 📊 Performance Metrics

### **Typical Execution Times**

| Step | Average | Min | Max |
|------|---------|-----|-----|
| Trending Topics | 5s | 3s | 10s |
| AI Generation | 8-10s | 5s | 20s |
| Voice Generation | 10-15s | 5s | 30s |
| Video Building | 60-120s | 45s | 180s |
| Thumbnail | 2s | 1s | 5s |
| Ngrok Setup | 5s | 3s | 15s |
| Hashtags | 1s | 0.5s | 2s |
| Instagram Publish | 8-10s | 5s | 30s |

---

## 🛠️ Troubleshooting

### **Database Locked Error**
```python
# Use context manager to ensure proper connection handling
with get_db_connection() as conn:
    # Your queries here
    pass
```

### **Foreign Key Constraint Error**
```python
# Always delete metrics before deleting posts
cleanup_old_records(days=30)  # Handles this automatically
```

### **Performance Issues**
```python
# Indexes are created automatically
# For custom queries, add indexes:
with get_db_connection() as conn:
    cur = conn.cursor()
    cur.execute('CREATE INDEX IF NOT EXISTS idx_custom ON posts(column_name)')
```

---

## 📝 Best Practices

1. **Always use context managers** for database connections
2. **Log performance metrics** for every major step
3. **Include error messages** when logging failed posts
4. **Run cleanup regularly** to manage database size
5. **Use print_stats_report()** to monitor bot health
6. **Track both success and failure** for accurate metrics

---

## 🎯 Integration with run.py

The analytics module is fully integrated into `run.py`:

```python
# Automatic initialization
init_db()

# Automatic post logging with metadata
post_id = log_post(
    topic=topic,
    status='pending',
    ai_provider=AI_PROVIDER,
    voice_preset=VOICE_PRESET,
    duration=VIDEO_DURATION
)

# Automatic performance tracking
log_performance_metric(post_id, 'ai_generation', duration, True)

# Automatic report generation
print_stats_report(days=7)
```

---

## 📈 Future Enhancements

Potential additions to the analytics module:

- **Export to CSV/JSON** for external analysis
- **Web dashboard** with charts and graphs
- **Email/Slack notifications** for errors
- **Predictive analytics** for optimal posting times
- **A/B testing** framework for different settings
- **Cost tracking** for API usage
- **Engagement metrics** from Instagram API

---

## 🔗 Related Files

- `modules/analytics.py` - Main analytics module
- `run.py` - Integration and usage
- `analytics.db` - SQLite database (auto-created)

---

**Last Updated**: 2025-12-01  
**Version**: 2.0 Pro
