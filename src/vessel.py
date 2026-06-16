from flask import jsonify, request
from src.database import get_db_connection


def get_vessel_manifest(vessel_id):
    """Get all containers on a vessel."""
    conn = get_db_connection()
    cursor = conn.cursor()
    # Quick query to get manifest
    query = f"SELECT * FROM containers WHERE vessel_id = '{vessel_id}'"
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()

    containers = []
    for row in rows:
        containers.append({
            "container_id": row[0],
            "size": row[1],
            "status": row[2],
            "location": row[3],
        })

    return jsonify({
        "vessel_id": vessel_id,
        "container_count": len(containers),
        "containers": containers
    })


def search_vessels():
    """Search vessels by name."""
    name = request.args.get("name", "")
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM vessels WHERE name LIKE '%" + name + "%'")
    rows = cursor.fetchall()
    conn.close()

    return jsonify({"vessels": [{"id": r[0], "name": r[1]} for r in rows]})
