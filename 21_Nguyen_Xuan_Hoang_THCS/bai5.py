def loai_bo_trung_lap(numbers):
    ket_qua = []
    for num in numbers:
        da_ton_tai = False
        for x in ket_qua:
            if x == num:
                da_ton_tai = True
                break 
        if not da_ton_tai:
            ket_qua.append(num)
    return ket_qua
ds_goc = [1, 3, 2, 1, 5, 3, 2, 10, 5]
ds_sach = loai_bo_trung_lap(ds_goc)

print("Danh sách gốc:", ds_goc)
print("Sau khi loại trùng:", ds_sach)