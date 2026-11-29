# Evidencias de mi práctica — Lab 1

## 1. Identificación

**Alumna:** Leire Pérez Caballero  
**Fecha:** 29/11/2026  
**Versión de Python:** 3.12.10  
**Entorno:** Windows, Visual Studio Code y entorno virtual `.venv`.

## 2. Comprobaciones realizadas

Se ha configurado el entorno de ejecución con Python 3.12.10, instalado las dependencias del proyecto y verificado el funcionamiento mediante pruebas automatizadas y comprobaciones manuales.

### 2.1. Ejecuciones principales

| Comando o escenario | Resultado obtenido | Evidencia |
|---|---|---|
| Instalación de dependencias | Instalación completada correctamente | `requirements.txt` y salida de pip |
| Suite completa de pruebas | 23 passed in 0.15s | `tests/test_lab.py` y `tests/test_additional_cases.py` |
| Pruebas originales | 12 casos superados dentro de la suite | `tests/test_lab.py` |
| Pruebas adicionales | 11 casos superados dentro de la suite | `tests/test_additional_cases.py` |
| Ejecución del CLI | Procesadas 3 incidencias sintéticas | `frc_incidents.cli` |
| Generación de JSON | Archivo generado con 3 predicciones | `output/predictions.json` |

**Comando de ejecución de pruebas:**

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

**Resultado obtenido:**

```text
23 passed in 0.15s
```

**Comando de ejecución de la aplicación:**

```powershell
.\.venv\Scripts\python.exe -m frc_incidents.cli --training data/training.csv --input data/incidents.csv --output output/predictions.json
```

**Resultado obtenido:**

```text
Procesadas 3 incidencias sintéticas -> output/predictions.json
```

### 2.2. Resultados de clasificación

Se han procesado las tres incidencias sintéticas proporcionadas en el laboratorio.

| ID | Categoría | Confianza | Prioridad |
|---|---|---|---|
| FRC-101 | card_fraud | 0.9792 | LOW |
| FRC-102 | transfer_risk | 0.9538 | HIGH |
| FRC-103 | kyc_review | 0.9748 | LOW |

Cada predicción contiene los cinco campos definidos en el contrato de salida:

- `incident_id`: identificador de la incidencia.
- `category`: categoría sugerida por el clasificador.
- `confidence`: confianza asociada a la clasificación.
- `priority`: prioridad calculada mediante reglas de negocio.
- `explanation`: explicación del resultado obtenido.

El archivo JSON generado se ha abierto y revisado en Visual Studio Code, comprobando que contiene las tres predicciones y los campos correspondientes.

## 3. Casos positivos, negativos y límites

### 3.1. Caso positivo: clasificación de incidencias

La ejecución del CLI ha permitido procesar correctamente las tres incidencias sintéticas, conservando sus identificadores y generando una predicción explicada para cada una.

Por ejemplo, la incidencia `FRC-102` se ha clasificado como `transfer_risk`, con una confianza de `0.9538` y prioridad `HIGH`.

La categoría representa el tipo de incidencia sugerido a partir de su descripción, mientras que la prioridad indica el nivel de atención que requiere según el importe y la urgencia.

Ambos resultados se obtienen mediante componentes diferentes y cumplen funciones independientes.

### 3.2. Casos negativos: validaciones de dominio

Se han incorporado pruebas automatizadas que verifican el rechazo de entradas que incumplen las reglas del dominio.

| Entrada | Comportamiento comprobado |
|---|---|
| Identificador vacío o formado únicamente por espacios | Se lanza `DomainValidationError` |
| Descripción inferior a 10 caracteres | Se lanza `DomainValidationError` |
| Importe negativo | Se lanza `DomainValidationError` |
| Confianza fuera del intervalo permitido | Se rechaza la predicción |
| Prioridad distinta de LOW, MEDIUM o HIGH | Se rechaza la predicción |
| Intento de modificar una entidad congelada | Se lanza `FrozenInstanceError` |

Estas validaciones impiden que los objetos se creen o modifiquen con información que incumple las reglas establecidas.

### 3.3. Casos límite: política de prioridad

Se han incorporado pruebas parametrizadas para comprobar los umbrales de prioridad definidos en la guía.

| Importe (€) | Urgente | Prioridad obtenida |
|---|---|---|
| 999,99 | No | LOW |
| 1.000 | No | MEDIUM |
| 9.999,99 | No | MEDIUM |
| 10.000 | No | HIGH |
| 20 | Sí | HIGH |

Los resultados confirman que:

- Los importes inferiores a 1.000 € sin urgencia reciben prioridad LOW.
- Los importes desde 1.000 € hasta menos de 10.000 € sin urgencia reciben prioridad MEDIUM.
- Los importes iguales o superiores a 10.000 € reciben prioridad HIGH.
- La urgencia tiene precedencia sobre el importe.

**Evidencia:** `tests/test_additional_cases.py`.

## 4. Comprobaciones manuales adicionales

