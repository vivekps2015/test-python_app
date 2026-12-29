from flask import Flask, request, jsonify
import sqlite3
import subprocess

app = Flask(__name__)

# Hardcoded secret
SECRET_KEY = "my_super_secret_password_123"

DATABASE = "users.db"


@app.route("/user", methods=["GET"])
def get_user():

    user_id = request.args.get("id")

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # SQL Injection vulnerability
    query = f"SELECT * FROM users WHERE id = {user_id}"

    cursor.execute(query)

    user = cursor.fetchone()
    conn.close()

    return jsonify({"user": user})


@app.route("/ping", methods=["GET"])
def ping_server():

    host = request.args.get("host")

    # Command Injection vulnerability
    result = subprocess.check_output(
        f"ping -c 1 {host}",
        shell=True
    )

    return result.decode()


@app.route("/admin", methods=["GET"])
def admin_panel():

    # Missing authentication
    return jsonify({
        "message": "Welcome to admin panel",
        "secret": SECRET_KEY
    })


if __name__ == "__main__":

    # Debug mode enabled
    app.run(host="0.0.0.0", port=5000, debug=True)
