print("KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI")
print("========================================\n")

# (1) Thiết kế kiến trúc & Luồng dữ liệu
# Định nghĩa 5 trường thông tin:
# 1. employee_id        (string)   - "Enter Employee ID (Ví dụ: DEV01):"
# 2. employee_name      (string)   - "Enter Full Name (Ví dụ: Nguyen Van A):"
# 3. current_salary     (float)    - "Enter current Salary in VND (Number > 0):"
# 4. performance_score  (float)    - "Enter Performance Score (1.0 to 5.0):"
# 5. experience_years   (int)      - "Enter Year of Experience (Integer >= 0):"
#
# Validation:
# - employee_id, employee_name: không được bỏ trống hoặc toàn khoảng trắng
# - current_salary: > 0
# - performance_score: từ 1.0 đến 5.0
# - experience_years: >= 0
#
# Luồng chương trình (Pseudocode):
# while True:
#   nhập employee_id, employee_name (check rỗng)
#   nhập current_salary (while salary <= 0 → nhập lại)
#   nhập performance_score (while score not in [1.0, 5.0] → nhập lại)
#   nhập experience_years (while < 0 → nhập lại)
#   in Hồ sơ điện tử + Log hệ thống
#   hỏi tiếp tục nhập nhân viên khác? (y/n)
#   nếu n → break

while True:
    print("[Nhập thông tin nhân viên]")

    # Nhập ID nhân viên
    employee_id = input("1. Enter Employee ID (Ví dụ: DEV01): ").strip()
    if not employee_id:
        print("[!] LỖI: Mã nhân viên không được bỏ trống!\n")
        continue

    # Nhập Họ tên
    employee_name = input("2. Enter Full Name (Ví dụ: Nguyen Van A): ").strip()
    if not employee_name:
        print("[!] LỖI: Họ và tên không được bỏ trống!\n")
        continue

    # Nhập Lương (validation > 0)
    while True:
        try:
            current_salary = float(input("3. Enter current Salary in VND (Number > 0): "))
            if current_salary <= 0:
                print("[!] LỖI: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")
                continue
            break
        except ValueError:
            print("[!] LỖI: Vui lòng nhập số hợp lệ!")

    # Nhập KPI Score (validation 1.0–5.0)
    while True:
        try:
            performance_score = float(input("4. Enter Performance Score (1.0 to 5.0): "))
            if performance_score < 1.0 or performance_score > 5.0:
                print("[!] LỖI: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!")
                continue
            break
        except ValueError:
            print("[!] LỖI: Vui lòng nhập số hợp lệ!")

    # Nhập số năm kinh nghiệm (validation >= 0)
    while True:
        try:
            experience_years = int(input("5. Enter Year of Experience (Integer >= 0): "))
            if experience_years < 0:
                print("[!] LỖI: Số năm kinh nghiệm không thể âm!")
                continue
            break
        except ValueError:
            print("[!] LỖI: Vui lòng nhập số nguyên hợp lệ!")

    # In Hồ sơ điện tử
    print("\n========================================")
    print("E-PROFILE CẬP NHẬT")
    print("========================================")
    print(f"- ID: {employee_id}")
    print(f"- Name: {employee_name}")
    print(f"- Salary: {current_salary} VND")
    print(f"- KPI Score: {performance_score} / 5.0")
    print(f"- Experience: {experience_years} years")
    print("========================================")

    # In Log hệ thống (tên biến + kiểu dữ liệu)
    print("IT SYSTEM LOG")
    print("========================================")
    print("employee_id        |", type(employee_id))
    print("employee_name      |", type(employee_name))
    print("current_salary     |", type(current_salary))
    print("performance_score  |", type(performance_score))
    print("experience_years   |", type(experience_years))
    print("========================================\n")

    # Hỏi tiếp tục nhập nhân viên khác?
    choice = input("Do you want to enter another employee? (y/n): ").strip().lower()
    if choice != "y":
        print("\nĐang tắt Kiosk... Tạm biệt!")
        break
