def kiem_tra_doi_xung(ma_tran):
    so_hang = 0
    for _ in ma_tran:
        so_hang += 1
    if so_hang == 0:
        return True
    so_cot = 0
    for _ in ma_tran[0]:
        so_cot += 1
    if so_hang != so_cot:
        return False
    n = so_hang 
    for i in range(n):
        for j in range(i): 
            if ma_tran[i][j] != ma_tran[j][i]:
                return False 
    return True
ma_tran_A = [
    [1, 2, 3],
    [2, 4, 5],
    [3, 5, 6]
]
ma_tran_B = [
    [1, 2, 3],
    [2, 4, 9],
    [3, 5, 6]
]
def in_ket_qua(mt, ten):
    print(f"Ma trận {ten}:")
    for hang in mt:
        print(hang)
    if kiem_tra_doi_xung(mt):
        print("=> Kết luận: Là ma trận đối xứng.")
    else:
        print("=> Kết luận: KHÔNG phải ma trận đối xứng.")
    print("-" * 30)
in_ket_qua(ma_tran_A, "A")
in_ket_qua(ma_tran_B, "B")