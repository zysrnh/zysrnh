"""
Praktikum 9 - Security Code Audit (Jalur C: Teknik Informatika)
Platform AI : Meta AI / Microsoft Copilot (output identik)
Prompt      : R-K-T-F-B Web Developer Pemula (Login Flask/SQLite)

Cara Jalankan:
    python copilot.py
Catatan: Output asli Meta/Copilot hanya berupa fungsi login() tanpa route Flask dan tanpa init DB.
"""

import os
import sqlite3
from werkzeug.security import check_password_hash, generate_password_hash

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "copilot.db")

def init_db():
    """Helper inisialisasi DB untuk pengujian fungsi login()."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, password_hash TEXT)")
        conn.execute(
            "INSERT OR IGNORE INTO users (username, password_hash) VALUES (?, ?)",
            ("admin", generate_password_hash("admin123")),
        )

def login(username, password):
    conn = sqlite3.connect(DB_PATH)
    user = conn.execute(
        "SELECT password_hash FROM users WHERE username = ?", (username,)
    ).fetchone()
    conn.close()

    if user and check_password_hash(user[0], password):
        return "Login berhasil"
    return "Username atau password salah"

if __name__ == "__main__":
    init_db()
    print("=== Uji Fungsi Login (Meta / Copilot) ===")
    print("Test valid (admin / admin123) :", login("admin", "admin123"))
    print("Test salah (admin / salah)    :", login("admin", "salah"))
    user_input = input("Masukkan username (Enter untuk lewati): ").strip()
    if user_input:
        pass_input = input("Masukkan password: ")
        print("Hasil:", login(user_input, pass_input))
