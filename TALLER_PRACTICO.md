# Taller práctico - Semana 12

## Nombre del taller

**Automatización de respaldos y reportes con scripts en Python**

## Objetivo

Aplicar los conceptos de script, automatización, respaldo y reporte mediante la ejecución y análisis de un proyecto en VS Code.

---

# Parte 1. Reconocimiento del proyecto

Abre la carpeta del proyecto y responde:

1. ¿Cuál es el nombre del archivo principal que ejecuta el programa?

El archivo principal es main.py

2. ¿En qué carpeta están los datos de entrada?

Se encuentran en la carpeta data/.

3. ¿En qué carpeta se guardan los reportes?

Se almacenan en la carpeta outputs/reportes/.

4. ¿En qué carpeta se guardan los respaldos?

Se almacenan en la carpeta outputs/respaldos/.

5. ¿Qué archivo se usa como bitácora o log?

El archivo de registro se llama ejecucion.log, ubicado dentro de la carpeta logs/.

---

# Parte 2. Ejecución básica

Ejecuta el programa con:

```bash
python src/main.py
```

Responde:

1. ¿Qué mensaje aparece en la terminal?

Aparece un resumen que indica de manera clara: Registros exitosos: 7 | Registros rechazados: 0, seguido por las líneas de información del sistema ([INFO]) confirmando las rutas donde se guardaron tanto el reporte como el respaldo con la fecha y hora de la ejecución.

2. ¿Qué archivo nuevo apareció en `outputs/reportes/`?

Apareció el archivo de texto reporte_semanal_2026-05-28_1734.txt.

3. ¿Qué archivo nuevo apareció en `outputs/respaldos/`?

Apareció el archivo de copia de seguridad respaldo_produccion_finca_2026-05-28_173421.csv.

4. ¿Qué información contiene el reporte?

Contiene el título formal del informe, la cantidad total de unidades acumuladas en la semana, el promedio diario obtenido para la producción de leche y las métricas comerciales preestablecidas.

5. ¿Qué información contiene el log?

Muestra un registro cronológico estructurado de los eventos del script, indicando la fecha y hora exacta de inicio, la lectura exitosa del CSV de origen, la validación de cada línea de datos y la correcta creación de los archivos finales en el disco.

---

# Parte 3. Análisis de reporte

Abre el reporte generado y responde:

1. ¿Cuál fue el total semanal de leche?

El total semanal de leche calculado es de 164.0 unidades.

2. ¿Cuál fue el promedio diario de leche?

El promedio diario de producción de leche es de 23.42 unidades.

3. ¿Cuál producto tuvo mayor cantidad total?

El producto con el mayor volumen de producción registrado en la semana es la leche.

4. ¿Qué día tuvo menor producción de leche?

El día con menor desempeño en la recolección fue el domingo (con base en los valores del registro de origen).

5. ¿Apareció alguna alerta? Explica.

No apareció ninguna alerta ni error en este reporte inicial, dado que la consola reportó Registros rechazados: 0. Todos los datos de origen cumplieron estrictamente con los formatos y tipos de datos esperados por las reglas de validación.

---

# Parte 4. Prueba con datos incorrectos

Ejecuta:

```bash
python src/main.py --data data/produccion_finca_con_errores.csv
```

Responde:

1. ¿Qué errores detectó el programa?

El script detectó de manera precisa tres problemas específicos: un valor numérico negativo, un espacio de datos completamente vacío y un texto alfabético no válido dentro del campo reservado para cantidades de producción.

2. ¿Qué registros fueron rechazados?

Fueron rechazadas tres líneas del set de datos: la correspondiente a porcinos/carne con cantidad "-10", la de ganadería/leche con la celda vacía "", y la de ganadería/leche con el texto "abc".

3. ¿Qué registros sí pudieron procesarse?

El programa procesó y cargó exitosamente los 4 registros restantes del archivo que sí contaban con su información correcta y limpia.

4. ¿Por qué el programa no debería aceptar cantidades negativas?

Porque físicamente no es viable obtener una producción menor a cero en un entorno real. Permitir valores negativos alteraría e invalidaría el cálculo correcto de los promedios y los totales acumulados, dañando la toma de decisiones del negocio.

5. ¿Por qué el programa debe informar los errores encontrados?

Para garantizar la transparencia y la integridad de las bases de datos. Al notificar el error exacto y el número de línea que falló, el administrador puede corregir la fuente de datos manualmente en lugar de arrastrar inconsistencias invisibles en el sistema.