Además de la suite automatizada, se han realizado cuatro comprobaciones manuales desde la terminal de Visual Studio Code, utilizando Python 3.12.10.

El objetivo ha sido verificar directamente el comportamiento de las validaciones y de la política de prioridad.

### 4.1. Resumen de resultados

| Escenario | Entrada | Resultado observado | Validación |
|---|---|---|---|
| Importe negativo | `amount_eur=-1` | `DomainValidationError: amount_eur no puede ser negativo` | Correcta |
| Urgencia inválida | `urgent=quizas` en CSV temporal | `ValueError: urgent debe ser true o false` | Correcta |
| Umbral de prioridad MEDIUM | 1.000 €, `urgent=False` | `MEDIUM` | Correcta |
| Precedencia de urgencia | 20 €, `urgent=True` | `HIGH` | Correcta |

### 4.2. Prueba manual 1: rechazo de importe negativo

Se ha intentado crear una incidencia con importe negativo mediante el siguiente comando:

```powershell
.\.venv\Scripts\python.exe -c "from frc_incidents.domain import Incident; Incident('FRC-1', 'Descripción suficientemente larga', -1, False)"
```

**Resultado observado:**

```text
frc_incidents.domain.DomainValidationError: amount_eur no puede ser negativo
```

La aplicación ha rechazado correctamente la incidencia, demostrando que la validación se ejecuta al construir el objeto.

### 4.3. Prueba manual 2: rechazo de urgencia inválida

Se ha generado un archivo CSV temporal con el valor `urgent=quizas` para comprobar que el repositorio no acepta valores distintos de `true` o `false`.

**Resultado observado:**

```text
ValueError: urgent debe ser true o false
```

El repositorio ha rechazado correctamente la entrada. Para esta comprobación se ha utilizado un archivo temporal, sin modificar los CSV originales del laboratorio.

Esta validación evita interpretar incorrectamente cadenas de texto como valores booleanos.

### 4.4. Prueba manual 3: umbral de prioridad MEDIUM

Se ha creado una incidencia con importe de 1.000 € y urgencia desactivada.

```powershell
.\.venv\Scripts\python.exe -c "from frc_incidents.domain import Incident; from frc_incidents.service import PriorityPolicy; print(PriorityPolicy().calculate(Incident('FRC-TEST', 'Descripción de prueba', 1000, False)))"
```

**Resultado observado:**

```text
MEDIUM
```

La prueba confirma que el importe de 1.000 € pertenece al intervalo de prioridad MEDIUM.

### 4.5. Prueba manual 4: precedencia de la urgencia

Se ha creado una incidencia con importe de 20 € y urgencia activada.

```powershell
.\.venv\Scripts\python.exe -c "from frc_incidents.domain import Incident; from frc_incidents.service import PriorityPolicy; print(PriorityPolicy().calculate(Incident('FRC-TEST', 'Descripción de prueba', 20, True)))"
```

**Resultado observado:**

```text
HIGH
```

El resultado demuestra que la urgencia prevalece sobre el importe. Aunque el importe sea bajo, una incidencia urgente recibe prioridad HIGH.

### 4.6. Conclusión de las comprobaciones manuales

Las cuatro comprobaciones han producido los resultados esperados.

Las pruebas negativas confirman que la aplicación rechaza entradas inválidas. En estos casos, la aparición de una excepción constituye el comportamiento correcto.

Las pruebas de prioridad demuestran que se aplican los umbrales definidos y que la urgencia tiene precedencia.

Estas comprobaciones complementan los 23 tests automatizados y permiten verificar directamente las reglas implementadas.

## 5. Decisiones técnicas y justificación

### Decisión 1. Centralizar las validaciones en las entidades de dominio

Se han implementado las validaciones en los métodos `__post_init__` de `Incident` y `Prediction`.

Esta decisión permite comprobar las reglas de negocio desde el momento en que se crean los objetos, independientemente del componente que proporcione los datos.

Además, se ha mantenido `frozen=True` para evitar modificaciones posteriores de las entidades.

De esta forma, una incidencia no puede cambiar sus atributos entre la clasificación y el cálculo de prioridad.

### Decisión 2. Separar la clasificación de la política de prioridad

Se ha mantenido la separación entre el clasificador proporcionado y la clase `PriorityPolicy`.

El clasificador determina la categoría y la confianza a partir de la descripción de la incidencia.

La política de prioridad utiliza reglas deterministas basadas en el importe y la urgencia.

Esta separación permite modificar o comprobar las reglas de prioridad sin alterar el algoritmo de clasificación, facilitando el mantenimiento y las pruebas.

## 6. Limitaciones de la solución

La aplicación utiliza exclusivamente datos sintéticos y un clasificador didáctico proporcionado en el laboratorio.

La confianza obtenida no garantiza que la clasificación sea correcta en situaciones reales. Además, la política de prioridad se basa en reglas simplificadas que no contemplan todos los factores que podrían intervenir en una evaluación bancaria.

