from core.ui_helper import run_ui_exercise  
from core.screen import gotoxy

class Product:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.price = price

        if price <= 0: 
            raise ValueError("El precio debe ser mayor a cero.")
    
class Student:
    def __init__(self, name, notes=None):
        self.name = name
        self.notes = notes

        if notes is None:
            self.notes = []
        else:
            self.notes = notes

class Student_Dict:
    def __init__(self, id_student, name, notes):
        self.id_student = id_student
        self.name = name
        self.notes = notes
 
    @classmethod
    def from_dictionary(cls, data):
        return cls(data["id_student"], data["name"], data["notes"])
    
class Book:
    def __init__(self, id_book, nameBook, author, gender):
        self.id_book = id_book
        self.nameBook = nameBook
        self.author = author
        self.gender = gender
    
    @classmethod
    def from_dictionary(cls, data):
        return cls(data["id_book"], data["name"], data["author"], data["gender"])
        

class Block1Exercises:

    def exercise_1(self):

        produc1 = Product("P001", "Cookies", 0.50)
        produc2 = Product("P002", "Polaca", 0.75)

        def content(x, y):

            gotoxy(x + 3, y + 3)
            print(f"Code:{produc1.code} | Name: {produc1.name} | Price $: {produc1.price}")

            gotoxy(x + 3, y + 5)
            print(f"Code:{produc1.code} | Name: {produc2.name} | Price $: {produc2.price}")

        run_ui_exercise("EXERCISE 1", 60, 12, content) 

    def exercise_2(self):
        student1 = Student("Alejandra", [10, 8, 7])
        student2 = Student("Valentina")

        def content(x, y):

            gotoxy(x + 3, y + 3)
            print(f"Name: {student1.name} | Notes: {student1.notes}")

            gotoxy(x + 3, y + 5)
            print(f"Name: {student2.name} | Notes: {student2.notes}")

        run_ui_exercise("EXERCISE 2", 60, 12, content)
    
    def exercise_3(self):
        data = {
            "id_student": 1, 
            "name": "Daniel", 
            "notes": [10, 8, 7]
        }

        student3 = Student_Dict.from_dictionary(data)

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"ID: {student3.id_student} | Name: {student3.name} | Notes: {student3.notes}")

        run_ui_exercise("EXERCISE 3", 60, 12, content)

    def exercise_4(self):
        data = {
            "id_book": 1,
            "name": "North and South",
            "author": "Elizabeth Gaskell",
            "gender": "Romance"
        }

        book1 = Book.from_dictionary(data)

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"ID: {book1.id_book} | Book Name: {book1.nameBook} | Author: {book1.author} | Gender: {book1.gender}")

        run_ui_exercise("EXERCISE 4", 90, 12, content)
