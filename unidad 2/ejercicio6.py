# Lista de integrantes con nombre, edad y calificación
tabla = [
    ["Nombre", "Edad", "Calificación"],
    ["Angela", 18, 9.0],
    ["Michelle", 19, 8.5],
    ["Aaron", 20, 7.8],
    ["Santiago", 18, 8.2],
    ["Alma", 21, 9.3],
    ["Jorge", 19, 7.5],
    ["Carlos", 20, 8.0],
    ["Gabriel", 22, 8.7]
]

# Imprimir la tabla de forma ordenada
for fila in tabla:
    print(f"{fila[0]:<10} {fila[1]:<5} {fila[2]:<12}")

