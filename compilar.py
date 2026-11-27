import argparse
import os
from pathlib import Path
import platform
import subprocess
import tempfile
from urllib.request import urlretrieve
from xml.etree.ElementTree import Element, ElementTree, SubElement
from zipfile import BadZipFile, ZipFile


VERSION = "0.17.0"
URL = (
    "https://github.com/tectonic-typesetting/tectonic/releases/download/"
    f"tectonic%40{VERSION}/tectonic-{VERSION}-x86_64-pc-windows-msvc.zip"
)


def preparar_tectonic():
    carpeta = Path(os.environ["LOCALAPPDATA"]) / "Tectonic" / VERSION
    ejecutable = carpeta / "tectonic.exe"
    if ejecutable.is_file():
        return ejecutable

    print(f"Descargando Tectonic {VERSION}...", flush=True)
    carpeta.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=carpeta) as temporal:
        archivo = Path(temporal) / "tectonic.zip"
        urlretrieve(URL, archivo)
        with ZipFile(archivo) as zip_tectonic:
            extraido = Path(zip_tectonic.extract("tectonic.exe", temporal))
        extraido.replace(ejecutable)
    return ejecutable


def entorno_tectonic(carpeta):
    entorno = os.environ.copy()
    if not entorno.get("FONTCONFIG_FILE"):
        configuracion = Element("fontconfig")
        fuentes = Path(entorno.get("WINDIR", "C:/Windows")) / "Fonts"
        SubElement(configuracion, "dir").text = fuentes.as_posix()
        SubElement(configuracion, "cachedir").text = (carpeta / "cache").as_posix()
        archivo = carpeta / "fonts.conf"
        ElementTree(configuracion).write(archivo, encoding="utf-8", xml_declaration=True)
        entorno["FONTCONFIG_FILE"] = str(archivo)
    return entorno


def descubrir_documentos(raiz):
    documentos = []
    for carpeta, subcarpetas, archivos in os.walk(raiz):
        subcarpetas[:] = [
            nombre for nombre in subcarpetas
            if not nombre.startswith(".")
            and nombre not in {"__pycache__", "node_modules", "venv"}
        ]
        if "main.tex" in archivos:
            documentos.append(Path(carpeta) / "main.tex")
    return sorted(documentos, key=lambda ruta: ruta.relative_to(raiz).as_posix().casefold())


def seleccionar_documento(documentos, raiz):
    print("\nDocumentos disponibles:")
    for numero, documento in enumerate(documentos, start=1):
        print(f"  {numero}. {documento.relative_to(raiz).as_posix()}")
    print("  0. Salir")

    while True:
        opcion = input("\nSelecciona el documento a compilar: ").strip()
        if opcion == "0":
            return None
        try:
            numero = int(opcion)
        except ValueError:
            numero = -1
        if 1 <= numero <= len(documentos):
            return documentos[numero - 1]
        print(f"Opción inválida. Escribe un número entre 0 y {len(documentos)}.")


def main():
    raiz = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="Detecta los main.tex del repositorio y permite elegir cuál compilar."
    )
    parser.add_argument(
        "--salida",
        type=Path,
        help="Carpeta donde se genera main.pdf (por defecto, la del documento elegido).",
    )
    opciones = parser.parse_args()

    if platform.system() != "Windows" or platform.machine().upper() not in {"AMD64", "X86_64"}:
        parser.error("Este script requiere Windows x64.")
    documentos = descubrir_documentos(raiz)
    if not documentos:
        parser.error("No se encontraron archivos main.tex en el repositorio.")

    try:
        documento = seleccionar_documento(documentos, raiz)
    except (EOFError, KeyboardInterrupt):
        print("\nCompilación cancelada.")
        return 130
    if documento is None:
        return 0
    informe = documento.parent

    try:
        print("Comprobando Tectonic...", flush=True)
        tectonic = preparar_tectonic()
        subprocess.run([tectonic, "--version"], check=True)
        salida = opciones.salida.resolve() if opciones.salida else informe
        salida.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="tectonic-fuentes-") as temporal:
            resultado = subprocess.run(
                [tectonic, "--outdir", salida, "main.tex"],
                cwd=informe,
                env=entorno_tectonic(Path(temporal)),
            )
    except (OSError, BadZipFile, subprocess.CalledProcessError) as error:
        parser.exit(1, f"No se pudo compilar el informe: {error}\n")

    if resultado.returncode == 0:
        print(f"PDF generado: {salida / 'main.pdf'}", flush=True)
    return resultado.returncode


if __name__ == "__main__":
    raise SystemExit(main())
