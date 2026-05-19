import datetime

def danh_gia_benh_nhan():
    print("\n--- 1. HỆ THỐNG ĐÁNH GIÁ TÌNH TRẠNG BỆNH NHÂN ---")
    ten = input("Nhập tên bệnh nhân: ")
    nam_sinh = int(input("Nhập năm sinh: "))
    so_ngay_benh = int(input("Nhập số ngày bị bệnh: "))
    nhiet_do = float(input("Nhập nhiệt độ cơ thể (°C): "))
    chi_phi_kham = float(input("Nhập chi phí khám: "))

    nam_hien_tai = datetime.datetime.now().year

    # Kiểm tra dữ liệu hợp lệ
    if not ten.strip():
        print("Lỗi: Tên bệnh nhân không được để trống!")
    elif not (1900 <= nam_sinh <= nam_hien_tai):
        print("Lỗi: Năm sinh không hợp lệ!")
    elif so_ngay_benh < 0:
        print("Lỗi: Số ngày bị bệnh không hợp lệ!")
    elif not (30 <= nhiet_do <= 45):
        print("Lỗi: Nhiệt độ không hợp lệ!")
    elif chi_phi_kham <= 0:
        print("Lỗi: Chi phí khám không hợp lệ!")
    else:
        # Tính toán thông tin
        tuoi = nam_hien_tai - nam_sinh
        phu_phi = chi_phi_kham * 0.1
        tong_chi_phi = chi_phi_kham + phu_phi

        # Phân loại tình trạng sức khỏe
        if nhiet_do > 38 and so_ngay_benh > 3:
            tinh_trang = "Nguy hiểm"
        elif nhiet_do > 38:
            tinh_trang = "Sốt cao"
        elif nhiet_do > 37.5:
            tinh_trang = "Sốt nhẹ"
        else:
            tinh_trang = "Bình thường"

        # Đánh giá mức độ ưu tiên
        if tinh_trang == "Nguy hiểm":
            if tuoi > 60:
                muc_uu_tien = "Cấp cứu"
            else:
                muc_uu_tien = "Ưu tiên cao"
        else:
            muc_uu_tien = "Bình thường"

        # Đánh giá mức chi phí
        muc_chi_phi = "Cao" if tong_chi_phi > 500000 else "Thấp"

        # In kết quả
        print("\n--- KẾT QUẢ ĐÁNH GIÁ ---")
        print(f"Tên: {ten}")
        print(f"Tuổi: {tuoi}")
        print(f"Nhiệt độ: {nhiet_do} °C")
        print(f"Số ngày bệnh: {so_ngay_benh}")
        print()
        print(f"Tình trạng: {tinh_trang}")
        print(f"Mức độ ưu tiên: {muc_uu_tien}")
        print()
        print(f"Tổng chi phí: {tong_chi_phi} VND")
        print(f"Mức chi phí: {muc_chi_phi}")


def phan_loai_cap_cuu():
    print("\n--- 2. HỆ THỐNG PHÂN LOẠI CẤP CỨU (NHỊP TIM) ---")
    heart_rate = int(input("Nhập nhịp tim bệnh nhân (nhịp/phút): "))

    # Đã sửa lỗi logic: Sắp xếp điều kiện từ cao xuống thấp
    if heart_rate > 120:
        phan_loai = "Đỏ (RED) — Nguy kịch, cấp cứu ngay"
    elif heart_rate > 100:
        phan_loai = "Vàng (YELLOW) — Bất thường, cần theo dõi sát"
    elif heart_rate < 60:
        phan_loai = "Xanh dương (BLUE) — Nhịp tim chậm, cần kiểm tra thêm"
    else:
        phan_loai = "Xanh lá (GREEN) — Ổn định, chờ theo thứ tự"

    print(f"\n--- KẾT QUẢ PHÂN LOẠI ---")
    print(f"Nhịp tim: {heart_rate} bpm")
    print(f"Mức độ ưu tiên: {phan_loai}")


def kiem_tra_hien_mau():
    print("\n--- 3. BLOOD DONOR SCREENING SYSTEM ---")
    donor_age = int(input("Enter donor's age: "))
    donor_weight = float(input("Enter donor's weight (kg): "))

    # Đã sửa lỗi logic: Sử dụng 'and' thay vì 'or'
    if donor_age >= 18 and donor_weight >= 50:
        print("Result: ELIGIBLE. Please proceed to the blood donation room.")
    else:
        print("Result: NOT ELIGIBLE. Thank you for your interest.")


# --- CHƯƠNG TRÌNH CHÍNH (MAIN MENU) ---
while True:
    print("\n" + "="*50)
    print("   HỆ THỐNG QUẢN LÝ PHÒNG KHÁM ĐA KHOA   ")
    print("="*50)
    print("1. Đánh giá tình trạng bệnh nhân tổng hợp")
    print("2. Phân loại cấp cứu (Đo nhịp tim)")
    print("3. Kiểm tra điều kiện hiến máu (Kiosk)")
    print("0. Thoát chương trình")
    print("="*50)
    
    lua_chon = input("Nhập lựa chọn của bạn (0-3): ")
    
    if lua_chon == '1':
        danh_gia_benh_nhan()
    elif lua_chon == '2':
        phan_loai_cap_cuu()
    elif lua_chon == '3':
        kiem_tra_hien_mau()
    elif lua_chon == '0':
        print("Đang thoát chương trình... Chúc bạn một ngày tốt lành!")
        break
    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 0 đến 3.")