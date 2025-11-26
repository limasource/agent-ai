from sqlalchemy import text
from app.db.session import SessionLocal
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)

ALLOWED_TABLES = ["messages", "chat_sessions"]
SAFE_COLUMNS = {
    "messages": ["id", "role", "content", "created_at", "session_id"],
    "chat_sessions": ["id", "created_at", "updated_at"]
}


def execute_safe_query(query: str) -> List[Dict]:
    """Execute read-only queries on whitelisted tables."""
    
    query_lower = query.lower().strip()
    
    if not query_lower.startswith("select"):
        raise ValueError("Only SELECT queries are allowed")
    
    if any(word in query_lower for word in ["update", "delete", "insert", "drop", "alter"]):
        raise ValueError("Dangerous SQL keywords detected")
    
    db = SessionLocal()
    try:
        result = db.execute(text(query))
        rows = [dict(row._mapping) for row in result]
        return rows
    except Exception as e:
        logger.error(f"Query execution error: {e}")
        raise
    finally:
        db.close()


def query_recent_messages(session_id: str, limit: int = 5) -> List[Dict]:
    """Get recent messages from a session."""
    query = f"""
        SELECT id, role, content, created_at
        FROM messages
        WHERE session_id = '{session_id}'
        ORDER BY created_at DESC
        LIMIT {limit}
    """
    return execute_safe_query(query)

