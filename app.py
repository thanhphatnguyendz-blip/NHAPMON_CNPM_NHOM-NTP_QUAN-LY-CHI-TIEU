
from flask import (
    Flask, render_template, request,
    redirect, url_for, session, flash
)

import sqlite3
import hashlib
from pathlib import Path
from datetime import date

from database import (
    db_them_giao_dich,
    db_lay_giao_dich,
    db_thong_ke,
    db_lay_danh_muc,
    db_them_danh_muc,
    db_xoa_danh_muc,
    DANH_MUC_THU,
    DANH_MUC_CHI
)

app = Flask(__name__)
app.secret_key = "quan_ly_chi_tieu_ntp"

DATABASE = Path(__file__).with_name("users.db")


# ================= ĐĂNG NHẬP =================

def ma_hoa_mat_khau(password):
    return hashlib.sha256(password.encode()).hexdigest()


def kiem_tra_dang_nhap():
    return "username" in session


# ================= LẤY DANH MỤC =================

def lay_danh_muc_day_du(username, loai):
    mac_dinh = DANH_MUC_THU if loai == "Thu" else DANH_MUC_CHI
    danh_muc_da_luu = db_lay_danh_muc(username, loai)

    return list(dict.fromkeys(mac_dinh + danh_muc_da_luu))


# ================= TRANG ĐĂNG NHẬP =================

@app.route("/login", methods=["GET", "POST"])
def dang_nhap():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        try:
            cursor.execute("""
                SELECT id, fullname, username
                FROM users
                WHERE username = ? AND password = ?
            """, (username, ma_hoa_mat_khau(password)))

            user = cursor.fetchone()

        finally:
            conn.close()

        if user:
            session["username"] = user[2]
            session["fullname"] = user[1]

            return redirect(url_for("home"))

        flash("Tên đăng nhập hoặc mật khẩu không đúng!")

    return render_template("login.html")


# ================= ĐĂNG KÝ =================

@app.route("/register", methods=["GET", "POST"])
def dang_ky():
    if request.method == "POST":
        fullname = request.form.get("fullname", "").strip()
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not fullname or not username or not password or not confirm_password:
            flash("Vui lòng nhập đầy đủ thông tin!")
            return render_template("register.html")

        if password != confirm_password:
            flash("Mật khẩu nhập lại không khớp!")
            return render_template("register.html")

        if len(password) < 6:
            flash("Mật khẩu phải có ít nhất 6 ký tự!")
            return render_template("register.html")

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        try:
            cursor.execute("""
                INSERT INTO users (fullname, username, password)
                VALUES (?, ?, ?)
            """, (fullname, username, ma_hoa_mat_khau(password)))

            conn.commit()

            flash("Đăng ký thành công! Hãy đăng nhập.")
            return redirect(url_for("dang_nhap"))

        except sqlite3.IntegrityError:
            flash("Tên đăng nhập đã tồn tại!")

        finally:
            conn.close()

    return render_template("register.html")


# ================= TRANG CHỦ =================

@app.route("/")
def home():
    if not kiem_tra_dang_nhap():
        return redirect(url_for("dang_nhap"))

    username = session["username"]

    tong_thu, tong_chi, so_du = db_thong_ke(username)
    giao_dich = db_lay_giao_dich(username)

    return render_template(
        "dashboard.html",
        fullname=session.get("fullname", username),
        tong_thu=tong_thu,
        tong_chi=tong_chi,
        so_du=so_du,
        giao_dich=giao_dich
    )


# ================= THÊM GIAO DỊCH =================

