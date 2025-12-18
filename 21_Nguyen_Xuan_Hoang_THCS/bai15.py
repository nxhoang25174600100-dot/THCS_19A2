def xu_ly_tuple():
    try:
        input_str = input("Nhập các số nguyên (cách nhau bởi dấu cách): ")
        original_tuple = tuple(map(int, input_str.split()))
    except ValueError:
        print("Lỗi: Vui lòng chỉ nhập các số nguyên!")
        return
    chan_tuple = tuple(x for x in original_tuple if x % 2 == 0)
    le_tuple = tuple(x for x in original_tuple if x % 2 != 0)
    tong_chan = sum(chan_tuple)
    tong_le = sum(le_tuple)
    print("\n--- KẾT QUẢ ---")
    print(f"Tuple ban đầu: {original_tuple}")
    print("-" * 20)
    print(f"Tuple số chẵn: {chan_tuple}")
    print(f"Tổng các số chẵn: {tong_chan}")
    print("-" * 20)
    print(f"Tuple số lẻ: {le_tuple}")
    print(f"Tổng các số lẻ: {tong_le}")
xu_ly_tuple()