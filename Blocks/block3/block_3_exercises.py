from core.ui_helper import run_ui_exercise  
from core.screen import gotoxy

class Block3Exercises:
    def exercise_1(self):
        # Variables given by the exercise
        a = 20
        b = 4

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Arithmetic Operators ---")
            
            # Listing all operations step by step
            gotoxy(x + 3, y + 5)
            print(f"Addition = {a + b}")
            
            gotoxy(x + 3, y + 6)
            print(f"Subtraction = {a - b}")
            
            gotoxy(x + 3, y + 7)
            print(f"Multiplication = {a * b}")
            
            gotoxy(x + 3, y + 8)
            print(f"Division = {a / b}")
            
            gotoxy(x + 3, y + 9)
            print(f"Modulus = {a % b}")
            
            gotoxy(x + 3, y + 10)
            print(f"Exponentiation = {a ** b}")
            
            gotoxy(x + 3, y + 11)
            print(f"Floor Division = {a // b}")

        run_ui_exercise("EXERCISE 1", 65, 15, content)

    def exercise_2(self):
        list_a = [1, 2]
        list_b = [1, 2]

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Identity vs Equality ---")
            
            gotoxy(x + 3, y + 5)
            print(f"List A: {list_a} | List B: {list_b}")
            
            gotoxy(x + 3, y + 7)
            print(f"Using '==' (Same values?): list_a == list_b -> {list_a == list_b}")
            
            gotoxy(x + 3, y + 8)
            print(f"Using 'is' (Same memory object?): list_a is list_b -> {list_a is list_b}")

        run_ui_exercise("EXERCISE 2", 70, 12, content)

    def exercise_3(self):
        # Mathematical expression to evaluate
        result = 2 + 1 * 2 % 2 + (2**1)//2

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Operator Precedence Evaluation ---")
            
            gotoxy(x + 3, y + 5)
            print(f"Expression: 2 + 1 * 2 % 2 + (2**1)//2")
            gotoxy(x + 3, y + 6)
            print(f"Final Result: {result}")
            
            # Explanation of PEMDAS / Operator order step-by-step
            gotoxy(x + 3, y + 8)
            print("Step-by-step Evaluation Order:")
            
            gotoxy(x + 5, y + 9)
            print("1. Parenthesis & Exponent first: (2**1) -> 2")
            
            gotoxy(x + 5, y + 10)
            print("2. Multiplication next: 1 * 2 -> 2")
            
            gotoxy(x + 5, y + 11)
            print("3. Modulus division: 2 % 2 -> 0")
            
            gotoxy(x + 5, y + 12)
            print("4. Floor division: 2 // 2 -> 1")
            
            gotoxy(x + 5, y + 13)
            print("5. Final Additions left-to-right: 2 + 0 + 1 -> 3")

        run_ui_exercise("EXERCISE 3", 70, 10, content)

    def exercise_4(self):
        z = True
        w = False
        lista = [1, 2, 3, 4]

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(z and w)

            gotoxy(x + 3, y + 4)
            print(z or w)
            
            gotoxy(x + 3, y + 5)
            print(not z)
            
            gotoxy(x + 3, y + 6)
            print(2 in lista)
            
            gotoxy(x + 3, y + 7)
            print(5 not in lista)
        
        run_ui_exercise("EXERCISE 4", 70, 10, content)

