"""--keilani esteban gonzalez--"""
import json
from pathlib import Path

ruta = Path("config_practica.json")
ruta.write_text('{"curso": "Python", "nivel": 1}', encoding="utf-8")
config = json.loads(ruta.read_text(encoding="utf-8"))
print(config["curso"])
print(config["nivel"] + 1)  # Imprime 2
