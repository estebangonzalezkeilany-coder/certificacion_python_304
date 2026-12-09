import random

nombres = ["Ana", "Luis", "Marta", "Pablo", "Sofía"]
ganadores = random.sample(nombres, 3)

assert len(ganadores) == len(set(ganadores)) == 3
assert set(ganadores).issubset(nombres)
print("Sorteo válido")
