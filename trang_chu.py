
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

# ================= CỬA SỔ CHÍNH =================

window = tk.Tk()
window.title("Phần mềm quản lý chi tiêu cá nhân")
window.geometry("1000x650")
window.configure(bg="#F1F5F9")
window.resizable(False, False)

# Tài khoản thử nghiệm
username = "demo"

# Dữ liệu thống kê
tong_thu = 0
tong_chi = 0
tong_du = 0

# Lưu giao dịch tạm thời để chạy thử
danh_sach_giao_dich = []

# ================= TIÊU ĐỀ =================

header = tk.Frame(window, bg="#1D4ED8", height=100)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="QUẢN LÝ CHI TIÊU CÁ NHÂN",
    font=("Arial", 25, "bold"),
    bg="#1D4ED8",
    fg="white"
).pack(expand=True)

# ================= THỐNG KÊ =================

frame_stats = tk.Frame(window, bg="#F1F5F9")
frame_stats.pack(pady=30)

def tao_o_thong_ke(parent, ten, mau):
    box = tk.Frame(parent, bg=mau, width=270, height=125)
    box.pack(side="left", padx=12)
    box.pack_propagate(False)

    tk.Label(
        box,
        text=ten,
        font=("Arial", 15, "bold"),
        bg=mau,
        fg="white"
    ).pack(pady=15)

    label = tk.Label(
        box,
        text="0 VNĐ",
        font=("Arial", 21, "bold"),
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

def cap_nhat_thong_ke():
    label_thu.config(text=f"{tong_thu:,.0f} VNĐ")
    label_chi.config(text=f"{tong_chi:,.0f} VNĐ")
    label_du.config(text=f"{tong_du:,.0f} VNĐ")

# ================= LỊCH SỬ GIAO DỊCH =================

def xem_lich_su():
    popup = tk.Toplevel(window)
    popup.title("Lịch sử giao dịch")
    popup.geometry("750x400")
    popup.configure(bg="white")

    tk.Label(
        popup,
        text="LỊCH SỬ GIAO DỊCH",
        font=("Arial", 18, "bold"),
        bg="white",
        fg="#2563EB"
    ).pack(pady=15)

    bang = ttk.Treeview(
        popup,
        columns=("loai", "danhmuc", "tien", "ghichu", "ngay"),
        show="headings"
    )

    bang.heading("loai", text="Loại")
    bang.heading("danhmuc", text="Danh mục")
    bang.heading("tien", text="Số tiền")
    bang.heading("ghichu", text="Ghi chú")
    bang.heading("ngay", text="Ngày")

    bang.column("loai", width=100)
    bang.column("danhmuc", width=130)
    bang.column("tien", width=130)
    bang.column("ghichu", width=170)
    bang.column("ngay", width=130)

    bang.pack(fill="both", expand=True, padx=15, pady=10)

    for gd in danh_sach_giao_dich:
        bang.insert("", "end", values=gd)

# ================= THÊM GIAO DỊCH =================

def mo_form_giao_dich(loai):

    global tong_thu, tong_chi, tong_du

    popup = tk.Toplevel(window)
    popup.title("Thêm khoản " + loai)
    popup.geometry("420x470")
    popup.configure(bg="white")
    popup.resizable(False, False)
    popup.transient(window)
    popup.grab_set()

    mau = "#16A34A" if loai == "Thu" else "#DC2626"

    tk.Label(
        popup,
        text="THÊM KHOẢN " + loai.upper(),
        font=("Arial", 19, "bold"),
        bg="white",
        fg=mau
    ).pack(pady=20)

    # Số tiền
    tk.Label(
        popup,
        text="Nhập số tiền (VNĐ):",
        font=("Arial", 12),
        bg="white"
    ).pack()

    entry_tien = tk.Entry(
        popup,
        font=("Arial", 14),
        justify="center",
        width=28
    )
    entry_tien.pack(pady=10, ipady=5)

    # Danh mục
    tk.Label(
        popup,
        text="Danh mục:",
        font=("Arial", 12),
        bg="white"
    ).pack()

    if loai == "Thu":
        danh_sach = [
            "Lương",
            "Thưởng",
            "Tiền phụ cấp",
            "Tiền làm thêm",
            "Khác"
        ]
    else:
        danh_sach = [
            "Ăn uống",
            "Mua sắm",
            "Đi lại",
            "Học tập",
            "Giải trí",
            "Hóa đơn",
            "Khác"
        ]

    combo = ttk.Combobox(
        popup,
        values=danh_sach,
        state="readonly",
        font=("Arial", 12),
        width=26
    )
    combo.set("Khác")
    combo.pack(pady=10)

    # Ghi chú
    tk.Label(
        popup,
        text="Ghi chú:",
        font=("Arial", 12),
        bg="white"
    ).pack()

    entry_ghi_chu = tk.Entry(
        popup,
        font=("Arial", 12),
        width=28
    )
    entry_ghi_chu.pack(pady=10, ipady=5)

    # Hàm lưu phải nằm bên trong hàm mở form
    def luu_giao_dich():

        global tong_thu, tong_chi, tong_du

        tien = entry_tien.get().strip()

        if not tien:
            messagebox.showwarning(
                "Thông báo",
                "Vui lòng nhập số tiền!",
                parent=popup
            )
            return

        try:
            so_tien = float(
                tien.replace(".", "").replace(",", "")
            )
        except ValueError:
            messagebox.showerror(
                "Lỗi",
                "Số tiền không hợp lệ!",
                parent=popup
            )
            return

        if so_tien <= 0:
            messagebox.showwarning(
                "Thông báo",
                "Số tiền phải lớn hơn 0!",
                parent=popup
            )
            return

        danh_muc = combo.get()
        ghi_chu = entry_ghi_chu.get().strip()

        if loai == "Chi" and so_tien > tong_du:
            messagebox.showwarning(
                "Không đủ số dư",
                "Số dư hiện tại không đủ!",
                parent=popup
            )
            return

        # Cập nhật thống kê
        if loai == "Thu":
            tong_thu += so_tien
            tong_du += so_tien
        else:
            tong_chi += so_tien
            tong_du -= so_tien

        # Lưu giao dịch vào danh sách tạm
        danh_sach_giao_dich.append((
            loai,
            danh_muc,
            f"{so_tien:,.0f} VNĐ",
            ghi_chu,
            date.today().isoformat()
        ))

        cap_nhat_thong_ke()

        messagebox.showinfo(
            "Thành công",
            "Đã thêm giao dịch thành công!",
            parent=popup
        )

        popup.destroy()

    # Nút lưu
    tk.Button(
        popup,
        text="LƯU GIAO DỊCH",
        font=("Arial", 11, "bold"),
        bg="#2563EB",
        fg="white",
        width=20,
        height=2,
        command=luu_giao_dich
    ).pack(pady=15)

    # Nút hủy
    tk.Button(
        popup,
        text="HỦY",
        font=("Arial", 10, "bold"),
        bg="#DC2626",
        fg="white",
        width=12,
        command=popup.destroy
    ).pack()

    entry_tien.focus_set()

# ================= CHỨC NĂNG =================

tk.Label(
    window,
    text="CÁC CHỨC NĂNG",
    font=("Arial", 19, "bold"),
    bg="#F1F5F9",
    fg="#1E293B"
).pack(pady=15)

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
        width=28,
        height=2,
        relief="flat",
        cursor="hand2",
        command=command
    ).grid(row=hang, column=cot, padx=15, pady=10)

tao_nut(
    "THÊM KHOẢN THU",
    0, 0,
    lambda: mo_form_giao_dich("Thu")
)

tao_nut(
    "THÊM KHOẢN CHI",
    0, 1,
    lambda: mo_form_giao_dich("Chi")
)

tao_nut(
    "LỊCH SỬ GIAO DỊCH",
    1, 0,
    xem_lich_su
)

tao_nut(
    "THỐNG KÊ CHI TIÊU",
    1, 1,
    lambda: messagebox.showinfo(
        "Thông báo",
        "Chức năng thống kê sẽ được hoàn thiện tiếp!"
    )
)

tao_nut(
    "QUẢN LÝ DANH MỤC",
    2, 0,
    lambda: messagebox.showinfo(
        "Thông báo",
        "Chức năng quản lý danh mục sẽ được hoàn thiện tiếp!"
    )
)

tao_nut(
    "THOÁT CHƯƠNG TRÌNH",
    2, 1,
    window.destroy
)

# ================= CHẠY CHƯƠNG TRÌNH =================

cap_nhat_thong_ke()
window.mainloop()
