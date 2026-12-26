
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
import sys

# ================= CỬA SỔ CHÍNH =================

window = tk.Tk()
window.title("Phần mềm quản lý chi tiêu cá nhân")
window.geometry("1000x650")
window.configure(bg="#F1F5F9")
window.resizable(False, False)

# Nhận tài khoản từ login.py
username = sys.argv[1] if len(sys.argv) > 1 else "demo"

# ================= DỮ LIỆU =================

tong_thu = 0
tong_chi = 0
tong_du = 0

danh_sach_giao_dich = []

danh_muc_thu = [
    "Lương",
    "Thưởng",
    "Tiền phụ cấp",
    "Tiền làm thêm",
    "Khác"
]

danh_muc_chi = [
    "Ăn uống",
    "Mua sắm",
    "Đi lại",
    "Học tập",
    "Giải trí",
    "Hóa đơn",
    "Khác"
]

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

# ================= THỐNG KÊ TRANG CHỦ =================

frame_stats = tk.Frame(window, bg="#F1F5F9")
frame_stats.pack(pady=30)


def tao_o_thong_ke(parent, ten, mau):
    box = tk.Frame(
        parent,
        bg=mau,
        width=270,
        height=125
    )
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
    global tong_thu, tong_chi, tong_du

    label_thu.config(
        text=f"{tong_thu:,.0f} VNĐ"
    )

    label_chi.config(
        text=f"{tong_chi:,.0f} VNĐ"
    )

    label_du.config(
        text=f"{tong_du:,.0f} VNĐ"
    )


# ================= LỊCH SỬ GIAO DỊCH =================

