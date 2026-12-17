# Análisis de continuidad operacional de startups de Y Combinator

## Información académica

- Universidad Andrés Bello
- Magíster en Ciencia de Datos e Inteligencia Artificial
- Asignatura: MCDI500 – Programación para la Ciencia de Datos
- Evaluación Sumativa 3 – Fase 4
- Estudiante: Fauricio Eduardo Corona Anfossi
- Docente: Omar Salinas Silva

## 1. Descripción del proyecto

El proyecto analiza la continuidad operacional de startups pertenecientes a Y Combinator, comparando empresas con y sin etiqueta de inteligencia artificial (IA).

El análisis incorpora la antigüedad de las empresas para abordar las diferencias de exposición temporal identificadas durante las evaluaciones anteriores.

## 2. Objetivo general

Analizar la relación entre la clasificación de las startups según su vinculación con la inteligencia artificial y su continuidad operacional, considerando la antigüedad desde su participación en Y Combinator.

## 3. Fuente de datos

Dataset: Y Combinator Companies.

Fuente: [Cotera](https://cotera.co/datasets/library/y-combinator-companies)

- Registros originales: 6.194
- Variables originales: 37
- Registros depurados: 6.193
- Empresas consideradas en el análisis ajustado: 5.044

## 4. Estructura del repositorio

| Directorio o archivo | Descripción |
|---|---|
| F1/ | Definición del problema y exploración inicial |
| F2/ | Limpieza y transformación de datos |
| F3/ | Programación orientada a objetos y eficiencia |
| F4/ | Visualizaciones, análisis y conclusiones |
| data/ | Datos originales y procesados |
| docs/ | Perfil de variables y mediciones de eficiencia |
| figuras/ | Gráficos y tablas de respaldo |
| requirements.txt | Dependencias del proyecto |
| ejecutar.py | Ejecución automatizada |
| COMPROBAR.cmd | Ejecución desde Windows |
| changelog.md | Registro de mejoras y trazabilidad |

## 5. Entorno de desarrollo

El proyecto fue ejecutado en Windows utilizando:

- Python 3.12.10
- Pandas 2.2.3
- NumPy 2.3.5
- Matplotlib 3.10.8
- JupyterLab 4.7.0

## 6. Instrucciones de ejecución

### Clonar el repositorio

```bash
git clone https://github.com/fcorona-bit/G7-Programacion-Ciencia-de-Datos.git
cd G7-Programacion-Ciencia-de-Datos
```

### Crear y activar un entorno virtual en Windows (CMD)

```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
```

### Instalar dependencias

```cmd
python -m pip install -r requirements.txt
python -m pip install jupyterlab==4.7.0
```

### Ejecución automatizada

```cmd
python ejecutar.py
```

### Ejecución mediante JupyterLab

```cmd
python -m jupyterlab
```

Ejecutar los notebooks en el siguiente orden:

1. [Fase 1](F1/F1.ipynb)
2. [Fase 2](F2/F2.ipynb)
3. [Fase 3](F3/F3.ipynb)
4. [Fase 4](F4/F4.ipynb)

Se recomienda reiniciar el kernel y ejecutar todas las celdas de cada notebook antes de avanzar al siguiente.

## 7. Metodología

El desarrollo considera las siguientes actividades:

- Exploración y caracterización del conjunto de datos.
- Identificación y tratamiento de valores faltantes.
- Corrección y registro de anomalías.
- Implementación de programación orientada a objetos.
- Validación de equivalencia entre implementaciones.
- Evaluación de eficiencia computacional.
- Estandarización directa por antigüedad.
- Análisis de sensibilidad.
- Construcción de visualizaciones analíticas.

## 8. Principales resultados

| Indicador | Resultado |
|---|---:|
| Tasa operacional con etiqueta IA | 84,8 % |
| Tasa operacional sin etiqueta IA | 65,3 % |
| Brecha general | 19,5 puntos porcentuales |
| Brecha en población comparable | 10,0 puntos porcentuales |
| Brecha ajustada por antigüedad | 5,0 puntos porcentuales |

La diferencia observada se reduce aproximadamente a la mitad al estandarizar la distribución de antigüedad dentro de la población comparable.

Los resultados tienen un alcance descriptivo y no permiten establecer una relación causal.

## 9. Visualizaciones

Las visualizaciones generadas mediante Matplotlib permiten
analizar la composición temporal y la continuidad operacional
de las startups estudiadas.

| Figura | Visualización | Datos de respaldo |
|---|---|---|
| 1 | [Distribución por antigüedad](figuras/1.png) | [CSV](figuras/composicion.csv) |
| 2 | [Continuidad operacional general](figuras/2.png) | [CSV](figuras/tasas.csv) |
| 3 | [Comparación ajustada por antigüedad](figuras/3.png) | [CSV](figuras/ajuste.csv) |

Las figuras y sus respectivas tablas pueden reproducirse
mediante la ejecución del notebook de la Fase 4.

[Consultar notebook con resultados gráficos](F4/F4.ipynb)

## 10. Validación y reproducibilidad

El proyecto incorpora controles sobre identificadores únicos, valores faltantes, consistencia de variables, equivalencia de resultados y manejo de excepciones.

Las mediciones de eficiencia se realizaron sobre conjuntos de 1.000, 10.000 y 100.000 elementos mediante timeit y tracemalloc.

Los tiempos de ejecución pueden variar dependiendo de las características del equipo utilizado.

## 11. Antecedentes y trazabilidad

El proyecto da continuidad al trabajo académico desarrollado en las evaluaciones anteriores por el Grupo 7 y al desarrollo de la segunda entrega documentado por Daniel Castillo.

La tercera evaluación se desarrolla individualmente, incorporando las observaciones recibidas en la primera evaluación y las mejoras metodológicas correspondientes.

Se utilizó asistencia de inteligencia artificial para apoyar la preparación del código, las pruebas y la documentación.
Los cuatro notebooks fueron ejecutados y sus resultados revisados por el estudiante en su entorno local.

[Repositorio original del Grupo 7](https://github.com/Marco-Basso-B/Grupo-7-Programacion-Ciencia-de-Datos)

[Antecedentes de la segunda entrega](https://github.com/DanielCas7illo/U-Andres-Bello/tree/6e7c41c41bde1cf2707aec7b28206e48b8a3a136)

[Registro de mejoras](changelog.md)

[Historial de commits](https://github.com/fcorona-bit/G7-Programacion-Ciencia-de-Datos/commits/main/)
