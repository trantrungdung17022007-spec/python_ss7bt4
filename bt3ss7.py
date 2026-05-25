
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

def normalize_employee(emp):
    fields = emp.split(";")

    emp_id = fields[0].strip().upper()
    name = fields[1].strip().title()
    phone = fields[2].strip()
    dept = fields[3].strip().upper()


    phone = phone.replace("-", "")
    if phone.isdigit():
        phone = "******" + phone[-4:]
    else:
        phone = "Invalid Format"

    return emp_id, name, phone, dept


def get_all_employees():
    employees = raw_data.split("|")
    result = []

    for emp in employees:
        emp = emp.strip()
        result.append(normalize_employee(emp))

    return result


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Chọn chức năng: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice == 1:
        print("\nDữ liệu gốc:")
        print(raw_data)

    elif choice == 2:
        print("\nBÁO CÁO NHÂN VIÊN:")
        print(f"{'ID':<10} {'Tên':<20} {'SĐT':<15} {'Phòng ban':<10}")

        employees = get_all_employees()
        for emp in employees:
            print(f"{emp[0]:<10} {emp[1]:<20} {emp[2]:<15} {emp[3]:<10}")

    elif choice == 3:
        search_id = input("Nhập mã nhân viên: ")
        search_id = search_id.strip().upper()

        employees = get_all_employees()
        found = False

        for emp in employees:
            if emp[0] == search_id:
                print("\nThông tin nhân viên:")
                print(f"ID: {emp[0]}")
                print(f"Tên: {emp[1]}")
                print(f"SĐT: {emp[2]}")
                print(f"Phòng ban: {emp[3]}")
                found = True
                break

        if not found:
            print("Không tìm thấy nhân viên")

    elif choice == 4:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")