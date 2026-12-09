"""--AQUI COLOCAR EL NOMBRE COMPLETO DEL ALUMNO--"""
def repartir(total, texto):
    try:
        return total / int(texto)
    except ValueError as error:
        print(f"Escribe un entero ({error})")
    except ZeroDivisionError:
        print("Debe haber al menos una persona")
    return None

# Casos de prueba:
# 1. Devuelve 4.0 (No ocurre excepción)
print(repartir(20, "5"))

# 2. Devuelve None (Captura ZeroDivisionError)
print(repartir(20, "0"))

# 3. Devuelve None (Captura ValueError porque "5.5" no es entero directo)
print(repartir(20, "5.5"))
