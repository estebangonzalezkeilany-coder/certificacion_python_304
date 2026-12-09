try:
    with open("config_practica.txt", "x", encoding="utf-8") as archivo:
        archivo.write("idioma=es\n")
except FileExistsError:
    print("La configuración ya existe.")
