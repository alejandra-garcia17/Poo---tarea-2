from core.ui_helper import run_ui_exercise  
from core.screen import gotoxy
from core.mixins import ValidationMixin

class Block5Exercises(ValidationMixin):
    def exercise_1(self):
        def content(x, y):
            value = self.get_valid_number("Enter an integer number: ", x + 3, y + 3)

            number = int(value)
            result = "Even" if number % 2 == 0 else "Odd"

            gotoxy(x + 3, y + 3)
            print(f"Number entered: {number}")
            gotoxy(x + 3, y + 5)
            print(f"Result: {number} is {result}")

        run_ui_exercise("EXERCISE 1 - Result", 50, 10, content)
    
    def exercise_2(self):
        def content(x, y):
            value = self.get_valid_number("Enter an integer number: ", x + 3, y + 3)

            grade = float(value)
            if grade < 0 or grade > 100:
                raise ValueError("Grade must be between 0 and 100.")

            if grade >= 90:
                letter = "A"
            elif grade >= 80:
                letter = "B"
            elif grade >= 70:
                letter = "C"
            elif grade >= 60:
                letter = "D"
            else:
                letter = "F"

            gotoxy(x + 3, y + 6)
            print(f"Grade entered: {grade}")
            gotoxy(x + 3, y + 7)
            print(f"Letter grade assigned: {letter}")
            gotoxy(x + 3, y + 8)
            print("Scale: A>=90 | B>=80 | C>=70 | D>=60 | F<60")


        run_ui_exercise("EXERCISE 3 - Result", 60, 12, content)

    def exercise_3(self):
        def content(x, y):
            gotoxy(x + 3, y + 3)
            user = input("Username: ")
            gotoxy(x + 3, y + 4)
            password = input("Password: ")

            if not user or not password:
                raise ValueError("Username and password cannot be empty.")

            if user == "admin" and password == "123":
                msg = "Welcome, admin! Access granted."
                status = "SUCCESS"
            else:
                msg = "Access denied. Wrong credentials."
                status = "FAILED"
            
            gotoxy(x + 3, y + 6)
            print(f"User: '{user}'  |  Status: {status}")
            gotoxy(x + 3, y + 7)
            print(msg)

        run_ui_exercise("EXERCISE 3 - Result", 65, 14, content)

    def exercise_4(self):
        def content(x, y):
            age = self.get_valid_number("Enter your age: ", x + 3, y + 3)

            if 0 <= age <= 5:
                classify = "Early childhood"
            elif 6 <= age <= 11:
                classify = "Childhood"
            elif 12 <= age <= 17:
                classify = "Teenager"
            elif 18 <= age <= 59:
                classify = "Adult"
            else:
                classify = "Senior Adult"

            gotoxy(x + 3, y + 5)
            print(f"Age admitted: {age}")
            gotoxy(x + 3, y + 6)
            print(f"Based on your age, you are:: {classify}")

        run_ui_exercise("EXERCISE 3 - Result", 65, 14, content)





