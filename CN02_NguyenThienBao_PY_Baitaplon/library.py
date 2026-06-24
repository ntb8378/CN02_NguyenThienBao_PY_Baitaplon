from models.book import Book
from models.student import Student


class Library:

    def __init__(self):
        self.books = []
        self.students = []

    # ================= BOOK =================

    def add_book(self):

        try:
            id = input("Nhap ma sach: ")
            title = input("Nhap ten sach: ")
            author = input("Nhap tac gia: ")
            quantity = int(input("Nhap so luong: "))

            if quantity < 0:
                print("So luong khong duoc am!")
                return

            new_book = Book(id, title, author, quantity)
            self.books.append(new_book)

            print("Them sach thanh cong!")

        except ValueError:
            print("Du lieu khong hop le!")

    def view_books(self):

        if len(self.books) == 0:
            print("Danh sach rong!")
            return

        print(f"{'ID':<10}{'TITLE':<25}{'AUTHOR':<25}{'QUANTITY':<10}")

        for book in self.books:
            book.show_info()

    def search_book(self):

        search_id = input("Nhap ma sach can tim: ")

        for book in self.books:
            if book.id == search_id:
                print("Da tim thay sach:")
                book.show_info()
                return

        print("Book not found!")

    def delete_book(self):

        delete_id = input("Nhap ma sach can xoa: ")

        for book in self.books:
            if book.id == delete_id:
                self.books.remove(book)
                print("Xoa thanh cong!")
                return

        print("Book not found!")

    # ================= STUDENT =================

    def add_student(self):

        id = input("Nhap ma sinh vien: ")
        name = input("Nhap ho ten: ")
        class_name = input("Nhap lop: ")

        new_student = Student(id, name, class_name)

        self.students.append(new_student)

        print("Them sinh vien thanh cong!")

    def view_students(self):

        if len(self.students) == 0:
            print("Danh sach rong!")
            return

        print(f"{'ID':<10}{'NAME':<25}{'CLASS':<15}")

        for student in self.students:
            student.show_info()

    def search_student(self):

        search_id = input("Nhap ma sinh vien can tim: ")

        for student in self.students:
            if student.id == search_id:
                print("Da tim thay sinh vien:")
                student.show_info()
                return

        print("Student not found!")

    def delete_student(self):

        delete_id = input("Nhap ma sinh vien can xoa: ")

        for student in self.students:
            if student.id == delete_id:
                self.students.remove(student)
                print("Xoa thanh cong!")
                return

        print("Student not found!")

    # ================= BORROW =================

    def borrow_book(self):

        student_id = input("Nhap ma sinh vien: ")
        book_id = input("Nhap ma sach: ")

        student_found = False

        for student in self.students:
            if student.id == student_id:
                student_found = True
                break

        if not student_found:
            print("Student not found!")
            return

        for book in self.books:

            if book.id == book_id:

                if book.borrow_book():
                    print("Muon sach thanh cong!")
                else:
                    print("Sach da het!")

                return

        print("Book not found!")

    # ================= RETURN =================

    def return_book(self):

        book_id = input("Nhap ma sach tra: ")

        for book in self.books:

            if book.id == book_id:
                book.return_book()
                print("Tra sach thanh cong!")
                return

        print("Book not found!")