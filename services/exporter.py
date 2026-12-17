# Модуль формирования сводного отчета по выручке (Версия 1.2.1)
from services.calculator import calculate_order_total

def generate_revenue_report(orders: list) -> dict:
    """
    Формирует сводный отчет по завершенным заказам.
    По ТЗ: учитываются только заказы со статусом 'completed'.
    Корректно обрабатывает пустые заказы и заказы с ошибками.
    """
    total_revenue = 0.0
    valid_orders_count = 0

    for order in orders:
        if order.get("status") != "completed":
            continue

        try:
            order_sum = calculate_order_total(order)
            total_revenue += order_sum
            valid_orders_count += 1
        except (ValueError, TypeError, KeyError):
            continue

    if valid_orders_count == 0:
        average_check = 0.0
    else:
        average_check = total_revenue / valid_orders_count

    return {
        "orders_processed": valid_orders_count,
        "total_revenue": round(total_revenue, 2),
        "average_check": round(average_check, 2)
    }
