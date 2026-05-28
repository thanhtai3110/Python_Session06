# câu 1
price = int(input("Nhập đơn giá của sản phẩm: "))
quantity = int(input("Nhập số lượng mua: "))

total_money = price * quantity
if total_money >= 1000000 :
    voucher = total_money * 0.1

last_money = total_money - voucher 
print("Số tiền bạn cần thanh toán là :",last_money)

# câu 2
password = 123456
count = 0
for i in range(3):
    password_input = int(input("Nhập mật khẩu của bạn: "))
    if (password_input == password):
        print("Đăng nhập thành công.")
        break
    else:
        print("Mật khẩu bạn sai vui lòng nhập lại ")
        count = count + 1
    if (count == 3):
        print("Tài khoản đã bị khóa")

#câu 3
total_product = 0
number_box_valid = 0
for i in range(5):
    quantity = int(input("Nhập số lượng từng thùng: "))
    if quantity < 0 :
        print("Số lượng không hợp lệ")
    elif quantity == 0:
        break
    else:
        total_product+=quantity
        number_box_valid += 1
print("Tổng số lượng thùng hàng hợp lệ: ",number_box_valid)
print("Tổng số lượng sản phẩm thu được: ",total_product)

