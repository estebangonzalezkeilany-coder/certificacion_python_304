import io

with io.StringIO("10\n20\n30\n") as memoria:
    total = sum(int(linea) for linea in memoria)

print(total)
