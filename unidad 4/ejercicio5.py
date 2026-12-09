#keilani esteban gonzalez
texto = input("numero entero:") 
try:
    numero=int(texto)
except ValueError:
    print("el dato no es entero") 
else:
    print(f"el doble es{numero*2}")     
         