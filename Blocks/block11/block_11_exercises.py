from core.ui_helper import run_ui_exercise
from core.screen import gotoxy

class Block11Exercises:

    def exercise_1(self):
        A = {1, 2, 3, 4, 5}
        B = {4, 5, 6, 7, 8}

        union = A | B
        intersection = A & B
        difference = A - B

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"Set A = {A}")
            gotoxy(x + 3, y + 4)
            print(f"Set B = {B}")
            gotoxy(x + 3, y + 6)
            print(f"Union (A | B)        = {union}")
            gotoxy(x + 3, y + 7)
            print(f"Intersection (A & B) = {intersection}")
            gotoxy(x + 3, y + 8)
            print(f"Difference (A - B)   = {difference}")

        run_ui_exercise("EXERCISE 1 - Set Operations", 60, 14, content)

    def exercise_2(self):
        original_list = [1, 2, 2, 3, 3, 3, 4]
        no_duplicates = list(set(original_list))
        no_duplicates.sort()

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Remove duplicates using set() ---")
            gotoxy(x + 3, y + 5)
            print(f"Original list : {original_list}")
            gotoxy(x + 3, y + 7)
            print(f"After set()   : {no_duplicates}")
            gotoxy(x + 3, y + 9)
            print("set() removes all duplicate values automatically.")

        run_ui_exercise("EXERCISE 2 - Remove Duplicates", 60, 14, content)

    def exercise_3(self):
        A = {1, 2, 3, 4}
        B = {3, 4, 5, 6}

        union = A | B
        intersection = A & B
        sym_diff_manual = union - intersection
        sym_diff_operator = A ^ B

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"A = {A}  |  B = {B}")
            gotoxy(x + 3, y + 5)
            print(f"A | B = {union}")
            gotoxy(x + 3, y + 6)
            print(f"A & B = {intersection}")
            gotoxy(x + 3, y + 7)
            print(f"(A|B) - (A&B) = {sym_diff_manual}")
            gotoxy(x + 3, y + 9)
            print(f"Same as A ^ B = {sym_diff_operator}")
            gotoxy(x + 3, y + 11)
            print("Result = Symmetric difference: elements in one")
            gotoxy(x + 3, y + 12)
            print("set but NOT in both (not shared).")

        run_ui_exercise("EXERCISE 3 - Symmetric Difference", 65, 17, content)

    def exercise_4(self):
        set_a = {1, 2, 3}
        set_b = {1, 2, 3, 4, 5}
        
        is_subset = set_a.issubset(set_b)
        
        is_superset = set_b.issuperset(set_a)

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Set Relationships (Subsets & Supersets) ---")
            
            gotoxy(x + 3, y + 5)
            print(f"Set A: {set_a}")
            gotoxy(x + 3, y + 6)
            print(f"Set B: {set_b}")
            
            gotoxy(x + 3, y + 8)
            if is_subset:
                print("Result 1: Set A IS a subset of Set B (set_a.issubset(set_b) -> True)")
            else:
                print("Result 1: Set A IS NOT a subset of Set B")
                
            gotoxy(x + 3, y + 10)
            if is_superset:
                print("Result 2: Set B IS a superset of Set A (set_b.issuperset(set_a) -> True)")
            else:
                print("Result 2: Set B IS NOT a superset of Set A")

            gotoxy(x + 3, y + 12)
            print("Conclusion: All elements of A are safely contained inside B.")

        # Width 80 is chosen because the explanation strings are a bit long
        run_ui_exercise("EXERCISE - Set Relations", 80, 15, content)
