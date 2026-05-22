# Poo - tarea 2
# Tarea 2 — Programación Orientada a Objetos en Python

## Descripción

Aplicación de consola con menú interactivo que cubre los **Bloques 0 al 17** de la Guía Práctica de POO.

---

## Estructura de carpetas

```
tarea2/
├── main.py                         # Punto de entrada — menú principal
├── core/
│   ├── __init__.py
│   ├── frame.py                    # Clase Frame — dibuja marcos en consola
│   ├── menu.py                     # Clase Menu — menú reutilizable con manejo de errores
│   ├── screen.py                   # Funciones: clear_screen(), gotoxy(), pause()
│   └── ui_helper.py                # run_ui_exercise() — renderiza cada ejercicio
└── Blocks/
    ├── __init__.py
    ├── block0/   — Intro a POO
    ├── block1/   — Constructor __init__
    ├── block2/   — Variables y tipos
    ├── block3/   — Operadores
    ├── block4/   — Entrada y Salida
    ├── block5/   — Condicionales
    ├── block6/   — Bucles
    ├── block7/   — Funciones
    ├── block8/   — Listas
    ├── block9/   — Tuplas
    ├── block10/  — Diccionarios
    ├── block11/  — Conjuntos
    ├── block12/  — Excepciones
    ├── block13/  — Decoradores
    ├── block14/  — Unpacking
    ├── block15/  — Funciones de orden superior
    ├── block16/  — Archivos y JSON
    └── block17/  — Mixins
```

Cada bloque contiene:
- `block_N_exercises.py` — clases y lógica de cada ejercicio
- `menu_blockN.py` — menú del bloque
- `__init__.py`

---

## Cómo ejecutar

```bash
python main.py
```

Requisitos: Python 3.10+, terminal con soporte ANSI (Linux/macOS o Windows Terminal).

---

## Arquitectura de clases

### `Frame` (core/frame.py)
Dibuja un marco con caracteres Unicode (╔═╗║╚╝) en coordenadas (x, y).

### `Menu` (core/menu.py)
Constructor: `Menu(title, options, x, y)`
- Recibe título, lista de tuplas `(texto, función)` y coordenadas.
- Usa `for` para recorrer las opciones.
- Maneja errores de selección y errores dentro de ejercicios.

### `run_ui_exercise` (core/ui_helper.py)
Función global que:
1. Limpia la pantalla.
2. Dibuja un marco con el título del ejercicio.
3. Ejecuta la función `content_func(x, y)` provista por cada ejercicio.
4. Espera Enter al fondo del marco.

---

## Uso de IA — Documentación de prompts

### Bloque 4 — Entrada y Salida

**IA utilizada:** Claude (Anthropic)

**Prompt principal:**
> "Explícame cómo funciona input() en Python y por qué siempre devuelve str. Muéstrame cómo convertir con int() y float() y qué pasa si no lo hago."

**Prompt para proceso similar:**
> "Genera un ejercicio similar donde pida dos números y calcule su promedio, mostrando qué pasa si intento sumar sin convertir."

**Resolución propia:** ejercicio_2 y ejercicio_3 de block4.

---

### Bloque 5 — Condicionales

**IA utilizada:** Claude (Anthropic)

**Prompt principal:**
> "Explícame la diferencia entre if/elif/else y el operador ternario en Python con ejemplos prácticos."

**Prompt para proceso similar:**
> "Genera un sistema de login simple con usuario y contraseña donde si no coinciden muestre 'Acceso denegado'."

**Resolución propia:** exercise_3 de block5.

---

### Bloque 6 — Bucles

**IA utilizada:** Claude (Anthropic)

**Prompt principal:**
> "¿Cuándo uso while vs for en Python? Muéstrame enumerate() y list comprehension con ejemplos."

**Prompt para proceso similar:**
> "Genera un ejercicio de list comprehension que filtre cuadrados de números pares entre 1 y 10."

**Resolución propia:** exercise_3 de block6.

---

### Bloque 7 — Funciones

**IA utilizada:** Claude (Anthropic)

**Prompt principal:**
> "Explícame *args, **kwargs y la recursividad en Python. ¿Cuál es el caso base de una función recursiva?"

**Prompt para proceso similar:**
> "Crea una función recursiva para calcular el factorial y muéstrame el stack de llamadas paso a paso."

**Resolución propia:** factorial() y sum_all() en block7.

