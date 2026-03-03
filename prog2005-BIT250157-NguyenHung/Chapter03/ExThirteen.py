#Data: 23, 89, 12, 45, 67, 31, 56, 90, 11, 78, 44, 29, 62, 15, 83, 54, 37, 92, 08, 71, 19, 42, 63, 85, 30, 3, 4, 5, 6, 7, 8, 9

chuoi = input("Nhập chuỗi: ")
if chuoi == chuoi[::-1]:
    print("Chuỗi này là Palindrome")
else:
    print("Chuỗi này không phải là Palindrome")