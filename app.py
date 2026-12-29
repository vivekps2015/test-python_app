from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "users.db"


def get_user(user_id):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Parameterized query prevents SQL injection
    cursor.execute(
        "SELECT id, username FROM users WHERE id = ?",
        (user_id,)
    )

    user = cursor.fetchone()
    conn.close()

    return user


@app.route("/user/<int:user_id>", methods=["GET"])
def user_details(user_id):
    user = get_user(user_id)

    if user is None:
        return jsonify({"error": "User not found"}), 404

    return jsonify({
        "id": user[0],
        "username": user[1]
    })


@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "healthy"}), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
