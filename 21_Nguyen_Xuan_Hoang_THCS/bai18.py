def dao_nguoc_dictionary(dict_goc):
    dict_dao_nguoc = {}
    for key in dict_goc:
        value = dict_goc[key]
        dict_dao_nguoc[value] = key
    return dict_dao_nguoc
danh_ba = {
    "Alice": "0912345678",
    "Bob": "0988888888",
    "Charlie": "0900112233"
}
ket_qua = dao_nguoc_dictionary(danh_ba)
print("Dictionary gốc (Tên -> SĐT):")
print(danh_ba)
print("-" * 35)
print("Dictionary đảo ngược (SĐT -> Tên):")
print(ket_qua)