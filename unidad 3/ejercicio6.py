with open("asistentes.txt", "r", encoding="utf-8") as archivo:
    primera = archivo.readline()
    print("Primera línea:", repr(primera))
    resto = archivo.read()
    print("Texto restante:", repr(resto))
    print("Lectura al final:", repr(archivo.readline()))
    archivo.seek(0)
    for linea in archivo:
        print(linea.rstrip("\n"))
