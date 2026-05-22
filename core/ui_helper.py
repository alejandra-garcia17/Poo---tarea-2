# core/ui_helper.py
from core.frame import Frame
from core.screen import clear_screen, gotoxy

def run_ui_exercise(title, width, height, content_func):
    """
    Función global para renderizar cualquier ejercicio dentro de un marco.
    Centraliza el borrado de pantalla, el título y el botón de salida.
    """
    clear_screen()
    
    x = 20
    y = 5
    
    frame = Frame()
    frame.draw(x, y, width, height)
    
    # Título del ejercicio
    gotoxy(x + 20, y + 1)
    print(title)
    
    # Ejecuta el contenido específico que le mande cada archivo
    content_func(x, y)
    
    # Input de cierre automático al fondo del marco
    gotoxy(x + 3, y + (height - 1))
    input("Press enter...")