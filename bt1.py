# Phân tích lỗi – Trace code & giải thích
# Trong đoạn code hiện tại:
# for employee_number in range(1, 4):

#     # Khởi tạo chiếc hộp đựng tổng tiền
#     total_budget = 0

# Lỗi logic kinh điển: Biến total_budget được khởi tạo lại bằng 0 bên trong vòng lặp.
# Nghĩa là mỗi lần xử lý một nhân viên, chương trình lại tạo một “chiếc hộp mới” rỗng, rồi cộng lương vào đó.
# Kết quả: sau vòng lặp, chỉ còn giá trị của lần nhập cuối cùng (nhân viên số 3).

# Luồng thực thi:
# Lặp 1: total_budget = 0 -> total_budget = 0 + 5000000 -> 5000000
# Lặp 2: total_budget = 0 -> total_budget = 0 + 4000000 -> 4000000
# Lặp 3: total_budget = 0 -> total_budget = 0 + 6000000 -> 6000000

# Sau vòng lặp: in ra 6000000 (chỉ giữ giá trị cuối).
# Đây chính là lỗi “khởi tạo biến tích lũy bên trong vòng lặp” – một sai lầm rất phổ biến với người mới học.

# code lại:
print(" -- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG -- ")

# Khởi tạo chiếc hộp dựng tổng tiền
total_budget = 0
# Vòng Lặp chạy 3 Lần dể nhập Lương cho 3 nhân viên
for employee_number in range(1, 4):

    print("Đang xử lý nhân viên số", employee_number)
    # Nhập mức lương
    salary = int(input(" Nhập mức lương (VNĐ): "))

    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print ("- KẾT QUA: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")