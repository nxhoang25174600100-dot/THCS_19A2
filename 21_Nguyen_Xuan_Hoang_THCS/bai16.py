def dem_tan_suat_ky_tu(chuoi):
    tan_suat = {}
    for ky_tu in chuoi:
        da_ton_tai = False
        for key in tan_suat:
            if key == ky_tu:
                da_ton_tai = True
                break
        if da_ton_tai:
            tan_suat[ky_tu] += 1
        else:
            tan_suat[ky_tu] = 1 
    return tan_suat
van_ban = "hello python"
ket_qua = dem_tan_suat_ky_tu(van_ban)
print(f"Chuỗi ban đầu: '{van_ban}'")
print("Tần suất xuất hiện của các ký tự:")
for k, v in ket_qua.items():
    print(f"'{k}': {v}")