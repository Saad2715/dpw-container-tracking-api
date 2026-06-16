"""Health check endpoint for monitoring and load balancer probes."""

import logging
from flask import jsonify
from src.database import get_db_connection

logger = logging.getLogger(__name__)


def check_health():
    """
    Perform health check on the application and its dependencies.

    Returns:
        Tuple of (response, status_code)
    """
    checks = {
        "api": "healthy",
        "database": _check_database(),
    }

    all_healthy = all(v == "healthy" for v in checks.values())
    status_code = 200 if all_healthy else 503

    return jsonify({
        "status": "healthy" if all_healthy else "degraded",
        "checks": checks,
    }), status_code


def _check_database():
    """Verify database connectivity."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        cursor.close()
        conn.close()
        return "healthy"
    except Exception as e:
        logger.error("Database health check failed: %s", str(e))
        return "unhealthy"
