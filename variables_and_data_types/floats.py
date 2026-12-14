product_price = 2499.50
discount_percentage = 15.5
tax_percentage = 18.0

discount = product_price * discount_percentage / 100
discounted_price = product_price - discount
tax = discounted_price * tax_percentage / 100
final_price = discounted_price + tax

print("Original Price:", product_price)
print("Discount:", round(discount, 2))
print("Discounted Price:", round(discounted_price, 2))
print("Tax:", round(tax, 2))
print("Final Price:", round(final_price, 2))
