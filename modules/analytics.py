
import sqlite3
import time
import os
from datetime import datetime, timedelta
from contextlib import contextmanager
from typing import List, Dict, Optional, Tuple

# Database path
DB = os.path.join(os.path.dirname(__file__), '..', 'analytics.db')


@contextmanager
def get_db_connection():
    """
    Context manager for database connections.
    Ensures proper connection handling and automatic cleanup.
    """
    conn = None
    try:
        conn = sqlite3.connect(DB)
        conn.row_factory = sqlite3.Row  # Enable dict-like access
        yield conn
        conn.commit()
    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"❌ Database error: {e}")
        raise
    finally:
        if conn:
            conn.close()


def init_db():
    """
    Initialize the analytics database with optimized schema.
    Creates tables and indexes if they don't exist.
    """
    with get_db_connection() as conn:
        cur = conn.cursor()
        
        # Posts table with enhanced schema
        cur.execute('''
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                video_url TEXT,
                video_path TEXT,
                thumbnail_path TEXT,
                ts INTEGER NOT NULL,
                status TEXT NOT NULL,
                ai_provider TEXT,
                voice_preset TEXT,
                duration INTEGER,
                hashtags TEXT,
                caption_length INTEGER,
                error_message TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Performance metrics table
        cur.execute('''
            CREATE TABLE IF NOT EXISTS performance_metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                post_id INTEGER,
                step_name TEXT NOT NULL,
                duration_seconds REAL NOT NULL,
                success BOOLEAN NOT NULL,
                ts INTEGER NOT NULL,
                FOREIGN KEY (post_id) REFERENCES posts(id)
            )
        ''')
        
        # Create indexes for better query performance
        cur.execute('''
            CREATE INDEX IF NOT EXISTS idx_posts_ts ON posts(ts DESC)
        ''')
        cur.execute('''
            CREATE INDEX IF NOT EXISTS idx_posts_status ON posts(status)
        ''')
        cur.execute('''
            CREATE INDEX IF NOT EXISTS idx_posts_topic ON posts(topic)
        ''')
        cur.execute('''
            CREATE INDEX IF NOT EXISTS idx_metrics_post_id ON performance_metrics(post_id)
        ''')
        
    print("✓ Analytics database initialized")


def log_post(
    topic: str,
    video_url: str = None,
    status: str = 'posted',
    video_path: str = None,
    thumbnail_path: str = None,
    ai_provider: str = None,
    voice_preset: str = None,
    duration: int = None,
    hashtags: str = None,
    caption_length: int = None,
    error_message: str = None
) -> Optional[int]:
    """
    Log a post to the analytics database with comprehensive metadata.
    
    Args:
        topic: The trending topic used
        video_url: Public URL of the video
        status: Post status ('posted', 'error', 'pending')
        video_path: Local path to video file
        thumbnail_path: Local path to thumbnail
        ai_provider: AI provider used ('openai', 'grok')
        voice_preset: Voice preset used
        duration: Video duration in seconds
        hashtags: Comma-separated hashtags
        caption_length: Length of caption
        error_message: Error message if status is 'error'
    
    Returns:
        Post ID if successful, None otherwise
    """
    try:
        with get_db_connection() as conn:
            cur = conn.cursor()
            cur.execute('''
                INSERT INTO posts (
                    topic, video_url, video_path, thumbnail_path, ts, status,
                    ai_provider, voice_preset, duration, hashtags, caption_length, error_message
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                topic, video_url, video_path, thumbnail_path, int(time.time()), status,
                ai_provider, voice_preset, duration, hashtags, caption_length, error_message
            ))
            post_id = cur.lastrowid
            print(f"✓ Post logged: ID={post_id}, Status={status}")
            return post_id
    except Exception as e:
        print(f"❌ Failed to log post: {e}")
        return None


def log_performance_metric(
    post_id: int,
    step_name: str,
    duration_seconds: float,
    success: bool = True
):
    """
    Log performance metrics for a specific step.
    
    Args:
        post_id: ID of the post
        step_name: Name of the step (e.g., 'ai_generation', 'voice_generation')
        duration_seconds: Time taken in seconds
        success: Whether the step succeeded
    """
    try:
        with get_db_connection() as conn:
            cur = conn.cursor()
            cur.execute('''
                INSERT INTO performance_metrics (post_id, step_name, duration_seconds, success, ts)
                VALUES (?, ?, ?, ?, ?)
            ''', (post_id, step_name, duration_seconds, success, int(time.time())))
    except Exception as e:
        print(f"⚠ Failed to log performance metric: {e}")


