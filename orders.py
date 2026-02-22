def add_order(orders, customer_name, product, price):
    order = {
        "customer": customer_name,
        "product": product,
        "price": price
    }
    orders.append(order)

def print_orders(orders, currency="$"):
    for order in orders:
        print(f"{order['customer']} bought {order['product']} for {currency}{order['price']}")

def add_order_with_validation(orders, customer_name, product, price):
    if price < 0:
        return False
    add_order(orders, customer_name, product, price)
    return True

def get_products_under_price(orders, max_price):
    cheap_products = []
    for order in orders:
        if order["price"] <= max_price:
            cheap_products.append(order)
    return cheap_products


