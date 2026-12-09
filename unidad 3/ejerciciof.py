 with open("notas.txt", "a", encoding="utf-8") as archivo:
    archivo.write("Módulos\n")

with open("notas.txt", "r", encoding="utf-8") as archivo:
    total = 0
    for linea in archivo:
        total += 1

print(total)
