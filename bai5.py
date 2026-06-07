from datetime import datetime

er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]

def find_patient_index(patient_list, er_id):
    er_id = er_id.strip().upper()

    for index, patient in enumerate(patient_list):
        if patient.startswith(er_id + "|"):
            return index
    return -1

def extract_vital_value(vital_string):
    return float(vital_string.split(":")[1])

def display_dashboard(patient_list):
    if len(patient_list) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return

    print("--- BẢNG THEO DÕI CA CẤP CỨU ------------------------------------")

    for i, patient in enumerate(patient_list, start=1):
        data = patient.split("|")
        hr = data[2].split(":")[1]
        temp = data[3].split(":")[1]

        print(f"{i}. [{data[0]}] {data[1]} | Nhịp tim: {hr} bpm | Nhiệt độ: {temp} °C")

    print("-----------------------------------------------------------------")

def input_hr():
    while True:
        hr = input("Nhập nhịp tim HR: ").strip()

        try:
            hr = float(hr)

            if hr > 0:
                return hr

        except:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")

def input_temp():
    while True:
        temp = input("Nhập nhiệt độ TEMP: ").strip()

        try:
            temp = float(temp)

            if temp >= 36.5:
                return temp

        except:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
def admit_patient(patient_list):
    print("--- TIẾP NHẬN CA CẤP CỨU MỚI ---")

    er_id = input("Nhập mã ER: ").strip().upper()

    if len(er_id) == 0:
        print("Mã ER không được để trống!")
        return

    if find_patient_index(patient_list, er_id) != -1:
        print("Mã ca cấp cứu đã tồn tại!")
        return

    patient_name = input("Nhập tên bệnh nhân: ").strip().title()

    if len(patient_name) == 0:
        print("Tên bệnh nhân không được để trống!")
        return

    hr = input_hr()
    temp = input_temp()

    patient = f"{er_id}|{patient_name}|HR:{int(hr) if hr.is_integer() else hr}|TEMP:{temp}"
    patient_list.append(patient)

    print("\nTiếp nhận ca cấp cứu mới thành công!")
    print(patient)

def update_vitals(patient_list):
    print("--- CẬP NHẬT LẠI SINH HIỆU ---")

    er_id = input("Nhập mã ER cần cập nhật: ").strip().upper()

    index = find_patient_index(patient_list, er_id)

    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    data = patient_list[index].split("|")

    print(f"Tìm thấy bệnh nhân: {data[1]}")
    print(f"Sinh hiệu hiện tại: {data[2]} | {data[3]}")
    print("Bạn muốn cập nhật:")
    print("1. Nhịp tim HR")
    print("2. Nhiệt độ TEMP")

    choice = input("Chọn loại sinh hiệu: ").strip()

    if choice == "1":
        while True:
            value = input("Nhập nhịp tim mới: ").strip()

            try:
                value = float(value)

                if value > 0:
                    data[2] = f"HR:{int(value) if value.is_integer() else value}"
                    patient_list[index] = "|".join(data)
                    print("\nCập nhật nhịp tim thành công!")
                    break

            except:
                print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")

    elif choice == "2":
        while True:
            value = input("Nhập nhiệt độ mới: ").strip()

            try:
                value = float(value)

                if value >= 36.5:
                    data[3] = f"TEMP:{value}"
                    patient_list[index] = "|".join(data)
                    print("\nCập nhật nhiệt độ thành công!")
                    break
            except:
                print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")

def trigger_red_alert(patient_list):
    if len(patient_list) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return

    danger_list = []

    for patient in patient_list:
        data = patient.split("|")

        hr = extract_vital_value(data[2])
        temp = extract_vital_value(data[3])

        if hr > 100 or temp >= 39.0:
            danger_list.append(patient)

    if len(danger_list) == 0:
        print("--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
        return

    print("!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")

    for i, patient in enumerate(danger_list, start=1):
        data = patient.split("|")
        hr = data[2].split(":")[1]
        temp = data[3].split(":")[1]

        print(f"{i}. [{data[0]}] {data[1]} | HR: {hr} bpm | TEMP: {temp} °C | CẦN XỬ LÝ KHẨN CẤP")

    print("-----------------------------------------------------")
    print(f"Tổng số ca nguy kịch: {len(danger_list)}")

def discharge_patient(patient_list):
    print("--- XUẤT VIỆN / CHUYỂN KHOA ---")

    er_id = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()

    if len(er_id) == 0:
        print("Mã ER không được để trống!")
        return

    index = find_patient_index(patient_list, er_id)

    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    patient_name = patient_list[index].split("|")[1]

    patient_list.pop(index)

    print(f"Đã chuyển khoa thành công cho bệnh nhân {patient_name}!")

def show_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====")
    print("1. Bảng theo dõi bệnh nhân")
    print("2. Tiếp nhận ca cấp cứu mới")
    print("3. Cập nhật lại sinh hiệu")
    print("4. BÁO ĐỘNG ĐỎ Lọc bệnh nhân nguy kịch")
    print("5. Xuất viện / Chuyển khoa")
    print("6. Thoát chương trình")
    print("=================================================")

def main():
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ")
        match choice:
            case "1":
                display_dashboard(er_patients)
            case "2":
                admit_patient(er_patients)
            case "3":
                update_vitals(er_patients)
            case "4":
                trigger_red_alert(er_patients)
            case "5":
                discharge_patient(er_patients)
            case "6":
                print("Kết thúc ca trực. Chúc một ngày tốt lành!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
main()