#ciclo externo para el numero de la base
for i in range(1,4):
    print(f"---tabla de {i}---")
    #ciclo interno nios multiplica la base(i) pór el numero(j)
    for j in range(1,11):
        print(f"{i} x {j} = {i*j}")
        print(f"aqui termina la atabla del{i}")