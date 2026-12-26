
# ================= THÊM GIAO DỊCH =================

def mo_form_giao_dich(loai):
    global tong_du

    # Kiểm tra loại giao dịch
    if loai not in ("Thu", "Chi"):
        messagebox.showerror("Lỗi", "Loại giao dịch không hợp lệ!")
        return

    # Kiểm tra cửa sổ chính
    if "window" not in globals() or window is None:
        messagebox.showerror("Lỗi", "Không tìm thấy cửa sổ chính!")
        return

    # ================= TẠO CỬA SỔ =================

    popup = tk.Toplevel(window)
    popup.title("Thêm khoản " + loai)
    popup.geometry("420x450")
    popup.configure(bg="white")
    popup.resizable(False, False)
    popup.transient(window)

    popup.update_idletasks()

    x = window.winfo_rootx() + (window.winfo_width() - 420) // 2
    y = window.winfo_rooty() + (window.winfo_height() - 450) // 2
    popup.geometry(f"+{max(0, x)}+{max(0, y)}")

    mau_chu = "#16A34A" if loai == "Thu" else "#DC2626"

    # Lấy số dư mới nhất nhưng không để lỗi làm mất cửa sổ
    try:
        ket_qua = cap_nhat_thong_ke()
        if ket_qua is not None:
            tong_du = float(ket_qua[2])
    except Exception as e:
        print("Lỗi cập nhật thống kê:", e)

    # ================= TIÊU ĐỀ =================

    tk.Label(
        popup,
        text="THÊM KHOẢN " + loai.upper(),
        font=("Arial", 18, "bold"),
        bg="white",
        fg=mau_chu
    ).pack(pady=18)

    # ================= SỐ TIỀN =================

    tk.Label(
        popup,
        text="Nhập số tiền (VNĐ):",
        font=("Arial", 11),
        bg="white"
    ).pack()

    entry_tien = tk.Entry(
        popup,
        font=("Arial", 13),
        justify="center",
        width=30,
        relief="solid",
        bd=1
    )
    entry_tien.pack(pady=10, ipady=4)

    # ================= DANH MỤC =================

    tk.Label(
        popup,
        text="Danh mục:",
        font=("Arial", 11),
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

    combo_danh_muc = ttk.Combobox(
        popup,
        values=danh_sach,
        font=("Arial", 11),
        state="readonly",
        width=27
    )
    combo_danh_muc.set("Khác")
    combo_danh_muc.pack(pady=10)

    # ================= GHI CHÚ =================

    tk.Label(
        popup,
        text="Ghi chú:",
        font=("Arial", 11),
        bg="white"
    ).pack()

    entry_ghi_chu = tk.Entry(
        popup,
        font=("Arial", 12),
        width=30,
        relief="solid",
        bd=1
    )
    entry_ghi_chu.pack(pady=10, ipady=4)

    # ================= LƯU GIAO DỊCH =================

    def luu_giao_dich():
        global tong_du

        tien = entry_tien.get().strip()

        if not tien:
            messagebox.showwarning(
                "Thông báo",
                "Vui lòng nhập số tiền!",
                parent=popup
            )
            entry_tien.focus_set()
            return

        # Chỉ nhận số và dấu phân cách
        if not tien.replace(".", "").replace(",", "").isdigit():
            messagebox.showerror(
                "Lỗi",
                "Số tiền không hợp lệ!",
                parent=popup
            )
            entry_tien.focus_set()
            return

        so_tien = int(tien.replace(".", "").replace(",", ""))

        if so_tien <= 0:
            messagebox.showwarning(
                "Thông báo",
                "Số tiền phải lớn hơn 0!",
                parent=popup
            )
            return

        danh_muc = combo_danh_muc.get()
        ghi_chu = entry_ghi_chu.get().strip()

        if not danh_muc:
            messagebox.showwarning(
                "Thông báo",
                "Vui lòng chọn danh mục!",
                parent=popup
            )
            return

        # Kiểm tra số dư mới nhất trước khi chi
        try:
            ket_qua = cap_nhat_thong_ke()
            if ket_qua is not None:
                tong_du = float(ket_qua[2])
        except Exception as e:
            messagebox.showerror(
                "Lỗi",
                f"Không thể kiểm tra số dư:\n{e}",
                parent=popup
            )
            return

        if loai == "Chi" and so_tien > tong_du:
            messagebox.showwarning(
                "Không đủ số dư",
                f"Số dư hiện tại: {tong_du:,.0f} VNĐ\n"
                f"Số tiền cần chi: {so_tien:,.0f} VNĐ",
                parent=popup
            )
            return

        # Kiểm tra tài khoản
        if "username" not in globals() or not username:
            messagebox.showerror(
                "Lỗi",
                "Không tìm thấy tài khoản đang đăng nhập!",
                parent=popup
            )
            return

        # Lưu giao dịch
        try:
            db_them_giao_dich(
                username,
                loai,
                danh_muc,
                so_tien,
                ghi_chu,
                date.today().isoformat()
            )

            # Cập nhật giao diện thống kê
            ket_qua_moi = cap_nhat_thong_ke()

            if ket_qua_moi is not None:
                tong_du = float(ket_qua_moi[2])

            messagebox.showinfo(
                "Thành công",
                "Lưu giao dịch thành công!",
                parent=popup
            )

            popup.destroy()

        except Exception as e:
            messagebox.showerror(
                "Lỗi",
                f"Không thể lưu giao dịch:\n{e}",
                parent=popup
            )

    # ================= KHUNG NÚT =================

    frame_nut = tk.Frame(popup, bg="white")
    frame_nut.pack(pady=22)

    tk.Button(
        frame_nut,
        text="LƯU GIAO DỊCH",
        font=("Arial", 10, "bold"),
        bg="#2563EB",
        fg="white",
        activebackground="#1D4ED8",
        activeforeground="white",
        width=17,
        height=2,
        cursor="hand2",
        command=luu_giao_dich
    ).pack(side="left", padx=5)

    tk.Button(
        frame_nut,
        text="HỦY",
        font=("Arial", 10, "bold"),
        bg="#DC2626",
        fg="white",
        activebackground="#B91C1C",
        activeforeground="white",
        width=10,
        height=2,
        cursor="hand2",
        command=popup.destroy
    ).pack(side="left", padx=5)

    popup.bind("<Return>", lambda event: luu_giao_dich())

    # Đưa cửa sổ lên trước
    popup.lift()
    popup.focus_force()
    popup.grab_set()

    entry_tien.focus_set()
