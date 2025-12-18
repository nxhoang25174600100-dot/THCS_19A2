def xoa_khoang_trang_thua(s):
    start = 0
    while start < len(s) and s[start] == " ":
        start += 1
    end = len(s) - 1
    while end >= 0 and s[end] == " ":
        end -= 1
    if start > end:
        return ""
    ket_qua = ""
    for i in range(start, end + 1):
        if s[i] != " ":
            ket_qua += s[i]
        else:
            if s[i-1] != " ":
                ket_qua += " "
                
    return ket_qua
chuoi_vao = "   xin  chao   cac     ban    !   "
chuoi_sach = xoa_khoang_trang_thua(chuoi_vao)

print("Chuỗi ban đầu: [" + chuoi_vao + "]")
print("Chuỗi sau khi xử lý: [" + chuoi_sach + "]")