# Registro de mejoras y trazabilidad

## Información del proyecto

- Universidad Andrés Bello
- Magíster en Ciencia de Datos e Inteligencia Artificial
- Asignatura: MCDI500 – Programación para la Ciencia de Datos
- Evaluación Sumativa 3 – Fase 4
- Estudiante: Fauricio Eduardo Corona Anfossi

## 1. Propósito

El presente documento registra las mejoras incorporadas durante la consolidación del proyecto, considerando la retroalimentación recibida en la primera evaluación, 
los desarrollos de las fases anteriores y los requisitos de la evaluación final.

## 2. Antecedentes

El proyecto tiene su origen en el trabajo académico desarrollado por el Grupo 7 durante las evaluaciones anteriores.

La tercera entrega se desarrolla individualmente, manteniendo la continuidad temática y metodológica del proyecto original.

## 3. Mejoras implementadas

### Fase 1. Definición del problema

**Observación inicial**

La comparación entre startups con y sin etiqueta de inteligencia artificial presentaba diferencias de antigüedad que podían afectar la interpretación de los resultados.

**Mejoras**

- Reformulación de la pregunta de investigación.
- Incorporación de la antigüedad como variable de análisis.
- Verificación de identificadores únicos.
- Revisión de la estructura y composición del dataset.
- Delimitación del alcance descriptivo del estudio.

**Evidencia**

- [Notebook F1](F1/F1.ipynb)
- [Commit 9e5aee3](https://github.com/fcorona-bit/G7-Programacion-Ciencia-de-Datos/commit/9e5aee3ec5ed8ce4cdc39e2231e2bd90be34e067)

### Fase 2. Limpieza y transformación de datos

**Observación inicial**

La primera entrega requería profundizar el procesamiento, la transformación y la validación del conjunto de datos.

**Mejoras**

- Identificación de valores faltantes.
- Imputación de 108 registros de tamaño de equipo.
- Tratamiento de 154 registros sin información de país.
- Corrección y registro de una antigüedad negativa.
- Exclusión de la aceleradora Y Combinator.
- Validación mediante instrucciones assert.
- Generación de una base depurada de 6.193 empresas.

**Evidencia**

- [Notebook F2](F2/F2.ipynb)
- [Base depurada](data/limpio.csv)
- [Perfil de variables](docs/perfil.csv)
- [Commit 4204164](https://github.com/fcorona-bit/G7-Programacion-Ciencia-de-Datos/commit/4204164e0e15fada2a5a837aed43881e7bafa61f)

### Fase 3. Arquitectura y eficiencia computacional

**Mejoras**

- Implementación de programación orientada a objetos.
- Aplicación de encapsulamiento, herencia y polimorfismo.
- Verificación de equivalencia entre F2 y F3.
- Pruebas de casos normales, límites y excepciones.
- Comparación de soluciones iterativas y vectorizadas.
- Medición de tiempos con timeit.
- Medición de memoria con tracemalloc.

**Resultados de eficiencia**

| Elementos | Ciclo (ms) | Vectorizado (ms) |
|---:|---:|---:|
| 1.000 | 0,1213 | 0,0013 |
| 10.000 | 1,1491 | 0,0051 |
| 100.000 | 12,3844 | 0,0229 |

Las mediciones corresponden a la ejecución local del proyecto y pueden variar según las características del equipo utilizado.

**Evidencia**

- [Notebook F3](F3/F3.ipynb)
- [Mediciones de eficiencia](docs/eficiencia.csv)
- [Commit 78b2d20](https://github.com/fcorona-bit/G7-Programacion-Ciencia-de-Datos/commit/78b2d20914121ddfdc9705d24677882b98573f02)

### Fase 4. Análisis y comunicación de resultados

**Mejoras**

- Construcción de tres visualizaciones analíticas.
- Incorporación de una comparación por año de antigüedad.
- Aplicación de estandarización directa.
- Definición de una población comparable.
- Análisis de sensibilidad.
- Generación de tablas de respaldo.
- Identificación de limitaciones metodológicas.

**Principales resultados**

| Indicador | Resultado |
|---|---:|
| Empresas analizadas | 6.193 |
| Empresas comparables | 5.044 |
| Brecha general | 19,5 puntos porcentuales |
| Brecha comparable sin ajuste | 10,0 puntos porcentuales |
| Brecha ajustada | 5,0 puntos porcentuales |

La estandarización por antigüedad permite abordar la principal observación metodológica recibida en la primera evaluación.

Los resultados muestran una reducción de la brecha dentro de la población comparable, sin establecer una relación causal.

**Evidencia**

- [Notebook F4](F4/F4.ipynb)
- [Visualizaciones](figuras/)
- [Resultados del ajuste](figuras/ajuste.csv)
- [Commit 9502af1](https://github.com/fcorona-bit/G7-Programacion-Ciencia-de-Datos/commit/9502af12412f6bf177f10a6c495947a3fb39d4b3)

## 4. Reproducibilidad técnica

Se incorporaron las siguientes mejoras:

- Utilización de rutas relativas.
- Identificación de dependencias y versiones.
- Configuración de un entorno virtual.
- Automatización de la ejecución de las cuatro fases.
- Validaciones de integridad y consistencia.

**Evidencia**

- [Dependencias](requirements.txt)
- [Script de ejecución](ejecutar.py)
- [Comprobación en Windows](COMPROBAR.cmd)
- [Commit 2ef2b2b](https://github.com/fcorona-bit/G7-Programacion-Ciencia-de-Datos/commit/2ef2b2b1d7979a5b7db1cde26faafab21b359101)

## 5. Documentación del proyecto

Se actualizó el archivo README incorporando:

- Información académica.
- Objetivos y metodología.
- Estructura del repositorio.
- Instrucciones de ejecución.
- Resultados principales.
- Acceso a visualizaciones y datos de respaldo.
- Antecedentes y contribuciones del proyecto.

**Evidencia**

- [README](README.md)
- [Commit b7704e9](https://github.com/fcorona-bit/G7-Programacion-Ciencia-de-Datos/commit/b7704e99648c405e609c0a7d10f42669c05218a6)

## 6. Control de versiones

Las publicaciones correspondientes a la consolidación individual del proyecto se encuentran registradas en la rama principal del repositorio.

[Consultar historial completo de commits](https://github.com/fcorona-bit/G7-Programacion-Ciencia-de-Datos/commits/main/)

## 7. Consideraciones finales

Las mejoras incorporadas permiten fortalecer la reproducibilidad técnica, la calidad del procesamiento de datos, la eficiencia computacional y la interpretación de los resultados.

Se mantienen como oportunidades de desarrollo futuro la incorporación de información longitudinal, el análisis por sectores económicos y la disponibilidad de fechas efectivas de cierre o adquisición de las empresas.
