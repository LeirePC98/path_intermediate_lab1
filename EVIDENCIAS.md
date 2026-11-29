### Entorno y comprobaciones realizadas

**Alumno:** Leire Pérez Caballero  
**Fecha:** 29/11/2026  
**Versión de Python:** 3.12.10  
**Entorno:** Windows, Visual Studio Code y entorno virtual `.venv`.

| Comprobación | Resultado real | Evidencia |
|---|---|---|
| Instalación de dependencias | Instalación completada correctamente | `requirements.txt` y salida de pip |
| Suite completa de pruebas | 23 passed in 0.15s | `python -m pytest -q` |
| Pruebas originales | 12 casos superados dentro de la suite | `tests/test_lab.py` |
| Pruebas adicionales | 11 casos superados dentro de la suite | `tests/test_additional_cases.py` |
| Ejecución del CLI | Procesadas 3 incidencias sintéticas | `frc_incidents.cli` |
| Generación de JSON | Archivo generado con 3 predicciones | `output/predictions.json` |

### Resultados de clasificación

| ID | Categoría | Confianza | Prioridad |
|---|---|---|---|
| FRC-101 | card_fraud | 0.9792 | LOW |
| FRC-102 | transfer_risk | 0.9538 | HIGH |
| FRC-103 | kyc_review | 0.9748 | LOW |

Las tres predicciones incluyen identificador, categoría, confianza, prioridad y explicación. Los resultados se han obtenido utilizando exclusivamente datos sintéticos.
