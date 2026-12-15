products = [
    {"name": "Keyboard", "price": 1200, "quantity": 3},
    {"name": "Mouse", "price": 700, "quantity": 5},
    {"name": "Headphones", "price": 1800, "quantity": 2}
]
def add_product(products, name, price, quantity):
    result = {}
    result["name"] = name
    result["price"] = price
    result["quantity"] = quantity
    products.append(result)
def find_product(products, name):
    for product in products:
        if product["name"] == name:
            return product
def update_price(products, name, new_price):
    for product in products:
        if product["name"] == name:
            product["price"] = new_price
def update_quantity(products, name, quantity):
    for product in products:
        if product["name"] == name:
            product["quantity"] = quantity
def total_value(products):
    total = 0
    for product in products:
        result = product["price"] * product["quantity"]
        total += result
    return total
def most_expensive(products):
    most_exp = None
    for product in products:
        if most_exp is None or most_exp["price"] < product["price"]:
            most_exp = product
    return most_exp
def low_stock(products, limit):
    result = []
    for product in products:
        if product["quantity"] <= limit:
            result.append(product)
    return result
def delete_product(products, name):
    for product in products:
        if product["name"] == name:
            products.remove(product)
def show_products(products):
    for product in products:
        print(f'{product["name"]} - {product["price"]} грн, кількість: {product["quantity"]}')

add_product(products,"Monitor", 5000,2)
update_price(products, "Mouse", 900)
update_quantity(products, "Keyboard", 10)
print(find_product(products, "Headphones"))
print(low_stock(products, 2))
print(most_expensive(products))
print(total_value(products))
delete_product(products, "Mouse")
show_products(products)

for i in range(1, 5):
    print(i, "=")
    
print("f")
print("2222")