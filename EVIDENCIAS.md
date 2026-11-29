# Evidencias de mi práctica — Lab 1

## 1. Identificación

**Alumna:** Leire Pérez Caballero  
**Fecha:** 29/11/2026  
**Versión de Python:** 3.12.10  
**Entorno:** Windows, Visual Studio Code y entorno virtual `.venv`.

## 2. Comprobaciones realizadas

| Comando o escenario | Resultado obtenido | Evidencia |
|---|---|---|
| Instalación de dependencias | Instalación completada correctamente | `requirements.txt` y salida de pip |
| Suite completa de pruebas | 23 passed in 0.15s | `tests/test_lab.py` y `tests/test_additional_cases.py` |
| Pruebas originales | 12 casos superados | `tests/test_lab.py` |
| Pruebas adicionales | 11 casos superados | `tests/test_additional_cases.py` |
| Ejecución del CLI | Procesadas 3 incidencias sintéticas | `frc_incidents.cli` |
| Generación de JSON | Archivo generado con 3 predicciones | `output/predictions.json` |

**Comando de ejecución de pruebas:**

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

**Resultado:**

```text
23 passed in 0.15s
```

**Comando de ejecución de la aplicación:**

```powershell
.\.venv\Scripts\python.exe -m frc_incidents.cli --training data/training.csv --input data/incidents.csv --output output/predictions.json
```

**Resultado:**

```text
Procesadas 3 incidencias sintéticas -> output/predictions.json
```

## 3. Casos positivos y negativos

### Caso positivo: clasificación de incidencias

Se han procesado tres incidencias sintéticas, obteniendo los siguientes resultados:

| ID | Categoría | Confianza | Prioridad |
|---|---|---|---|
| FRC-101 | card_fraud | 0.9792 | LOW |
| FRC-102 | transfer_risk | 0.9538 | HIGH |
| FRC-103 | kyc_review | 0.9748 | LOW |

Cada predicción incluye identificador, categoría, confianza, prioridad y explicación.

La categoría identifica el tipo de incidencia mediante el clasificador proporcionado, mientras que la prioridad se calcula a partir de reglas explícitas de importe y urgencia.

### Casos negativos: validaciones de dominio

Se han incorporado pruebas que verifican el rechazo de entradas inválidas:

| Entrada | Resultado esperado y comprobado |
|---|---|
| Identificador vacío o formado por espacios | Se lanza `DomainValidationError` |
| Descripción inferior a 10 caracteres | Se lanza `DomainValidationError` |
| Importe negativo | Se lanza `DomainValidationError` |
| Intento de modificar una entidad congelada | Se lanza `FrozenInstanceError` |

Estas comprobaciones impiden que las incidencias inválidas continúen en el proceso de clasificación.

### Casos límite: política de prioridad

| Importe (€) | Urgente | Prioridad obtenida |
|---|---|---|
| 999,99 | No | LOW |
| 1.000 | No | MEDIUM |
| 9.999,99 | No | MEDIUM |
| 10.000 | No | HIGH |
| 20 | Sí | HIGH |

Las pruebas confirman que la urgencia tiene precedencia sobre el importe y que los umbrales se aplican correctamente.

**Evidencia:** `tests/test_additional_cases.py`.

## 4. Decisiones técnicas y justificación

### Decisión 1. Centralizar las validaciones en las entidades de dominio

Se han implementado las validaciones en los métodos `__post_init__` de `Incident` y `Prediction`.

Esto permite garantizar que las entidades cumplen las reglas mínimas desde el momento de su creación, independientemente de si los datos proceden del CSV, del servicio o de una prueba.

Además, se mantiene `frozen=True` para evitar modificaciones posteriores de los objetos.

### Decisión 2. Separar la clasificación de la política de prioridad

Se ha mantenido la separación entre el clasificador proporcionado y la clase `PriorityPolicy`.

El clasificador determina la categoría y la confianza a partir del texto de la incidencia. La política calcula la prioridad mediante reglas deterministas basadas en el importe y la urgencia.

Esta separación facilita las pruebas, la comprensión de los resultados y la modificación de las reglas sin alterar el algoritmo de clasificación.

## 5. Limitaciones

La solución utiliza exclusivamente datos sintéticos y un clasificador didáctico proporcionado en el laboratorio.

