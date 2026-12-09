import math
import os
import sys
from datetime import datetime

if len(sys.argv) != 2:
    sys.exit("Uso: python pedido.py CARPETA")

carpeta = sys.argv[1]
producto = input("Producto: ").strip()

try:
    piezas = int(input("Piezas: "))
    capacidad = int(input("Capacidad por caja: "))
except ValueError:
    sys.exit("Escribe números enteros.")

if not producto or "|" in producto:
    sys.exit("Escribe un producto válido sin el carácter |.")
if piezas <= 0 or capacidad <= 0:
    sys.exit("La cantidad y la capacidad deben ser positivas.")

cajas = math.ceil(piezas / capacidad)
fecha = datetime.now().strftime("%Y-%m-%d %H:%M")

os.makedirs(carpeta, exist_ok=True)
ruta = os.path.join(carpeta, "pedidos.txt")

with open(ruta, "a", encoding="utf-8") as archivo:
    archivo.write(f"{fecha} | {producto} | {piezas} | {cajas}\n")

with open(ruta, "r", encoding="utf-8") as archivo:
    registros = sum(1 for linea in archivo)

print(f"Cajas: {cajas} | Registros: {registros}")
