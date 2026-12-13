menu = {
    "coffee": 80000,
    "tea": 50000,
    "cake": 120000,
    "juice": 95000,
    "sandwich": 150000
}


def show_menu():
    print("\n========== منوی کافه ==========")
    print(f"{'محصول':<15}{'قیمت (تومان)':>15}")
    print("-" * 30)
    for item, price in menu.items():
        print(f"{item:<15}{price:>15,}")
    print("-" * 30)


def is_in_menu(item_name):
    return item_name.lower() in menu


def get_price(item_name):
    return menu.get(item_name.lower(), 0)