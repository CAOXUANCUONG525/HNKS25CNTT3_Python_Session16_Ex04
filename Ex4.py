"""
===================================================================================================
(1) PHÂN TÍCH THIẾT KẾ HÀM (TÀI LIỆU NGHIỆP VỤ)
---------------------------------------------------------------------------------------------------
Tên hàm: generate_age_report
- Input (Tham số): records (List[List[str]]): Danh sách thông tin bệnh nhân đã qua xử lý tách mảng.
- Output (Trả về): None (Chức năng chỉ in báo cáo thống kê trực tiếp ra màn hình Terminal).
- Mô tả luồng xử lý (Pseudocode):
  1. Khởi tạo 3 biến đếm cho 3 nhóm tuổi: tre_em = 0, truong_thanh = 0, nguoi_cao_tuoi = 0.
  2. Lấy năm hiện tại (2026). Duyệt qua từng bệnh nhân trong danh sách `records`.
  3. Ép kiểu chuỗi của Năm sinh (ở chỉ mục index số 2) sang kiểu số nguyên (int).
  4. Tính tuổi: tuoi = 2026 - nam_sinh.
  5. Dùng câu lệnh điều kiện rẽ nhánh (if-elif-else) để phân loại tuổi:
     - Nếu tuoi < 16: Tăng tre_em lên 1 đơn vị.
     - Nếu 16 <= tuoi <= 60: Tăng truong_thanh lên 1 đơn vị.
     - Nếu tuoi > 60: Tăng nguoi_cao_tuoi lên 1 đơn vị.
  6. In kết quả thống kê ra màn hình theo đúng chuẩn giao diện Terminal yêu cầu.
===================================================================================================
"""

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def split_raw_data(patient_records):
    data = []
    for patient in patient_records:
        data.append(patient.split("-"))
    return data

def display_records(records):
    list_id = [id[0] for id in records]
    list_name = [name[1] for name in records]
    list_year = [year[2] for year in records]
    list_disease = [disease[3] for disease in records]

    if not list_id:
        print("Khoa cấp cứu hiện đang trống! ")
    else:
        for index, (id, name, year, disease) in enumerate(zip(list_id, list_name, list_year, list_disease)):
            print(f"{index + 1}. [{id}] {name:<25} | Năm sinh: {year:<25} | Chẩn đoán: {disease}")
        print("-"*150)

def check_er(list_id, id):
    if id in list_id:
        return list_id.index(id)
    else:
        return -1
    
def admit_patient(patient_list, processed_data): 
    print("--- TIẾP NHẬN CA CẤP CỨU MỚI ---")
    list_id = [id[0] for id in processed_data]
    er_input = input("Nhập mã bệnh nhân: ").strip().upper()
    
    if er_input in list_id:
        index = check_er(list_id, er_input)
        print("Mã ca cấp cứu đã tồn tại!")
        print(patient_list[index])
        return
    else:
        name_input = input("Nhập tên bệnh nhân: ").strip()
        name_parts = name_input.split("-")
        name_cleaned = " ".join([parts.strip() for parts in name_parts])
        name_input = name_cleaned.title()
 
        while True:
            year_input = input("Nhập năm sinh: ").strip() 
            check_year = year_input.isdigit()
            if check_year:
                if int(year_input) < 1900 or int(year_input) > 2026:
                    print("Dữ liệu năm sinh không hợp lệ!, Vui lòng nhập lại.")
                else:
                    break
            else:
                print("Dữ liệu năm sinh không hợp lệ vui lòng nhập lại")

            
        diagnose = input("Nhập chẩn đoán: ").strip()
        diagnose_parts = diagnose.split("-")
        diagnose_cleaned = " ".join([diagnose.strip() for diagnose in diagnose_parts])
        diagnose = diagnose_cleaned.title()
        
        new_patient_info = [er_input, name_input, year_input, diagnose]
        new_patient_string = "-".join(new_patient_info)
        patient_list.append(new_patient_string)
        processed_data.append(new_patient_string.split("-"))
        print(f"Đã tiếp nhận bệnh nhân {er_input} thành công!")

def update_diagnosis(raw_data,records):
    list_id = [id[0] for id in records]
    list_name = [name[1] for name in records]
    list_diagnose = [diagnose[3] for diagnose in records]
    print("--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    print()
    find_input = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    index = check_er(list_id, find_input)
    if index == -1:
        print(f"Không tìm thấy mã bệnh nhân mang mã {find_input}")
    else:
        print(f'''
Tìm thấy bệnh nhân: {list_name[index]}
Chẩn đoán hiện tại: {list_diagnose[index]}
''')
        new_diagnose = input("Nhập chẩn đoán mới: ").strip()
        diagnose_parts = new_diagnose.split("-")
        handle_diagnose = " ".join(diagnose_parts)
        new_diagnose = handle_diagnose.title()

        raw_data[index]= f"{find_input}-{list_name[index]}-{records[index][2]}-{new_diagnose}"
        print()
        print("Cập nhật chẩn đoán thành công!")
        print("Dữ liệu mới được lưu:")
        print(f"{raw_data[index]}")

def generate_age_report(records):
    tre_em = 0
    truong_thanh = 0
    nguoi_cao_tuoi = 0
    current_year = 2026

    for patient in records:
        birth_year = int(patient[2])
        age = current_year - birth_year
        
        if age < 16:
            tre_em += 1
        elif age <= 60:
            truong_thanh += 1
        else:
            nguoi_cao_tuoi += 1

    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {nguoi_cao_tuoi} bệnh nhân")
    print("-" * 38)


data = split_raw_data(patient_records)
def main():
    global data
    while True:
        try:
            choice = int(input('''
===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình
================================================== 
Chọn chức năng (1-5):
'''))
            if choice <= 0 or choice > 5:
                print("Vui lòng chọn đúng menu có sẵn!")
                continue

            match choice:
                case 1:
                    data = split_raw_data(patient_records)
                    print("===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
                    display_records(data)
                case 2:
                    admit_patient(patient_records, data)
                case 3:
                    update_diagnosis(patient_records, data)
                case 4:
                    generate_age_report(data)
                case 5:
                    print("Cảm ơn bạn đã sử dụng hệ thống!")
                    break
            
        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu!")

main()