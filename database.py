
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")

def ket_noi():
    return sqlite3.connect(DB_PATH)

def tao_bang_giao_dich():
    conn = ket_noi()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            loai TEXT NOT NULL,
            danh_muc TEXT NOT NULL,
            so_tien REAL NOT NULL,
            ghi_chu TEXT,
            ngay TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def them_giao_dich(username, loai, danh_muc, so_tien, ghi_chu, ngay):
    conn = ket_noi()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions
        (username, loai, danh_muc, so_tien, ghi_chu, ngay)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (username, loai, danh_muc, so_tien, ghi_chu, ngay))

    conn.commit()
    conn.close()

# Lấy danh sách giao dịch
def lay_giao_dich(username):
    conn = ket_noi()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, loai, danh_muc, so_tien, ghi_chu, ngay
        FROM transactions
        WHERE username = ?
        ORDER BY ngay DESC, id DESC
    """, (username,))

    danh_sach = cursor.fetchall()
    conn.close()

    return danh_sach