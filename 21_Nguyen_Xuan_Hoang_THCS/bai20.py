def loc_dictionary(dict_goc, nguong):
    ket_qua = {}
    for key in dict_goc:
        gia_tri = dict_goc[key]
        if gia_tri > nguong:
            ket_qua[key] = gia_tri
    return ket_qua
kho_hang = {
    "Sách": 45,
    "Bút": 12,
    "Tai nghe": 150,
    "Chuột": 65,
    "Thước": 8
}
muc_gia_loc = 50
ket_qua_loc = loc_dictionary(kho_hang, muc_gia_loc)
print(f"Dữ liệu gốc: {kho_hang}")
print(f"Điều kiện: Giá trị > {muc_gia_loc}")
print("-" * 40)
print(f"Kết quả sau khi lọc: {ket_qua_loc}")