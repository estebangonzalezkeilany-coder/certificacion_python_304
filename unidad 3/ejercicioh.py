import os
from tempfile import TemporaryDirectory

with TemporaryDirectory() as carpeta:
    ruta = os.path.join(carpeta, "temporal.txt")
    with open(ruta, "x", encoding="utf-8") as archivo:
        archivo.write("Ejercicio\n")
    if os.path.isfile(ruta):
        os.remove(ruta)
    print(os.path.exists(ruta))