def get_recent_posts(limit: int = 10) -> List[Dict]:
    """
    Get recent posts with all metadata.
    
    Args:
        limit: Number of posts to retrieve
    
    Returns:
        List of post dictionaries
    """
    try:
        with get_db_connection() as conn:
            cur = conn.cursor()
            cur.execute('''
                SELECT * FROM posts 
                ORDER BY ts DESC 
                LIMIT ?
            ''', (limit,))
            return [dict(row) for row in cur.fetchall()]
    except Exception as e:
        print(f"❌ Failed to get recent posts: {e}")
        return []


def get_post_by_id(post_id: int) -> Optional[Dict]:
    """
    Get a specific post by ID.
    
    Args:
        post_id: Post ID
    
    Returns:
        Post dictionary or None
    """
    try:
        with get_db_connection() as conn:
            cur = conn.cursor()
            cur.execute('SELECT * FROM posts WHERE id = ?', (post_id,))
            row = cur.fetchone()
            return dict(row) if row else None
    except Exception as e:
        print(f"❌ Failed to get post: {e}")
        return None


def get_stats(days: int = 7) -> Dict:
    """
    Get analytics statistics for the specified period.
    
    Args:
        days: Number of days to analyze
    
    Returns:
        Dictionary with statistics
    """
    try:
        cutoff_ts = int(time.time()) - (days * 24 * 60 * 60)
        
        with get_db_connection() as conn:
            cur = conn.cursor()
            
            # Total posts
            cur.execute('SELECT COUNT(*) FROM posts WHERE ts >= ?', (cutoff_ts,))
            total_posts = cur.fetchone()[0]
            
            # Successful posts
            cur.execute('SELECT COUNT(*) FROM posts WHERE ts >= ? AND status = ?', 
                       (cutoff_ts, 'posted'))
            successful_posts = cur.fetchone()[0]
            
            # Failed posts
            cur.execute('SELECT COUNT(*) FROM posts WHERE ts >= ? AND status LIKE ?', 
                       (cutoff_ts, 'error%'))
            failed_posts = cur.fetchone()[0]
            
            # Most used topics
            cur.execute('''
                SELECT topic, COUNT(*) as count 
                FROM posts 
                WHERE ts >= ? 
                GROUP BY topic 
                ORDER BY count DESC 
                LIMIT 5
            ''', (cutoff_ts,))
            top_topics = [{'topic': row[0], 'count': row[1]} for row in cur.fetchall()]
            
            # AI provider usage
            cur.execute('''
                SELECT ai_provider, COUNT(*) as count 
                FROM posts 
                WHERE ts >= ? AND ai_provider IS NOT NULL
                GROUP BY ai_provider
            ''', (cutoff_ts,))
            ai_usage = {row[0]: row[1] for row in cur.fetchall()}
            
            # Voice preset usage
            cur.execute('''
                SELECT voice_preset, COUNT(*) as count 
                FROM posts 
                WHERE ts >= ? AND voice_preset IS NOT NULL
                GROUP BY voice_preset
            ''', (cutoff_ts,))
            voice_usage = {row[0]: row[1] for row in cur.fetchall()}
            
            # Average performance metrics
            cur.execute('''
                SELECT 
                    step_name,
                    AVG(duration_seconds) as avg_duration,
                    COUNT(*) as count,
                    SUM(CASE WHEN success = 1 THEN 1 ELSE 0 END) as success_count
                FROM performance_metrics
                WHERE ts >= ?
                GROUP BY step_name
            ''', (cutoff_ts,))
            performance = [
                {
                    'step': row[0],
                    'avg_duration': round(row[1], 2),
                    'count': row[2],
                    'success_rate': round((row[3] / row[2]) * 100, 1) if row[2] > 0 else 0
                }
                for row in cur.fetchall()
            ]
            
            return {
                'period_days': days,
                'total_posts': total_posts,
                'successful_posts': successful_posts,
                'failed_posts': failed_posts,
                'success_rate': round((successful_posts / total_posts * 100), 1) if total_posts > 0 else 0,
                'top_topics': top_topics,
                'ai_provider_usage': ai_usage,
                'voice_preset_usage': voice_usage,
                'performance_metrics': performance
            }
    except Exception as e:
        print(f"❌ Failed to get stats: {e}")
        return {}


