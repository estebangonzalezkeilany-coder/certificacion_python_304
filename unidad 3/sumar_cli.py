import sys

if len(sys.argv) != 3:
    sys.exit("Uso: python sumar_cli.py ENTERO ENTERO")

try:
    a, b = int(sys.argv[1]), int(sys.argv[2])
except ValueError:
    sys.exit("Los dos argumentos deben ser enteros.")

print(a + b)
