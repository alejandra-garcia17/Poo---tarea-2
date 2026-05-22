from core.ui_helper import run_ui_exercise  
from core.screen import gotoxy
from core.mixins import ValidationMixin

class Block4Exercises(ValidationMixin):
    def exercise_1(self):
        def content(x, y):
            gotoxy(x + 3, y + 3)
            name = input("Enter your name: ")
            age = self.get_valid_number("Enter your age: ", x + 3, y + 4)

            gotoxy(x + 3, y + 6)
            print(f"Hello, {name}! You are {age} years old.")
            gotoxy(x + 3, y + 7)
            print("¿Sabías que todos los planetas del sistema solar podrían caber dentro del sol y aún así sobraría espacio?")

        run_ui_exercise("EXERCISE 1 - Result", 110, 10, content)
    
    def exercise_2(self):
        def content(x, y):
            num1 = self.get_valid_number("Enter first number: ", x + 3, y + 3)
            num2 = self.get_valid_number("Enter second number: ", x + 3, y + 4)

            num1 = float(num1)
            num2 = float(num2)
            total = num1 + num2
            average = total / 2

            gotoxy(x + 3, y + 6)
            print(f"Number 1: {num1}  |  Number 2: {num2}")
            gotoxy(x + 3, y + 7)
            print(f"Sum: {total}")
            gotoxy(x + 3, y + 8)
            print(f"Average: {average}")

        run_ui_exercise("EXERCISE 3 - Result", 60, 12, content)

    def exercise_3(self):
        def content(x, y):
            gotoxy(x + 3, y + 3)
            num = input("Enter a number (without converting): ")
            result = num + "5"

            gotoxy(x + 3, y + 3)
            print("--- What happens without int() conversion? ---")
            gotoxy(x + 3, y + 5)
            print(f"You entered: '{num}'  (type: {type(num).__name__})")
            gotoxy(x + 3, y + 7)
            print(f"Result of num + '5' = '{result}'  <- Concatenation, not addition!")
            gotoxy(x + 3, y + 9)
            print("To add numbers use: int(input(...))")

        run_ui_exercise("EXERCISE 3 - Result", 65, 14, content)

    def exercise_4(self):
        def content(x, y):
            num = self.get_valid_number("Enter a number: ", x + 3, y + 3)

            gotoxy(x + 3, y + 5)
            print(f"El doble de {num} es {num*2}")
            gotoxy(x + 3, y + 6)
            print(f"El triple de {num} es {num*3}")

        run_ui_exercise("EXERCISE 3 - Result", 65, 14, content)





