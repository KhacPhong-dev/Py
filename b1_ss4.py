hoa_don = int(input("Nhập số tiền hóa đơn ban đầu:"))
so_tien_giam_gia = 0
print("---HÓA ĐƠN THANH TOÁN CHO RIKKEI STORE---")
if hoa_don >=500000:

    so_tien_giam_gia = hoa_don *0.1
    print(f"Số tiền được giảm giá :{so_tien_giam_gia}")
else:
    so_tien_giam_gia = 0
    print(f"Số tiền được giảm giá :{so_tien_giam_gia}")

print(f"Tổng tiền khách phải trả là {hoa_don - so_tien_giam_gia}")