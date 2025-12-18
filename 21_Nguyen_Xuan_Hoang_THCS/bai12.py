def nhan_hai_ma_tran(A, B):
    rows_A = 0
    for _ in A: rows_A += 1
    cols_A = 0
    if rows_A > 0:
        for _ in A[0]: cols_A += 1
    rows_B = 0
    for _ in B: rows_B += 1
    cols_B = 0
    if rows_B > 0:
        for _ in B[0]: cols_B += 1
    if cols_A != rows_B:
        return "Lỗi: Số cột của ma trận A phải bằng số hàng của ma trận B!"
    C = []
    for i in range(rows_A):
        hang_moi = []
        for j in range(cols_B):
            hang_moi.append(0)
        C.append(hang_moi)
    for i in range(rows_A):         
        for j in range(cols_B):    
            tong_tich = 0
            for k in range(cols_A):  
                tong_tich += A[i][k] * B[k][j]
            C[i][j] = tong_tich
            
    return C
ma_tran_A = [
    [1, 2],
    [3, 4]
]
ma_tran_B = [
    [5, 6],
    [7, 8]
]
ket_qua = nhan_hai_ma_tran(ma_tran_A, ma_tran_B)
if isinstance(ket_qua, str):
    print(ket_qua)
else:
    print("Kết quả phép nhân ma trận A x B là:")
    for hang in ket_qua:
        print(hang)