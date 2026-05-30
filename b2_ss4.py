doanh_thu= []
for i in range(1,8):
    doanh_thuNgay = int(input(f"Nhập doanh thu ngày {i}:"))
    doanh_thu +=[doanh_thuNgay]

result = [i for i in doanh_thu if i > 5000000]
print("---BÁO CÁO DOANH THU TUẦN RIKKEI STORE---")
print(f"Tổng doanh thu cả tuần: {sum(doanh_thu)}")
print(f"Tổng doanh thu trung bình mỗi ngày {sum(doanh_thu)/len(doanh_thu)}")
print(f"Số ngày đạt doanh thu mục tiêu (>=5000000) {len(result)}")

















#cach 2
total, avg, count = 0, 0, 0

for i in range(1, 8):
    doanh_thu1 = int(input(f"Nhập doanh thu ngày {i}: "))

    total += doanh_thu1

    if doanh_thu1 >= 5000000:
        count += 1

avg = total / 7

print("Tổng doanh thu:", total)
print("Doanh thu trung bình:", avg)
print("Số ngày đạt mục tiêu:", count)