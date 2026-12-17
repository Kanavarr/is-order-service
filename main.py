# Точка входа ИС "OrderService" (Версия 1.2.1)
import json
from services.exporter import generate_revenue_report

def main():
    with open("data/orders.json", "r", encoding="utf-8") as f:
        orders = json.load(f)

    report = generate_revenue_report(orders)
    print("Сводный отчет по выручке:", report)

if __name__ == "__main__":
    main()
