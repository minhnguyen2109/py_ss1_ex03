"""
    Phân tích và thiết kế giải pháp:
        Input:
            Họ tên bệnh nhân: kiểu dữ liệu str
            Mã bệnh án: kiểu dữ liệu str
            Khoa/phòng khám: kiểu dữ liệu str
        Output:
            Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]

        Đề xuất giải pháp:
            Sử dụng hàm input() để nhận dữ liệu từ bàn phím
            Lưu trữ vào ba biến riêng (dạng str)
            Dùng print() với f-string để ghép chuỗi theo đúng mẫu
            Không cần ép kiểu vì tất cả đều là chuỗi
        
        Thiết kế thuật toán:
            In tiêu đề "--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---"
            Nhập họ tên: ten = input("Nhập họ tên bệnh nhân: ")
            Nhập mã bệnh án: ma_ba = input("Nhập mã bệnh án: ")
            Nhập khoa/phòng: khoa = input("Nhập khoa/phòng khám chỉ định: ")
            In tiêu đề "--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---"
            In nội dung theo định dạng:
                f"Bệnh nhân: {ten} - Mã BA: {ma_ba} - Chuyển tới: {khoa}"
           
"""
#Code:
print("--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---")
ten = input("Nhập họ tên bệnh nhân: ")
ma_ba = input("Nhập mã bệnh án (VD: BN1024): ")
khoa = input("Nhập khoa/phòng khám chỉ định: ")

print("\n--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
print(f"Bệnh nhân: {ten} - Mã BA: {ma_ba} - Chuyển tới: {khoa}")