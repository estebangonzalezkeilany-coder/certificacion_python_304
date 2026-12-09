#creando un diccionario
persona={
    "nombre":"luis"
    "Edad":41
    "profesion":"ingeniero"
    "estudiante":false
}
print(persona)
#accediendo a un valor en especifico
print(persona["nombre"])
#se puede usar el metodo get()
#es util porque no marca error si el valor no existe
print(persona.get("profesion"))
#modificar un valor existente
persona["edad"]=43
print(persona["edad"])
#agregar un par(clave:valor)
persona["ciudad]=san pepe ranch
print(persona)
#recorrer un diccionario con un bucle


