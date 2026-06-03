grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades():
    print('\n--- BẢNG ĐIỂM HỌC SINH ---')
    print(f'{'MÃ SV':<10} | {'Tên Học Sinh':<20} | {'Điểm Toán':<20} | {'Điểm Anh':<20} | {'ĐTB':<20}')
    print('-'*90)
    for value in grade_book:
        avg_score = (value["info"][0] + value["info"][1]) / len(value["info"])
        print(f"{value["id"]:<10} | {value["name"]:<20} | {value["info"][0]:<20} | {value["info"][1]:<20} | {avg_score}")
    print('-'*90)

def add_student():
    while True:
        new_student_id = input("Nhập mã học sinh mới: ").strip().upper()
        found = False
        for student in grade_book:
            if new_student_id == student["id"]:
                found = True
                print(f"Lỗi: Mã học sinh {new_student_id} đã tồn tại! Vui lòng nhập mã khác.")
                break
        
        if found == False:
            break
    
    new_student_name = input("Nhập tên học sinh: ").strip()
    new_math_score = float(input("Nhập điểm Toán: "))
    new_english_score = float(input("Nhập điểm Anh: "))

    grade_book.append({
        "id": new_student_id, 
        "name": new_student_name, 
        "info": (new_math_score, new_english_score)
    })
    print(f"Thành công: Đã thêm học sinh {new_student_id} vào hệ thống!")
    
def update_student():
    while True:
        update_score = input("Nhập mã cần cập nhật điểm: ").strip().upper()
        flag = None 
        
        for i in grade_book:
            if i["id"] == update_score:
                flag = i
                break
                
        if flag is None:
            print("Yêu cầu nhập lại mã: ")
            continue 
        else:
            math_new = float(input("Nhập điểm toán mới: "))
            eng_new = float(input("Nhập điểm tiếng anh mới: "))
            flag["info"] = (math_new, eng_new)
            print(f"ĐÃ CẬP NHẬT THÀNH CÔNG SV {update_score}")
            break

def delete_student():
    delete_id = input("Nhập mã cần xóa: ").strip().upper()
    flag = 1
    
    for i in grade_book:
        if i["id"] == delete_id:
            flag = 0
            grade_book.remove(i)
            print("Thông báo thành công")
            break
            
    if flag == 1:
        print("Mã không tồn tại")

if __name__ == '__main__':
    while True:
        print("""
        === HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
        1. Xem bảng điểm học sinh
        2. Thêm hồ sơ học sinh mới
        3. Cập nhật điểm số
        4. Xóa hồ sơ học sinh
        5. Thoát chương trình
        ================================
        Chọn chức năng (1-5):
        """)

        choice = int(input("nhập lựa chọn từ 1 đến 5: "))

        match choice: 
            case 5:
                print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case 1:
                display_grades()
            case 2:
                add_student()
            case 3:
                update_student()
            case 4:
                delete_student()
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")