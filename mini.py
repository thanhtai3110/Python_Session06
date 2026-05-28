laptop = 0
phone = 0
tablet = 0
while True:
    print("------------ MENU ------------")
    print("1.Xem báo cáo tồn kho")
    print("2.Nhập kho")
    print("3.Xuất kho")
    print("4.Cảnh báo hàng tồn kho thấp")
    print("5.Thoát chương trình")

    choice = print(int(input("Nhập lựa chọn của bạn: ")))
    if (choice == 1):
        print("Báo cáo tồn kho")
        