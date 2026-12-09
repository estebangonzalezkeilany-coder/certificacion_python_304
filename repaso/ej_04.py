"""--AQUI COLOCAR EL NOMBRE COMPLETO DEL ALUMNO--"""
def cm_a_metros(texto):
    try:
        cm = float(texto)
    except ValueError:
        print("Aviso: Entrada inválida, escribe un número.")
    else:
        print(cm / 100)

cm_a_metros("250")  # Muestra 2.5
cm_a_metros("dos")  # Muestra el aviso
