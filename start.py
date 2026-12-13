import random
from colorama import Fore
from colorama import Style

from result import check_guess


def start_game():
    secret_number = random.randint(1, 20)
    print("Я загадав число від 1 до 20.")

    while True:
        try:
            guess = int(input(Style.RESET_ALL + "Введи число: "))
        except ValueError:
            print("Потрібно ввести ціле число.")
            continue

        result = check_guess(secret_number, guess)
        if result == "замало":
            color = Fore.YELLOW
        elif result == "забагато":
            color = Fore.RED
        else:
            color = Fore.GREEN

        print(color + Style.DIM + result + Style.RESET_ALL)
        if result == "вгадав":
            break

