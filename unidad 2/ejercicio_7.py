def calcular(precio1,precio2,precio3): 
    calcular = (precio1+precio2+precio3) 
    return calcular 

def calcular_iva(calcular): 
    calcular_iva =(calcular *0.16) 
    return calcular_iva 

def ventatotal(calcular,calcular_iva): 
    ventatotal_calcular = (calcular+calcular_iva) 
    return ventatotal_calcular

print(calcular(100, 200, 300))
print(calcular_iva(calcular(100, 200, 300)))
print(ventatotal(calcular(100, 200, 300), calcular_iva(calcular(100, 200, 300))))
