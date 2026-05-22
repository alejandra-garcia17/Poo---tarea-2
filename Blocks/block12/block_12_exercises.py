from core.ui_helper import run_ui_exercise
from core.screen import gotoxy

class Block12Exercises:

    def exercise_1(self):

        def content(x, y):

            gotoxy(x + 15, y + 1)
            print("EXERCISE 1")

            gotoxy(x + 3, y + 3)

            try:
                number = int(input("Enter an integer: "))
                gotoxy(x + 3, y + 5)
                print(f"Valid number: {number}")
            except ValueError:
                gotoxy(x + 3, y + 5)
                print("ValueError caught!")

        run_ui_exercise("EXERCISE 3 - Result", 60, 12, content)

    def exercise_2(self):
        my_list = [10, 20, 30]
        error_msg = None
        result = None

        try:
            result = my_list[5]  
        except IndexError as e:
            error_msg = str(e)

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"List: {my_list}  (length: {len(my_list)})")
            gotoxy(x + 3, y + 5)
            print("Attempt: my_list[5]")
            gotoxy(x + 3, y + 7)
            if error_msg:
                print(f"IndexError caught: '{error_msg}'")
                gotoxy(x + 3, y + 9)
                print("Valid indices: 0, 1, 2  (or -3, -2, -1)")
            else:
                print(f"Result: {result}")

        run_ui_exercise("EXERCISE 2 - IndexError", 60, 14, content)

    def exercise_3(self):

        def content(x, y):

            gotoxy(x + 15, y + 1)
            print("EXERCISE 3")

            try:
                number1 = int(input("Enter first number: "))
                number2 = int(input("Enter second number: "))
                result = number1 / number2

                gotoxy(x + 3, y + 6)
                print(f"Result: {result}")
            except ValueError:
                gotoxy(x + 3, y + 6)
                print("ValueError detected!")

            except ZeroDivisionError:
                gotoxy(x + 3, y + 6)
                print("Cannot divide by zero!")

        run_ui_exercise("EXERCISE 3", 70, 14, content)

    def exercise_4(self):

        data = {
            "name": "Sofia",
            "age": 20
        }

        def content(x, y):

            gotoxy(x + 18, y + 1)
            print("EXERCISE 4")

            gotoxy(x + 3, y + 3)
            print("Dictionary:")

            gotoxy(x + 5, y + 5)
            print(data)

            try:
                city = data["city"]

                gotoxy(x + 3, y + 7)
                print(f"City: {city}")

            except KeyError:
                gotoxy(x + 3, y + 7)
                print("Error: key 'city' does not exist.")

        run_ui_exercise( "EXERCISE 4 - KeyError", 65, 12, content)
