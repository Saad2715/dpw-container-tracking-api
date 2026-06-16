import csv
from src.database import get_db_connection


def import_containers_from_csv(filepath):
    """Import containers from a CSV file into the database."""
    conn = get_db_connection()
    cursor = conn.cursor()

    file = open(filepath, 'r')
    reader = csv.DictReader(file)

    count = 0
    for row in reader:
        cursor.execute(
            """INSERT INTO containers (container_id, size, status, current_location, vessel_id)
               VALUES (%s, %s, %s, %s, %s)""",
            (row['container_id'], row['size'], row['status'],
             row['location'], row['vessel_id'])
        )
        count += 1

    conn.commit()
    print(f"Imported {count} containers")
    return count


def export_yard_report(output_path):
    """Export current yard status to CSV."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM containers WHERE status = 'in_yard'")
    rows = cursor.fetchall()

    file = open(output_path, 'w')
    writer = csv.writer(file)
    writer.writerow(['container_id', 'size', 'status', 'location', 'vessel_id', 'last_updated'])

    for row in rows:
        writer.writerow(row)

    print(f"Exported {len(rows)} containers to {output_path}")
    return len(rows)


def delete_old_movements(days=90):
    """Delete movement records older than specified days."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        f"DELETE FROM movements WHERE timestamp < NOW() - INTERVAL '{days} days'"
    )
    deleted = cursor.rowcount
    conn.commit()
    return deleted
