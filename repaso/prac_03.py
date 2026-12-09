def repartir(total,texto):
    try:
        return total / int (texto)
    except ValueError as error:
        print(f"Escribe un entero((error))")
    except ZeroDivisionError:
        print("deve haber al menos una persona")
    return None

for entrada in ("4","cero","0")
    print(repartir(12, entrada))
    