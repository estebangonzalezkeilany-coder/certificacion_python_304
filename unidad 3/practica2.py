#keilani esteban gonzalez
try:
    with open("datos.txt","r",encoding="utf-8")as archivo:
     contenido=archivo.read()
    print("datos guardados en el archivo txt:")
    print(contenido)
except FileNotFoundError:
     print("no se encontro el archivo datos.txt primero ejecutar la practica 1")
     crea una carpeta terporal que se limpie al salir del bloque del with
     with TemporaryDirectory() as carpeta:
        #construye la ruta de borrador.txt dentro de la carpeta temporal
        ruta=os.path.join(carpeta,"borrador.txt")
             
