import pandas as pd


def cmTopulgadas(cm):
    """Convert centimeters to inches."""
    return cm / 2.54


# leer el archivo Excel
df = pd.read_excel('piezas_muebles.xlsx')

# Añadir una nueva columna con la conversión a pulgadas
df['Pulgadas'] = df['Centimetros'].apply(cmTopulgadas)
# Exportar el DataFrame modificado a un nuevo archivo Excel
df.to_excel('piezas_muebles_con_pulgadas.xlsx', index=False)

print("Archivo 'piezas_muebles_con_pulgadas.xlsx' creado con éxito.")
# leer el archivo Excel
df = pd.read_excel('piezas_muebles.xlsx')  
