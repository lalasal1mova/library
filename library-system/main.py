import json

from library.book import Book
from library.member import Member

with open("books.json", "r", encoding="utf-8") as f:
    data = json.load(f)

books = []

for item in data:
    book = Book(item["title"], item["author"], item["year"],item["isbn"])
    books.append(book)


member1 = Member("Aysel", 1)
member2 = Member("Murad", 2)

member1.borrow_book(books[0])
member1.borrow_book(books[1])

member2.borrow_book(books[0])

member1.borrow_book(books[2])
member1.borrow_book(books[3])

member1.return_book(books[0])

member2.borrow_book(books[0])

print("\n--- KİTABLAR ---")

for book in books:
    print("----------------")
    print(book)


print("\n--- ÜZVLƏR ---")

print(member1)
print("----------------")
print(member2)