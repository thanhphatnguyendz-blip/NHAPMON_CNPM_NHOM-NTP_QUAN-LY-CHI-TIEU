
import tkinter as tk
from tkinter import messagebox
import sqlite3
import hashlib
import os
import sys
import subprocess

# Mã hóa mật khẩu
def ma_hoa_mat_khau(password):
    return hashlib.sha256(password.encode()).hexdigest()


# Chức năng đăng nhập
def login():
    username = entry_username.get()
    password = entry_password.get()

    if username == "" or password == "":
        messagebox.showwarning(
            "Thông báo",
            "Vui lòng nhập đầy đủ thông tin!"
        )
        return

    conn = sqlite3.connect(
        os.path.join(os.path.dirname(__file__), "users.db")
    )
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, ma_hoa_mat_khau(password))
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        messagebox.showinfo(
            "Thành công",
            "Đăng nhập thành công!"
        )

        duong_dan = os.path.join(
            os.path.dirname(__file__),
            "trang_chu.py"
        )

        window.destroy()

        subprocess.Popen([
            sys.executable,
            duong_dan,
            username
        ])

    else:
        messagebox.showerror(
            "Lỗi",
            "Tên đăng nhập hoặc mật khẩu không đúng!"
        )


# Mở giao diện đăng ký
def mo_dang_ky():
    duong_dan = os.path.join(
        os.path.dirname(__file__),
        "register.py"
    )
    subprocess.Popen([sys.executable, duong_dan])


# Tạo cửa sổ
window = tk.Tk()
window.title("Đăng nhập")
window.geometry("500x500")
window.resizable(False, False)
window.configure(bg="#F0F4F8")

# Tiêu đề
title = tk.Label(
    window,
    text="ĐĂNG NHẬP",
    font=("Arial", 24, "bold"),
    bg="#F0F4F8",
    fg="#2563EB"
)
title.pack(pady=40)

# Tên đăng nhập
tk.Label(
    window,
    text="Tên đăng nhập",
    font=("Arial", 12),
    bg="#F0F4F8"
).pack()

entry_username = tk.Entry(
    window,
    font=("Arial", 13),
    width=30
)
entry_username.pack(pady=10)

# Mật khẩu
tk.Label(
    window,
    text="Mật khẩu",
    font=("Arial", 12),
    bg="#F0F4F8"
).pack()

entry_password = tk.Entry(
    window,
    font=("Arial", 13),
    width=30,
    show="*"
)
entry_password.pack(pady=10)

# Nút đăng nhập
btn_login = tk.Button(
    window,
    text="ĐĂNG NHẬP",
    font=("Arial", 13, "bold"),
    bg="#2563EB",
    fg="white",
    width=20,
    command=login
)
btn_login.pack(pady=25)

# Nút đăng ký
tk.Label(
    window,
    text="Chưa có tài khoản?",
    font=("Arial", 11),
    bg="#F0F4F8"
).pack()

btn_register = tk.Button(
    window,
    text="Đăng ký ngay",
    font=("Arial", 11, "bold"),
    fg="#2563EB",
    bg="#F0F4F8",
    relief="flat",
    command=mo_dang_ky
)
btn_register.pack(pady=5)

window.mainloop()
