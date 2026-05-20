# Nhập thêm thư viện sys
import sys 

print("--- HỆ THỐNG KHỞI TẠO & PHÂN LUỒNG BỆNH ÁN SỐ ---")

# nhận dữ liệu từ bàn phím
raw_name = input("Nhập họ và tên bệnh nhân: ")
raw_age = input("Nhập tuổi của bệnh nhân: ")

# ép dl sang int bỏ khoảng trắnh
patient_name = raw_name.strip()
patient_age = int(raw_age)

# ktra dl rác hoặc lỗi 
if patient_name == "" or patient_age < 0 or patient_age > 150:
    print("\nLỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    # sử dụng sys để kết thúc chương trình lập tức và không in phiếu khám
    sys.exit()  

# xếp loại
if patient_age < 6:
    triage_result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
elif patient_age >= 80:
    triage_result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
else:
    triage_result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

# print
print("                       PHIẾU KHÁM BỆNH ĐIỆN TỬ")

print(f" Họ và tên bệnh nhân : {patient_name}")
print(f" Tuổi bệnh nhân      : {patient_age} tuổi")
print(f" Kết quả phân luồng  : {triage_result}")
