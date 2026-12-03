class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)

    def find_by_author(self, author):
        return [b for b in self.books if b.author == author]


lib = Library()
b1 = Book("Clean Code", "Robert Martin")
b2 = Book("Clean Architecture", "Robert Martin")
b3 = Book("Python Crash Course", "Eric Matthes")
for b in (b1, b2, b3):
    lib.add_book(b)

for b in lib.find_by_author("Robert Martin"):
    print(b.title)

lib.remove_book(b3)
print(len(lib.books))  # 2