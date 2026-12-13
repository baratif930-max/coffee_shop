from Menu import show_menu, is_in_menu, get_price

orders = []


def add_order():
    show_menu()
    item_name = input("نام محصول موردنظر: ").strip().lower()

    if not is_in_menu(item_name):
        print(f"❌ محصول «{item_name}» در منو وجود ندارد!")
        return

    try:
        quantity = int(input(f"تعداد {item_name}: "))
        if quantity <= 0:
            print("❌ تعداد باید عددی مثبت باشد.")
            return
    except ValueError:
        print("❌ تعداد نامعتبر است. لطفاً عدد وارد کنید.")
        return

    price = get_price(item_name)
    order = {
        "name": item_name,
        "price": price,
        "quantity": quantity,
        "subtotal": price * quantity
    }
    orders.append(order)
    print(f"✅ سفارش «{quantity} × {item_name}» با موفقیت ثبت شد.")


def show_orders():
    if not orders:
        print("\n⚠️ هنوز هیچ سفارشی ثبت نشده است.")
        return

    print("\n========== لیست سفارش‌ها ==========")
    print(f"{'ردیف':<6}{'محصول':<12}{'قیمت':>12}{'تعداد':>8}{'جمع':>14}")
    print("-" * 52)
    for i, order in enumerate(orders, start=1):
        print(f"{i:<6}{order['name']:<12}"
              f"{order['price']:>12,}{order['quantity']:>8}"
              f"{order['subtotal']:>14,}")
    print("-" * 52)


def get_orders():
    return orders