# Glosario técnico - Semana 12

## Instrucción para el estudiante

Construye un glosario con mínimo **10 términos**. Cada término debe tener:

1. Definición con tus propias palabras.
2. Ejemplo aplicado a una finca, escuela o proyecto comunitario.
3. Importancia del término dentro de la automatización.

---

## Términos sugeridos

| Término | Definición base | Ejemplo contextualizado |
|---|---|---|
| Script | Programa corto que ejecuta instrucciones específicas. | Un archivo Python que genera un reporte semanal. |
| Automatización | Ejecución de tareas con mínima intervención manual. | Crear respaldos automáticamente cada semana. |
| Respaldo | Copia de seguridad de información importante. | Copia del archivo de producción de leche. |
| Reporte | Documento que resume datos y resultados. | Total semanal y promedio diario de maíz. |
| CSV | Archivo de texto con datos separados por comas. | Tabla de producción guardada como `.csv`. |
| Dato | Información individual que puede procesarse. | 25 litros de leche el lunes. |
| Entrada | Información que recibe el programa. | Archivo `produccion_finca.csv`. |
| Proceso | Acciones que realiza el programa con los datos. | Calcular totales y promedios. |
| Salida | Resultado generado por el programa. | Archivo `reporte_semanal.txt`. |
| Validación | Revisión de que los datos sean correctos. | No aceptar cantidades negativas. |
| Error | Problema que afecta el funcionamiento del programa. | Un dato vacío o mal escrito. |
| Depuración | Búsqueda y corrección de errores. | Revisar por qué no se genera el reporte. |
| Log | Registro de eventos del programa. | Archivo que indica cuándo se ejecutó el script. |
| Ruta | Ubicación de un archivo o carpeta. | `outputs/reportes/reporte.txt`. |
| Carpeta | Espacio donde se organizan archivos. | Carpeta `respaldos`. |
| Función | Bloque de código reutilizable. | Función para calcular promedios. |
| Terminal | Herramienta para ejecutar comandos. | Ejecutar `python src/main.py`. |
| IDE | Entorno de desarrollo integrado. | Visual Studio Code. |
| Evidencia | Archivo o captura que demuestra el trabajo realizado. | Captura del reporte generado. |
| Bitácora | Registro organizado del proceso y hallazgos. | Documento donde se anotan errores y soluciones. |

---

| pathlib (Módulo) |
Es la librería moderna integrada de Python utilizada para interactuar con el sistema de archivos de la computadora de forma segura y multiplataforma. Permite manipular rutas, verificar la existencia de carpetas y escribir o leer archivos de texto usando objetos especializados.

| write_text (Método) |
Función integrada en los objetos de tipo `Path` que abre un archivo en modo de escritura, guarda el contenido de texto suministrado y lo cierra automáticamente. Facilita la creación limpia de reportes sin necesidad de gestionar manualmente los descriptores de archivos.

| try-except (Bloque de control) |
Estructura sintáctica de Python diseñada para interceptar errores potenciales en tiempo de ejecución. Permite "intentar" ejecutar un código delicado (como convertir un texto a número) y definir una ruta de escape controlada en caso de que ocurra una falla (excepción), evitando que el script se cierre abruptamente.

| ValueError (Excepción) |
Tipo de error específico en Python que se genera de forma automática cuando una función recibe un argumento con el tipo de datos correcto pero con un valor inadecuado. En el taller ocurre cuando intentamos convertir la cadena de texto `"abc"` en un número decimal (`float`).

| rsplit (Método de strings) |
Función de manipulación de cadenas de texto que divide un String en partes empezando desde el extremo derecho. En tu ejercicio se utiliza con el argumento `(".", 1)` para separar limpiamente el nombre de un archivo de su extensión, localizando el último punto del texto.

| strftime (Formateador de tiempo) |
Método de los objetos de fecha y hora (`datetime`) en Python que traduce una marca temporal del sistema a una cadena de texto común, estructurándola bajo un patrón de diseño definido por el desarrollador usando directivas de formato (como `%Y` para el año o `%H` para la hora).

| Argumentos por línea de comandos (CLI) |
Parámetros adicionales que se le envían a un script de programación directamente en la terminal al momento de ejecutarlo (por ejemplo, `--data data/produccion_finca_con_errores.csv`). Le permiten al software modificar su comportamiento interno de forma dinámica sin editar su código fuente.

| Código Limpio (Clean Code) |
Filosofía de desarrollo de software enfocada en escribir código que sea fácil de leer, entender y mantener por cualquier programador. Se logra aplicando nombres descriptivos a las variables, estructurando funciones con una única responsabilidad y manteniendo comentarios lógicos claros.

| Argumento posicional / Keyword Argument |
Parámetros que recibe una función dentro de Python para operar. Los posicionales dependen del orden estricto en el que se envían, mientras que los de palabras clave (`keyword`) se asignan directamente por su nombre de variable, mejorando la claridad de la llamada.

| encoding (Codificación de caracteres) |
Conjunto de reglas que determina cómo se traducen los caracteres de texto alfabéticos a un formato binario comprensible por el hardware de almacenamiento. Especificar `encoding="utf-8"` al guardar el reporte asegura que los caracteres especiales y acentos en español se muestren correctamente en cualquier sistema operativo.

***

<p align="center">
  <b>Glosario</b>
</p>
---

## Plantilla para completar

```text
Término:
Definición:
Ejemplo:
Importancia:
```
