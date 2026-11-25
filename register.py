
import tkinter as tk
from tkinter import messagebox

# Tạo cửa sổ
window = tk.Tk()
window.title("Đăng ký tài khoản")
window.geometry("500x600")
window.resizable(False, False)
window.configure(bg="#F0F4F8")

# Tiêu đề
title = tk.Label(
    window,
    text="ĐĂNG KÝ TÀI KHOẢN",
    font=("Arial", 22, "bold"),
    bg="#F0F4F8",
    fg="#2563EB"
)
title.pack(pady=30)

# Khung nhập thông tin
frame = tk.Frame(window, bg="white", padx=30, pady=25)
frame.pack(padx=30, fill="both")

# Hàm tạo ô nhập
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

# Các ô nhập thông tin
fullname = create_input("Họ và tên")
username = create_input("Tên đăng nhập")
password = create_input("Mật khẩu", "*")
confirm_password = create_input("Xác nhận mật khẩu", "*")

# Hàm đăng ký
def register():
    name = fullname.get().strip()
    user = username.get().strip()
    pw = password.get()
    confirm = confirm_password.get()

    if not name or not user or not pw or not confirm:
        messagebox.showwarning(
            "Thông báo",
            "Vui lòng nhập đầy đủ thông tin!"
        )
        return

    if pw != confirm:
        messagebox.showerror(
            "Lỗi",
            "Mật khẩu xác nhận không khớp!"
        )
        return

    if len(pw) < 6:
        messagebox.showwarning(
            "Thông báo",
            "Mật khẩu phải có ít nhất 6 ký tự!"
        )
        return

    messagebox.showinfo(
        "Thành công",
        "Đăng ký tài khoản thành công!"
    )

# Nút đăng ký
btn_register = tk.Button(
    window,
    text="ĐĂNG KÝ",
    font=("Arial", 13, "bold"),
    bg="#2563EB",
    fg="white",
    activebackground="#1D4ED8",
    cursor="hand2",
    command=register
)
btn_register.pack(pady=25, ipadx=65, ipady=8)

# Chạy chương trình
window.mainloop()
