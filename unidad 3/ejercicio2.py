producto = "Teclado"
precio = 83.30
total = precio * 3
descuento = 0.15

print(f"{producto}: ${total:.2f}")
print("{}: ${:.2f}".format(producto, total))
print("Descuento:", format(descuento, ".0%"))
unitario = f"${precio:.2f}"
print(f"Unitario: {unitario:>9}")
