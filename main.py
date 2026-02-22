from orders import add_order, print_orders, add_order_with_validation, get_products_under_price

def main():
    orders = []

    # Add orders
    add_order(orders, "Alice", "Laptop", 1200)
    add_order(orders, "Bob", "Mouse", 15)
    add_order(orders, "Charlie", "Keyboard", 75)
    add_order(orders, "David", "Pen", 5)

    # Using validation
    customer_name = "Eve"
    product = "Notebook"
    price = 10
    add_order_with_validation(orders, customer_name, product, price)

    # Print all orders
    print("All orders:")
    print_orders(orders)

    # Print cheap products
    cheap_products = get_products_under_price(orders, 20)
    print("\nProducts under $20:")
    print_orders(cheap_products)

if __name__ == "__main__":
    main()

