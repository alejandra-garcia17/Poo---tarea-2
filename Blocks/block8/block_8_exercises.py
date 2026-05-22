from core.ui_helper import run_ui_exercise  
from core.screen import gotoxy

class Block8Exercises:
    def exercise_1(self):
        my_list = [15, 3, 42]
        initial_copy = list(my_list) 
        
        my_list.append(8)
        my_list.append(27)
        my_list.append(1)
        
        sorted_list = sorted(my_list)

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- List Operations ---")
            
            gotoxy(x + 3, y + 5)
            print(f"Created list (Initial):  {initial_copy}")
            
            gotoxy(x + 3, y + 6)
            print(f"After append() (3 items): {my_list}")
            
            gotoxy(x + 3, y + 7)
            print(f"Sorted list (sorted()):   {sorted_list}")
            
            gotoxy(x + 3, y + 9)
            print("Note: sorted() creates a new list, original remains modified by append.")

        run_ui_exercise("EXERCISE 1 - Lists & append()", 75, 14, content)

    def exercise_2(self):
        nums = [5, 3, 8, 1, 9, 3]

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"List: {nums}")
            gotoxy(x + 3, y + 5)
            print(f"len()  = {len(nums)}")
            gotoxy(x + 3, y + 6)
            print(f"sum()  = {sum(nums)}")
            gotoxy(x + 3, y + 7)
            print(f"max()  = {max(nums)}")
            gotoxy(x + 3, y + 8)
            print(f"min()  = {min(nums)}")

        run_ui_exercise("EXERCISE 2 - sum / max / min", 55, 14, content)

    def exercise_3(self):
        original = [1, 2, 3]
        ref_copy = original          
        real_copy = original.copy()  

        ref_copy.append(4)           

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Reference vs Real Copy ---")
            gotoxy(x + 3, y + 5)
            print(f"original    = {original}  <- changed! (ref_copy shares it)")
            gotoxy(x + 3, y + 6)
            print(f"ref_copy    = {ref_copy}  <- same object")
            gotoxy(x + 3, y + 7)
            print(f"real_copy   = {real_copy}  <- independent copy, unchanged")
            gotoxy(x + 3, y + 9)
            print("Use .copy() to avoid unintended mutations.")

        run_ui_exercise("EXERCISE 3 - Reference vs Copy", 65, 14, content)

    def exercise_4(self):
        numbers = [1, 2, 3, 2, 4, 1, 5]
        
        unique_numbers = list(set(numbers))

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Removing Duplicates with set() ---")
            
            gotoxy(x + 3, y + 5)
            print(f"Original list: {numbers}")
            
            gotoxy(x + 3, y + 6)
            print(f"Unique list:   {unique_numbers}")

        run_ui_exercise("EXERCISE - Unique Lists", 65, 13, content)