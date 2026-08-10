sales = [500, 700, 0, 900, 1200, 1500]
valid_sales = [s for s in sales if s != 0]
total = sum(valid_sales)
transaction_count = len(valid_sales)
average_sale = total / transaction_count if transaction_count else 0
highest_sale = max(valid_sales) if valid_sales else 0
lowest_sale = min(valid_sales) if valid_sales else 0
target = 500
print("Total Sales:", total)
print("Valid Transactions:", transaction_count)
print("Average Sale:", average_sale)
print("Highest Sale:", highest_sale)
print("Lowest Sale:", lowest_sale)
print(f"Sales above {target} :")
for sale in valid_sales:
    if sale > target:
        print(sale)
if total >= 4000:
    discount = total * 0.10
else:
    discount = 0
final_total = total - discount
print("Discount:", discount)
print("Final Total:", final_total)