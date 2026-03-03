#Data: 34 98 9 88 883 33

input2 = input("Nhập các số nguyên: ")
danhsach = [int(x) for x in input2.split()]
so_lan_hoan_doi = 0
n = len(danhsach)
for i in range(n):
    for j in range(0, n - i - 1):
        if danhsach[j] > danhsach[j + 1]:
            danhsach[j], danhsach[j + 1] = danhsach[j + 1], danhsach[j]
            so_lan_hoan_doi += 1
print(f"Danh sách tăng dần: {danhsach}")
print(f"Số lần hoán đổi: {so_lan_hoan_doi}")