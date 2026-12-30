"""Crea en dist/ los ZIP instalables a partir de extension/.

Uso: python tools/empaquetar.py

El código es el mismo para todos. Solo cambia el manifiesto: Firefox declara de otra
forma el archivo de fondo y necesita un identificador propio.
"""
import json
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / "extension"

FIREFOX = {
    "background": {"scripts": ["background.js"]},
    "browser_specific_settings": {
        "gecko": {
            # No cambiar después de publicar: la tienda lo tomaría como otra extensión.
            "id": "flatphpmyadmin@semilla-in.github.io",
            "strict_min_version": "128.0",
            "data_collection_permissions": {"required": ["none"]},
        }
    },
}


def crear(destino, manifiesto):
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("manifest.json", json.dumps(manifiesto, ensure_ascii=False, indent=2) + "\n")
        for archivo in sorted(ORIGEN.rglob("*")):
            if archivo.is_file() and archivo.name != "manifest.json":
                z.write(archivo, archivo.relative_to(ORIGEN).as_posix())
        z.write(RAIZ / "LICENSE", "LICENSE.txt")
    print(f"{destino.relative_to(RAIZ)}  {destino.stat().st_size // 1024} KB")


base = json.loads((ORIGEN / "manifest.json").read_text(encoding="utf-8"))
firefox = {k: v for k, v in base.items() if k != "minimum_chrome_version"} | FIREFOX

(RAIZ / "dist").mkdir(exist_ok=True)
# Sin número de versión: así los enlaces de descarga del README siempre sirven.
nombre = "FlatPhpMyAdmin"
print("Versión", base["version"])
crear(RAIZ / "dist" / f"{nombre}-chrome-edge.zip", base)
crear(RAIZ / "dist" / f"{nombre}-firefox.zip", firefox)
