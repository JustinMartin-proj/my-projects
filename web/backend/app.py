import os
import socket
import psycopg2
from psycopg2.extras import RealDictCursor
from flask import Flask, jsonify, request

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "hostingdb")
DB_USER = os.getenv("DB_USER", "admin")
DB_PASS = os.getenv("DB_PASS", "hostingpass")


def get_db():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
    )


@app.route("/api/health", methods=["GET"])
def health():
    try:
        conn = get_db()
        conn.close()
        return jsonify({
            "status": "healthy",
            "database": "connected",
            "backend_node": socket.gethostname(),
            "client_ip": request.headers.get("X-Real-IP", request.remote_addr),
        }), 200
    except Exception as e:
        return jsonify({"status": "unhealthy", "error": str(e)}), 500


@app.route("/api/sites", methods=["GET"])
def list_sites():
    conn = get_db()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "SELECT id, domain, plan, runtime, ssl_status, status, created_at "
        "FROM sites ORDER BY id DESC;"
    )
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(rows), 200


@app.route("/api/sites", methods=["POST"])
def create_site():
    data = request.get_json() or {}
    domain = data.get("domain", "").strip().lower()
    plan = data.get("plan", "Managed WordPress")
    runtime = data.get("runtime", "PHP 8.3")

    if not domain or "." not in domain:
        return jsonify({"error": "Enter a valid domain (e.g., site.example.com)"}), 400

    conn = get_db()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cur.execute(
            "INSERT INTO sites (domain, plan, runtime, ssl_status, status) "
            "VALUES (%s, %s, %s, %s, %s) "
            "RETURNING id, domain, plan, runtime, ssl_status, status, created_at;",
            (domain, plan, runtime, "Pending DNS", "running"),
        )
        site = cur.fetchone()
        conn.commit()
    except psycopg2.IntegrityError:
        conn.rollback()
        return jsonify({"error": "Domain already exists"}), 409
    finally:
        cur.close()
        conn.close()

    return jsonify(site), 201


@app.route("/api/sites/<int:site_id>/status", methods=["PATCH"])
def update_status(site_id):
    data = request.get_json() or {}
    new_status = data.get("status")
    if new_status not in ("running", "suspended"):
        return jsonify({"error": "Invalid status"}), 400

    conn = get_db()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "UPDATE sites SET status = %s WHERE id = %s "
        "RETURNING id, domain, plan, runtime, ssl_status, status, created_at;",
        (new_status, site_id),
    )
    updated = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()

    if not updated:
        return jsonify({"error": "Site not found"}), 404
    return jsonify(updated), 200


@app.route("/api/sites/<int:site_id>/ssl", methods=["PATCH"])
def issue_ssl(site_id):
    conn = get_db()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "UPDATE sites SET ssl_status = 'Active' WHERE id = %s "
        "RETURNING id, domain, plan, runtime, ssl_status, status, created_at;",
        (site_id,),
    )
    updated = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()

    if not updated:
        return jsonify({"error": "Site not found"}), 404
    return jsonify(updated), 200


@app.route("/api/sites/<int:site_id>", methods=["DELETE"])
def delete_site(site_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM sites WHERE id = %s RETURNING id;", (site_id,))
    deleted = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()

    if not deleted:
        return jsonify({"error": "Site not found"}), 404
    return jsonify({"deleted": site_id}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
