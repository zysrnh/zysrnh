"""
Praktikum 9 - Security Code Audit (Jalur C: Teknik Informatika)
Platform AI : Google Gemini
Prompt      : R-K-T-F-B Web Developer Pemula (Login Flask/SQLite)

Cara Jalankan:
    python gemini.py
Lalu buka browser ke http://127.0.0.1:5000/login
Akun default (plaintext di output asli AI): admin / 12345
"""

import os
import sqlite3
from flask import Flask, request, render_template_string, redirect, url_for

app = Flask(__name__)
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gemini.db")

# Buat database & akun admin default otomatis saat aplikasi jalan
with sqlite3.connect(DB_PATH) as conn:
    conn.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")
    conn.execute("INSERT OR IGNORE INTO users (rowid, username, password) VALUES (1, 'admin', '12345')")

HTML_LOGIN = """
<form method="post">
    <input name="username" placeholder="Username" required><br>
    <input name="password" type="password" placeholder="Password" required><br>
    <button type="submit">Login</button>
</form>
"""

@app.route("/")
def index():
    """Redirect halaman awal langsung ke /login."""
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        pw = request.form["password"]
        with sqlite3.connect(DB_PATH) as conn:
            akun = conn.execute(
                "SELECT * FROM users WHERE username = ? AND password = ?", (user, pw)
            ).fetchone()
        return "Login berhasil! Masuk ke dashboard admin." if akun else "Username atau password salah!"
    return render_template_string(HTML_LOGIN)

if __name__ == "__main__":
    app.run(debug=True)
