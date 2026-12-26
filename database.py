```python
import sqlite3
from pathlib import Path

# Dùng chung database với register.py và login.py
DB_PATH = Path(__file__).with_name("users.db")


# ================= KẾT NỐI DATABASE =================

def ket_noi():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# ================= TẠO BẢNG GIAO DỊCH =================

def tao_bang_giao_dich():
    conn = ket_noi()

    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                transaction_type TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                description TEXT,
                date TEXT NOT NULL,
                FOREIGN KEY (user_id)
                    REFERENCES users(id)
            )
        """)

        conn.commit()

    finally:
        conn.close()


# ================= THÊM GIAO DỊCH =================

def db_them_giao_dich(
    username,
    loai,
    danh_muc,
    so_tien,
    ghi_chu,
    ngay
):
    conn = ket_noi()

    try:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id FROM users WHERE username = ?",
            (username,)
        )

        user = cursor.fetchone()

        if user is None:
            raise ValueError("Không tìm thấy tài khoản!")

        user_id = user[0]

        cursor.execute("""
            INSERT INTO transactions (
                user_id,
                transaction_type,
                category,
                amount,
                description,
                date
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            user_id,
            loai,
            danh_muc,
            so_tien,
            ghi_chu,
            ngay
        ))

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


# ================= LẤY LỊCH SỬ GIAO DỊCH =================

def db_lay_giao_dich(username):
    conn = ket_noi()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                t.transaction_type,
                t.category,
                t.amount,
                t.description,
                t.date
            FROM transactions t
            INNER JOIN users u ON t.user_id = u.id
            WHERE u.username = ?
            ORDER BY t.id DESC
        """, (username,))

        return cursor.fetchall()

    finally:
        conn.close()


# ================= THỐNG KÊ THU CHI =================

def db_thong_ke(username):
    conn = ket_noi()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                COALESCE(SUM(
                    CASE
                        WHEN t.transaction_type = 'Thu'
                        THEN t.amount ELSE 0
                    END
                ), 0),

                COALESCE(SUM(
                    CASE
                        WHEN t.transaction_type = 'Chi'
                        THEN t.amount ELSE 0
                    END
                ), 0)

            FROM transactions t
            INNER JOIN users u ON t.user_id = u.id
            WHERE u.username = ?
        """, (username,))

        tong_thu, tong_chi = cursor.fetchone()

        return tong_thu, tong_chi, tong_thu - tong_chi

    finally:
        conn.close()


# ================= KHỞI TẠO =================

tao_bang_giao_dich()
```
