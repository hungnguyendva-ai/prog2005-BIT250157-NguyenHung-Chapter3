def count_vowels(s):
    nguyenam = "aeiou"
    dem = 0
    for ky_tu in s.lower():
        if ky_tu in nguyenam:
            dem += 1
    return dem

chuoi = input("Nhập một chuỗi: ")
fin = count_vowels(chuoi)
print(f"Số lượng nguyên âm: {fin}")