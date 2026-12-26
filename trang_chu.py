
import tkinter as tk
from tkinter import messagebox

# ================= CỬA SỔ CHÍNH =================
window = tk.Tk()
window.title("Phần mềm quản lý chi tiêu cá nhân")
window.geometry("900x600")
window.configure(bg="#F1F5F9")
window.resizable(False, False)

# ================= TIÊU ĐỀ =================
header = tk.Frame(window, bg="#1D4ED8", height=90)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="QUẢN LÝ CHI TIÊU CÁ NHÂN",
    font=("Arial", 23, "bold"),
    bg="#1D4ED8",
    fg="white"
).pack(pady=25)

# ================= THỐNG KÊ =================
frame_stats = tk.Frame(window, bg="#F1F5F9")
frame_stats.pack(pady=25)

# Dữ liệu thống kê
tong_thu = 0
tong_chi = 0
tong_du = 0

def cap_nhat_thong_ke():
    label_thu.config(text=f"{tong_thu:,.0f} VNĐ")
    label_chi.config(text=f"{tong_chi:,.0f} VNĐ")
    label_du.config(text=f"{tong_du:,.0f} VNĐ")

def tao_o_thong_ke(parent, ten, mau):
    box = tk.Frame(parent, bg=mau, width=250, height=115)
    box.pack(side="left", padx=12)
    box.pack_propagate(False)

    tk.Label(
        box,
        text=ten,
        font=("Arial", 14, "bold"),
        bg=mau,
        fg="white"
    ).pack(pady=12)

    label = tk.Label(
        box,
        text="0 VNĐ",
        font=("Arial", 19, "bold"),
        bg=mau,
        fg="white"
    )
    label.pack()

    return label

label_du = tao_o_thong_ke(
    frame_stats, "TỔNG SỐ DƯ", "#2563EB"
)

label_thu = tao_o_thong_ke(
    frame_stats, "TỔNG THU", "#16A34A"
)

label_chi = tao_o_thong_ke(
    frame_stats, "TỔNG CHI", "#DC2626"
)

# ================= CHỨC NĂNG =================
tk.Label(
    window,
    text="CÁC CHỨC NĂNG",
    font=("Arial", 18, "bold"),
    bg="#F1F5F9",
    fg="#1E293B"
).pack(pady=12)

def thong_bao(chuc_nang):
    messagebox.showinfo(
        "Thông báo",
        f"Bạn đã chọn chức năng: {chuc_nang}"
    )

# Thêm giao dịch
def them_giao_dich(loai):
    popup = tk.Toplevel(window)
    popup.title(loai)
    popup.geometry("350x250")
    popup.configure(bg="white")
    popup.resizable(False, False)

    tk.Label(
        popup,
        text=loai.upper(),
        font=("Arial", 16, "bold"),
        bg="white",
        fg="#2563EB"
    ).pack(pady=15)

    tk.Label(
        popup,
        text="Nhập số tiền (VNĐ):",
        bg="white",
        font=("Arial", 12)
    ).pack()

    entry_tien = tk.Entry(
        popup,
        font=("Arial", 13),
        justify="center"
    )
    entry_tien.pack(pady=10)

    def luu():
        global tong_thu, tong_chi, tong_du

        try:
            so_tien = float(entry_tien.get())

            if so_tien <= 0:
                messagebox.showwarning(
                    "Cảnh báo", "Số tiền phải lớn hơn 0!"
                )
                return

            if loai == "Thêm khoản thu":
                tong_thu += so_tien
                tong_du += so_tien
            else:
                if so_tien > tong_du:
                    messagebox.showwarning(
                        "Cảnh báo", "Số dư không đủ!"
                    )
                    return

                tong_chi += so_tien
                tong_du -= so_tien

            cap_nhat_thong_ke()
            messagebox.showinfo(
                "Thành công", "Đã thêm giao dịch!"
            )
            popup.destroy()

        except ValueError:
            messagebox.showerror(
                "Lỗi", "Vui lòng nhập số tiền hợp lệ!"
            )

    tk.Button(
        popup,
        text="LƯU GIAO DỊCH",
        font=("Arial", 11, "bold"),
        bg="#2563EB",
        fg="white",
        width=20,
        command=luu
    ).pack(pady=15)

# ================= CÁC NÚT =================
frame_buttons = tk.Frame(window, bg="#F1F5F9")
frame_buttons.pack(pady=5)

def tao_nut(ten, hang, cot, command):
    tk.Button(
        frame_buttons,
        text=ten,
        font=("Arial", 12, "bold"),
        bg="#2563EB",
        fg="white",
        activebackground="#1D4ED8",
        activeforeground="white",
        width=25,
        height=2,
        relief="flat",
        command=command
    ).grid(row=hang, column=cot, padx=15, pady=10)

tao_nut(
    "THÊM KHOẢN THU",
    0, 0,
    lambda: them_giao_dich("Thêm khoản thu")
)

tao_nut(
    "THÊM KHOẢN CHI",
    0, 1,
    lambda: them_giao_dich("Thêm khoản chi")
)

tao_nut(
    "LỊCH SỬ GIAO DỊCH",
    1, 0,
    lambda: thong_bao("Lịch sử giao dịch")
)

tao_nut(
    "THỐNG KÊ CHI TIÊU",
    1, 1,
    lambda: thong_bao("Thống kê chi tiêu")
)

tao_nut(
    "QUẢN LÝ DANH MỤC",
    2, 0,
    lambda: thong_bao("Quản lý danh mục")
)

tao_nut(
    "THOÁT CHƯƠNG TRÌNH",
    2, 1,
    window.destroy
)

# ================= CHẠY CHƯƠNG TRÌNH =================
window.mainloop()
