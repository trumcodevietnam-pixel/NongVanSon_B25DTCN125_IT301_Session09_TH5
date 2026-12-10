"""Menu dong lenh quan ly thong bao don hang Tiki."""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """In menu chinh."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def show_latest(feed):
    """Nhap k va in cac thong bao moi nhat."""
    k_text = input("Số thông báo: ")
    notices = latest(feed, k_text)
    for index, text in enumerate(notices, 1):
        print(f"{index}. {text}")


def show_benchmark():
    """Menu phu do hai thao tac."""
    print("1. Đo thời gian thêm n phần tử vào đầu")
    print("2. Đo thời gian đọc 200 vị trí")
    choice = input("Chọn phép đo (1-2): ").strip()

    if choice == "1":
        rows = bench_front(FRONT_SIZES)
    elif choice == "2":
        rows = bench_index(INDEX_SIZES)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    print("n | list (ms) | danh sách liên kết (ms)")
    for n, list_ms, feed_ms in rows:
        print(f"{n} | {list_ms:.2f} | {feed_ms:.2f}")


def main():
    """Chay menu den khi nguoi dung chon thoat."""
    feed = make_feed()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            try:
                show_latest(feed)
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            text = input("Nội dung: ")
            try:
                push(feed, text)
                print(f"Đã thêm. Có {feed.size} thông báo.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            i_text = input("Thứ tự: ")
            try:
                print(notice_at(feed, i_text))
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            show_benchmark()

        elif choice == "5":
            print("Cảm ơn bạn đã mua sắm trên Tiki!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
