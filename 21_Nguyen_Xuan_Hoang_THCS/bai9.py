def tong_duong_cheo_phu(ma_tran):
    n = 0
    for _ in ma_tran:
        n += 1
    tong = 0
    for i in range(n):
        j = (n - 1) - i
        tong += ma_tran[i][j]
    return tong
ma_tran_vuong = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
ket_qua = tong_duong_cheo_phu(ma_tran_vuong)
print("Ma trận:")
for hang in ma_tran_vuong:
    print(hang)
print("-" * 20)
print(f"Tổng các phần tử trên đường chéo phụ là: {ket_qua}")