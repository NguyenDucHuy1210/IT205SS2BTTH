import sys
from datetime import datetime

# 1. Nhập thông tin bệnh nhân
name = input("Nhập tên bệnh nhân: ").strip()
try:
    birth_year = int(input("Nhập năm sinh: "))
    sick_days = int(input("Nhập số ngày bị bệnh: "))
    temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
    base_cost = float(input("Nhập chi phí khám: "))
except ValueError:
    print("Lỗi: Dữ liệu nhập vào sai định dạng số!")
    sys.exit()

# 2. Kiểm tra dữ liệu hợp lệ
current_year = datetime.now().year

if not name:
    print("Lỗi: Tên bệnh nhân không được để trống!")
    sys.exit()
if not (1900 <= birth_year <= current_year):
    print(f"Lỗi: Năm sinh phải nằm trong khoảng từ 1900 đến {current_year}!")
    sys.exit()
if sick_days < 0:
    print("Lỗi: Số ngày bị bệnh phải lớn hơn hoặc bằng 0!")
    sys.exit()
if not (30 <= temperature <= 45):
    print("Lỗi: Nhiệt độ cơ thể phải nằm trong khoảng từ 30°C đến 45°C!")
    sys.exit()
if base_cost <= 0:
    print("Lỗi: Chi phí khám phải lớn hơn 0!")
    sys.exit()

# 3. Tính toán thông tin
age = current_year - birth_year
surcharge = base_cost * 0.1
total_cost = base_cost + surcharge

# 4. Phân loại tình trạng sức khỏe
if temperature > 38 and sick_days > 3:
    health_status = "Nguy hiểm"
elif temperature > 38:
    health_status = "Sốt cao"
elif temperature > 37.5:
    health_status = "Sốt nhẹ"
else:
    health_status = "Bình thường"

# 5. Đánh giá mức độ ưu tiên (Nested If)
if health_status == "Nguy hiểm":
    if age > 60:
        priority = "Cấp cứu"
    else:
        priority = "Ưu tiên cao"
else:
    priority = "Bình thường"

# 6. Đánh giá mức chi phí (Toán tử 3 ngôi)
cost_level = "Cao" if total_cost > 500000 else "Thấp"

# 7. Hiển thị kết quả
print("\n" + "="*30)
print("KẾT QUẢ SÀNG LỌC BỆNH NHÂN")
print("="*30)
print(f"Tên bệnh nhân: {name}")
print(f"Tuổi: {age}")
print(f"Tình trạng sức khỏe: {health_status}")
print(f"Mức độ ưu tiên: {priority}")
print(f"Tổng chi phí: {total_cost:,.0f} VND ({cost_level})")
print("="*30)