from core.ui_helper import run_ui_exercise  
from core.screen import gotoxy
from core.mixins import ValidationMixin

def double(x):
    return x * 2

def sum_all(*numbers):
    return sum(numbers)

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

def average(lista):
    return sum(lista) / len(lista)

class Block7Exercises(ValidationMixin):

    def exercise_1(self):
        
        def content(x, y):
            gotoxy(x + 3, y + 2)
            print("--- Double of a Number ---")
            
            num = self.get_valid_number("Enter a number: ", x + 3, y + 4, allow_negative=True)
            
            result = double(num)
            
            gotoxy(x + 3, y + 7)
            print(f"Result -> double({num}) = {result}")

        run_ui_exercise("EXERCISE 1 - double()", 60, 12, content)

    def exercise_2(self):
        
        def content(x, y):
            gotoxy(x + 3, y + 2)
            print("--- Sum Elements with *args ---")
            
            numbers_list = self.get_valid_number_list("Enter numbers separated by space: ", x + 3, y + 4)
            
            total_sum = sum_all(*numbers_list)
            
            gotoxy(x + 3, y + 7)
            print(f"Result -> sum_all{tuple(numbers_list)} = {total_sum}")

        run_ui_exercise("EXERCISE 2 - *args", 65, 12, content)

    def exercise_3(self):
        
        def content(x, y):
            gotoxy(x + 3, y + 2)
            print("--- Recursive Factorial ---")

            n = self.get_valid_number("Enter a positive integer: ", x + 3, y + 4, allow_negative=False)
            
            result = factorial(n)
            
            gotoxy(x + 3, y + 7)
            print(f"Result -> factorial({n}) = {result}")

        run_ui_exercise("EXERCISE 3 - Recursion", 60, 12, content)

    def exercise_4(self):
        
        def content(x, y):
            amount =  self.get_valid_number("How many numbers do you want to enter? ", x + 3, y + 3)
            nums = []

            for i in range(amount):
                num = self.get_valid_number(f"Enter the number {i+1}: ", x + 3, y + 5 + i)
                nums.append(num)
        
            y_result = y + 5 + amount + 1
            
            gotoxy(x + 3, y_result)
            print(f"The average is: {average(nums):.2f}")
        
        run_ui_exercise("EXERCISE 4", 60, 16, content)
