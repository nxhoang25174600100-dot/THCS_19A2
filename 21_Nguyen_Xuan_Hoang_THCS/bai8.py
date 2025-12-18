def dich_chuyen_phai(numbers, k):
    n = 0
    for _ in numbers:
        n += 1
    if n == 0 or k == 0:
        return numbers
    k = k % n
    ket_qua = [None] * n
    for i in range(n):
        vi_tri_moi = (i + k) % n
        ket_qua[vi_tri_moi] = numbers[i]
    return ket_qua
ds_goc = [1, 2, 3, 4, 5]
k_nhap = int(input("Nhập số vị trí cần dịch sang phải: "))

ds_moi = dich_chuyen_phai(ds_goc, k_nhap)

print(f"Danh sách gốc: {ds_goc}")
print(f"Dịch phải {k_nhap} vị trí: {ds_moi}")