@app.route("/giao-dich/<loai>", methods=["GET", "POST"])
def them_giao_dich(loai):
    if not kiem_tra_dang_nhap():
        return redirect(url_for("dang_nhap"))

    if loai not in ["Thu", "Chi"]:
        return redirect(url_for("home"))

    username = session["username"]

    if request.method == "POST":
        danh_muc = request.form.get("category", "").strip()
        so_tien = request.form.get("amount", "")
        ghi_chu = request.form.get("description", "").strip()
        ngay = request.form.get("date", "")

        try:
            so_tien = float(so_tien)

            if so_tien <= 0:
                raise ValueError

            danh_muc_hop_le = lay_danh_muc_day_du(username, loai)

            if not danh_muc or danh_muc not in danh_muc_hop_le or not ngay:
                flash("Danh mục hoặc ngày giao dịch không hợp lệ!")
                return redirect(url_for("them_giao_dich", loai=loai))

            if loai == "Chi":
                tong_thu, tong_chi, so_du = db_thong_ke(username)

                if so_tien > so_du:
                    flash("Số dư không đủ để thực hiện khoản chi!")
                    return redirect(url_for("them_giao_dich", loai=loai))

            db_them_giao_dich(
                username, loai, danh_muc,
                so_tien, ghi_chu, ngay
            )

            flash("Thêm giao dịch thành công!")
            return redirect(url_for("home"))

        except ValueError:
            flash("Số tiền không hợp lệ!")

        except Exception as e:
            flash("Không thể lưu giao dịch: " + str(e))

    danh_muc = lay_danh_muc_day_du(username, loai)

    return render_template(
        "giao_dich.html",
        loai=loai,
        danh_muc=danh_muc,
        ngay_hom_nay=date.today().isoformat()
    )


# ================= LỊCH SỬ GIAO DỊCH =================

@app.route("/lich-su")
def lich_su():
    if not kiem_tra_dang_nhap():
        return redirect(url_for("dang_nhap"))

    giao_dich = db_lay_giao_dich(session["username"])

    return render_template(
        "lich_su.html",
        giao_dich=giao_dich
    )


# ================= THỐNG KÊ =================

@app.route("/thong-ke")
def thong_ke():
    if not kiem_tra_dang_nhap():
        return redirect(url_for("dang_nhap"))

    username = session["username"]

    tong_thu, tong_chi, so_du = db_thong_ke(username)
    giao_dich = db_lay_giao_dich(username)

    return render_template(
        "thong_ke.html",
        tong_thu=tong_thu,
        tong_chi=tong_chi,
        so_du=so_du,
        giao_dich=giao_dich
    )


# ================= QUẢN LÝ DANH MỤC =================

@app.route("/danh-muc", methods=["GET", "POST"])
def quan_ly_danh_muc():
    if not kiem_tra_dang_nhap():
        return redirect(url_for("dang_nhap"))

    username = session["username"]

    if request.method == "POST":
        hanh_dong = request.form.get("action")
        loai = request.form.get("loai", "").strip()
        danh_muc = request.form.get("danh_muc", "").strip()

        if loai not in ["Thu", "Chi"]:
            flash("Loại danh mục không hợp lệ!")

        elif not danh_muc:
            flash("Vui lòng nhập tên danh mục!")

        elif hanh_dong == "them":
            if db_them_danh_muc(username, loai, danh_muc):
                flash("Thêm danh mục thành công!")
            else:
                flash("Danh mục này đã tồn tại!")

        elif hanh_dong == "xoa":
            if db_xoa_danh_muc(username, loai, danh_muc):
                flash("Xóa danh mục thành công!")
            else:
                flash("Không thể xóa danh mục mặc định hoặc danh mục không tồn tại!")

        return redirect(url_for("quan_ly_danh_muc"))

    danh_muc_thu = lay_danh_muc_day_du(username, "Thu")
    danh_muc_chi = lay_danh_muc_day_du(username, "Chi")

    return render_template(
        "danh_muc.html",
        danh_muc_thu=danh_muc_thu,
        danh_muc_chi=danh_muc_chi
    )


# ================= ĐĂNG XUẤT =================

@app.route("/logout")
def dang_xuat():
    session.clear()
    return redirect(url_for("dang_nhap"))


# ================= CHẠY WEBSITE =================

if __name__ == "__main__":
    app.run(debug=True)
