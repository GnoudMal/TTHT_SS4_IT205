# 1. Nhập thông tin bệnh nhân
# Người dùng nhập các thông tin:

# Tên bệnh nhân
# Năm sinh
# Số ngày bị bệnh
# Nhiệt độ cơ thể (°C)
# Chi phí khám

current_year = 2026

name = input("-> Nhập tên bệnh nhân:").strip()
input_year = input("->Nhập vào năm sinh:")
input_sick_day = input("-> Nhập số ngày bị bệnh:")
input_body_temp = input("-> Nhập nhiệt độ cơ thể (°C): ")
input_price = input("Nhập chi phí khám: ")

#  yc 2
if(name == ""):
    print("Ten không được để trống")

if(input_year == ""):
    print("không được để rỗng trường năm sinh")
else:
    birth_year = int(input_year)
    if(birth_year < 1900 or birth_year > 2026):
        print("năm sinh không hợp lệ")

if(input_sick_day == ""):
    print("không được để rỗng trường ngày bị bệnh")
else:
    sick_day = int(input_sick_day)
    if(sick_day < 0):
        print("số ngày không hợp lệ")
    

if(input_body_temp == ""):
    print("không được để rỗng nhiệt độ cơ thể")
else:
    body_temp = float(input_body_temp)
    if(body_temp < 36.5 or body_temp > 40 ):
        print("Nhiệt độ cơ thể không hợp !!")


if(input_price == ""):
    print("không được để rỗng giá tiêng")
else:
    price = float(input_price)
    if(price < 0):
        print("Chi phí khám không hợp lệ (price < 0) !!")

# yc 3
age = current_year - birth_year # tuổi

# Tính phụ phí = 10% chi phí khám
# Tính tổng chi phí = chi phí khám + phụ phí
total_price = price * 1.1

# yc 4

if(body_temp > 38 ):
    status = "Sốt cao"
    if(sick_day > 3):
        status = "Nguy Hiểm"
elif (body_temp > 37.5):
    status = "Sốt nhẹ"
else:
    status = "bình thường"

# yc 5

if(status == "Nguy Hiểm"):
    if(age > 60):
        status2 = "Cấp Cứu"
    else:
        status2 = "Ưu tiên cao"
else:
    status2 = "Bình Thường"

# yc 6
review = "Cao" if total_price > 500000 else "Thấp"

print("-" * 50)
print(" "* 22 + "Kết Quả" + " "*22)
print("-" * 50)
print(f"Tên: {name}")
print(f"Tuổi: {age}")
print(f"nhiệt độ: {body_temp}")
print(f"số ngày bệnh: {sick_day}")
print("\n")
print(f"Tình trạng: {status}")
print(f"Mức độ ưu tiên: {status2}")
print("\n")
print(f"Tổng chi phí: {total_price}")
print(f"Mức chi phí: {review}")



