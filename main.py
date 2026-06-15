"""
Hệ thống Quản lý Vé Rikkei Esports Arena.
Tuân thủ tiêu chuẩn PEP 8, Single Responsibility và Exception Handling triệt để.
"""

import logging
from typing import List, Dict, Any, Tuple

# --- CẤU HÌNH LOGGING ---
logging.basicConfig(
    filename='arena_tickets.log',
    filemode='a',
    format='%(asctime)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# --- DỮ LIỆU KHỞI TẠO MẪU (MOCK DATA) ---
ticket_db: List[Dict[str, Any]] = [
    {"ticket_id": "T01", "buyer_name": "Nguyen Van A", "price": 500.0, "status": "Booked", "seat": ("A", 1)},
    {"ticket_id": "T02", "buyer_name": "Tran Thi B", "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
    {"ticket_id": "T03", "buyer_name": "Le Van C", "price": 500.0, "status": "Booked", "seat": ("A", 2)}
]


# --- CÁC HÀM TIỆN ÍCH TRỢ GIÚP NHẬP LIỆU (HELPER FUNCTIONS) ---
def get_valid_float(prompt: str) -> float:
    """Yêu cầu nhập số thực lớn hơn 0, bẫy lỗi ValueError."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("\nGiá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            return value
        except ValueError:
            print("\nGiá vé phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")


def get_valid_int(prompt: str) -> int:
    """Yêu cầu nhập số nguyên dương, bẫy lỗi ValueError."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("\nSố ghế phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            return value
        except ValueError:
            print("\nSố ghế phải là số nguyên. Vui lòng nhập lại.")


# --- CHỨC NĂNG CHÍNH CỦA HỆ THỐNG ---
def display_tickets(tickets: List[Dict[str, Any]]) -> None:
    """Chức năng 1: Hiển thị danh sách vé dưới dạng bảng."""
    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    print("\n--- DANH SÁCH VÉ ---")
    print(f"{'Mã Vé':<6} | {'Tên Khách Hàng':<15} | {'Giá Vé':<7} | {'Chỗ Ngồi':<8} | {'Trạng Thái'}")
    print("-" * 60)

    try:
        for t in tickets:
            # Ép kiểu kiểm tra bẫy KeyError dữ liệu thiếu trường
            t_id = t["ticket_id"]
            name = t["buyer_name"]
            price = t["price"]
            status = t["status"]
            seat: Tuple[str, int] = t["seat"]  # Có thể ném ra KeyError nếu thiếu

            seat_str = f"{seat[0]}-{seat[1]}"
            status_str = f"{status} [ĐÃ HỦY]" if status == "Cancelled" else status

            print(f"{t_id:<6} | {name:<15} | {price:<7} | {seat_str:<8} | {status_str}")
        logging.info("User viewed ticket list.")
    except KeyError as e:
        print(f"Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
        logging.error(f"Missing key while displaying ticket: {e}")
    print("-" * 60)


def book_ticket(tickets: List[Dict[str, Any]]) -> None:
    """Chức năng 2: Đặt vé mới vào hệ thống."""
    print("\n--- ĐẶT VÉ MỚI ---")
    ticket_id = input("Nhập mã vé: ").strip()

    # Kiểm tra trùng mã vé
    for t in tickets:
        if t.get("ticket_id") == ticket_id:
            print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
            logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
            return

    buyer_name = input("Nhập tên khách hàng: ").strip()
    price = get_valid_float("Nhập giá vé: ")
    zone = input("Nhập khu vực ghế: ").strip().upper()
    seat_num = get_valid_int("Nhập số ghế: ")

    # Tạo tuple đóng gói chỗ ngồi (Bất biến)
    new_seat = (zone, seat_num)

    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": new_seat
    }
    tickets.append(new_ticket)
    print(f"\nThành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}.")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")


def change_seat(tickets: List[Dict[str, Any]]) -> None:
    """Chức năng 3: Thay thế/Cập nhật chỗ ngồi bằng Tuple mới."""
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ").strip()

    for t in tickets:
        if t.get("ticket_id") == ticket_id:
            new_zone = input("Nhập khu vực ghế mới: ").strip().upper()
            new_seat_num = get_valid_int("Nhập số ghế mới: ")

            # Thay thế bằng một Tuple hoàn toàn mới để tránh TypeError
            t["seat"] = (new_zone, new_seat_num)
            print(f"\nThành công: Đã đổi chỗ vé {ticket_id} sang {new_zone}-{new_seat_num}.")
            logging.info(f"Seat changed for ticket {ticket_id} to {new_zone}-{new_seat_num}")
            return

    print(f"Không tìm thấy vé mang mã {ticket_id}.")
    logging.warning(f"Change seat failed - Ticket {ticket_id} not found")


def cancel_ticket(tickets: List[Dict[str, Any]]) -> None:
    """Chức năng 4: Chuyển trạng thái vé thành Cancelled."""
    print("\n--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ").strip()

    for t in tickets:
        if t.get("ticket_id") == ticket_id:
            if t["status"] == "Cancelled":
                print(f"Vé {ticket_id} đã ở trạng thái Cancelled trước đó.")
                return
            t["status"] = "Cancelled"
            print(f"\nThành công: Vé {ticket_id} đã được hủy.")
            logging.warning(f"Ticket {ticket_id} has been cancelled.")
            return

    print(f"Không tìm thấy vé mang mã {ticket_id}.")
    logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")


def calculate_revenue(tickets: List[Dict[str, Any]]) -> Tuple[int, int, float]:
    """Chức năng 5: Tính toán doanh thu (Hàm phục vụ kiểm thử Unit Test)."""
    booked_count = 0
    cancelled_count = 0
    total_revenue = 0.0

    for t in tickets:
        if "price" not in t:
            logging.error("Missing key while calculating revenue: 'price'")
            raise KeyError("price")

        if t["status"] == "Booked":
            booked_count += 1
            total_revenue += t["price"]
        elif t["status"] == "Cancelled":
            cancelled_count += 1

    return booked_count, cancelled_count, total_revenue


def display_revenue_report(tickets: List[Dict[str, Any]]) -> None:
    """Hàm hiển thị giao diện báo cáo doanh thu độc lập."""
    print("\n--- BÁO CÁO DOANH THU ---")
    try:
        booked, cancelled, revenue = calculate_revenue(tickets)
        print(f"Tổng số vé đã đặt: {booked}")
        print(f"Tổng số vé đã hủy: {cancelled}")
        print(f"Tổng doanh thu hợp lệ: {revenue:,}")
        logging.info(f"Revenue report generated. Total: {revenue}")
    except KeyError:
        print("Lỗi: Một vé đang bị thiếu dữ liệu doanh thu.")
        print("Tổng doanh thu hợp lệ: 0.0")


# --- ĐIỀU HƯỚNG CHƯƠNG TRÌNH CHÍNH (MAIN BLOCK) ---
if __name__ == "__main__":
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
        print("1. Xem danh sách vé đã bán")
        print("2. Đặt vé mới")
        print("3. Đổi chỗ ngồi (Cập nhật vé)")
        print("4. Hủy vé")
        print("5. Báo cáo doanh thu")
        print("6. Thoát chương trình")
        print("========================================")

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            display_tickets(ticket_db)
        elif choice == "2":
            book_ticket(ticket_db)
        elif choice == "3":
            change_seat(ticket_db)
        elif choice == "4":
            cancel_ticket(ticket_db)
        elif choice == "5":
            display_revenue_report(ticket_db)
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports.")
            logging.info("Ticket management system closed.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 6.")