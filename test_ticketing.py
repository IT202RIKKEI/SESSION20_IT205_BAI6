import pytest
# Import hàm cần kiểm nghiệm từ file main sang
from main import calculate_total_revenue


def test_revenue_with_mixed_status():
    """Test Case 1: Danh sách có cả vé Booked và Cancelled ➔ Trả về đúng tổng tiền vé Booked"""
    mock_tickets = [
        {"ticket_id": "T01", "price": 500.0, "status": "Booked"},
        {"ticket_id": "T02", "price": 300.0, "status": "Cancelled"},
        {"ticket_id": "T03", "price": 400.0, "status": "Booked"}
    ]
    result = calculate_total_revenue(mock_tickets)
    # Khẳng định tổng tiền chỉ cộng dồn vé Booked (500 + 400 = 900)
    assert result == 900.0


def test_revenue_empty_list():
    """Test Case 2: Danh sách trống [] ➔ Hàm phải trả về 0.0"""
    mock_tickets = []
    result = calculate_total_revenue(mock_tickets)
    assert result == 0.0


def test_revenue_missing_price_key():
    """Test Case mở rộng: Kiểm tra xem hàm có ném ra lỗi KeyError khi dữ liệu mất thuộc tính price"""
    mock_tickets = [
        {"ticket_id": "T01", "status": "Booked"}  # Thiếu thuộc tính 'price'
    ]
    # Khẳng định hệ thống sẽ ném ra ngoại lệ KeyError đúng lúc để bảo vệ luồng dữ liệu
    with pytest.raises(KeyError):
        calculate_total_revenue(mock_tickets)
