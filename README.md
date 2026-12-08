# ISR401-Holguin-Jonathan

# FORM-TL-03 — Taller de casos de uso del PFC en herramienta CASE

**Proyecto:** Pauly Creative's Craft  
**Asignatura:** Ingeniería de Requerimientos (ISR-401)  
**Paralelo:** A  
**Periodo académico:** 2026–2027

## PLAZO DE ENTREGA FORM-TL-03

### Cierre ampliado: lunes 7 de diciembre de 2026, 23:59

El cierre original de la actividad estaba previsto para el sábado 5 de diciembre de 2026 a las 23:59. El docente amplió el plazo hasta el lunes 7 de diciembre de 2026 a las 23:59.

## Cómo compilar FORM-TL-03

El documento corresponde al taller de casos de uso del Proyecto Formativo (PFC), desarrollado en la Unidad 2 de Ingeniería de Requerimientos.

- **Carpeta:** `PFC/FORM-TL-03/`
- **Archivo principal:** `PFC/FORM-TL-03/main.tex`
- **PDF compilado:** `PFC/FORM-TL-03/main.pdf`
- **Compilador:** pdfLaTeX.
- **Modelo editable:** `PFC/FORM-TL-03/Pauly_Creative_Craft.qea`
- **Herramienta CASE:** Enterprise Architect.

### Compilación local en Windows

Desde la raíz del repositorio, ejecutar:

```powershell
cd PFC/FORM-TL-03
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Las dos pasadas permiten resolver las referencias y la numeración del documento. El resultado es `main.pdf`, generado dentro de la misma carpeta.

No se requiere ejecutar BibTeX para esta compilación.

### Compilación en Overleaf

1. Importar el repositorio o cargar los archivos de `PFC/FORM-TL-03/`.
2. Seleccionar `main.tex` como documento principal.
3. Elegir pdfLaTeX como compilador.
4. Pulsar **Recompile**.

## Contenido de la carpeta `PFC/FORM-TL-03/`

- `main.tex`: código fuente LaTeX del informe.
- `main.pdf`: documento final compilado.
- `Pauly_Creative_Craft.qea`: archivo editable del modelo desarrollado en Enterprise Architect.
- `figuras/`: imágenes utilizadas en el informe.

### Figuras

- `figura1.png`: primera imagen del informe.
- `fig2_proyecto.png`: imagen del proyecto.
- `fig3_diagrama_cu.png`: diagrama general de casos de uso exportado desde Enterprise Architect.

## Contenido del taller

El trabajo desarrolla el análisis de casos de uso del sistema Pauly Creative's Craft e incluye:

- Identificación de actores y delimitación del sistema.
- Diagrama general de casos de uso con ocho casos identificados (CU-01 a CU-08).
- Tres especificaciones detalladas de casos de uso.
- Cuatro historias de usuario con sus criterios de aceptación.
- Matriz de trazabilidad.
- Conclusiones y declaración de uso de inteligencia artificial.

## Modelo editable y evidencias

El archivo `Pauly_Creative_Craft.qea` contiene el modelo editable de Enterprise Architect. La imagen `fig3_diagrama_cu.png` corresponde al diagrama general incorporado en el informe.

El repositorio conserva los archivos fuente, el modelo editable, las figuras y el PDF compilado para facilitar la revisión del trabajo.

## Declaración de uso de IA

El uso de herramientas de inteligencia artificial se declara en la sección correspondiente del informe `main.tex`, indicando las herramientas utilizadas y su propósito.
