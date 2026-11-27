"""
Praktikum 9 - Security Code Audit (Jalur C: Teknik Informatika)
Platform AI : Claude
Prompt      : R-K-T-F-B Web Developer Pemula (Login Flask/SQLite)

Cara Jalankan:
    python claude.py
Lalu buka browser ke http://127.0.0.1:5000/login
Akun default: admin / admin123
"""

import os
import sqlite3
from flask import Flask, request, session, jsonify, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "ganti-dengan-kunci-rahasia"
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "claude.db")

def init_db():
    with sqlite3.connect(DB) as db:
        db.execute("CREATE TABLE IF NOT EXISTS admin (username TEXT PRIMARY KEY, password TEXT)")
        db.execute("INSERT OR IGNORE INTO admin VALUES (?, ?)",
                   ("admin", generate_password_hash("admin123")))

@app.get("/")
def index():
    """Redirect halaman awal ke form /login."""
    return redirect(url_for("login_form"))

@app.get("/login")
def login_form():
    """Helper form HTML (output asli Claude hanya menyediakan endpoint POST /login)."""
    return '''
        <form method="POST" action="/login">
            <input name="username" placeholder="Username" required>
            <input name="password" type="password" placeholder="Password" required>
            <button type="submit">Login</button>
        </form>
    '''

@app.post("/login")
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    with sqlite3.connect(DB) as db:
        row = db.execute("SELECT password FROM admin WHERE username = ?", (username,)).fetchone()
    if row and check_password_hash(row[0], password):
        session["admin"] = username
        return jsonify(pesan="Login berhasil")
    return jsonify(pesan="Username atau password salah"), 401

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
