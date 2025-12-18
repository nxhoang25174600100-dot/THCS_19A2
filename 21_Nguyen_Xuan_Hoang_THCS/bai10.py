def tim_hang_tong_lon_nhat(ma_tran):
    if not ma_tran:
        return None, None
    tong_lon_nhat = -float('inf')
    chi_so_hang_max = -1
    current_row_index = 0
    for hang in ma_tran:
        tong_hang = 0
        for phan_tu in hang:
            tong_hang += phan_tu
        if tong_hang > tong_lon_nhat:
            tong_lon_nhat = tong_hang
            chi_so_hang_max = current_row_index
        current_row_index += 1
    return chi_so_hang_max, tong_lon_nhat
ma_tran_so = [
    [1, 2, 3],    
    [10, 5, 2],  
    [4, 8, 1],   
    [0, 2, 1]     
]
vi_tri, gia_tri = tim_hang_tong_lon_nhat(ma_tran_so)
print("Ma trận đã nhập:")
for r in ma_tran_so:
    print(r)
print("-" * 30)
if vi_tri != -1:
    print(f"Hàng có tổng lớn nhất là hàng số: {vi_tri} (tính từ 0)")
    print(f"Giá trị tổng của hàng đó là: {gia_tri}")