def xem_lich_su():
    popup = tk.Toplevel(window)
    popup.title("Lịch sử giao dịch")
    popup.geometry("800x450")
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
        columns=(
            "loai",
            "danhmuc",
            "tien",
            "ghichu",
            "ngay"
        ),
        show="headings"
    )

    bang.heading("loai", text="Loại")
    bang.heading("danhmuc", text="Danh mục")
    bang.heading("tien", text="Số tiền")
    bang.heading("ghichu", text="Ghi chú")
    bang.heading("ngay", text="Ngày")

    bang.column("loai", width=90)
    bang.column("danhmuc", width=140)
    bang.column("tien", width=140)
    bang.column("ghichu", width=200)
    bang.column("ngay", width=150)

    bang.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=10
    )

    for gd in reversed(danh_sach_giao_dich):
        loai, danh_muc, so_tien, ghi_chu, ngay = gd

        bang.insert(
            "",
            "end",
            values=(
                loai,
                danh_muc,
                f"{so_tien:,.0f} VNĐ",
                ghi_chu,
                ngay
            )
        )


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

    tk.Label(
        popup,
        text="Danh mục:",
        font=("Arial", 12),
        bg="white"
    ).pack()

    danh_sach = (
        danh_muc_thu if loai == "Thu"
        else danh_muc_chi
    )

    combo = ttk.Combobox(
        popup,
        values=danh_sach,
        state="readonly",
        font=("Arial", 12),
        width=26
    )
    combo.set("Khác")
    combo.pack(pady=10)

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
            so_tien = int(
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

        if not danh_muc:
            messagebox.showwarning(
                "Thông báo",
                "Vui lòng chọn danh mục!",
                parent=popup
            )
            return

        ghi_chu = entry_ghi_chu.get().strip()

        if loai == "Chi" and so_tien > tong_du:
            messagebox.showwarning(
                "Không đủ số dư",
                f"Số dư hiện tại: {tong_du:,.0f} VNĐ",
                parent=popup
            )
            return

        if loai == "Thu":
            tong_thu += so_tien
            tong_du += so_tien
        else:
            tong_chi += so_tien
            tong_du -= so_tien

        danh_sach_giao_dich.append((
            loai,
            danh_muc,
            so_tien,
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


# ================= THỐNG KÊ CHI TIÊU =================

def xem_thong_ke():
    popup = tk.Toplevel(window)
    popup.title("Thống kê chi tiêu")
    popup.geometry("750x600")
    popup.configure(bg="white")

    tk.Label(
        popup,
        text="THỐNG KÊ CHI TIÊU",
        font=("Arial", 20, "bold"),
        fg="#2563EB",
        bg="white"
    ).pack(pady=15)

    frame_so_lieu = tk.Frame(popup, bg="white")
    frame_so_lieu.pack(fill="x", pady=5)

    tk.Label(
        frame_so_lieu,
        text=f"TỔNG THU: {tong_thu:,.0f} VNĐ",
        font=("Arial", 12, "bold"),
        fg="#16A34A",
        bg="white"
    ).pack(pady=5)

    tk.Label(
        frame_so_lieu,
        text=f"TỔNG CHI: {tong_chi:,.0f} VNĐ",
        font=("Arial", 12, "bold"),
        fg="#DC2626",
        bg="white"
    ).pack(pady=5)

    tk.Label(
        frame_so_lieu,
        text=f"SỐ DƯ: {tong_du:,.0f} VNĐ",
        font=("Arial", 12, "bold"),
        fg="#2563EB",
        bg="white"
    ).pack(pady=5)

    tk.Label(
        popup,
        text="BIỂU ĐỒ CHI TIÊU THEO DANH MỤC",
        font=("Arial", 14, "bold"),
        bg="white"
    ).pack(pady=10)

    thong_ke = {}

    for gd in danh_sach_giao_dich:
        loai, danh_muc, so_tien, ghi_chu, ngay = gd

        if loai == "Chi":
            thong_ke[danh_muc] = (
                thong_ke.get(danh_muc, 0) + so_tien
            )

    frame_bieu_do = tk.Frame(popup, bg="white")
    frame_bieu_do.pack()

    canvas = tk.Canvas(
        frame_bieu_do,
        width=280,
        height=220,
        bg="white",
        highlightthickness=0
    )
    canvas.pack(side="left", padx=10)

    frame_chu_thich = tk.Frame(
        frame_bieu_do,
        bg="white"
    )
    frame_chu_thich.pack(side="left", padx=10)

    mau = [
        "#2563EB",
        "#16A34A",
        "#DC2626",
        "#F59E0B",
        "#9333EA",
        "#0891B2",
        "#EA580C",
        "#64748B"
    ]

    tong_chi_thong_ke = sum(thong_ke.values())

    if tong_chi_thong_ke == 0:
        canvas.create_text(
            140,
            110,
            text="Chưa có dữ liệu chi tiêu",
            font=("Arial", 12),
            fill="gray"
        )
    else:
        goc = 0

        for i, (ten, tien) in enumerate(thong_ke.items()):
            mau_hien_tai = mau[i % len(mau)]
            goc_quet = tien / tong_chi_thong_ke * 360

            canvas.create_arc(
                35, 10, 235, 210,
                start=goc,
                extent=goc_quet,
                fill=mau_hien_tai,
                outline="white",
                width=2
            )

            goc += goc_quet

            tk.Label(
                frame_chu_thich,
                text=f"{ten}: {tien:,.0f} VNĐ",
                font=("Arial", 10),
                bg="white",
                fg=mau_hien_tai
            ).pack(anchor="w", pady=3)

    tk.Label(
        popup,
        text="CHI TIẾT CHI TIÊU",
        font=("Arial", 13, "bold"),
        bg="white"
    ).pack(pady=10)

    bang = ttk.Treeview(
        popup,
        columns=("danhmuc", "tien", "tyle"),
        show="headings",
        height=5
    )

    bang.heading("danhmuc", text="Danh mục")
    bang.heading("tien", text="Số tiền")
    bang.heading("tyle", text="Tỷ lệ")

    bang.column("danhmuc", width=180)
    bang.column("tien", width=180)
    bang.column("tyle", width=150)

    bang.pack(fill="x", padx=20, pady=5)

    for ten, tien in thong_ke.items():
        tyle = tien / tong_chi_thong_ke * 100

        bang.insert(
            "",
            "end",
            values=(
                ten,
                f"{tien:,.0f} VNĐ",
                f"{tyle:.1f}%"
            )
        )


# ================= QUẢN LÝ DANH MỤC =================

def quan_ly_danh_muc():
    popup = tk.Toplevel(window)
    popup.title("Quản lý danh mục")
    popup.geometry("500x520")
    popup.configure(bg="white")
    popup.transient(window)
    popup.grab_set()

    tk.Label(
        popup,
        text="QUẢN LÝ DANH MỤC",
        font=("Arial", 19, "bold"),
        fg="#2563EB",
        bg="white"
    ).pack(pady=18)

    tk.Label(
        popup,
        text="Chọn loại danh mục:",
        font=("Arial", 11),
        bg="white"
    ).pack()

    combo_loai = ttk.Combobox(
        popup,
        values=["Thu", "Chi"],
        state="readonly",
        width=25
    )
    combo_loai.set("Chi")
    combo_loai.pack(pady=10)

    danh_sach_box = tk.Listbox(
        popup,
        font=("Arial", 12),
        width=35,
        height=10
    )
    danh_sach_box.pack(pady=10)

    entry_ten = tk.Entry(
        popup,
        font=("Arial", 12),
        width=30
    )
    entry_ten.pack(pady=10)

    def lay_danh_sach():
        if combo_loai.get() == "Thu":
            return danh_muc_thu
        return danh_muc_chi

    def hien_thi():
        danh_sach_box.delete(0, tk.END)

        for ten in lay_danh_sach():
            danh_sach_box.insert(tk.END, ten)

    def chon_danh_muc(event=None):
        chon = danh_sach_box.curselection()

        if chon:
            entry_ten.delete(0, tk.END)
            entry_ten.insert(
                0,
                danh_sach_box.get(chon[0])
            )

    def them():
        ten = entry_ten.get().strip()

        if not ten:
            messagebox.showwarning(
                "Thông báo",
                "Vui lòng nhập tên danh mục!",
                parent=popup
            )
            return

        ds = lay_danh_sach()

        if ten in ds:
            messagebox.showwarning(
                "Thông báo",
                "Danh mục đã tồn tại!",
                parent=popup
            )
            return

        ds.append(ten)
        hien_thi()
        entry_ten.delete(0, tk.END)

        messagebox.showinfo(
            "Thành công",
            "Đã thêm danh mục!",
            parent=popup
        )

    def sua():
        chon = danh_sach_box.curselection()
        ten_moi = entry_ten.get().strip()

        if not chon or not ten_moi:
            messagebox.showwarning(
                "Thông báo",
                "Hãy chọn danh mục và nhập tên mới!",
                parent=popup
            )
            return

        ds = lay_danh_sach()
        vi_tri = chon[0]
        ten_cu = ds[vi_tri]

        if ten_cu == "Khác":
            messagebox.showwarning(
                "Thông báo",
                "Không thể sửa danh mục Khác!",
                parent=popup
            )
            return

        if ten_moi in ds and ten_moi != ten_cu:
            messagebox.showwarning(
                "Thông báo",
                "Tên danh mục đã tồn tại!",
                parent=popup
            )
            return

        ds[vi_tri] = ten_moi
        hien_thi()

        messagebox.showinfo(
            "Thành công",
            "Đã sửa danh mục!",
            parent=popup
        )

    def xoa():
        chon = danh_sach_box.curselection()

        if not chon:
            messagebox.showwarning(
                "Thông báo",
                "Hãy chọn danh mục cần xóa!",
                parent=popup
            )
            return

        ds = lay_danh_sach()
        ten = ds[chon[0]]

        if ten == "Khác":
            messagebox.showwarning(
                "Thông báo",
                "Không thể xóa danh mục Khác!",
                parent=popup
            )
            return

        if any(gd[1] == ten for gd in danh_sach_giao_dich):
            messagebox.showwarning(
                "Không thể xóa",
                "Danh mục đã được sử dụng trong giao dịch!",
                parent=popup
            )
            return

        xac_nhan = messagebox.askyesno(
            "Xác nhận",
            f"Bạn có chắc muốn xóa danh mục {ten}?",
            parent=popup
        )

        if xac_nhan:
            ds.remove(ten)
            hien_thi()
            entry_ten.delete(0, tk.END)

            messagebox.showinfo(
                "Thành công",
                "Đã xóa danh mục!",
                parent=popup
            )

    frame_nut = tk.Frame(popup, bg="white")
    frame_nut.pack(pady=15)

    tk.Button(
        frame_nut,
        text="THÊM",
        bg="#16A34A",
        fg="white",
        width=10,
        command=them
    ).pack(side="left", padx=5)

    tk.Button(
        frame_nut,
        text="SỬA",
        bg="#2563EB",
        fg="white",
        width=10,
        command=sua
    ).pack(side="left", padx=5)

    tk.Button(
        frame_nut,
        text="XÓA",
        bg="#DC2626",
        fg="white",
        width=10,
        command=xoa
    ).pack(side="left", padx=5)

    combo_loai.bind(
        "<<ComboboxSelected>>",
        lambda event: hien_thi()
    )

    danh_sach_box.bind(
        "<<ListboxSelect>>",
        chon_danh_muc
    )

    hien_thi()


# ================= TẠO NÚT =================

tk.Label(
    window,
    text="CÁC CHỨC NĂNG",
    font=("Arial", 19, "bold"),
    bg="#F1F5F9",
    fg="#1E293B"
).pack(pady=15)

frame_buttons = tk.Frame(
    window,
    bg="#F1F5F9"
)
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
    ).grid(
        row=hang,
        column=cot,
        padx=15,
        pady=10
    )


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
    xem_thong_ke
)

tao_nut(
    "QUẢN LÝ DANH MỤC",
    2, 0,
    quan_ly_danh_muc
)

tao_nut(
    "THOÁT CHƯƠNG TRÌNH",
    2, 1,
    window.destroy
)


# ================= CHẠY CHƯƠNG TRÌNH =================

cap_nhat_thong_ke()
window.mainloop()
