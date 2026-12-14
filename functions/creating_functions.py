def calculate_total(price, quantity):
    return price * quantity


def display_order(product, price, quantity):
    total = calculate_total(price, quantity)

    print("Product:", product)
    print("Price:", price)
    print("Quantity:", quantity)
    print("Total:", total)


display_order("Keyboard", 1500, 2)
display_order("Mouse", 750, 3)
