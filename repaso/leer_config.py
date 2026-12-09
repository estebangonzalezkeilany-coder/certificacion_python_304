import json
from pathlib import Path

ruta = Path("config_practica.json")
ruta.write_text('{"curso": "Python"}', encoding="utf-8")
config = json.loads(ruta.read_text(encoding="utf-8"))
print(config["curso"])
