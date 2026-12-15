import logging
import requests

logging.basicConfig(
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename="big_project.log",
    encoding="utf-8"
    
)
class BankAccount:
    def __init__(self, owner, balance,  age, passport=False):
        owner_input = input("Введіть своє ім'я: ")
        balance_input = int(input("Введіть ваш баланс: "))
        age_input = int(input("Введіть ваш вік: "))
        passport = input("Присутній паспорт?(так/ні): ").lower().strip()
        
        self.owner = owner or owner_input
        self._balance = balance_input if balance_input is not None else balance
        self.age = age_input if age_input is not None else age
        if passport == "так":
            passport = True
        elif passport == "ні":
            passport = False
        else:
            print("Помилка паспорту!")
            passport = False
        self.passport = passport
        
        self.count_transaction = 0
        
    def registration(self):
        if self.age < 18:
            print("Користування банком дозволено лише з 18 років")
            logging.warning("Користування банком дозволено лише з 18 років")
            return False
        if len(self.owner) < 6:
            print("Ім'я не може бути менше 6 символів!")
            logging.warning("Ім'я не може бути менше 6 символів!")
            return False
        elif not self.passport:
            print("Користування банком без паспорта заборонено!")
            logging.info("Користування банком без паспорта заборонено!")
            return False
        else:
            print("Реєстрація успішно пройдена!")
            logging.info("Успішна реєстрація!")
            return True

class Transactions:
    def __init__(self, account: BankAccount):
        self.account = account
        self.limit = 5
    
    def check_limits(self):
        try:
            limit = int(input("Введи ліміт транзакцій: "))
            if limit < 0:
                print("Ліміт не може бути від'ємним!")
                return
            self.limit = limit
            print(f"Новий ліміт транзакцій: {self.limit}")
            logging.info(f"Введено новий ліміт транзакцій для {self.account.owner} : {self.limit}")
        except ValueError:
            print("Введенно недійсні значення!")
            logging.warning("Введено недійсні значення для зміни ліміту")
    def deposit(self):
        try:
            if self.account.count_transaction < self.limit:
                amount = int(input("Введіть кількість грошей яку хочете додати до балансу: "))
                if amount > 0:
                    self.account._balance += amount
                    print(f"Баланс на суму {amount} успішно доданий!    Ваш баланс: {self.account._balance}")
                    logging.info("Баланс успішно доданий!")
                    self.account.count_transaction += 1
                else:
                    print("Сума поповнення має бути більшою за нуль!") 
            else:
                print(f"Ліміт на транзакції! {self.account.count_transaction}/{self.limit}")
                logging.warning("Ліміт на транзакції!")
        except ValueError:
            print("Введенно недійсні значення!")
            logging.warning("Введено недійсні значення для депозиту!")
    
    def withdraw(self):
        try:
            if self.account.count_transaction < self.limit:
                amount = int(input("Введіть кількість грошей яку зняти з балансу: "))
                if self.account._balance < amount:
                    print("Недостатньо грошей для зняття з балансу!")
                    logging.warning("Недостатньо грошей для зняття з балансу!")
                    return False
                elif amount <= 0:
                    print("Не можна знімати від'ємну суму!")
                    return False
                else:
                    self.account._balance -= amount
                    print(f"Кошти успішно знято!    Ваш баланс: {self.account._balance}")
                    logging.info("Кошти успішно знято!")
                    self.account.count_transaction += 1
            else:
                print(f"Ліміт на транзакції! {self.account.count_transaction}/{self.limit}")
        except ValueError:
            print("Введенно недійсні значення!")
            logging.warning("Введено недійсні значення для зняття з балансу!")
     
    def get_history_transactions(self):
        pass
    
    def transfer(self, other_bank):
        try:
            if self.account.count_transaction < self.limit:
                amount = int(input("Введи суму для переказу на іншу картку: "))
                if amount <= 0:
                    print("Не можна переказувати від'ємну суму!")
                    return False
                elif self.account._balance < amount:
                    print("Не вистачає коштів для переказу на картку!")
                    logging.warning("Не вистачає коштів для переказу на картку!")
                    return False
                else:
                    other_bank._balance += amount
                    self.account._balance -= amount
                    print(f"Кошти успішно переказано!    Ваш баланс: {self.account._balance}")
                    logging.info("Кошти успішно переказано!")
                    self.account.count_transaction += 1
            else:
                print(f"Ліміт на транзакції! {self.account.count_transaction}/{self.limit}")
        except ValueError:
            print("Введенно недійсні значення!")
            logging.warning("Введено недійсні значення для переказу на іншу картку!")
            
    def get_balance(self):
        return f"Поточний баланс: {self.account._balance}"
    
    def show_rates():
        url = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"
        try:
            resposne = requests.get(url, timeout=14)
            resposne.raise_for_status()
            print(resposne.status_code)
            
            data = resposne.json()
            
            print("=== Курси валют (UAH) ===")
            for item in data:
                if item.get("cc") in ("USD", "EUR"):
                    print(f"{item['cc']}: {item['rate']:.2f}")
                    
            logging.info("Переглянуто курси валют")
        except requests.exceptions.Timeout:
            print("Час на запит вичерпано!")
            logging.warning("Час на запит вичерпано!")      
        except requests.exceptions.RequestException as e:
            print("Виникла помилка!", e)
            logging.error("Виникла помилка!")
        except (ValueError, KeyError, TypeError) as exc:
            print("Некоректні дані!")
            logging.error("Некоректні дані!")
class MainMenu:
    def __init__(self, account: BankAccount, other_account: BankAccount):
        self.account = account
        self.other_account = other_account
        self.running = True
        
    def show_options(self):
        print("=" * 20, "Меню", "=" * 20)
        print(" " * 5, "1 -- Поповнити баланс", " " * 5)
        print(" " * 5, "2 -- Зняти кошти", " " * 5)
        print(" " * 5, "3 -- Переказати кошти на іншу картку", " " * 5)
        print(" " * 5, "4 -- Подивитись історію транзакцій", " " * 5)
        print(" " * 5, "5 -- Подивитись поточний баланс", " " * 5)
        print(" " * 5, "6 -- Змінити ліміти транзакцій", " " * 5)
    
    def run(self):
        while self.running:
            self.show_options()
            choice = input("Вибери опцію(exit -- Вихід): ").strip()
            tr = Transactions(self.account)
            if choice == "1":
                tr.deposit()
            elif choice == "2": 
                tr.withdraw()
            elif choice == "3":
                tr.transfer(self.other_account)
            elif choice == "4":
                tr.get_history_transactions()
            elif choice == "5":
                print(tr.get_balance())
            elif choice == "6":
                tr.check_limits()
            elif choice == "exit":
                self.running = False
                logging.info("Користувач вийшов з меню!")
            else:
                print("Невідома операція!")
                
if __name__ == "__main__":
    print("=== Реєстрація основного аккаунту ===")
    acc1 = BankAccount("", 0, 0)
    if not acc1.registration():
        raise SystemExit
    
    print("=== Реєстрація другого аккаунту ===")
    acc2 = BankAccount("", 0, 0)
    if not acc2.registration():
        raise SystemExit
    
    menu = MainMenu(acc1, acc2)
    
    menu.run()
    