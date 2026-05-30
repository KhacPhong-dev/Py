so_luong= int(input("Nhập số lượng hóa đơn trong ca :"))
tongHoaDon =[]
for i in range(1,so_luong+1):
    hoa_don= int(input(f"Nhập giá trị hóa đơn thứ {i}: "))
    tongHoaDon += [hoa_don]

print("---KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE---")
print(f"Hóa đơn có giá trị cao nhất: {max(tongHoaDon)}")
print(f"Hóa đơn có giá trị thấp nhất: {min(tongHoaDon)}")
















so_hoa_don = int(input("Nhập số lượng hóa đơn: "))

max_hd = 0
min_hd = 0

for i in range(1, so_hoa_don + 1):
    hoa_don = int(input(f"Nhập giá trị hóa đơn {i}: "))

    if i == 1:
        max_hd = hoa_don
        min_hd = hoa_don
    else:
        if hoa_don > max_hd:
            max_hd = hoa_don

        if hoa_don < min_hd:
            min_hd = hoa_don

print("Hóa đơn lớn nhất:", max_hd)
print("Hóa đơn nhỏ nhất:", min_hd)