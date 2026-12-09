"""--AQUI COLOCAR EL NOMBRE COMPLETO DEL ALUMNO--"""
from edades import validar_edad

for edad in (0, 120, 121):
    try:
        resultado = validar_edad(edad)
        print(f"Edad {edad} -> Devuelve: {resultado}")
    except ValueError as error:
        print(f"Edad {edad} -> Lanza excepción ValueError: {error}")
