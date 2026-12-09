def factorial(numero):
    if numero < 0:
        raise ValueError("el numero no deve ser negativo")
    elif numero == 0:
        return 1
    else:
        resultado = 1
        for i in range(1, numero + 1):
            resultado = resultado * i
        return resultado

p
rint(factorial(5)) realizar un programa que me solicite tres numeros por el teclado como flotantes,si el promedio de estps tres numeros es mayor a 10 me mande una escepcion utilizando raiceen la cual me diga el promedio no deve ser mayor a 10 
 