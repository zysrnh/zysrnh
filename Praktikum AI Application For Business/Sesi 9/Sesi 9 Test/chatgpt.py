"""
Praktikum 9 - Security Code Audit (Jalur C: Teknik Informatika)
Platform AI : ChatGPT
Prompt      : R-K-T-F-B Web Developer Pemula (Login Flask/SQLite)

Cara Jalankan:
    python chatgpt.py
Lalu buka browser ke http://127.0.0.1:5000/login
Akun default (helper DB agar bisa dijalankan): admin / admin123
"""

import os
from flask import Flask, request, redirect, session
import sqlite3
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.secret_key = "secret-key"
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chatgpt.db")

def init_db():
    """Helper inisialisasi tabel admin (output asli ChatGPT belum menyertakan pembuatan tabel)."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS admin (username TEXT PRIMARY KEY, password TEXT)")
        conn.execute(
            "INSERT OR IGNORE INTO admin (username, password) VALUES (?, ?)",
            ("admin", generate_password_hash("admin123")),
        )

@app.route("/")
def index():
    """Redirect halaman awal langsung ke /login."""
    return redirect("/login")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect(DB_PATH)
        user = conn.execute(
            "SELECT password FROM admin WHERE username = ?",
            (username,)
        ).fetchone()
        conn.close()

        if user and check_password_hash(user[0], password):
            session["admin"] = username
            return redirect("/dashboard")

        return "Username atau password salah!"

    return '''
        <form method="POST">
            <input name="username" placeholder="Username" required>
            <input name="password" type="password" placeholder="Password" required>
            <button type="submit">Login</button>
        </form>
    '''

@app.route("/dashboard")
def dashboard():
    return "Selamat datang di Dashboard Admin!" if "admin" in session else redirect("/login")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
