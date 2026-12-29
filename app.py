import sqlite3 from flask import Flask, request, jsonify from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(name)

DATABASE = "users.db"

def get_db_connection(): conn = sqlite3.connect(DATABASE) conn.row_factory = sqlite3.Row return conn

@app.route("/register", methods=["POST"]) def register(): data = request.get_json()

username = data.get("username")
password = data.get("password")

if not username or not password:
    return jsonify({"error": "Username and password required"}), 400

if len(password) < 12:
    return jsonify({"error": "Password must be at least 12 characters"}), 400

hashed_password = generate_password_hash(password)

conn = get_db_connection()

conn.execute(
    "INSERT INTO users (username, password) VALUES (?, ?)",
    (username, hashed_password)
)

conn.commit()
conn.close()

return jsonify({"message": "User registered successfully"}), 201


@app.route("/login", methods=["POST"]) def login(): data = request.get_json()

username = data.get("username")
password = data.get("password")

conn = get_db_connection()

user = conn.execute(
    "SELECT * FROM users WHERE username = ?",
    (username,)
).fetchone()

conn.close()

if user and check_password_hash(user["password"], password):
    return jsonify({"message": "Login successful"}), 200

return jsonify({"error": "Invalid credentials"}), 401


if name == "main": app.run(debug=False)
