'''
            Input:
                Người dùng nhập số lượng phiếu đăng ký (kiểu số nguyên).
                Với mỗi phiếu, nhập một chuỗi dạng: Họ tên | Tên khóa học | Mã học viên | Email.

            Output:
                Nếu số lượng phiếu ≤ 0 → báo lỗi và kết thúc.
                Với mỗi phiếu:
                    Nếu dữ liệu không đủ 4 phần → báo lỗi, bỏ qua.
                    Nếu email không chứa @ → báo lỗi, bỏ qua.
                    Nếu mã học viên < 5 ký tự → báo lỗi, bỏ qua.
                    Nếu hợp lệ → chuẩn hóa và in báo cáo
        Giải pháp
            Dùng .split("|") để tách dữ liệu.
            Chuẩn hóa:
                Họ tên: .strip().title()
                Khóa học: .strip().title()
                Mã học viên: .strip().upper()
                Email: .strip().lower()
            Kiểm tra điều kiện hợp lệ theo edge cases.
            Tạo mã xác nhận: Mã học viên + "_" + Khóa học viết hoa, thay khoảng trắng bằng "-".
        
'''

# Triển khai code

num = int(input("Nhập số lượng phiếu đăng ký: "))

if num <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(num):
        raw_data = input(f"Nhập phiếu đăng ký {i+1}: ")

        parts = raw_data.split("|")

        # Kiểm tra đủ 4 phần
        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()
        student_code = parts[2].strip().upper()
        email = parts[3].strip().lower()

        # Kiểm tra 
        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirm_code = student_code + "_" + course_name.upper().replace(" ", "-")

        # In báo cáo
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", student_name)
        print("Khóa học:", course_name)
        print("Mã học viên:", student_code)
        print("Email:", email)
        print("Mã xác nhận:", confirm_code)