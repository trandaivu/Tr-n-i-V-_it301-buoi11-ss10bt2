"""Chương trình menu dòng lệnh hàng chờ tổng đài Mobifone. Chạy: python main.py"""
from tong_dai import make_queue, incoming, answer, waiting


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOBIFONE - TỔNG ĐÀI 9090 =====")
    print("1. Xem hàng chờ")
    print("2. Có cuộc gọi đến")
    print("3. Nhận cuộc gọi")
    print("4. Xem cuộc gọi tiếp theo")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:  # hết dữ liệu nhập: kết thúc êm
            choice = "5"
        try:
            if choice == "1":
                for position, (code, phone) in enumerate(waiting(queue), start=1):
                    print(f"{position}. {code} | {phone}")
                print(f"Đang chờ: {queue.size()} cuộc gọi")
            elif choice == "2":
                code, phone = incoming(queue, input("Số điện thoại: "))
                print(f"Đã xếp {code} ({phone}), vị trí {queue.size()}.")
            elif choice == "3":
                code, phone = answer(queue)
                print(f"Đang nghe {code} ({phone}).")
            elif choice == "4":
                if queue.is_empty():
                    print("Không có cuộc gọi đang chờ.")
                else:
                    code, phone = queue.peek()
                    print(f"Tiếp theo: {code} ({phone})")
            elif choice == "5":
                print("Tổng đài kết thúc ca trực. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except (ValueError, EOFError) as error:  # lỗi dữ liệu: báo rồi quay lại menu
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