---

### Bloque 8 — Listas

**IA utilizada:** Claude (Anthropic)

**Prompt principal:**
> "Explícame la diferencia entre lista.copy() y asignar una lista a otra variable. ¿Por qué el original cambia?"

**Prompt para proceso similar:**
> "Genera un ejercicio donde demuestre que copia_ref = lista comparte la misma referencia y copia_real = lista.copy() no."

**Resolución propia:** exercise_3 de block8.

---

### Bloque 9 — Tuplas

**IA utilizada:** Claude (Anthropic)

**Prompt principal:**
> "¿Por qué las tuplas son inmutables? Muéstrame el unpacking con * y cómo recorrer una lista de tuplas."

**Prompt para proceso similar:**
> "Genera un ejercicio de unpacking donde la primera variable tome el primer elemento y *resto tome el resto."

**Resolución propia:** exercise_2 de block9.

---

### Bloque 10 — Diccionarios

**IA utilizada:** Claude (Anthropic)

**Prompt principal:**
> "¿Cuál es la diferencia entre dict['key'] y dict.get('key')? ¿Cuándo debo usar cada uno?"

**Prompt para proceso similar:**
> "Genera un ejercicio donde itera sobre .items() de un diccionario e imprime clave y valor."

**Resolución propia:** exercise_2 y exercise_3 de block10.

---

### Bloque 11 — Conjuntos

**IA utilizada:** Claude (Anthropic)

**Prompt principal:**
> "Explícame las operaciones matemáticas de sets en Python: unión, intersección, diferencia y diferencia simétrica."

**Prompt para proceso similar:**
> "Genera un ejercicio donde calcule (A|B) - (A&B) y explique que eso es la diferencia simétrica."

**Resolución propia:** exercise_3 de block11.

---

### Bloque 12 — Excepciones

**IA utilizada:** Claude (Anthropic)

**Prompt principal:**
> "Explícame la estructura try/except/else/finally en Python. ¿Cuándo uso raise? Muéstrame múltiples except."

**Prompt para proceso similar:**
> "Genera un ejercicio que capture tanto ValueError como ZeroDivisionError en un solo bloque try."

**Resolución propia:** exercise_3 de block12.

---

### Bloque 13 — Decoradores

**IA utilizada:** Claude (Anthropic)

**Prompt principal:**
> "¿Qué es un decorador en Python? Explícame la estructura wrapper y cómo se aplica con @. Muéstrame un ejemplo práctico."

**Prompt para proceso similar:**
> "Genera un decorador que valide que el argumento sea positivo antes de calcular su cuadrado."

**Resolución propia:** @positive_check y @log en block13.

---

### Bloque 14 — Unpacking

**IA utilizada:** Claude (Anthropic)

**Prompt principal:**
> "Explícame el unpacking con * en Python y cómo pasar una lista como argumentos a una función con *lista."

**Prompt para proceso similar:**
> "Genera un ejercicio donde combine dos diccionarios usando ** sin modificar los originales."

**Resolución propia:** exercise_3 de block14.

---

### Bloque 15 — Funciones de orden superior

**IA utilizada:** Claude (Anthropic)

**Prompt principal:**
> "Explícame map(), filter() y reduce() en Python con ejemplos. ¿Cuándo conviene usar cada uno?"

**Prompt para proceso similar:**
> "Genera un ejercicio que muestre el proceso paso a paso de reduce() multiplicando una lista."

**Resolución propia:** exercise_3 de block15.

---

### Bloque 16 — Archivos y JSON

**IA utilizada:** Claude (Anthropic)

**Prompt principal:**
> "¿Cómo leo y escribo archivos en Python con 'with open'? ¿Cuál es la diferencia entre json.dump y json.dumps?"

**Prompt para proceso similar:**
> "Genera un ejercicio que guarde una lista de usuarios en JSON y la vuelva a cargar con un for."

**Resolución propia:** exercise_3 de block16.

---

### Bloque 17 — Mixins

**IA utilizada:** Claude (Anthropic)

**Prompt principal:**
> "¿Qué es un Mixin en Python? ¿Por qué no se instancia solo? Muéstrame la diferencia con herencia normal."

**Prompt para proceso similar:**
> "Genera un ExportarMixin con métodos exportar_json y exportar_csv que otra clase pueda heredar."

**Resolución propia:** ExportarMixin y Reporte en block17.

