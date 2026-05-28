laptop = 0
phone = 0
tablet = 0

while True:
    print("\n====== MENU QUẢN LÝ KHO ======")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    
    choice = int(input("Nhập lựa chọn của bạn: "))

    if choice == 1:
        print("\n===== BÁO CÁO TỒN KHO =====")

        print("Laptop (", laptop, "): ", end="")
        for i in range(laptop):
            print("*", end="")
        print()

        print("Phone (", phone, "): ", end="")
        for i in range(phone):
            print("*", end="")
        print()

        print("Tablet (", tablet, "): ", end="")
        for i in range(tablet):
            print("*", end="")
        print()

    elif choice == 2:
        print("\n1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = int(input("Chọn mặt hàng muốn nhập: "))

        while True:
            quantity = int(input("Nhập số lượng cần thêm: "))

            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break

        if product == 1:
            laptop += quantity

        elif product == 2:
            phone += quantity

        elif product == 3:
            tablet += quantity

        else:
            print("Mặt hàng không hợp lệ!")

    elif choice == 3:
        print("\n1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = int(input("Chọn mặt hàng muốn xuất: "))

        while True:
            quantity = int(input("Nhập số lượng cần xuất: "))

            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break

        if product == 1:
            if quantity > laptop:
                print("Không đủ hàng!")
            else:
                laptop -= quantity

        elif product == 2:
            if quantity > phone:
                print("Không đủ hàng!")
            else:
                phone -= quantity

        elif product == 3:
            if quantity > tablet:
                print("Không đủ hàng!")
            else:
                tablet -= quantity

        else:
            print("Mặt hàng không hợp lệ!")

    elif choice == 4:
        print("\n===== CẢNH BÁO TỒN KHO =====")

        if laptop < 10:
            print("[CẢNH BÁO] Laptop sắp hết (Chỉ còn", laptop, "sản phẩm)")

        if phone < 10:
            print("[CẢNH BÁO] Phone sắp hết (Chỉ còn", phone, "sản phẩm)")

        if tablet < 10:
            print("[CẢNH BÁO] Tablet sắp hết (Chỉ còn", tablet, "sản phẩm)")

    elif choice == 5:
        print("Đã thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ!")