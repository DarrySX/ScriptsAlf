# Comparativa de Listas de Trabajadores

Este script en Python permite comparar dos listas en formato Excel (una "Matriz de Observados" y una "Lista Negra") para encontrar coincidencias y diferencias entre las personas de ambas listas.

## Características

- **Normalización de Texto**: Elimina tildes, signos de puntuación y convierte todo a mayúsculas para asegurar que la comparación sea limpia.
- **Independiente del Orden**: Genera una "clave canónica" que ordena alfabéticamente los nombres y apellidos. Esto permite que "PÉREZ JUAN" y "JUAN PEREZ" sean reconocidos como la misma persona.
- **Exportación en Excel**: Genera un archivo con múltiples hojas detallando la intersección y las diferencias.

## Requisitos

Para poder ejecutar el script, necesitas tener Python instalado junto con las siguientes librerías:

```bash
pip install pandas openpyxl
```

## Archivos de Entrada

El script espera los siguientes archivos Excel en el mismo directorio de ejecución (nombres configurables dentro del script):

1. `LISTA-MATRIZ-OBSERVADOS-OBRA-2026.xlsx`: Debe contener una columna llamada `TRABAJADOR` con el nombre completo.
2. `lista-negra-obra-2026-05-07.xlsx`: Debe contener las columnas `Apellido Paterno`, `Apellido Materno` y `Nombres`.

## Uso

Simplemente ejecuta el script en tu terminal:

```bash
python Comparativa.py
```

Al terminar, la consola mostrará un resumen cuantitativo con la cantidad de registros únicos procesados, los que coinciden y los que existen de forma aislada en cada lista.

## Archivos de Salida

Se generará automáticamente un archivo llamado `resultado_comparativa.xlsx` con tres hojas:

- **Coincidencias**: Personas que se encuentran en ambas listas.
- **Solo_Lista_Negra**: Personas que únicamente están presentes en el archivo de lista negra.
- **Solo_Matriz**: Personas que únicamente están presentes en la matriz de observados.
