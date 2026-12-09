#keilani esteban gonzalez
"""GENERANDO UNA EXCEPCION---AQUI COLOCA EL NOMBRE COMPLETO DEL ALUMNO--"""
def convertir(texto):
    try:
        return int(texto)
    except ValueError:
        return "Error: No se puede convertir el texto a número"

print(convertir("ocho"))
