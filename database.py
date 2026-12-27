
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("users.db")


# ================= KẾT NỐI DATABASE =================

def ket_noi():
    return sqlite3.connect(DB_PATH)


# ================= TẠO CÁC BẢNG =================

def tao_bang_giao_dich():
    conn = ket_noi()

    try:
        conn.execute("""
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

        conn.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                loai TEXT NOT NULL,
                danh_muc TEXT NOT NULL,
                UNIQUE(username, loai, danh_muc)
            )
        """)

        conn.commit()

    finally:
        conn.close()


# ================= THÊM GIAO DỊCH =================

def db_them_giao_dich(username, loai, danh_muc, so_tien, ghi_chu, ngay):
    conn = ket_noi()

    try:
        conn.execute("""
            INSERT INTO transactions
            (username, loai, danh_muc, so_tien, ghi_chu, ngay)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (username, loai, danh_muc, so_tien, ghi_chu, ngay))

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
            SELECT loai, danh_muc, so_tien, ghi_chu, ngay
            FROM transactions
            WHERE username = ?
            ORDER BY id DESC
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
                    CASE WHEN loai = 'Thu'
                    THEN so_tien ELSE 0 END
                ), 0),
                COALESCE(SUM(
                    CASE WHEN loai = 'Chi'
                    THEN so_tien ELSE 0 END
                ), 0)
            FROM transactions
            WHERE username = ?
        """, (username,))

        tong_thu, tong_chi = cursor.fetchone()

        return tong_thu, tong_chi, tong_thu - tong_chi

    finally:
        conn.close()


# ================= DANH MỤC MẶC ĐỊNH =================

DANH_MUC_THU = [
    "Lương",
    "Thưởng",
    "Tiền phụ cấp",
    "Tiền làm thêm",
    "Khác"
]

DANH_MUC_CHI = [
    "Ăn uống",
    "Mua sắm",
    "Đi lại",
    "Học tập",
    "Giải trí",
    "Hóa đơn",
    "Khác"
]


# ================= LẤY DANH MỤC =================

def db_lay_danh_muc(username, loai):
    conn = ket_noi()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT danh_muc
            FROM categories
            WHERE username = ? AND loai = ?
            ORDER BY id
        """, (username, loai))

        ket_qua = [dong[0] for dong in cursor.fetchall()]

        if not ket_qua:
            if loai == "Thu":
                return DANH_MUC_THU.copy()
            elif loai == "Chi":
                return DANH_MUC_CHI.copy()

        return ket_qua

    finally:
        conn.close()


# ================= THÊM DANH MỤC =================

def db_them_danh_muc(username, loai, danh_muc):
    conn = ket_noi()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO categories (username, loai, danh_muc)
            VALUES (?, ?, ?)
        """, (username, loai, danh_muc))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


# ================= XÓA DANH MỤC =================

def db_xoa_danh_muc(username, loai, danh_muc):
    conn = ket_noi()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM categories
            WHERE username = ?
            AND loai = ?
            AND danh_muc = ?
        """, (username, loai, danh_muc))

        conn.commit()
        return cursor.rowcount > 0

    finally:
        conn.close()


# ================= KHỞI TẠO DATABASE =================

tao_bang_giao_dich()
