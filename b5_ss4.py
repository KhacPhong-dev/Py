users =[]
is_suscess = True
count = 1

while is_suscess:
    
    user = int(input(f"Khách hàng {count} - Nhập giá trị hóa đơn: "))
    count+=1
    choice = input("Có muốn nhập tiếp không? (C/K): ")
    users += [user]
    if choice =="k" or choice =="K":
        is_suscess = False
result = [i for i in users if i > 1000000]
result2 = [i for i in users if i > sum(users)/len(users)]
print("--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {len(users)}")
print(f"Tổng doanh thu ngày hôm nay: {sum(users)}")
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {len(result)}")
print(f"Tỷ lệ hóa đơn lớn đạt: {(len(result2)/len(users))*100}% trên tổng số đơn hàng.")