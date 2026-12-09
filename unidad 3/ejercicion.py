import random

tiradas = [random.randrange(1, 7) for _ in range(20)]
seises = tiradas.count(6)

assert len(tiradas) == 20 and all(1 <= n <= 6 for n in tiradas)
assert 0 <= seises <= 20
print("Seises:", seises)
