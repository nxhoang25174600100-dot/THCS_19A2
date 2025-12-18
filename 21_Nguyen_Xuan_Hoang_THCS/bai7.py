def tim_cac_cap_tong_bang_k(numbers, k):
    cac_cap = []
    n = 0
    for _ in numbers:
        n += 1
    for i in range(n):
        for j in range(i + 1, n):
            if numbers[i] + numbers[j] == k:
                cac_cap.append((numbers[i], numbers[j]))
    return cac_cap
ds_so = [1, 5, 7, -1, 5, 3, 2]
muc_tieu = 6
ket_qua = tim_cac_cap_tong_bang_k(ds_so, muc_tieu)
print(f"Danh sách: {ds_so}")
print(f"Giá trị mục tiêu: {muc_tieu}")
print("-" * 30)
if not ket_qua:
    print("Không tìm thấy cặp số nào.")
else:
    print("Các cặp số có tổng bằng", muc_tieu, "là:")
    for cap in ket_qua:
        print(cap)