
# (1) Phân tích & Đề xuất giải pháp
# Input/Output:

# Input (dữ liệu đầu vào):
# age (int) – tuổi bệnh nhân
# blood_pressure (int) – huyết áp tâm thu (mmHg)
# blood_sugar (int) – đường huyết (mg/dL)

# Output (dữ liệu đầu ra):
# Nếu dữ liệu âm hoặc không hợp lệ -> "Dữ liệu nhập vào không hợp lệ"
# Nếu hợp lệ:
# Nếu thỏa mãn tất cả điều kiện (age < 75, 90 ≤ blood_pressure ≤ 140, blood_sugar < 150) → "ĐỦ ĐIỀU KIỆN PHẪU THUẬT"
# Ngược lại -> "TỪ CHỐI PHẪU THUẬT"

# Giải pháp 1 – Flat Logic (gộp điều kiện):
# if age < 75 and 90 <= blood_pressure <= 140 and blood_sugar < 150:
#     print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
# else:
#     print("TỪ CHỐI PHẪU THUẬT")

# Giải pháp 2 – Nested If (điều kiện lồng nhau):
# print("Hệ thống sàng lọc tiền phẫu thuật")
# age = int(input("Nhập tuổi bệnh nhân: "))
# blood_pressure = int(input("Nhập huyết áp tâm thu: "))
# blood_sugar = int(input("Nhập lượng đường huyết: "))
# if age < 0 or blood_pressure < 0 or blood_sugar < 0:
#     print("Không được phép âm")
# else:
#     if age < 75:
#         if 90 <= blood_pressure <= 140:
#             if blood_sugar < 150:
#                 print("Đủ điều kiện phẫu thuật")
#             else:
#                 print("Từ chối phẫu thuật")
#                 print("Không đủ điều kiện phẫu thuật do huyết áp trên 150")
#         else:
#             print("Từ chối phẫu thuật")
#             print("Huyết áp nằm ngoài 90 đến 140")
#     else:
#         print("Từ chối phẫu thuật")
#         print("Bệnh nhân vượt quá 75 tuổi")

# Chốt lựa chọn 2:  
# Nested If phù hợp hơn trong môi trường y khoa, vì thông báo chi tiết giúp nhân viên y tế hiểu rõ nguyên nhân từ chối 

# Triển khai code Python
print("Hệ thống sàng lọc tiền phẫu thuật")
age = int(input("Nhập tuổi bệnh nhân: "))
blood_pressure = int(input("Nhập huyết áp tâm thu: "))
blood_sugar = int(input("Nhập lượng đường huyết: "))
if age < 0 or blood_pressure < 0 or blood_sugar < 0:
    print("Không được phép âm")
else:
    if age < 75:
        if 90 <= blood_pressure <= 140:
            if blood_sugar < 150:
                print("Đủ điều kiện phẫu thuật")
            else:
                print("Từ chối phẫu thuật")
                print("Không đủ điều kiện phẫu thuật do huyết áp trên 150")
        else:
            print("Từ chối phẫu thuật")
            print("Huyết áp nằm ngoài 90 đến 140")
    else:
        print("Từ chối phẫu thuật")
        print("Bệnh nhân vượt quá 75 tuổi")

