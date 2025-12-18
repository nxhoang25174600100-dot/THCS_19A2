def kiem_tra_ma_tran_don_vi():
    rows = int(input("Nhập số hàng: "))
    cols = int(input("Nhập số cột: "))
    if rows != cols:
        print("Đây không phải là ma trận vuông, nên không thể là ma trận đơn vị.")
        return
    matrix = []
    print(f"Nhập các phần tử của ma trận {rows}x{cols}:")
    for i in range(rows):
        row_data = list(map(float, input(f"Nhập hàng {i+1} (các số cách nhau bởi dấu cách): ").split()))
        if len(row_data) != cols:
            print("Số lượng phần tử nhập vào không khớp với số cột đã khai báo!")
            return
        matrix.append(row_data)
    is_identity = True
    for i in range(rows):
        for j in range(cols):
            if i == j:
                if matrix[i][j] != 1:
                    is_identity = False
                    break
            else:
                if matrix[i][j] != 0:
                    is_identity = False
                    break
        if not is_identity:
            break
    if is_identity:
        print("=> Đây ĐÚNG là ma trận đơn vị.")
    else:
        print("=> Đây KHÔNG PHẢI là ma trận đơn vị.")
kiem_tra_ma_tran_don_vi()