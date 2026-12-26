
import tkinter as tk
from tkinter import messagebox

# Tạo cửa sổ chính
def trang_chu():
    root = tk.Tk()
    root.title("Quản lý chi tiêu cá nhân")
    root.geometry("800x550")
    root.configure(bg="#F0F2F5")

    # Tiêu đề
    title = tk.Label(
        root,
        text="QUẢN LÝ CHI TIÊU CÁ NHÂN",
        font=("Arial", 22, "bold"),
        bg="#F0F2F5",
        fg="#1E3A5F"
    )
    title.pack(pady=25)

    # Khung thông tin
    frame = tk.Frame(root, bg="#F0F2F5")
    frame.pack(pady=20)

    # Tổng thu nhập
    thu = tk.Label(
        frame,
        text="TỔNG THU NHẬP\n0 VNĐ",
        font=("Arial", 16, "bold"),
        bg="#D1FAE5",
        fg="#047857",
        width=22,
        height=5
    )
    thu.grid(row=0, column=0, padx=10)

    # Tổng chi tiêu
    chi = tk.Label(
        frame,
        text="TỔNG CHI TIÊU\n0 VNĐ",
        font=("Arial", 16, "bold"),
        bg="#FEE2E2",
        fg="#B91C1C",
        width=22,
        height=5
    )
    chi.grid(row=0, column=1, padx=10)

    # Số dư
    du = tk.Label(
        root,
        text="SỐ DƯ HIỆN TẠI: 0 VNĐ",
        font=("Arial", 18, "bold"),
        bg="#DBEAFE",
        fg="#1D4ED8",
        width=40,
        height=2
    )
    du.pack(pady=20)

    # Các chức năng
    def thong_bao(chuc_nang):
        messagebox.showinfo(
            "Thông báo",
            "Bạn đã chọn " + chuc_nang
        )

    tk.Button(
        root,
        text="QUẢN LÝ THU NHẬP",
        font=("Arial", 13, "bold"),
        width=25,
        command=lambda: thong_bao("Quản lý thu nhập")
    ).pack(pady=8)

    tk.Button(
        root,
        text="QUẢN LÝ CHI TIÊU",
        font=("Arial", 13, "bold"),
        width=25,
        command=lambda: thong_bao("Quản lý chi tiêu")
    ).pack(pady=8)

    tk.Button(
        root,
        text="THỐNG KÊ THU CHI",
        font=("Arial", 13, "bold"),
        width=25,
        command=lambda: thong_bao("Thống kê thu chi")
    ).pack(pady=8)

    tk.Button(
        root,
        text="ĐĂNG XUẤT",
        font=("Arial", 12, "bold"),
        width=25,
        command=root.destroy
    ).pack(pady=15)

    root.mainloop()


# Chạy trang chủ
if __name__ == "__main__":
    trang_chu()
