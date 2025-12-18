def tim_key_co_gia_tri_lon_nhat():
    data = {
        "Hà Nội": 25,
        "Sài Gòn": 32,
        "Đà Nẵng": 28,
        "Cần Thơ": 30,
        "Huế": 24
    }
    if not data:
        print("Dictionary trống!")
        return
    max_key = max(data, key=data.get)

    print(f"Dictionary hiện tại: {data}")
    print(f"Key có giá trị lớn nhất là: '{max_key}' với giá trị là {data[max_key]}")
tim_key_co_gia_tri_lon_nhat()