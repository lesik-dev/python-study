class Transaction:
    def __init__(self, amount, category):
        self.amount = amount
        self.category = category

    def __str__(self):
        return f"{self.category}: {self.amount}"


class Wallet:
    def __init__(self, owner):
        self.owner = owner
        self.transactions = []

    def add_transaction(self, transaction):
        self.transactions.append(transaction)

    def total_by_category(self, category):
        total = 0
        for cat in self.transactions:
            if cat.category == category:
                total += cat.amount
        return total

    def __len__(self):
        return len(self.transactions)

    def save_to_file(self, filename):
        with open(filename, "w", encoding="utf-8") as file:
            for line in self.transactions:
                result = f"{line.amount},{line.category}\n"
                file.write(result)

    def load_from_file(self, filename):
        self.transactions = []
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                try:
                    parts = line.strip().split(",")
                    amount = float(parts[0])
                    category = parts[1]
                    
                    transaction = Transaction(amount, category)
                    self.add_transaction(transaction)
                except (IndexError, ValueError):
                    print(f"Пошкоджений рядок пропущено: {line.strip()}")



wallet = Wallet("Олексій")


wallet.add_transaction(Transaction(100.0, "Їжа"))
wallet.add_transaction(Transaction(50.0, "Транспорт"))
wallet.add_transaction(Transaction(200.0, "Їжа"))

print(f"Всього транзакцій: {len(wallet)}")
print(f"Витрати на 'Їжа': {wallet.total_by_category('Їжа')}")


wallet.save_to_file("expenses.txt")


wallet.load_from_file("expenses.txt")
print(f"Після завантаження з файлу транзакцій: {len(wallet)}")
print("Плюс цей рядок")
