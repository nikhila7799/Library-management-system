class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.__available = True

    def is_available(self):
        return self.__available

    def issue(self):
        if self.__available:
            self.__available = False
            return True
        return False

    def return_book(self):
        self.__available = True


class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

    def borrow_book(self, book):
        self.borrowed_books.append(book)

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)


class StudentMember(Member):
    fine_per_day = 5


class StaffMember(Member):
    fine_per_day = 2


class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)

    def add_member(self, member):
        self.members.append(member)

    def search_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def get_member(self, member_id):
        for mem in self.members:
            if mem.member_id == member_id:
                return mem
        return None

    # Issue a book to a member
    def issue_book(self, book_title, member_id):
        book = self.search_book(book_title)
        member = self.get_member(member_id)

        if not book:
            return "Book not found"
        if not member:
            return "Member not found"

        if book.issue():
            member.borrow_book(book)
            return f"{book.title} successfully issued to {member.name}"
        else:
            return "Book is already issued"

    # Return a book with fine calculation
    def return_book(self, book_title, member_id, late_days):
        book = self.search_book(book_title)
        member = self.get_member(member_id)

        if not book or not member:
            return "Invalid return input"

        book.return_book()
        member.return_book(book)

        fine = late_days * member.fine_per_day
        return f"Book returned. Fine = {fine}"


# ---------------------------
# TESTING (OUTSIDE THE CLASS)
# ---------------------------

lib = Library()

# Add books
lib.add_book(Book("The Great Gatsby", "F. Scott Fitzgerald", "1234567890"))
lib.add_book(Book("To Kill a Mockingbird", "Harper Lee", "0987654321"))

# Add members
lib.add_member(StudentMember("Alice", "S001"))
lib.add_member(StaffMember("Bob", "ST001"))

# Issue books
print(lib.issue_book("The Great Gatsby", "S001"))
print(lib.issue_book("The Great Gatsby", "ST001"))

# Return book with fines
print(lib.return_book("The Great Gatsby", "S001", late_days=3))

# Issue again after return
print(lib.issue_book("The Great Gatsby", "ST001"))