---

# Parte 5. Modificación controlada

Abre el archivo:

```text
data/produccion_finca.csv
```

Agrega dos registros nuevos al final, por ejemplo:

```csv
2026-05-25,avicultura,huevos,130,unidades,Daniel,registro adicional
2026-05-26,avicultura,huevos,125,unidades,Daniel,registro adicional
```

Ejecuta nuevamente el programa.

Responde:

1. ¿El nuevo producto aparece en el reporte?

Sí, el reporte incluyó dinámicamente la nueva categoría denominada huevos.

2. ¿Qué total aparece para huevos?

Aparece reflejado un total acumulado de 255.0 unidades.

3. ¿Qué promedio aparece para huevos?

Aparece calculado un promedio diario de 127.5 unidades.

4. ¿Qué aprendiste sobre modificar datos de entrada?

Aprendí que un script bien estructurado y escalable trabaja de manera dinámica. Al modificar o agregar datos en el archivo de entrada (produccion_finca.csv), el sistema los lee, procesa, clasifica y actualiza en las salidas de forma automatizada, sin que sea necesario reprogramar la lógica interna del software.

---

# Parte 6. Ejercicios de código

Abre la carpeta:

```text
ejercicios_estudiante/
```

Desarrolla los siguientes ejercicios:

## Ejercicio 1

Completa `ejercicio_01_completar_respaldo.py` para que genere un nombre de respaldo con fecha.

## Ejercicio 2

Completa `ejercicio_02_validar_datos.py` para rechazar cantidades negativas o vacías.

## Ejercicio 3

Completa `ejercicio_03_crear_reporte.py` para escribir un reporte sencillo en archivo `.txt`.

---

# Parte 7. Preguntas de reflexión

1. ¿Qué tarea repetitiva automatizó este proyecto?

Se automatizó el proceso diario e iterativo de leer registros tabulares, ejecutar cálculos matemáticos agregados (sumas y promedios por categoría), formatear reportes organizados en archivos de texto planos y generar copias de seguridad fechadas secuencialmente.

2. ¿Qué ventajas tiene usar un script frente a hacerlo manualmente?

Garantiza una velocidad de procesamiento masiva, mitiga a cero la posibilidad de cometer errores de cálculo humanos, y permite estandarizar el formato de los entregables para que se ejecuten automáticamente en intervalos definidos de tiempo.

3. ¿Por qué los respaldos deben tener nombres claros?

Para mantener un control cronológico estricto que facilite la localización y restauración inmediata de un punto de recuperación exacto en caso de fallos del sistema o corrupción de la información principal.

4. ¿Qué riesgos existen si no se valida la información?

El sistema corre el riesgo de procesar datos erróneos o nulos, lo que generaría estados financieros o de inventario falsos, además de exponer a la aplicación a detenciones críticas por excepciones de código no controladas.

5. ¿Cómo se relaciona este proyecto con situaciones reales de una finca o escuela?

¿Cómo se relaciona este proyecto con situaciones reales de una finca o escuela?
Se relaciona directamente con cualquier sistema de control operativo actual, como la administración de un inventario comercial, el registro automatizado de notas académicas o el flujo transaccional de una plataforma web SaaS empresarial.

6. ¿Qué dificultad encontraste al ejecutar o entender el proyecto?

El reto inicial radicó en conceptualizar la interacción del flujo de datos entre múltiples módulos de Python (validador, respaldos, reportes) antes de unificarlos e integrarlos dentro del script de ejecución principal main.py.

7. ¿Cómo podrías mejorar el reporte generado?

El reporte se podría optimizar mediante la generación automatizada de gráficos analíticos de rendimiento visuales (barras o líneas) y la exportación estructurada directa hacia formatos de lectura universal como PDF o vistas en dashboards web.

8. ¿Qué otra tarea repetitiva automatizarías con Python?

Automatizaría el envío masivo programado de alertas o facturas electrónicas a clientes a fin de mes, o la sincronización automática de catálogos e inventarios entre una base de datos local y un servidor en la nube.

---

# Entregables

Entrega en Moodle:

1. Documento con respuestas del taller.
2. Captura de ejecución en VS Code.
3. Reporte generado.
4. Evidencia del respaldo creado.
5. Glosario con mínimo 10 términos.
6. Micro-quiz resuelto.