Por tanto, la solución constituye una herramienta de apoyo para clasificar y ordenar incidencias, pero no sustituye la revisión de un analista ni ejecuta decisiones bancarias materiales.

## 7. Ayuda consultada y comprensión

### 7.1. Fuentes y herramientas utilizadas

Durante la realización del laboratorio se han consultado:

- `GUIA_ALUMNO.md` y `GUIA_DE_INICIO.md`.
- `README.md` y `RUBRICA.md`.
- Código inicial, datos sintéticos y pruebas proporcionadas en el repositorio.
- ChatGPT como asistente de programación para apoyar la implementación, explicar conceptos técnicos, preparar pruebas adicionales y resolver problemas de configuración.

La utilización de IA se ha acompañado de comprobaciones mediante pytest y ejecuciones manuales en Python 3.12.10.

### 7.2. Comprensión del funcionamiento de la aplicación

El recorrido de una incidencia es el siguiente:

1. **Lectura:** el repositorio CSV obtiene los registros y convierte sus valores a los tipos correspondientes.
2. **Validación:** la entidad `Incident` comprueba que el identificador, la descripción y el importe cumplen las reglas del dominio.
3. **Clasificación:** el clasificador previamente entrenado analiza la descripción y devuelve una categoría sugerida y su confianza.
4. **Priorización:** `PriorityPolicy` calcula la prioridad mediante las reglas de importe y urgencia.
5. **Construcción de la predicción:** el servicio combina los resultados y genera una explicación.
6. **Exportación:** el CLI produce un archivo JSON con las predicciones obtenidas.

La categoría y la prioridad son conceptos diferentes. La primera identifica el tipo de incidencia, mientras que la segunda determina su nivel de atención.

Las validaciones garantizan que los datos cumplen las condiciones mínimas antes de continuar por el proceso.

La decisión final corresponde a una persona, que puede revisar, aceptar o descartar la clasificación propuesta.

## 8. Autoevaluación

La siguiente autoevaluación recoge los subcriterios definidos en `RUBRICA.md`, su puntuación máxima y las evidencias utilizadas para demostrar el comportamiento.

La calificación definitiva corresponde al evaluador.

| Criterio | Puntos solicitados | Evidencia |
|---|---:|---|
| Dataclasses congeladas | 4 | `domain.py`, `test_dataclasses_are_immutable` |
| Validación de identificador y descripción | 4 | `domain.py`, `test_invalid_incident_is_rejected` |
| Rechazo de importes negativos | 4 | `domain.py`, pruebas automatizadas y manuales |
| Validación de confianza y prioridad | 3 | `domain.py`, `test_lab.py` |
| Carga de tres incidencias tipadas | 5 | `repositories.py`, `test_lab.py` |
| Conversión y validación de urgencia | 5 | `repositories.py`, prueba manual de urgencia inválida |
| Carga de datos de entrenamiento | 5 | `TrainingCsvRepository`, pruebas CSV |
| Integración mediante fit y predict | 5 | `classifier.py`, `cli.py` |
| Categoría y confianza válidas | 5 | `test_lab.py`, JSON generado |
| Prioridad HIGH por urgencia o importe | 5 | `PriorityPolicy`, pruebas automatizadas y manuales |
| Prioridades MEDIUM y LOW | 5 | `PriorityPolicy`, pruebas parametrizadas |
| Casos límite de prioridad | 5 | `test_priority_boundaries` |
| Inyección de dependencias | 5 | `service.py` |
| Conservación de identificador, orden y número | 5 | `test_service_preserves_order_and_count` |
| Explicación coherente | 5 | `service.py`, pruebas y JSON |
| Ejecución del CLI | 5 | Ejecución con tres incidencias |
| Exportación JSON UTF-8 | 5 | `output/predictions.json`, pruebas |
| Suite proporcionada superada | 5 | 23 tests superados |
| Pruebas negativas y de límites | 5 | `test_additional_cases.py`, `test_lab.py` y comprobaciones manuales |
| Explicación de categoría, prioridad e invariantes | 4 | Apartados 3 y 7 |
| Comandos, resultados y ayuda consultada | 3 | Apartados 2, 4 y 7 |
| Datos sintéticos, limitación y revisión humana | 3 | Apartados 6 y 7 |
| **Total de puntos solicitados** | **100** | **Pendiente de evaluación docente** |

## 9. Conclusión

Se han completado los métodos solicitados en el laboratorio, conservando los componentes proporcionados y la separación de responsabilidades entre dominio, repositorios, clasificador y servicio.

La solución se ha comprobado con Python 3.12.10, obteniendo 23 pruebas automatizadas superadas, cuatro comprobaciones manuales satisfactorias y el procesamiento correcto de las tres incidencias sintéticas.

El ejercicio ha permitido aplicar conceptos de programación orientada a objetos, validación de datos, modularidad, pruebas automatizadas y control de versiones mediante GitHub.

Las comprobaciones realizadas permiten justificar los principales comportamientos de la aplicación y las decisiones técnicas adoptadas.
