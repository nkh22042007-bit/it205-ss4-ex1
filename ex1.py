def tinh_tien_hoa_don():
    print("--- CHƯƠNG TRÌNH QUẢN LÝ HÓA ĐƠN RIKKEI STORE ---")
    
    # Chức năng 1: Cho phép thu ngân nhập vào tổng số tiền ban đầu (số nguyên)
    try:
        tong_tien_ban_dau = int(input("Nhập tổng tiền hóa đơn ban đầu: "))
        
        # Kiểm tra nếu số tiền nhập vào là số âm
        if tong_tien_ban_dau < 0:
            print("Số tiền không hợp lệ. Vui lòng chạy lại và nhập số lớn hơn hoặc bằng 0.")
            return
            
    except ValueError:
        print("Lỗi: Vui lòng chỉ nhập số nguyên (không chứa chữ cái hay ký tự đặc biệt).")
        return

    # Chức năng 2: Áp dụng các kiến thức đã học để tính số tiền giảm giá
    # - Nếu hóa đơn từ 500,000 VND trở lên: Giảm 10%
    # - Nếu hóa đơn dưới 500,000 VND: Giảm 0%
    if tong_tien_ban_dau >= 500000:
        tiem_giam_gia = int(tong_tien_ban_dau * 0.1)  # Giảm 10%
    else:
        tiem_giam_gia = 0  # Giảm 0%

    # Chức năng 3: Tính toán số tiền thực tế khách phải trả
    tong_tien_phai_tra = tong_tien_ban_dau - tiem_giam_gia

    # In kết quả ra màn hình theo đúng định dạng mẫu
    print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
    print(f"Số tiền được giảm giá: {tiem_giam_gia} VND")
    print(f"Tổng tiền khách phải trả: {tong_tien_phai_tra} VND")

# Chạy chương trình
if __name__ == "__main__":
    tinh_tien_hoa_don()