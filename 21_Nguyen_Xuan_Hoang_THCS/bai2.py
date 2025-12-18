van_ban = input("Nhập vào một chuỗi: ")
n = int(input("Nhập giá trị n: "))
danh_sach_ket_qua = []
tu_hien_tai = ""
do_dai_tu = 0
van_ban_xu_ly = van_ban + " "

for ky_tu in van_ban_xu_ly:
    if ky_tu != " ":
        tu_hien_tai += ky_tu
        do_dai_tu += 1
    else:
        if do_dai_tu > n:
            danh_sach_ket_qua.append(tu_hien_tai)
        tu_hien_tai = ""
        do_dai_tu = 0
print("Các từ có độ dài lớn hơn", n, "là:")
for tu in danh_sach_ket_qua:
    print(tu)