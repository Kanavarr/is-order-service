import unittest
from services.calculator import calculate_order_total
from services.exporter import generate_revenue_report

class TestOrderService(unittest.TestCase):

    def test_empty_order(self):
        order = {"id": 1, "status": "completed", "items": []}
        self.assertEqual(calculate_order_total(order), 0.0)

    def test_negative_price_raises(self):
        order = {
            "id": 2,
            "status": "completed",
            "items": [{"name": "Товар", "price": -100, "qty": 1}]
        }
        with self.assertRaises(ValueError):
            calculate_order_total(order)

    def test_discount_and_vat_order(self):
        # 6000 > 5000 → скидка 10% → 5400 + НДС 20% = 6480
        order = {
            "id": 3,
            "status": "completed",
            "items": [{"name": "Товар", "price": 6000, "qty": 1}]
        }
        self.assertEqual(calculate_order_total(order), 6480.0)

    def test_no_discount(self):
        # 4000 ≤ 5000 → без скидки + НДС 20% = 4800
        order = {
            "id": 4,
            "status": "completed",
            "items": [{"name": "Товар", "price": 4000, "qty": 1}]
        }
        self.assertEqual(calculate_order_total(order), 4800.0)

    def test_canceled_order_ignored(self):
        orders = [
            {
                "id": 5,
                "status": "canceled",
                "items": [{"name": "Товар", "price": 10000, "qty": 1}]
            }
        ]
        report = generate_revenue_report(orders)
        self.assertEqual(report["orders_processed"], 0)
        self.assertEqual(report["total_revenue"], 0.0)

    def test_empty_list_no_crash(self):
        report = generate_revenue_report([])
        self.assertEqual(report["orders_processed"], 0)
        self.assertEqual(report["average_check"], 0.0)

if __name__ == "__main__":
    unittest.main()
