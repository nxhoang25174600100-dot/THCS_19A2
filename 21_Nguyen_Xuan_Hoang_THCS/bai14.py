
def thao_tac_tap_hop():
    input_a = input("Nhập các phần tử của tập hợp A (cách nhau bởi khoảng trắng): ")
    set_a = set(input_a.split())
    input_b = input("Nhập các phần tử của tập hợp B (cách nhau bởi khoảng trắng): ")
    set_b = set(input_b.split())
    print("\n--- KẾT QUẢ ---")
    diff_a_b = set_a - set_b
    print(f"1. Thuộc A nhưng không thuộc B (A - B): {diff_a_b}")
    diff_b_a = set_b - set_a
    print(f"2. Thuộc B nhưng không thuộc A (B - A): {diff_b_a}")
    intersection = set_a & set_b
    print(f"3. Giao của hai tập hợp (A ∩ B): {intersection}")
    union = set_a | set_b
    print(f"4. Hợp của hai tập hợp (A ∪ B): {union}")
thao_tac_tap_hop()