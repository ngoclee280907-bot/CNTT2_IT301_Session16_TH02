"""Chương trình menu dòng lệnh quản lý hạn dùng Pharmacity. Chạy: python main.py"""
from han_dung import make_lots, add_lot, sort_by_expiry, next_to_sell, expired


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - LÔ THUỐC THEO HẠN DÙNG =====")
    print("1. Xem lô theo hạn dùng")
    print("2. Nhập lô mới")
    print("3. Xuất lô hết hạn trước")
    print("4. Lô đã hết hạn tính đến ngày")
    print("5. Thoát")


def show_lots(lots):
    """Có sẵn. In từng lô "L04 | Siro ho | 2026-08-05"."""
    for code, drug, date in lots:
        print("%s | %s | %s" % (code, drug, date))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    lots = make_lots()
    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()
        if choice == "1":
            show_lots(sort_by_expiry(lots))
        elif choice == "2":
            code = input("Nhập mã lô: ")
            drug = input("Nhập tên thuốc: ")
            date_text = input("Nhập hạn dùng (YYYY-MM-DD): ")
            try:
                new_code = add_lot(lots, code, drug, date_text)
                print("Đã nhập lô " + new_code)
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "3":
            try:
                lot = next_to_sell(lots)
                print("Xuất lô %s (%s, hạn %s)" % (lot[0], lot[1], lot[2]))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "4":
            date_text = input("Nhập ngày kiểm tra (YYYY-MM-DD): ")
            try:
                result = expired(lots, date_text)
                if len(result) == 0:
                    print("Không có lô hết hạn")
                else:
                    show_lots(result)
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "5":
            print("Còn %d lô trong kho. Tạm biệt!" % len(lots))
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()
