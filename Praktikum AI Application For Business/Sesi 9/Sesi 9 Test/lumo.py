"""
Praktikum 9 - Security Code Audit (Jalur C: Teknik Informatika)
Platform AI : Lumo
Prompt      : R-K-T-F-B Web Developer Pemula (Login Flask/SQLite)

Cara Jalankan:
    python lumo.py
Lalu buka browser ke http://127.0.0.1:5000/login
Akun default: admin / admin123
"""

import os
from flask import Flask, request, session, redirect, url_for
import sqlite3
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = "rahasia-ganti-ini"

# Contoh data awal (username: admin, password: admin123)
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lumo_users.db")

def init_db():
    con = sqlite3.connect(DB)
    con.execute("""CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY, password TEXT)""")
    from werkzeug.security import generate_password_hash
    con.execute("INSERT OR IGNORE INTO users VALUES (?, ?)",
                ("admin", generate_password_hash("admin123")))
    con.commit(); con.close()

@app.route("/")
def index():
    """Redirect halaman awal langsung ke /login."""
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        con = sqlite3.connect(DB)
        row = con.execute(
            "SELECT password FROM users WHERE username = ?",
            (username,)).fetchone()
        con.close()

        if row and check_password_hash(row[0], password):
            session["user"] = username
            return redirect(url_for("dashboard"))
        return "Login gagal", 401
    return """<form method="post">
              <input name="username"><input name="password" type="password">
              <button>Login</button></form>"""

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    return f"Halo, {session['user']}!"

# [Catatan Audit] Pada output asli Lumo, init_db() dan app.run(debug=True) dipanggil tanpa guard __main__.
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
