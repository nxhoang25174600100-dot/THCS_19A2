def tim_so_lon_thu_hai(numbers):
    count = 0
    for _ in numbers:
        count += 1
    
    if count < 2:
        return "Danh sách cần ít nhất 2 phần tử"
    max_1 = -float('inf')
    max_2 = -float('inf')
    for num in numbers:
        if num > max_1:
            max_2 = max_1 
            max_1 = num    
        elif num > max_2 and num < max_1:
            max_2 = num
    if max_2 == -float('inf'):
        return "Không có số lớn thứ hai duy nhất"
    return max_2
ds_so = [12, 35, 1, 10, 34, 35, 1]
ket_qua = tim_so_lon_thu_hai(ds_so)

print("Danh sách:", ds_so)
print("Số lớn thứ hai là:", ket_qua)