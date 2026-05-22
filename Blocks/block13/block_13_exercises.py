from core.ui_helper import run_ui_exercise
from core.screen import gotoxy

def starting_decorator(func):

    def wrapper():
        print("Iniciando...")
        func()

    return wrapper

def positive_check(func):

    def wrapper(n):
        if n <= 0:
            print("Number must be positive.")
        else:
            return func(n)

    return wrapper

def log(func):
    def wrapper(a, b):
        print("Calling function...")
        return func(a, b)

    return wrapper

@starting_decorator
def greet():
    print("Hello!")

@positive_check
def square(n):
    return n ** 2

@log
def suma(a, b):
    return a + b

#adicional
def uppercase_decorator(func):

    def wrapper():
        text = func()
        return text.upper()

    return wrapper

@uppercase_decorator
def message():
    return "welcome to python"

class Block13Exercises:

    def exercise_1(self):

        def content(x, y):

            gotoxy(x + 3, y + 3)
            print("--- Decorator Example ---")

            gotoxy(x + 3, y + 5)
            greet()

        run_ui_exercise("EXERCISE 1", 60, 12, content)

    def exercise_2(self):

        def content(x, y):

            gotoxy(x + 3, y + 3)
            print("--- Positive Number Validation ---")

            gotoxy(x + 3, y + 5)
            result1 = square(4)

            gotoxy(x + 3, y + 6)
            print(f"square(4) = {result1}")

            gotoxy(x + 3, y + 8)
            print("square(-3):")

            gotoxy(x + 3, y + 9)
            square(-3)

        run_ui_exercise("EXERCISE 2", 60, 14, content)

    def exercise_3(self):

        def content(x, y):

            gotoxy(x + 3, y + 3)
            print("--- @log Analysis ---")

            gotoxy(x + 3, y + 5)
            result = suma(2, 3)

            gotoxy(x + 3, y + 7)
            print(f"Result: {result}")

        run_ui_exercise("EXERCISE 3", 60, 12, content)
    
    def exercise_4(self):

        def content(x, y):

            gotoxy(x + 3, y + 3)
            print("--- Uppercase Decorator ---")

            gotoxy(x + 3, y + 5)
            print("Original text:")

            gotoxy(x + 5, y + 6)
            print("welcome to python")

            gotoxy(x + 3, y + 8)
            print("Modified text:")

            gotoxy(x + 5, y + 9)
            print(message())
        
        run_ui_exercise("EXERCISE 4", 60, 14, content)