from core.ui_helper import run_ui_exercise  
from core.screen import gotoxy

class Block6Exercises:
    def exercise_1(self):
        numbers = []
        counter = 1
        while counter <= 10:
            numbers.append(counter)
            counter += 1
        
        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Numbers 1 to 10 using while ---")
            gotoxy(x + 3, y + 4)
            print("  ".join(str(n) for n in numbers))

        run_ui_exercise("EXERCISE 1 - while loop", 60, 10, content)

    def exercise_2(self):
        fruits = ["Apple", "Banana", "Cherry", "Mango", "Strawberry"]

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Fruits list with enumerate() ---")
            for index, fruit in enumerate(fruits):
                gotoxy(x + 5, y + 5 + index)
                print(f"[{index}] {fruit}")

        run_ui_exercise("EXERCISE 2 - enumerate()", 55, 14, content)
    
    def exercise_3(self):
        squares_of_evens = [x**2 for x in range(1, 11) if x % 2 == 0]

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Squares of even numbers (1-100) ---")
            gotoxy(x + 3, y + 5)
            print(f"Result: {squares_of_evens}")
            gotoxy(x + 3, y + 6)
            pairs = [x for x in range(1, 11) if x % 2 == 0]
            print(f"Even numbers: {pairs}")

        run_ui_exercise("EXERCISE 3 - List Comprehension", 70, 14, content)

    def exercise_4(self):
        addition = 0
        for i in range(1, 101):
            addition += i

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"The sum of the numbers from 1 to 100 is: {addition}")
        
        run_ui_exercise("EXERCISE 3 - List Comprehension", 70, 14, content)

