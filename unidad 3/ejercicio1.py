# Solicitamos el dato cliente
cliente = input("Nombre: ").strip()
# Solicitamos el dato cantidad
cantidad = int(input("Cantidad: "))
# Solicitamos el dato precio
precio = float(input("Precio por unidad: "))
# Calculamos el subtotal
subtotal = cantidad * precio
# Mostramos el resultado en pantalla
print(f"{cliente} | Subtotal | {subtotal:.2f}")
