from price_utils import format_price, apply_discount

price = 7980
sale = apply_discount(price)
print(f'原價：{format_price(price)}')
print(f'特價：{format_price(sale)}')