"""
Hàm 1: display_grades(records)
Input:records: danh sách sinh viên (list các dictionary).
Output:Không trả về giá trị (None).
    Hiển thị bảng điểm và học lực của sinh viên.
Pseudocode:
    Nếu danh sách rỗng
        Thông báo chưa có dữ liệu
    Ngược lại
        Duyệt từng sinh viên
        Tính điểm trung bình
        Xác định học lực
        In thông tin sinh viên
Hàm 2: update_student_score(records)
Input: records: danh sách sinh viên
Output: Không trả về giá trị (None).
    Cập nhật điểm của sinh viên.
Pseudocode:
    Nhập mã sinh viên
    Chuẩn hóa mã
    Tìm sinh viên:
        Nếu không tìm thấy
            Thông báo lỗi
        Ngược lại
            Chọn môn học cần cập nhật
            Nhập điểm mới
            Kiểm tra điểm hợp lệ
            Cập nhật điểm
            Thông báo thành công
Hàm 3: generate_report(records)
Input:records: danh sách sinh viên
Output: Không trả về giá trị (None).
    Hiển thị báo cáo thống kê
Pseudocode:
    Nếu danh sách rỗng
        Thông báo chưa có dữ liệu
    Đếm số sinh viên đỗ
    Đếm số sinh viên trượt

    Tính tỷ lệ %:
        In kết quả
Hàm 4: find_valedictorian(records)
Input:records: danh sách sinh viên
Output : Không trả về giá trị (None)
    Hiển thị thông tin thủ khoa
Pseudocode:
    Nếu danh sách rỗng
        Thông báo chưa có dữ liệu

    Giả sử sinh viên đầu tiên là thủ khoa
    Duyệt các sinh viên còn lại
        Nếu điểm trung bình lớn hơn
            Cập nhật thủ khoa
    In thông tin thủ khoa

"""

student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


def display_grades(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")
    count = 1
    for student in records:
        average = (student["math"] + student["physics"] + student["chemistry"]) / 3

        if average >= 8:
            rank = "Giỏi"
        elif average >= 6.5:
            rank = "Khá"
        elif average >= 5:
            rank = "Trung bình"
        else:
            rank = "Yếu"

        print(
            str(count) +
            ". [" + student["student_id"] + "] " +
            student["name"] +
            " | Toán: " + str(student["math"]) +
            " | Lý: " + str(student["physics"]) +
            " | Hóa: " + str(student["chemistry"]) +
            " | ĐTB: " + format(average, ".2f") +
            " - " + rank
        )

        count += 1


def update_student_score(records):
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    index = -1
    for i in range(len(records)):
        if records[i]["student_id"] == student_id:
            index = i
            break
    if index == -1:
        print("Không tìm thấy sinh viên mang mã", student_id,"trong hệ thống!")
    else:
        print("1. Toán")
        print("2. Lý")
        print("3. Hóa")

        choice = input("Chọn môn học (1-3): ")
        score = float(input("Nhập điểm mới: "))

        while score < 0 or score > 10:
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
            score = float(input("Nhập lại điểm mới: "))

        if choice == "1":
            records[index]["math"] = score

        elif choice == "2":
            records[index]["physics"] = score

        elif choice == "3":
            records[index]["chemistry"] = score

        print("Cập nhật điểm thành công!")


def generate_report(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    passed = 0
    failed = 0
    for student in records:
        average = (student["math"] + student["physics"] + student["chemistry"]) / 3

        if average >= 5:
            passed += 1
        else:
            failed += 1

    total = len(records)

    print("\n--- BÁO CÁO HỌC VỤ ---")
    print("Tổng số sinh viên:", total)
    print(
        "Số lượng qua môn:",
        passed,
        "sinh viên (Chiếm",
        format(passed * 100 / total, ".2f"),
        "%)"
    )
    print(
        "Số lượng trượt:",
        failed,
        "sinh viên (Chiếm",
        format(failed * 100 / total, ".2f"),
        "%)"
    )
    print("----------------------")


def find_valedictorian(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    top_student = records[0]

    top_average = (records[0]["math"] +records[0]["physics"] +records[0]["chemistry"]) / 3

    for student in records:

        average = (student["math"] +student["physics"] +student["chemistry"]) / 3

        if average > top_average:
            top_average = average
            top_student = student

    print("\n--- VINH DANH THỦ KHOA ---")
    print(
        "Sinh viên:",
        top_student["name"],
        "(Mã:",
        top_student["student_id"] + ")")
    
    print("Điểm Trung Bình:",format(top_average, ".2f"))

    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")


while True:

    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        display_grades(student_records)

    elif choice == "2":
        update_student_score(student_records)

    elif choice == "3":
        generate_report(student_records)

    elif choice == "4":
        find_valedictorian(student_records)

    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break

    else:
        print("Lựa chọn không hợp lệ!")
