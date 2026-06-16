from flask import Flask, jsonify, request
from flask_cors import CORS
from src.database import get_db_connection
from src.models import Container, Movement

app = Flask(__name__)
CORS(app)


@app.route("/api/containers/<container_id>", methods=["GET"])
def get_container(container_id):
    """Get container status by ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM containers WHERE container_id = %s", (container_id,)
    )
    row = cursor.fetchone()
    conn.close()

    if not row:
        return jsonify({"error": "Container not found"}), 404

    container = Container.from_row(row)
    return jsonify(container.to_dict())


@app.route("/api/containers/<container_id>/move", methods=["POST"])
def move_container(container_id):
    """Record a container movement."""
    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body required"}), 400

    movement = Movement(
        container_id=container_id,
        from_location=data.get("from_location"),
        to_location=data.get("to_location"),
        moved_by=data.get("moved_by", "system"),
    )

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """INSERT INTO movements (container_id, from_location, to_location, moved_by, timestamp)
           VALUES (%s, %s, %s, %s, NOW())""",
        (movement.container_id, movement.from_location, movement.to_location, movement.moved_by),
    )
    conn.commit()
    conn.close()

    return jsonify({"status": "recorded", "movement": movement.to_dict()}), 201


@app.route("/api/yard/occupancy", methods=["GET"])
def yard_occupancy():
    """Get yard block occupancy rates."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """SELECT block_id, total_slots, occupied_slots,
           ROUND(occupied_slots::numeric / total_slots * 100, 1) as occupancy_pct
           FROM yard_blocks ORDER BY block_id"""
    )
    rows = cursor.fetchall()
    conn.close()

    blocks = [
        {
            "block_id": r[0],
            "total_slots": r[1],
            "occupied": r[2],
            "occupancy_percent": float(r[3]),
        }
        for r in rows
    ]
    return jsonify({"blocks": blocks})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
