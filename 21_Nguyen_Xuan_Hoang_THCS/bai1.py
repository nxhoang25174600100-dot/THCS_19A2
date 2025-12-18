# Nhập chuỗi từ bàn phím
s = input("Nhập vào một chuỗi: ")

# Khởi tạo các biến đếm
chu_cai = 0
chu_so = 0
ky_tu_dac_biet = 0

# Duyệt qua từng ký tự trong chuỗi
for char in s:
    if char.isalpha():        # Kiểm tra nếu là chữ cái
        chu_cai += 1
    elif char.isdigit():      # Kiểm tra nếu là chữ số
        chu_so += 1
    elif not char.isspace():  # Kiểm tra nếu không phải khoảng trắng thì là ký tự đặc biệt
        ky_tu_dac_biet += 1

# Xuất kết quả
print("-" * 20)
print(f"Số lượng chữ cái: {chu_cai}")
print(f"Số lượng chữ số: {chu_so}")
print(f"Số lượng ký tự đặc biệt: {ky_tu_dac_biet}")