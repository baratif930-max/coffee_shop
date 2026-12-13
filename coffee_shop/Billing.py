from Order import get_orders


def calculate_total():
    total = 0
    for order in get_orders():
        total += order["price"] * order["quantity"]
    return total


def calculate_discount(total):
    if total > 1_000_000:
        return total * 0.10
    return 0


def print_invoice():
    orders = get_orders()

    if not orders:
        print("\n⚠️ سفارشی برای صدور فاکتور وجود ندارد.")
        return

    total = calculate_total()
    discount = calculate_discount(total)
    final_amount = total - discount

    print("\n" + "=" * 42)
    print(" 🧾 فاکتور نهایی کافه")
    print("=" * 42)
    print(f"{'محصول':<15}{'تعداد':>10}{'جمع (تومان)':>17}")
    print("-" * 42)
    for order in orders:
        print(f"{order['name']:<15}{order['quantity']:>10}"
              f"{order['subtotal']:>17,}")
    print("-" * 42)
    print(f"{'مبلغ کل:':<25}{total:>17,}")
    print(f"{'تخفیف (۱۰٪):':<25}{discount:>17,.0f}")
    print(f"{'مبلغ قابل پرداخت:':<25}{final_amount:>17,.0f}")
    print("=" * 42)
    print(" از خرید شما متشکریم! ☕")
    print("=" * 42)