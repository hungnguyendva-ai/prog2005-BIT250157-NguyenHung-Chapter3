#Data: 23, 89, 12, 45, 67, 31, 56, 90, 11, 78, 44, 29, 62, 15, 83, 54, 37, 92, 08, 71, 19, 42, 63, 85, 30, 3, 4, 5, 6, 7, 8, 9


chuoi = input("Nhập chuỗi cần đảo ngược: ")
chuoi_slicing = chuoi[::-1]
print(f"Kết quả sử dụng Slicing: {chuoi_slicing}")
chuoi_khong_slicing = ""
for ky_tu in chuoi:
    chuoi_khong_slicing = ky_tu + chuoi_khong_slicing
print(f"Kết quả không sử dụng Slicing: {chuoi_khong_slicing}")