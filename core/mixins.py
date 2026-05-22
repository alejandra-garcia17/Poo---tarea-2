#core/mixins.py
# import os
from core.screen import gotoxy

class ValidationMixin:
    
    def get_valid_number(self, prompt, x, y, allow_negative=False):
        while True:
            gotoxy(x, y)
            print(" " * 50)
            
            gotoxy(x, y)
            user_input = input(prompt)
            
            try:
                number = int(user_input)
            except ValueError:
                self._show_validation_error("Error: ¡Debes ingresar solo NUMEROS! ✗", x, y + 3)
                continue 
                
            if not allow_negative and number < 0:
                self._show_validation_error("Error: No se permiten números NEGATIVOS. ✗", x, y + 3)
                continue
                
            return number 

    def _show_validation_error(self, message, x, y):
        gotoxy(x, y)
        print(message)
        
        gotoxy(x, y + 1)
        input("Press [Enter] to try again...")
        
        gotoxy(x, y)
        print(" " * len(message))
        gotoxy(x, y + 1)
        print(" " * 40)

    def get_valid_number_list(self, prompt, x, y):
        """Pide una lista de números separados por espacios. Valida y limpia si hay letras."""
        while True:
            gotoxy(x, y)
            print(" " * 60) # Limpieza
            
            gotoxy(x, y)
            user_input = input(prompt)
            
            try:
                # Intentamos convertir cada elemento separado por espacio en un entero
                number_list = [int(num) for num in user_input.split()]
                return number_list # Si todo está bien, devuelve la lista limpia
            except ValueError:
                self._show_validation_error("Error: ¡La lista solo debe contener NUMEROS! ✗", x, y + 3)