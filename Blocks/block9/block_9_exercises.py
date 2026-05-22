from core.ui_helper import run_ui_exercise  
from core.screen import gotoxy

class Block9Exercises:
    def exercise_1(self):
        my_tuple = (10, 20, 30, 40)
        error_msg = None
        try:
            my_tuple[0] = 99  # type: ignore  # intentional error
        except TypeError as e:
            error_msg = str(e)

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"Tuple: {my_tuple}")
            gotoxy(x + 3, y + 5)
            print("Attempt: my_tuple[0] = 99")
            gotoxy(x + 3, y + 7)
            print(f"TypeError caught: '{error_msg}'")
            gotoxy(x + 3, y + 9)
            print("Tuples are IMMUTABLE — elements cannot be changed.")

        run_ui_exercise("EXERCISE 1 - Tuple Immutability", 65, 14, content)

    def exercise_2(self):
        data = (100, 200, 300, 400)
        a, b, *rest = data

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"Tuple: {data}")
            gotoxy(x + 3, y + 5)
            print("Unpacking: a, b, *rest = data")
            gotoxy(x + 3, y + 7)
            print(f"a    = {a}")
            gotoxy(x + 3, y + 8)
            print(f"b    = {b}")
            gotoxy(x + 3, y + 9)
            print(f"rest = {rest}")

        run_ui_exercise("EXERCISE 2 - Tuple Unpacking", 60, 14, content)

    def exercise_3(self):
        coordinates = [(1, 2), (3, 4), (5, 6), (0, -1)]

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Coordinate pairs (tuples) ---")
            for i, (cx, cy) in enumerate(coordinates):
                gotoxy(x + 5, y + 5 + i)
                print(f"Point {i}: x={cx}, y={cy}")

        run_ui_exercise("EXERCISE 3 - Tuple for loop", 55, 14, content)

    def exercise_4(self):
      
        my_list = [10, 20, 30, 40]
        my_tuple = tuple(my_list)
        
        error_msg = None
        try:
            my_tuple[0] = 99  
        except TypeError as e:
            error_msg = str(e)

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- List to Tuple Conversion & Immutability ---")
            
            gotoxy(x + 3, y + 5)
            print(f"Original list: {my_list}")
            
            gotoxy(x + 3, y + 6)
            print(f"Created tuple: {my_tuple}")
            
            gotoxy(x + 3, y + 8)
            print("Attempting to modify -> my_tuple[0] = 99")
            
            gotoxy(x + 3, y + 10)
            print(f"Caught Error:  {error_msg}")
            
            gotoxy(x + 3, y + 12)
            print("Conclusion: Converted tuples retain full immutability features.")

        run_ui_exercise("EXERCISE - List to Tuple", 70, 15, content)