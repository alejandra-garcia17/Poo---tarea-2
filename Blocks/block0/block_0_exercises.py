from core.ui_helper import run_ui_exercise  
from core.screen import gotoxy


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Book:
    def __init__(self, name, author, category):
        self.name = name
        self.author = author
        self.category = category

class Block0Exercises:

    def exercise_1(self):
        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("5 classes for a library system:")
            
            classes = ["Book", "User", "Loan", "Author", "Category"]
            for i, cls in enumerate(classes):
                gotoxy(x + 5, y + 5 + i)
                print(f"- {cls}")

        run_ui_exercise("EXERCISE 1", 50, 12, content)

    def exercise_2(self):
        person1 = Person("Alejandra", 20)
        person2 = Person("Valentina", 19)
        person3 = Person("Sofia", 21)

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"Name: {person1.name} | Age: {person1.age}")
            gotoxy(x + 3, y + 5)
            print(f"Name: {person2.name} | Age: {person2.age}")
            gotoxy(x + 3, y + 7)
            print(f"Name: {person3.name} | Age: {person3.age}")

        run_ui_exercise("EXERCISE 2", 60, 12, content)

    def exercise_3(self):
        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("Difference between class and object:")
            gotoxy(x + 3, y + 5)
            print("A class is a template.")
            gotoxy(x + 3, y + 7)
            print("An object is an instance created from the class.")

        run_ui_exercise("EXERCISE 3", 65, 12, content)

    def exercise_4(self):
        book1 = Book("Pride and Prejudice", "Jane Austen", "Romance")

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"Name: {book1.name} | Author: {book1.author} | Category: {book1.category}")
            gotoxy(x + 3, y + 4)

        # Ajusté la altura a 10 como tenías originalmente, 
        # el "Press enter..." se adaptará automáticamente abajo del todo.
        run_ui_exercise("EXERCISE 4", 70, 10, content)