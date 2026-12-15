from .book import Book

class Member:
    MAX_BOOKS = 3

    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

    def borrow_book(self, book):
        try:
            if len(self.borrowed_books) >= Member.MAX_BOOKS:
                raise ValueError("En cox 3 kitab goturmek olar")

            if book.borrow(self.name):
                self.borrowed_books.append(book)
                print(f"{self.name} '{book.title}' kitabini goturdu!")
                return True

            return False

        except ValueError as error:
            print(error)
            return False

    def return_book(self, book):
        try:
            if book not in self.borrowed_books:
                raise ValueError("Bu kitab sizde deyil")

            if book.give_back():
                self.borrowed_books.remove(book)
                print("Kitab ugurla geri qaytarildi!")
                return True

            return False

        except ValueError as error:
            print(error)
            return False

    def list_books(self):
        if len(self.borrowed_books) == 0:
            return "Kitab yoxdur"

        else:
            result = ""

            for i, book in enumerate(self.borrowed_books, start=1):
                result += f"{i}. {book}\n"

            return result

    def info(self):
        return (
            f"Uzv: {self.name}\n"
            f"ID: {self.member_id}\n"
            f"Götürdüyü kitablar:\n{self.list_books()}"
        )

    def __str__(self):
        return self.info()