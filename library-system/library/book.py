from datetime import datetime

class Book:
    def __init__(self, title, author, year, isbn):
        self.title = title
        self.author = author
        self.year = year
        self.isbn = isbn
        self.is_available = True
        self.borrowed_by = None

    def borrow(self, member_name):
        try:
            if self.is_available:
                self.is_available = False
                self.borrowed_by = member_name
                return True

            else:
                raise ValueError

        except ValueError:
            print("Bu kitab artiq verilib!")
            return False

    def give_back(self):
        try:
            if not self.is_available:
                self.is_available = True
                self.borrowed_by = None
                return True

            else:
                raise ValueError

        except ValueError:
            print("Bu kitab artiq kitabxanadi")
            return False

    def age(self):
        current_year = datetime.now().year
        age = current_year - self.year

        return age

    def info(self):
        if self.is_available:
            return(f"{self.author} - {self.title}({self.year}) | movcuddur")

        else:
            return(f"{self.author} - {self.title}({self.year}) | verilib")

    def __str__(self):
        return self.info()
