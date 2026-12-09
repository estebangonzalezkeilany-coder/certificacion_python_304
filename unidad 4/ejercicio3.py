keilani esteban gonzalez
texto=input("¿cuantos boletos necesitas?")
try:
    cantidad=int(texto)
    print(f"Boletos solicitados{cantidad}")
except ValueError:
    print("escribe un error entero")   
print("Fin del registro")    
