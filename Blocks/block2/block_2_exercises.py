from core.ui_helper import run_ui_exercise  
from core.screen import gotoxy

class DataTester:
    def process_data(self):
        text_var = "Python"
        list_var = [10, 20, 30, 40]
        dict_var = {"username": "Alejandra", "level": "Advanced"}
        
        first_char = text_var[0]
        last_element = list_var[-1]
        dict_value = dict_var["username"]
        
        return first_char, last_element, dict_value
    
class Movie:
    def get_details(self):
        actors = ["Keira Knightley", "Matthew Macfadyen", "Rosamund Pike", "Simon Woods"]
        info = {"title": "Pride and Prejuice", "year": 2005}
        
        first_actor = actors[0]
        dict_value = info["title"]

        return first_actor, dict_value
        
class Block2Exercises:
    def exercise_1(self):
        #Tipos simples
        intenger = 20
        decimal = 25.5
        string = "Alejandra"
        boolean = True, False
        
        #tipos complejos
        List = [3, 6, 1, 6, "Manchas"]
        Tuple = ("Amarillo", "Azul", "Rojo")
        diccionary = {"name": "Sofia", "age": 22}
        Set = set([1, 2, 2, 3, 3])

        def content(x, y):

            gotoxy(x + 3, y + 3)
            print("---Variables Tipos Simples---")
            
            gotoxy(x + 3, y + 4)
            print(f"{intenger} | {decimal} | {string} | {boolean}")

            gotoxy(x + 3, y + 6)
            print("---Variables Tipos Complejos---")
            
            gotoxy(x + 3, y + 7)
            print(f"{List} | {Tuple} | {diccionary} | {Set}")
        
        run_ui_exercise("EXERCISE 1", 110, 12, content)
    
    def exercise_2(self):
        my_list = ["Apple", "Banana", "Cherry", "Peach", "Strawberry"]

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"Full list: {my_list}")
            
            gotoxy(x + 3, y + 5)
            print(f"First element (my_list[0]): {my_list[0]}")
            
            gotoxy(x + 3, y + 6)
            print(f"Last element (my_list[-1]): {my_list[-1]}")
            
            gotoxy(x + 3, y + 7)
            print(f"Slice portion (my_list[1:4]): {my_list[1:4]}")

        run_ui_exercise("EXERCISE 2", 65, 12, content)

    def exercise_3(self):
        tester = DataTester()
        char, last, value = tester.process_data()

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Internal Data Extraction ---")
            
            gotoxy(x + 3, y + 5)
            print(f"First character of the text: {char}")
            
            gotoxy(x + 3, y + 6)
            print(f"Last element of the list: {last}")
            
            gotoxy(x + 3, y + 7)
            print(f"Value of the key 'username': {value}")

        run_ui_exercise("EXERCISE 3", 65, 12, content)

    def exercise_4(self):
        movies = Movie()  
        actor, titlle = movies.get_details()      
        
        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- MOVIE DATA PRACTICE ---")
            
            gotoxy(x + 3, y + 5)
            print(f"First actor from the list: {actor}")
            
            gotoxy(x + 3, y + 6)
            print(f"Value of the key 'tittle': {titlle}")
            
        run_ui_exercise("PRACTICE", 60, 10, content)