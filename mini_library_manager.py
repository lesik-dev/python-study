class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.is_taken = False

    def take(self):
        self.is_taken = True

    def return_book(self):
        self.is_taken = False

    def __str__(self):
        status = "taken" if self.is_taken else "available"
        return f"{self.title} - {self.author} ({self.year}) [{status}]"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def show_books(self):
        if not self.books:
            print("Бібліотека порожня")
        else:
            for book in self.books:
                print(book)

    def take_book(self, title):
        for book in self.books:
            if book.title == title:
                book.take()
                print(f"Ви взяли книгу '{title}'")
                break
        else:
            print(f"Книгу '{title}' не знайдено")

    def return_book(self, title):
        for book in self.books:
            if book.title == title:
                book.return_book()
                print(f"Ви повернули книгу: '{title}'")
                break
        else:
            print(f"Книгу '{title}' не знайдено")

    def find_book(self, title):
        for book in self.books:
            if book.title == title:
                print(book)
                break
        else:
            print(f"Книгу '{title}' не знайдено")

    def find_by_author(self, author):
        result = []
        for book in self.books:
            if book.author == author:
                result.append(book)

        if not result:
            print(f"Книг автора '{author}' не знайдено")
        else:
            for book in result:
                print(book)
        return result

    def remove_book(self, title):
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                print(f"Книгу '{title}' успішно видалено")
                break
        else:
            print(f"Книгу '{title}' не знайдено для видалення")

    def save_to_file(self, filename="library.txt"):
        with open(filename, "w", encoding="utf-8") as file:
            for book in self.books:
                res = f"{book.title},{book.author},{book.year},{book.is_taken}\n"
                file.write(res)
        print("Дані збережено у файл!")

    def load_from_file(self, filename="library.txt"):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                self.books = []
                for line in file:
                    line = line.strip()
                    if line:
                        title, author, year, is_taken_str = line.split(",")
                        new_book = Book(title, author, int(year))
                        new_book.is_taken = (is_taken_str == "True")
                        self.books.append(new_book)
            print("Дані успішно завантажено з файлу!")
        except (ValueError, FileNotFoundError):
            print("Помилка при зчитанні файлу або файл не знайдено!")


library = Library()

book1 = Book("Python Basics", "Alex", 2024)
book2 = Book("Clean Code", "Robert Martin", 2008)
book3 = Book("The Clean Coder", "Robert Martin", 2011)

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

print("--- Початковий список книг ---")
library.show_books()


print("\n--- Пошук за автором 'Robert Martin' ---")
library.find_by_author("Robert Martin")


print("\n--- Взаємодія з книгами ---")
library.take_book("Clean Code")
library.show_books()


print("\n--- Збереження ---")
library.save_to_file("library.txt")


print("\n--- Завантаження у новий об'єкт бібліотеки ---")
new_library = Library()
new_library.load_from_file("library.txt")

print("\n--- Стан нової бібліотеки після завантаження ---")
new_library.show_books()