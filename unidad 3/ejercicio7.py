import os
from tempfile import TemporaryDirectory

with TemporaryDirectory() as carpeta:
    ruta = os.path.join(carpeta, "borrador.txt")
    with open(ruta, "x", encoding="utf-8") as archivo:
        archivo.write("Prueba de eliminación\n")
    print("Existe:", os.path.exists(ruta))
    print("Es archivo:", os.path.isfile(ruta))
    os.remove(ruta)
    print("Existe después:", os.path.exists(ruta))
