from book import Book
from student import Student


class Library:
    def __init__(self):
        self.books = []
        self.students = []

    def add_book(self):
        try:
            book_id = input("Book ID: ").strip()
            title = input("Title: ").strip()
            author = input("Author: ").strip()

            quantity = int(input("Quantity: "))

            if quantity < 0:
                raise ValueError("Quantity cannot be negative")

            self.books.append(
                Book(
                    book_id,
                    title,
                    author,
                    quantity
                )
            )

            print("Book added successfully")

        except ValueError as e:
            print(e)

    def view_books(self):
        if not self.books:
            print("No books found")
            return

        for book in self.books:
            book.show_info()

    def search_book(self):
        book_id = input("Enter Book ID: ").strip()

        for book in self.books:
            if book.id == book_id:
                print("Book found")
                book.show_info()
                return

        print("Book not found")

    def delete_book(self):
        book_id = input("Enter Book ID: ").strip()

        for book in self.books:
            if book.id == book_id:
                self.books.remove(book)
                print("Book deleted")
                return

        print("Book not found")

    def add_student(self):
        student_id = input("Student ID: ").strip()
        name = input("Student Name: ").strip()
        class_name = input("Class Name: ").strip()

        self.students.append(
            Student(
                student_id,
                name,
                class_name
            )
        )

        print("Student added successfully")

    def view_students(self):
        if not self.students:
            print("No students found")
            return

        for student in self.students:
            student.show_info()

    def search_student(self):
        student_id = input("Enter Student ID: ").strip()

        for student in self.students:
            if student.id == student_id:
                print("Student found")
                student.show_info()
                return

        print("Student not found")

    def delete_student(self):
        student_id = input("Enter Student ID: ").strip()

        for student in self.students:
            if student.id == student_id:
                self.students.remove(student)
                print("Student deleted")
                return

        print("Student not found")

    def borrow_book(self):
        book_id = input("Book ID: ").strip()

        for book in self.books:
            if book.id == book_id:
                try:
                    book.borrow()
                    print("Borrow successful")
                except ValueError as e:
                    print(e)
                return

        print("Book not found")

    def return_book(self):
        book_id = input("Book ID: ").strip()

        for book in self.books:
            if book.id == book_id:
                book.return_book()
                print("Return successful")
                return

        print("Book not found")