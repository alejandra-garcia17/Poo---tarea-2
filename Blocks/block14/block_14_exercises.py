from core.ui_helper import run_ui_exercise
from core.screen import gotoxy

def multiply(a, b, c):
    if not all(isinstance(v, (int, float)) for v in (a, b, c)):
        raise TypeError("All arguments must be numbers.")
    return a * b * c

def combine_dicts(d1, d2):
    if not isinstance(d1, dict) or not isinstance(d2, dict):
        raise TypeError("Both arguments must be dictionaries.")
    return {**d1, **d2}

class Block14Exercises:

    def exercise_1(self):
        data = (10, 20, 30, 40)
        primera, *mitad, ultima = data

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"Tuple: {data}")
            gotoxy(x + 3, y + 5)
            print("Unpacking: primera, *mitad, ultima = data")
            gotoxy(x + 3, y + 7)
            print(f"primera = {primera}")
            gotoxy(x + 3, y + 8)
            print(f"mitad   = {mitad}")
            gotoxy(x + 3, y + 9)
            print(f"ultima  = {ultima}")

        run_ui_exercise("EXERCISE 1 - Unpacking *", 60, 14, content)

    def exercise_2(self):
        args = [2, 3, 4]
        result = multiply(*args)

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- *list unpacking into function args ---")
            gotoxy(x + 3, y + 5)
            print(f"List: {args}")
            gotoxy(x + 3, y + 7)
            print("Call: multiply(*args)  -->  multiply(2, 3, 4)")
            gotoxy(x + 3, y + 9)
            print(f"Result: {args[0]} * {args[1]} * {args[2]} = {result}")

        run_ui_exercise("EXERCISE 2 - *list to function", 60, 14, content)

    def exercise_3(self):
        dict1 = {"name": "Ana", "age": 22}
        dict2 = {"city": "Quito", "active": True}

        original_dict1_copy = dict1.copy()
        combined = combine_dicts(dict1, dict2)

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"dict1 = {dict1}")
            gotoxy(x + 3, y + 4)
            print(f"dict2 = {dict2}")
            gotoxy(x + 3, y + 6)
            print("Combined: {**dict1, **dict2}")
            gotoxy(x + 3, y + 7)
            print(f"Result  = {combined}")
            gotoxy(x + 3, y + 9)
            print(f"dict1 unchanged = {original_dict1_copy == dict1}")

        run_ui_exercise("EXERCISE 3 - **dict combining", 65, 14, content)
    
    def exercise_4(self):
        a, b = 5, 10
        a, b = b, a

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Variable swapping with unpacking ---")
            gotoxy(x + 3, y + 5)
            print("Original: a = 5, b = 10")
            gotoxy(x + 3, y + 7)
            print("Swap: a, b = b, a")
            gotoxy(x + 3, y + 9)
            print(f"After swap: a = {a}, b = {b}")

        run_ui_exercise("EXERCISE 4 - Swap with unpacking", 65, 14, content)