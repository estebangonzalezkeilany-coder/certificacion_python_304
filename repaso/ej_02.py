# keilani esteban gonzalez 
entradas = ("12", "doce", "0", "101", "25", "8", "3.5", "1", "100")
total_piezas = 0
entradas_aceptadas = 0

for texto in entradas:
    try:
        cantidad = int(texto)
        if 1 <= cantidad <= 100:
            print("aceptada")
            total_piezas += cantidad
            entradas_aceptadas += 1
        else:
            print("rechazada por cantidad fuera de rango")
    except ValueError:
        print("rechazada por formato")
    finally:
        print("fin del intento")

print("Total de piezas:", total_piezas)
print("Entradas aceptadas:", entradas_aceptadas)
