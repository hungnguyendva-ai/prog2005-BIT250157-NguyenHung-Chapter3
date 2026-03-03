#Data: 23, 89, 12, 45, 67, 31, 56, 90, 11, 78, 44, 29, 62, 15, 83, 54, 37, 92, 08, 71, 19, 42, 63, 85, 30, 3, 4, 5, 6, 7, 8, 9

chuoi = input("Nhập các số: ")
dansach = [int(x) for x in chuoi.split()]
tong_chan = 0
print("Các số chẵn trong danh sách là:")
for so in dansach:
    if so % 2 == 0:
        print(so)
        tong_chan += so
print(f"Tổng các số chẵn: {tong_chan}")