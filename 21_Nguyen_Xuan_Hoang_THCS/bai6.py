def tinh_tong_chan_le(numbers):
    tong_chan = 0
    tong_le = 0
    for num in numbers:
        if num % 2 == 0:
            tong_chan += num
        else:
            tong_le += num
    return tong_chan, tong_le
danh_sach = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
t_chan, t_le = tinh_tong_chan_le(danh_sach)
print("Danh sách số:", danh_sach)
print("-" * 25)
print(f"Tổng các số chẵn là: {t_chan}")
print(f"Tổng các số lẻ là:  {t_le}")