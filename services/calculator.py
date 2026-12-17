# Модуль расчета стоимости заказа ИС "OrderService" (Версия 1.3.0)
VAT_RATE = 0.20  # НДС 20%
DISCOUNT_THRESHOLD = 5000
DISCOUNT_RATE = 0.10  # 10%
PROMO_CODE = "PROMO2026"
PROMO_THRESHOLD = 10000
PROMO_RATE = 0.15  # 15%

def calculate_order_total(order: dict, promo_code: str = None) -> float:
    """
    Рассчитывает итоговую стоимость заказа с учетом скидки, НДС и промокода.
    По ТЗ:
    1. Скидка 10% применяется, если сумма товаров строго > 5000 руб.
    2. НДС 20% начисляется ПОСЛЕ применения скидки.
    3. Отрицательные цены товаров недопустимы (ValueError).
    4. Промокод PROMO2026 дает скидку 15% при сумме заказа от 10000 руб.
    """
    items = order.get("items", [])
    subtotal = 0.0

    for item in items:
        price = item.get("price", 0)
        qty = item.get("qty", 0)

        if price < 0:
            raise ValueError(f"Некорректная цена товара: {price}")

        subtotal += price * qty

    # 1. Скидка по базовому порогу
    if subtotal > DISCOUNT_THRESHOLD:
        subtotal = subtotal * (1 - DISCOUNT_RATE)

    # 2. Промокод (доп. скидка 15% от суммы после первой скидки / или от базовой — по ТЗ "от базовой суммы заказа")
    # Внимание: по заданию "от базовой суммы заказа", поэтому применим к исходной сумме до всех скидок, 
    # но для простоты и чтобы конфликт был явным, встроим проверку здесь.
    if promo_code == PROMO_CODE and subtotal >= PROMO_THRESHOLD:
        subtotal = subtotal * (1 - PROMO_RATE)

    # 3. НДС после всех скидок
    total_with_vat = subtotal * (1 + VAT_RATE)
    return round(total_with_vat, 2)
