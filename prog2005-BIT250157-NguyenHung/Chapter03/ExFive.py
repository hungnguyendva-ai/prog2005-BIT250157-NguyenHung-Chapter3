# Data: 2 3 4 5 6 0 8 56 88

input1 = input("Nhập các số:   ")
danhsach = [float(x) for x in input1.split()]
for i in range(1, len(danhsach)):
    key = danhsach[i]
    j = i - 1
    while j >= 0 and key > danhsach[j]:
        danhsach[j + 1] = danhsach[j]
        j -= 1
    danhsach[j + 1] = key
print(f"Danh sách giảm dần: {danhsach}")