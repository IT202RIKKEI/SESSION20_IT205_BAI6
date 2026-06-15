"""
Kịch bản Unit Test tự động chạy để kiểm thử hàm tính toán doanh thu.
"""

import unittest
# Import hàm tính doanh thu từ file main chính sang để thẩm định
from main import calculate_revenue


class TestTicketingRevenue(unittest.TestCase):

    def test_normal_case(self):
        """Trường hợp dữ liệu ban đầu: Có cả vé đặt và vé hủy."""
        mock_data = [
            {"ticket_id": "T01", "status": "Booked", "price": 500.0},
            {"ticket_id": "T02", "status": "Cancelled", "price": 300.0},
            {"ticket_id": "T03", "status": "Booked", "price": 500.0}
        ]
        booked, cancelled, revenue = calculate_revenue(mock_data)
        self.assertEqual(booked, 2)
        self.assertEqual(cancelled, 1)
        self.assertEqual(revenue, 1000.0)

    def test_all_cancelled(self):
        """Trường hợp tất cả vé trong hệ thống đều bị hủy."""
        mock_data = [
            {"ticket_id": "T01", "status": "Cancelled", "price": 500.0},
            {"ticket_id": "T02", "status": "Cancelled", "price": 300.0}
        ]
        booked, cancelled, revenue = calculate_revenue(mock_data)
        self.assertEqual(booked, 0)
        self.assertEqual(cancelled, 2)
        self.assertEqual(revenue, 0.0)

    def test_empty_database(self):
        """Trường hợp danh sách database rỗng hoàn toàn."""
        mock_data = []
        booked, cancelled, revenue = calculate_revenue(mock_data)
        self.assertEqual(booked, 0)
        self.assertEqual(cancelled, 0)
        self.assertEqual(revenue, 0.0)

    def test_missing_price_key(self):
        """Trường hợp một vé bị mất key 'price' (Kỳ vọng ném ra KeyError)."""
        mock_data = [
            {"ticket_id": "T01", "status": "Booked"}  # Thiếu trường price
        ]
        with self.assertRaises(KeyError):
            calculate_revenue(mock_data)


if __name__ == "__main__":
    unittest.main()