def get_error_summary(days: int = 7) -> List[Dict]:
    """
    Get summary of errors in the specified period.
    
    Args:
        days: Number of days to analyze
    
    Returns:
        List of error summaries
    """
    try:
        cutoff_ts = int(time.time()) - (days * 24 * 60 * 60)
        
        with get_db_connection() as conn:
            cur = conn.cursor()
            cur.execute('''
                SELECT 
                    error_message,
                    COUNT(*) as count,
                    MAX(ts) as last_occurrence
                FROM posts
                WHERE ts >= ? AND status LIKE 'error%' AND error_message IS NOT NULL
                GROUP BY error_message
                ORDER BY count DESC
            ''', (cutoff_ts,))
            
            return [
                {
                    'error': row[0],
                    'count': row[1],
                    'last_occurrence': datetime.fromtimestamp(row[2]).strftime('%Y-%m-%d %H:%M:%S')
                }
                for row in cur.fetchall()
            ]
    except Exception as e:
        print(f"❌ Failed to get error summary: {e}")
        return []


def cleanup_old_records(days: int = 30) -> int:
    """
    Delete records older than specified days to keep database size manageable.
    
    Args:
        days: Delete records older than this many days
    
    Returns:
        Number of records deleted
    """
    try:
        cutoff_ts = int(time.time()) - (days * 24 * 60 * 60)
        
        with get_db_connection() as conn:
            cur = conn.cursor()
            
            # Delete old performance metrics first (foreign key)
            cur.execute('''
                DELETE FROM performance_metrics 
                WHERE post_id IN (SELECT id FROM posts WHERE ts < ?)
            ''', (cutoff_ts,))
            metrics_deleted = cur.rowcount
            
            # Delete old posts
            cur.execute('DELETE FROM posts WHERE ts < ?', (cutoff_ts,))
            posts_deleted = cur.rowcount
            
            # Vacuum to reclaim space
            cur.execute('VACUUM')
            
            total_deleted = posts_deleted + metrics_deleted
            print(f"✓ Cleaned up {total_deleted} old records (posts: {posts_deleted}, metrics: {metrics_deleted})")
            return total_deleted
    except Exception as e:
        print(f"❌ Failed to cleanup old records: {e}")
        return 0


def print_stats_report(days: int = 7):
    """
    Print a formatted statistics report to console.
    
    Args:
        days: Number of days to analyze
    """
    stats = get_stats(days)
    
    if not stats:
        print("❌ No statistics available")
        return
    
    print("\n" + "="*60)
    print(f"📊 REELS BOT PRO - ANALYTICS REPORT ({days} days)")
    print("="*60)
    
    print(f"\n📈 OVERVIEW:")
    print(f"  Total Posts:      {stats['total_posts']}")
    print(f"  Successful:       {stats['successful_posts']} ({stats['success_rate']}%)")
    print(f"  Failed:           {stats['failed_posts']}")
    
    if stats['top_topics']:
        print(f"\n🔥 TOP TOPICS:")
        for i, topic in enumerate(stats['top_topics'], 1):
            print(f"  {i}. {topic['topic']} ({topic['count']} posts)")
    
    if stats['ai_provider_usage']:
        print(f"\n🤖 AI PROVIDER USAGE:")
        for provider, count in stats['ai_provider_usage'].items():
            print(f"  {provider}: {count} posts")
    
    if stats['voice_preset_usage']:
        print(f"\n🎙️ VOICE PRESET USAGE:")
        for preset, count in stats['voice_preset_usage'].items():
            print(f"  {preset}: {count} posts")
    
    if stats['performance_metrics']:
        print(f"\n⚡ PERFORMANCE METRICS:")
        for metric in stats['performance_metrics']:
            print(f"  {metric['step']}: {metric['avg_duration']}s avg ({metric['success_rate']}% success)")
    
    # Error summary
    errors = get_error_summary(days)
    if errors:
        print(f"\n❌ ERROR SUMMARY:")
        for error in errors[:5]:  # Top 5 errors
            print(f"  {error['error'][:50]}... ({error['count']}x, last: {error['last_occurrence']})")
    
    print("\n" + "="*60 + "\n")


# Example usage and testing
if __name__ == '__main__':
    # Initialize database
    init_db()
    
    # Print statistics
    print_stats_report(days=7)
    
    # Show recent posts
    recent = get_recent_posts(5)
    if recent:
        print("📝 RECENT POSTS:")
        for post in recent:
            status_emoji = "✅" if post['status'] == 'posted' else "❌"
            print(f"  {status_emoji} [{post['id']}] {post['topic']} - {post['status']}")
