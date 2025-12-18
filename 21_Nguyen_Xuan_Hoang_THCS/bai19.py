def nhom_sinh_vien_theo_diem(data):
    grouped_data = {}
    for name, score in data.items():
        if score not in grouped_data:
            grouped_data[score] = []
        grouped_data[score].append(name)
    
    return grouped_data
students = {
    "An": 8,
    "Bình": 9,
    "Chi": 8,
    "Đông": 7,
    "Giang": 9,
    "Hương": 8
}
ket_qua = nhom_sinh_vien_theo_diem(students)
print("Kết quả nhóm theo điểm số:")
for score in sorted(ket_qua.keys(), reverse=True):
    print(f"Điểm {score}: {ket_qua[score]}")