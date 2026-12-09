#keilani esteban gonzañlez
nombre=input("ingresa tu nombre:")
grupo=input("ingresa tu grupo:")
promedio=input("ingresa tu promedio:")
#guardamos en el archivo datos.txt
with open("datos.txt","w",encoding="utf-8",)as archivo:
    archivo.write(f"Nombre:{nombre}\n")
    archivo.write(f"Grupo:{grupo}\n")
    archivo.write(f"Promedio:{promedio}\n")
    print("datos guardados correctamente en datos.txt")