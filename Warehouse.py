class Product:
    def __init__(self, name, quantity, price):
        self.name = name
        self.quantity = quantity
        self.price = price

    def total_value(self):
        return self.quantity * self.price

    def __str__(self):
        return f"{self.name}: {self.quantity} pcs, ${self.price} each"


class Warehouse:
    def __init__(self, name):
        self.name = name
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def find_low_stock(self, threshold):
        result = []
        for product in self.products:
            if product.quantity < threshold:
                result.append(product)
        return result

    def total_warehouse_value(self):
        total = 0
        for product in self.products:
            total += product.total_value()
        return total

    def save_to_file(self, filename):
        with open(filename, "w", encoding="utf-8") as file:
            for product in self.products:
                file.write(f"{product.name},{product.quantity},{product.price}\n")

    def load_from_file(self, filename):
        self.products = []
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                try:
                    line = line.strip().split(",")
                    name = line[0]
                    quantity = int(line[1])
                    price = float(line[2])
                    self.add_product(Product(name, quantity, price))
                except (IndexError, ValueError):
                    print("Error parsing line")


warehouse = Warehouse("Main Warehouse")
warehouse.add_product(Product("Laptop", 5, 1000.0))
warehouse.add_product(Product("Mouse", 2, 20.0))
warehouse.add_product(Product("Keyboard", 15, 45.0))

print(f"Total value: {warehouse.total_warehouse_value()}")
print("Low stock (threshold 10):")
for p in warehouse.find_low_stock(10):
    print(p)

warehouse.save_to_file("warehouse.txt")
warehouse.load_from_file("warehouse.txt")
print(f"After reload: {len(warehouse.products)} products")