import os
import pickle
from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name):
        self._name = name
    
    @abstractmethod
    def display_info(self):
        pass
    
    @property
    def name(self):
        return self._name

class User(Person):
    def __init__(self, name):
        super().__init__(name)
        self._borrowed_books = []
    
    def display_info(self):
        return f"Пользователь: {self._name}"
    
    def borrow_book(self, book_title):
        self._borrowed_books.append(book_title)
    
    def return_book(self, book_title):
        if book_title in self._borrowed_books:
            self._borrowed_books.remove(book_title)
            return True
        return False
    
    @property
    def borrowed_books(self):
        return self._borrowed_books.copy()
    
    @borrowed_books.setter
    def borrowed_books(self, books):
        self._borrowed_books = books

class Librarian(Person):
    def display_info(self):
        return f"Библиотекарь: {self._name}"

class Book:
    def __init__(self, title, author):
        self._title = title
        self._author = author
        self._is_available = True
    
    @property
    def title(self): return self._title
    @property
    def author(self): return self._author
    @property
    def is_available(self): return self._is_available
    @is_available.setter
    def is_available(self, value): self._is_available = value
    
    def __str__(self):
        status = "доступна" if self._is_available else "выдана"
        return f"'{self._title}' - {self._author} ({status})"

class Library:
    def __init__(self):
        self._books = []
        self._users = []
        self._librarians = []
        self._current_user = None
        self._current_librarian = None
    
    def save_data(self):
        with open("library.pkl", "wb") as f:
            pickle.dump((self._books, self._users, self._librarians), f)
        print("Данные сохранены!")
    
    def load_data(self):
        if os.path.exists("library.pkl"):
            with open("library.pkl", "rb") as f:
                self._books, self._users, self._librarians = pickle.load(f)
            print("Данные загружены!")
        else:
            self._books = []
            self._users = []
            self._librarians = [Librarian("Иванов Иван")]
            print("Созданы начальные данные (библиотекарь по умолчанию).")
    
    def add_book(self, title, author):
        self._books.append(Book(title, author))
        print(f"Книга '{title}' добавлена!")
        return True
    
    def remove_book(self, title):
        for i, book in enumerate(self._books):
            if book.title.lower() == title.lower():
                if not book.is_available:
                    print(f"Книга '{title}' выдана и не может быть удалена!")
                    return False
                del self._books[i]
                print(f"Книга '{title}' удалена!")
                return True
        print(f"Книга '{title}' не найдена!")
        return False
    
    def register_user(self, name):
        if any(user.name.lower() == name.lower() for user in self._users):
            print(f"Пользователь '{name}' уже есть!")
            return False
        self._users.append(User(name))
        print(f"Пользователь '{name}' зарегистрирован!")
        return True
    
    def view_all_users(self):
        if not self._users:
            print("Нет пользователей.")
            return
        print("\nВСЕ ПОЛЬЗОВАТЕЛИ")
        for i, user in enumerate(self._users, 1):
            print(f"{i}. {user.display_info()}")
            books = user.borrowed_books
            print(f"   Взятые книги: {', '.join(books) if books else 'нет'}")

    
    def view_all_books(self):
        if not self._books:
            print("Нет книг.")
            return
        print("\nВСЕ КНИГИ")
        for i, book in enumerate(self._books, 1):
            print(f"{i}. {book}")

    
    def view_available_books(self):
        available = [book for book in self._books if book.is_available]
        if not available:
            print("Нет доступных книг.")
            return
        print("\nДОСТУПНЫЕ КНИГИ")
        for i, book in enumerate(available, 1):
            print(f"{i}. '{book.title}' - {book.author}")
    
    def borrow_book_user(self, book_title):
        if not self._current_user:
            print("Ошибка авторизации!")
            return False
        
        for book in self._books:
            if book.title.lower() == book_title.lower():
                if book.is_available:
                    book.is_available = False
                    self._current_user.borrow_book(book.title)
                    print(f"Вы взяли книгу '{book.title}'!")
                    return True
                else:
                    print(f"Книга '{book.title}' уже выдана!")
                    return False
        
        print(f"Книга '{book_title}' не найдена!")
        return False
    
    def login_user(self, name):
        for user in self._users:
            if user.name.lower() == name.lower():
                self._current_user = user
                print(f"Добро пожаловать, {user.name}!")
                return True
        print(f"Пользователь '{name}' не найден!")
        return False
    
    def login_librarian(self, name):
        for librarian in self._librarians:
            if librarian.name.lower() == name.lower():
                self._current_librarian = librarian
                print(f"Добро пожаловать, {librarian.name}!")
                return True
        print(f"Библиотекарь '{name}' не найден!")
        return False
    
    def logout(self):
        self._current_user = None
        self._current_librarian = None
        print("Выход выполнен!")
    
    def get_current_role(self):
        if self._current_librarian: return "librarian"
        if self._current_user: return "user"
        return None

def main():
    library = Library()
    library.load_data()
    
    print("="*40)
    print("СИСТЕМА БИБЛИОТЕКИ")
    print("="*40)
    
    while True:
        role = library.get_current_role()
        
        if not role:
            print("\nВыберите роль:")
            print("1. Библиотекарь")
            print("2. Пользователь")
            print("3. Выход")
            
            choice = input("Введите номер: ").strip()
            
            if choice == "1":
                name = input("Введите ваше имя: ").strip()
                library.login_librarian(name)
            elif choice == "2":
                name = input("Введите ваше имя: ").strip()
                library.login_user(name)
            elif choice == "3":
                library.save_data()
                print("До свидания!")
                break
        
        elif role == "librarian":
            print("\nМЕНЮ БИБЛИОТЕКАРЯ")
            print("1. Добавить книгу")
            print("2. Удалить книгу")
            print("3. Зарегистрировать пользователя")
            print("4. Показать всех пользователей")
            print("5. Показать все книги")
            print("6. Выйти")
            
            choice = input("Введите номер: ").strip()
            
            if choice == "1":
                title = input("Название книги: ").strip()
                author = input("Автор: ").strip()
                library.add_book(title, author)
            elif choice == "2":
                title = input("Название для удаления: ").strip()
                library.remove_book(title)
            elif choice == "3":
                name = input("Имя нового пользователя: ").strip()
                library.register_user(name)
            elif choice == "4":
                library.view_all_users()
            elif choice == "5":
                library.view_all_books()
            elif choice == "6":
                library.logout()
        
        elif role == "user":
            print("\nМЕНЮ ПОЛЬЗОВАТЕЛЯ")
            print("1. Показать доступные книги")
            print("2. Взять книгу")
            print("3. Выйти")
            
            choice = input("Введите номер: ").strip()
            
            if choice == "1":
                library.view_available_books()
            elif choice == "2":
                title = input("Название книги: ").strip()
                library.borrow_book_user(title)
            elif choice == "3":
                library.logout()

if __name__ == "__main__":
    main()