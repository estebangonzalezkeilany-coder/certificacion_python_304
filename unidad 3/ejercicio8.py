import os

try:
    os.remove("borrador_inexistente.txt")
except FileNotFoundError:
    print("El borrador ya no existe.")