La confianza obtenida no garantiza que la clasificación sea correcta en situaciones reales. Además, las reglas de prioridad son simplificadas y no contemplan todos los factores que podrían intervenir en una evaluación de riesgo bancario.

Por tanto, la aplicación sirve como apoyo para organizar incidencias, pero no sustituye la revisión humana ni ejecuta decisiones bancarias materiales.

## 6. Ayuda consultada y comprensión

Para realizar el laboratorio se han consultado:

- `GUIA_ALUMNO.md` y `GUIA_DE_INICIO.md`.
- `README.md` y `RUBRICA.md`.
- Código inicial y pruebas proporcionadas en el repositorio.
- ChatGPT como asistente de programación para apoyar la implementación, explicar conceptos, preparar pruebas adicionales y resolver problemas de configuración del entorno.

La solución generada con ayuda de IA se ha verificado mediante la ejecución de la suite completa de pytest con Python 3.12.10 y la ejecución del CLI.

### Recorrido de una incidencia

1. El repositorio CSV lee los datos y los convierte a los tipos correspondientes.
2. La entidad `Incident` valida que los datos cumplen las reglas del dominio.
3. El clasificador previamente entrenado analiza la descripción y devuelve una categoría y su confianza.
4. `PriorityPolicy` calcula la prioridad a partir del importe y la urgencia.
5. El servicio construye una predicción con su explicación.
6. El CLI genera un archivo JSON con los resultados para su posterior revisión.

La categoría representa el tipo de incidencia, mientras que la prioridad indica el nivel de atención requerido. Son conceptos independientes.

La decisión final corresponde a una persona, que puede revisar o descartar la clasificación propuesta.

## 7. Autoevaluación

Autoevaluación técnica provisional basada en las comprobaciones realizadas. La calificación definitiva corresponde al evaluador.

| Criterio | Puntos solicitados | Evidencia |
|---|---:|---|
| Dataclasses congeladas | 4 | `domain.py`, `test_dataclasses_are_immutable` |
| Validación de identificador y descripción | 4 | `domain.py`, `test_invalid_incident_is_rejected` |
| Rechazo de importes negativos | 4 | `domain.py`, pruebas negativas |
| Validación de confianza y prioridad | 3 | `domain.py`, `test_lab.py` |
| Carga de tres incidencias tipadas | 5 | `repositories.py`, `test_lab.py` |
| Conversión y validación de urgencia | 5 | `repositories.py`, pruebas CSV |
| Carga de datos de entrenamiento | 5 | `TrainingCsvRepository`, pruebas CSV |
| Integración mediante fit y predict | 5 | `classifier.py`, `cli.py` |
| Categoría y confianza válidas | 5 | `test_lab.py`, JSON generado |
| Prioridad HIGH por urgencia o importe | 5 | `PriorityPolicy`, pruebas parametrizadas |
| Prioridades MEDIUM y LOW | 5 | `PriorityPolicy`, pruebas parametrizadas |
| Casos límite de prioridad | 5 | `test_priority_boundaries` |
| Inyección de dependencias | 5 | `service.py` |
| Conservación de identificador, orden y número | 5 | `test_service_preserves_order_and_count` |
| Explicación coherente | 5 | `service.py`, pruebas y JSON |
| Ejecución del CLI | 5 | Ejecución con tres incidencias |
| Exportación JSON UTF-8 | 5 | `output/predictions.json`, pruebas |
| Suite proporcionada superada | 5 | 23 tests superados |
| Pruebas negativas y de límites | 5 | `test_additional_cases.py`, `test_lab.py` |
| Explicación de categoría, prioridad e invariantes | 4 | Apartados 3 y 6 |
| Comandos, resultados y ayuda consultada | 3 | Apartados 2 y 6 |
| Datos sintéticos, limitación y revisión humana | 3 | Apartados 5 y 6 |
| **Total de puntos solicitados** | **100** | **Pendiente de evaluación docente** |

## 8. Conclusión

Se han completado los métodos solicitados, conservando los componentes proporcionados y la separación de responsabilidades entre dominio, repositorios, clasificador y servicio.

La solución se ha comprobado con Python 3.12.10, obteniendo 23 pruebas superadas y procesando correctamente las tres incidencias sintéticas del laboratorio.

El desarrollo ha permitido aplicar conceptos de programación orientada a objetos, validación de datos, modularidad, testing automatizado y control de versiones mediante GitHub.
