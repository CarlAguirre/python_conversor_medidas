# Conversor de Medidas

Proyecto para convertir medidas de piezas de muebles de centímetros a pulgadas utilizando Python y Pandas.

## Descripción

Este proyecto consta de dos scripts principales:
- **creador_excel.py**: Genera un archivo Excel con datos de ejemplo de piezas de muebles en centímetros
- **conversor.py**: Lee el archivo Excel, convierte las medidas de centímetros a pulgadas y genera un nuevo archivo con ambas unidades

## Requisitos

- Python 3.7 o superior
- pandas
- openpyxl

## Instalación

1. Clona o descarga este repositorio
2. Crea un entorno virtual (opcional pero recomendado):
```bash
python -m venv .venv
source .venv/bin/activate  # En Linux/Mac
# o
.venv\Scripts\activate  # En Windows
```

3. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

1. Primero, genera el archivo Excel con los datos de ejemplo:
```bash
python creador_excel.py
```
Esto creará el archivo `piezas_muebles.xlsx`

2. Luego, ejecuta el conversor:
```bash
python conversor.py
```
Esto generará el archivo `piezas_muebles_con_pulgadas.xlsx` con una columna adicional que contiene las medidas en pulgadas

## Archivos generados

- `piezas_muebles.xlsx`: Archivo original con las medidas en centímetros
- `piezas_muebles_con_pulgadas.xlsx`: Archivo con las medidas en centímetros y pulgadas

## Fórmula de conversión

La conversión utiliza la fórmula estándar:
```
pulgadas = centímetros / 2.54
```
