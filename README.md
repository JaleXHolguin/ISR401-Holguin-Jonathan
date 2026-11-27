# ISR401-Holguin-Jonathan

## Compilar con pdflatex

Instalar TeX Live, MiKTeX o MacTeX con los paquetes del documento y soporte de español. Comprobar que `pdflatex` esté disponible en la terminal.

Desde la raíz del repositorio, entrar en la carpeta del documento:

- `FORM-PC-01`
- `GA/TL-02`
- `formativas/GA-SIM-01`

Ejemplo (cambiar la carpeta para compilar otro documento):

```sh
cd formativas/GA-SIM-01
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Ejecutar los comandos en ese orden. Las dos pasadas resuelven las referencias y la numeración total de páginas con `lastpage`, y generan `main.pdf` en la carpeta elegida. No se requiere BibTeX ni Biber.

## Compilar con Python y Tectonic (Windows x64)

Instalar Python 3 y ejecutar desde la raíz del repositorio:

```powershell
py compilar.py
```

Seleccionar un documento en el menú o escribir `0` para salir. El script detecta los `main.tex`, descarga Tectonic si hace falta y guarda `main.pdf` junto al archivo elegido. Contar con conexión a internet para las descargas iniciales.

Para guardar el PDF en otra carpeta:

```powershell
py compilar.py --salida revision
```
