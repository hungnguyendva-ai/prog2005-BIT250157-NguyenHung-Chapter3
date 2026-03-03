Nhom_1 = ["Đỏ", "Xanh lam", "Vàng", "Cam", "Tím"]
try:
    Nhom_1.remove("Green")
except ValueError:
    print("Không có Green")
print(f"Danh sách hiện tại: {Nhom_1}")
print("\n")


Nhom_2 = ["Đỏ", "Green", "Vàng", "Cam", "Tím"]
try:
    Nhom_2.remove("Green")
except ValueError:
    print("Không có Green")
print(f"Danh sách hiện tại: {Nhom_2}")