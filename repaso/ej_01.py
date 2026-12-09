#keilani esteban gonzalez
"""GENERANDO UNA EXCEPCION---keilani esteban gonzalez--"""
def convertir(texto):
    try:
        return int(texto)
    except ValueError:
        return "Error: No se puede convertir el texto a número"

print(convertir("ocho"))
