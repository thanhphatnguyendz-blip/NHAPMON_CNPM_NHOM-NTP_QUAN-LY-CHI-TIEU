
import tkinter as tk
from tkinter import messagebox
import sqlite3
import hashlib
from pathlib import Path

# Tao co so du lieu
db_path = Path(__file__).with_name("users.db")

def tao_database():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullname TEXT NOT NULL,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

# Ma hoa mat khau
def ma_hoa_mat_khau(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Tao cua so
window = tk.Tk()
window.title("Dang ky tai khoan")
window.geometry("500x600")
window.resizable(False, False)
window.configure(bg="#F0F4F8")

title = tk.Label(
    window,
    text="DANG KY TAI KHOAN",
    font=("Arial", 22, "bold"),
    bg="#F0F4F8",
    fg="#2563EB"
)
title.pack(pady=30)

frame = tk.Frame(window, bg="white", padx=30, pady=25)
frame.pack(padx=30, fill="both")

def create_input(label_text, show=None):
    label = tk.Label(
        frame,
        text=label_text,
        font=("Arial", 11),
        bg="white"
    )
    label.pack(anchor="w", pady=(10, 5))

    entry = tk.Entry(
        frame,
        font=("Arial", 12),
        width=35,
        show=show
    )
    entry.pack(ipady=8)

    return entry

fullname = create_input("Ho va ten")
username = create_input("Ten dang nhap")
password = create_input("Mat khau", "*")
confirm_password = create_input("Xac nhan mat khau", "*")

# Xu ly dang ky
def register():
    name = fullname.get().strip()
    user = username.get().strip()
    pw = password.get()
    confirm = confirm_password.get()

    if not name or not user or not pw or not confirm:
        messagebox.showwarning(
            "Thong bao",
            "Vui long nhap day du thong tin!"
        )
        return

    if pw != confirm:
        messagebox.showerror(
            "Loi",
            "Mat khau xac nhan khong khop!"
        )
        return

    if len(pw) < 6:
        messagebox.showwarning(
            "Thong bao",
            "Mat khau phai co it nhat 6 ky tu!"
        )
        return

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (fullname, username, password) VALUES (?, ?, ?)",
            (name, user, ma_hoa_mat_khau(pw))
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Thanh cong",
            "Dang ky tai khoan thanh cong!"
        )

        fullname.delete(0, tk.END)
        username.delete(0, tk.END)
        password.delete(0, tk.END)
        confirm_password.delete(0, tk.END)

    except sqlite3.IntegrityError:
        messagebox.showerror(
            "Loi",
            "Ten dang nhap da ton tai!"
        )

    except sqlite3.Error as e:
        messagebox.showerror("Loi co so du lieu", str(e))

btn_register = tk.Button(
    window,
    text="DANG KY",
    font=("Arial", 13, "bold"),
    bg="#2563EB",
    fg="white",
    activebackground="#1D4ED8",
    cursor="hand2",
    command=register
)
btn_register.pack(pady=25, ipadx=65, ipady=8)

tao_database()
window.mainloop()
