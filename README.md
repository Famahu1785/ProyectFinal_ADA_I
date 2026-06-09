# Motor de Consultas sobre Datos Comprimidos por Rangos

Proyecto Final de **Análisis y Diseño de Algoritmos I** desarrollado en Python.

## Descripción

Este proyecto implementa un motor de consultas para secuencias representadas mediante **rangos comprimidos**, permitiendo realizar búsquedas, consultas, actualizaciones y operaciones sobre intervalos sin expandir completamente los datos en memoria.

La solución está diseñada para trabajar eficientemente con dominios muy grandes, donde almacenar la secuencia completa sería inviable.

## Integrantes

* Juan Cruz
* Jhoan Fabricio
* Samuel Ocampo
* Rigoberto Ospina

## Problema Resuelto

Se trabajó sobre el problema:

**Motor de consultas sobre datos comprimidos por rangos**

Una secuencia como:

```text
1 1 1 1 1 3 3 3 2 2 2 2
```

se almacena internamente como:

```text
Valor  Inicio  Fin
1      1       5
3      6       8
2      9       12
```

Esto reduce significativamente el consumo de memoria y permite procesar consultas de manera eficiente.

## Funcionalidades Implementadas

### VALUE posicion

Obtiene el valor almacenado en una posición específica.

**Ejemplo**

```text
VALUE 10
```

**Salida**

```text
VALUE 10 = 2
```

---

### COUNT_RANGES

Retorna la cantidad de rangos almacenados.

---

### SUM inicio fin

Calcula la suma de los valores contenidos en un intervalo.

---

### FREQUENCY valor

Calcula la frecuencia total de un valor dentro de la secuencia.

---

### MAX_RANGE inicio fin

Obtiene el valor máximo presente en un intervalo.

---

### MIN_RANGE inicio fin

Obtiene el valor mínimo presente en un intervalo.

---

### UPDATE inicio fin valor

Actualiza un rango completo con un nuevo valor.

---

### MERGE

Fusiona rangos consecutivos que poseen el mismo valor.

---

### DECOMPRESS inicio fin

Descomprime únicamente el segmento solicitado.

## Estructura del Proyecto

```text
PROYECTO_ADA/
│
├── __pycache__/
│
├── datos_prueba.txt
├── documento_tecnico.docx
├── Informe ADA.pdf
│
├── entrada.txt
│
├── main.py
├── motor_rangos.py
├── rango.py
│
└── README.md
```

### Descripción de los archivos

| Archivo                  | Descripción                                                                                   |
| ------------------------ | --------------------------------------------------------------------------------------------- |
| `main.py`                | Punto de entrada del programa. Gestiona la ejecución general del sistema.                     |
| `motor_rangos.py`        | Implementa la lógica principal del motor de consultas y operaciones sobre rangos comprimidos. |
| `rango.py`               | Define la estructura de datos utilizada para representar cada rango.                          |
| `entrada.txt`            | Archivo de entrada con los rangos iniciales y las operaciones a ejecutar.                     |
| `datos_prueba.txt`       | Casos de prueba utilizados durante el desarrollo y validación del proyecto.                   |
| `documento_tecnico.docx` | Documento técnico entregado para el proyecto.                                                 |
| `Informe ADA.pdf`        | Informe final del proyecto.                                                                   |
| `__pycache__/`           | Archivos generados automáticamente por Python.                                                |

## Estrategia de Divide y Vencer

La operación `VALUE` utiliza una búsqueda binaria sobre los rangos ordenados.

En cada iteración se divide el espacio de búsqueda en dos mitades, descartando una de ellas hasta localizar el rango que contiene la posición solicitada.

### Caso Base

Se encuentra el rango que contiene la posición buscada.

### División

El conjunto de rangos se divide en dos mitades mediante el cálculo del índice medio.

### Complejidad

```text
O(log R)
```

donde:

* `R` = número de rangos almacenados.

## Complejidad de las Operaciones

| Operación    | Complejidad |
| ------------ | ----------- |
| VALUE        | O(log R)    |
| COUNT_RANGES | O(1)        |
| SUM          | O(R)        |
| FREQUENCY    | O(R)        |
| MAX_RANGE    | O(R)        |
| MIN_RANGE    | O(R)        |
| UPDATE       | O(R)        |
| MERGE        | O(R)        |
| DECOMPRESS   | O(R + K)    |

Donde:

* `R` = número de rangos almacenados.
* `K` = cantidad de elementos descomprimidos.

## Distribución de Responsabilidades

### Juan Cruz

* Diseño de la estructura principal del sistema.
* Implementación del almacenamiento de rangos.
* Inserción y eliminación de rangos.
* Operaciones `VALUE` y `COUNT_RANGES`.

### Jhoan Fabricio

* Implementación de consultas:

  * `SUM`
  * `FREQUENCY`
  * `MAX_RANGE`
  * `MIN_RANGE`
* Análisis de complejidad temporal.
* Documentación de la estrategia Divide y Vencer.

### Samuel Ocampo

* Implementación de:

  * `UPDATE`
  * `MERGE`
* Manejo de división y fusión de rangos.
* Gestión de actualizaciones sobre intervalos.

### Rigo

* Integración general del sistema.
* Lectura y escritura de archivos.
* Implementación de `DECOMPRESS`.
* Casos de prueba y validación.

## Restricciones Consideradas

* No se expande la secuencia completa.
* No se utilizan estructuras avanzadas prohibidas por el proyecto.
* Se trabaja directamente sobre la representación comprimida.
* Se optimiza el uso de memoria para dominios grandes.
* Se implementan estructuras y algoritmos propios.

## Tecnologías Utilizadas

* Python 3
* Programación Orientada a Objetos (POO)
* Búsqueda Binaria
* Divide y Vencer
* Procesamiento de Archivos
* Análisis de Complejidad Algorítmica

## Ejecución

### Requisitos

* Python 3.10 o superior

### Ejecutar

```bash
python main.py
```

El programa leerá automáticamente:

```text
entrada.txt
```

y generará:

```text
salida.txt
```

## Conceptos Aplicados

* Análisis de complejidad temporal.
* Optimización de memoria.
* Estructuras de datos personalizadas.
* Manipulación de intervalos.
* Procesamiento de archivos.
* Divide y Vencer.
* Búsqueda binaria.
* Representación comprimida de datos.

## Conclusiones

La utilización de rangos comprimidos permite reducir significativamente el uso de memoria y procesar consultas sobre grandes volúmenes de datos sin necesidad de expandir la secuencia completa. Además, la implementación demuestra la aplicación práctica de técnicas fundamentales de Análisis y Diseño de Algoritmos, especialmente en optimización de estructuras, manejo eficiente de intervalos y estrategias de Divide y Vencer.
