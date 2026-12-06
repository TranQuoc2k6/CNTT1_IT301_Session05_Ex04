"""Chương trình menu dòng lệnh tiền điện tổ dân phố. Chạy: python main.py"""
from tien_dien import TIERS, SAMPLE_CUSTOMERS, make_customers, money, usage, bill, breakdown, total_bill, top_user, update_reading, find_code_customer

MESSAGER_MAIN = "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
MESSAGER_SECONDARY = "Lựa chọn không hợp lệ."


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== EVN HÀ NỘI - TIỀN ĐIỆN TỔ DÂN PHỐ 12 =====")
    print("1. Xem tiền điện")
    print("2. Ghi chỉ số mới")
    print("3. Tổng tiền cả tổ")
    print("4. Hộ dùng nhiều điện nhất")
    print("5. Thoát")


def view_menu(customers):
    """Chức năng 1, menu phụ: 1 mọi hộ "<mã> | <tên> | <kWh> kWh | <tiền>"; 2 chi tiết từng bậc của một hộ."""
    if not customers:
        print("Không có căn hộ nào !")
        return

    print("1. Tất cả các hộ  2. Chi tiết bậc của một hộ")
    pick = input("Chọn cách xem: ").strip()
    match pick:
        case "1":
            for house in customers:
                print(f"{house[0]} | {house[1]} | {usage(house)} kWh | {money(bill(usage(house), TIERS))}")
        case "2":
            code_customer = input("Mã khách hàng: ").strip().upper()
            cus = find_code_customer(customers, code_customer)
            if cus is None:
                print(f"Lỗi: Không có khách hàng {code_customer}")
                return
            kwh = usage(cus)
            if kwh == 0:
                print("Tháng này không dùng điện.")
                return
            details = breakdown(kwh, TIERS)
            for level, tier_kwh, tier_cost in details:
                print(f"Bậc {level}: {tier_kwh} kWh = {money(tier_cost)}")
        case _:
            print(MESSAGER_SECONDARY)


def update_menu(customers):
    """Chức năng 2: ghi chỉ số mới cho một hộ."""
    code = input("Mã khách hàng: ")
    reading_text = input("Chỉ số mới: ")
    try:
        cus = update_reading(customers, code, reading_text)
        kwh = usage(cus)
        print(f"Đã ghi {cus[0]}: {kwh} kWh, {money(bill(kwh, TIERS))}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    customers = make_customers()
    while (1):
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                view_menu(customers)
            case "2":
                update_menu(customers)
            case "3":
                total = total_bill(customers, TIERS)
                print(f"Tổng tiền điện cả tổ: {money(total)}")
            case "4":
                best = top_user(customers)
                if best is None:
                    print("Không có khách hàng nào.")
                else:
                    print(f"Dùng nhiều nhất: {best[0]} - {best[1]} ({usage(best)} kWh)")
            case "5":
                print("Đã chốt sổ ghi điện. Tạm biệt!")
                return
            case _:
                print(MESSAGER_MAIN)


if __name__ == "__main__":
    main()
